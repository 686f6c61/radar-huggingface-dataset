# mmalicki/kanade-flame-25hz-v3

## Resumen

Kanade Clean → FLAME 2023 Open v3 es un modelo de animación facial que predice articulación facial a 25 Hz a partir de identificadores Kanade Clean. Lo desarrolla el usuario mmalicki y se distribuye como grafo ONNX para ejecución en navegador mediante ONNX Runtime Web y WASM. No es un modelo de lenguaje: es un sistema de animación procedente de voz que estima coeficientes de expresión FLAME (100 coeficientes de expresión más 3 componentes de ángulo-eje de mandíbula en radianes) por token.

La versión v3 parte de los pesos congelados de v2 (206.117 parámetros) y añade una red convolucional temporal de 35.336 parámetros que estima el esfuerzo vocal a partir de las cinco coordenadas FSQ decodificadas. Incorpora detección automática de grito y tres controles manuales (esfuerzo vocal, sonrisa e ira). El interés actual radica en que permite animación facial en tiempo real en el navegador con latencia inferior a 1 ms por paso en WASM de un solo hilo, sin depender de un servidor de inferencia.

El modelo está orientado a inglés, no genera audio ni movimiento de cabeza, mirada o lengua, y su licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal (TCN) sobre predicciones de v2; grafo ONNX FP32 de 1.275.682 bytes |
| Parametros totales | 241.453 (206.117 de v2 congelados + 35.336 de la red de esfuerzo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40 IDs previos + ID actual + 4 IDs futuros en la red de esfuerzo; v2 usa 16 fotogramas pasados, el actual y 4 futuros |
| Tipos de cuantizacion | No disponible (solo FP32) |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | ONNX (dividido en student.onnx.part1 y student.onnx.part2), checkpoint effort.pt, adaptador student.mjs |

## Arquitectura y entrenamiento

El núcleo de animación es v2, una red que predice cada pose facial usando 16 fotogramas pasados, el fotograma actual y 4 futuros, con coarticulación aprendida. Sobre esos pesos congelados, v3 añade una red convolucional temporal de 35.336 parámetros que estima el esfuerzo vocal a partir de las cinco coordenadas FSQ decodificadas y que ve hasta 40 IDs previos y 4 futuros. Los scores se agrupan solo sobre tokens válidos, se mapean mediante una rampa ajustada en validación y se suavizan.

La respuesta facial al esfuerzo y los dos controles de emoción (sonrisa e ira) están definidos manualmente sobre FLAME 2023 Open. El conjunto BERSt aporta audio y etiquetas únicamente: no hay supervisión 3D para caras gritando en este experimento. Para controlar la apertura extra de mandíbula, v3 combina tres predicciones solapadas de v2, aplica un historial ponderado del hueco labial central para propagar la apertura a través de una vocal y una compuerta sobre el hueco actual que suprime la apertura añadida por debajo de 2,35 mm. La red de articulación no recibió nuevas etiquetas de fonemas. Datasets citados: Rosie-Lab/BERSt, mmalicki/kanade-flame-25hz y TheAgenticDataCompany/open-yap-1k.

## Capacidades

- Predicción de articulación facial a 25 Hz a partir de IDs Kanade Clean (rango 0 a 12799).
- Salida por paso: Float32Array con 100 coeficientes de expresión FLAME seguidos de 3 componentes de ángulo-eje de mandíbula en radianes.
- Detección automática de esfuerzo vocal (grito) con score crudo (row.score) e intensidad aplicada (row.effort).
- Controles manuales por token: effort (0 a 1), smile (0 a 1) y anger (0 a 1), encolados junto al token correspondiente.
- Modo de esfuerzo automático por defecto ({} o {effort: -1}) o retorno al movimiento original de v2 con {effort: 0} y los otros controles a cero.
- Ejecución en navegador con ONNX Runtime Web 1.22.0 (WASM), con adaptador JavaScript (Articulation.load, step, flush, close).
- Lookahead de 4 fotogramas (160 ms) en el detector; opción effortHistory: 24 para acortar la memoria del detector.
- No genera audio, movimiento de cabeza, mirada ni movimiento de lengua.

## Casos de uso

- Avatares en navegador en tiempo real: el adaptador WASM procesa pasos secuenciales con 0,784 ms de media y 0,800 ms p95 en Chromium 140 con un hilo, lo que permite animar un avatar a 25 Hz sin servidor de inferencia.
- Animación de personajes en videojuegos web: la salida de 103 valores por fotograma se enruta directamente a un rig FLAME, con controles de sonrisa e ira para expresividad sin reentrenamiento.
- Doblaje y locución automatizada: a partir de IDs Kanade Clean derivados de audio en inglés, se genera sincronía labial con coarticulación y detección de gritos para escenas de diálogo.
- Herramientas de accesibilidad y comunicación aumentativa: conversión de habla a animación facial en el cliente, sin enviar audio a un servidor, gracias a la ejecución local en WASM.
- Edición de animación con curvas de control: los parámetros effort, smile y anger se pueden ramificar por fotograma (por ejemplo, rampa de 4 fotogramas a esfuerzo completo) para ajustar interpretaciones concretas.
- Integración en pipelines de previsualización: el grafo ONNX de 1.275.682 bytes se carga en memoria y se ejecuta junto a otros modelos de ORT, útil para prototipado rápido de animación facial en el navegador.
- Evaluación de detección de grito en habla continua: el score crudo por clip y por fotograma permite construir un clasificador de esfuerzo vocal con AUROC de 0,930 a nivel de clip en el split de test de BERSt.

## Benchmarks y rendimiento

Evaluación en el split de test oficial de BERSt: 529 clips etiquetados de 10 hablantes no vistos (se excluyeron 3 filas marcadas como n/a). Umbral de 0,49 sobre la media del score crudo por clip, elegido en validación.

| Evaluación | AUROC | Balanced accuracy | Sensitivity | Specificity |
|---|---:|---:|---:|---:|
| Clip | 0,930 | 84,7% | 79,4% | 90,0% |
| Clip, solo mujeres (355 clips, 7 hablantes) | 0,945 | 86,1% | 84,8% | 87,5% |
| Fotogramas individuales, etiquetas débiles | 0,885 | 79,5% | 73,0% | 86,0% |

Rendimiento de inferencia: Chromium 140 en el host de entrenamiento, un hilo WASM, 1.000 pasos secuenciales tras el calentamiento. El adaptador final midió 0,784 ms de media y 0,800 ms p95; tres ejecuciones dieron 0,78–0,81 ms de media y 0,8–0,9 ms p95. Error absoluto máximo frente a la referencia PyTorch en la comprobación final: 2,39e-6. Estas cifras excluyen el codificador de audio, la carga del grafo y el renderizado.

## Requisitos de hardware

- VRAM estimada: no disponible; el grafo ONNX FP32 ocupa 1.275.682 bytes (aproximadamente 1,2 MB), por lo que el consumo es mínimo.
- GPU recomendadas: no disponible; el modelo está diseñado para CPU mediante WASM en navegador.
- Cabe en cualquier GPU de consumo y en CPU sin aceleración dedicada.
- Opciones de despliegue: ONNX Runtime Web 1.22.0 (WASM) en navegador con el adaptador student.mjs; el grafo ONNX ensamblado también funciona directamente. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 0,784 ms de media y 0,800 ms p95 por paso en WASM de un hilo (Chromium 140), equivalente a más de 1.000 pasos por segundo en secuencia, muy por encima de los 25 Hz necesarios.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanade-flame-25hz-v3 | TCN sobre predicciones v2 + detector de esfuerzo | 241.453 | 40 pasados + 4 futuros (detector); 16 + 4 (v2) | No disponible | Hugging Face, ONNX/WASM |
| kanade-flame-25hz-v2 | Red de animación facial | 206.117 | 16 pasados + 4 futuros | No disponible | Hugging Face |
| kanade-flame-25hz (v1) | Red de animación facial | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre v3, v2 y v1 en la información proporcionada, ni de modelos externos comparables documentados.

## Limitaciones y advertencias

- No hay supervisión 3D para caras gritando: la respuesta facial al esfuerzo está definida manualmente sobre FLAME 2023 Open, no aprendida de datos 3D.
- El detector tiene 4 fotogramas (160 ms) de lookahead y puede tardar más en responder a cambios abruptos; para cues precisos por fotograma se recomienda el esfuerzo manual.
- Los valores de effort y score son señales de animación sin escala de sonoridad calibrada.
- El modelo no genera audio, movimiento de cabeza, mirada ni lengua; la tokenización y el renderizado son externos.
- Solo soporta inglés y IDs Kanade Clean (0 a 12799); fuera de ese rango o de ese esquema de tokens no es utilizable.
- La licencia no está especificada, por lo que el uso comercial no está autorizado de forma explícita en la información disponible.
- Riesgo de sesgo: la evaluación separada por género muestra métricas distintas (AUROC 0,945 en mujeres frente a 0,930 global), lo que sugiere dependencia del hablante; no hay datos de sesgo por acento o edad.
- La métrica de fotogramas individuales usa etiquetas débiles (balanced accuracy 79,5%), inferior a la evaluación por clip.
- El grafo debe ensamblarse a partir de dos partes y servirse con ONNX Runtime Web 1.22.0; el adaptador debe inicializarse antes de otras sesiones de ORT.
- Se recomienda flush en los límites reales de enunciado y repetir los IDs de borde fuera de cada clip.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/kanade-flame-25hz-v3
- Versión v2: https://huggingface.co/mmalicki/kanade-flame-25hz-v2
- Versión v1: https://huggingface.co/mmalicki/kanade-flame-25hz
- Dataset Rosie-Lab/BERSt: https://huggingface.co/datasets/Rosie-Lab/BERSt
- Dataset mmalicki/kanade-flame-25hz: https://huggingface.co/datasets/mmalicki/kanade-flame-25hz
- Dataset TheAgenticDataCompany/open-yap-1k: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
- Archivos citados en la model card: student.mjs, effort.pt, evaluation.json, wasm-final.json, TRAINING.md, student.onnx.part1, student.onnx.part2, assemble.py, SHA256SUMS (disponibles en el repositorio del modelo)
