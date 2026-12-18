# mmalicki/kanade-flame-25hz-v2

## Resumen

Kanade Clean → FLAME 2023 Open v2 es un modelo de destilación de animación facial que predice coeficientes de expresión FLAME a 25 fotogramas por segundo a partir de identificadores de contenido de audio de Kanade Clean. Lo desarrolla el usuario mmalicki y es la segunda versión de una línea de modelos destilados: un estudiante convolucional temporal de 206.117 parámetros que imita la salida de dos profesores, Callable LipSync Tiny y ARTalk, sin necesidad de ejecutar ninguno de los dos en inferencia.

El problema que resuelve es el de la animación facial en tiempo real en el navegador: el modelo es lo bastante pequeño (206.117 parámetros) para ejecutarse en WebAssembly con ONNX Runtime Web con una latencia media de 0,398 ms por fotograma en Chromium 140 con un solo hilo. La versión v2 añade una segunda señal de supervisión procedente de ARTalk mediante un análisis de correlación canónica regularizado, lo que mejora métricas de apertura labial y movimiento mandibular respecto a v1 y a un control sin pérdida de ARTalk.

El modelo no predice rotación de cabeza, ojos ni lengua, y solo se ha evaluado con una hablante en inglés; otros hablantes e idiomas quedan sin probar según la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional temporal (estudiante de destilación) |
| Parametros totales | 206.117 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 21 fotogramas de entrada (16 pasados, el actual y 4 futuros, 160 ms) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | ONNX (FP32) y checkpoint PyTorch (best.pt), ambos comprimidos con xz; adaptador JavaScript (student.mjs) |

## Arquitectura y entrenamiento

El estudiante es una red convolucional temporal de 206.117 parámetros que recibe una ventana de 21 identificadores de tokens int32 (16 fotogramas pasados, el actual y 4 futuros) y produce 103 valores float32: 100 coeficientes de expresión FLAME seguidos de tres componentes de eje-ángulo de mandíbula en radianes. Los componentes Y y Z de la mandíbula son constantes heredadas del profesor de referencia. La salida se genera a 25 Hz y el adaptador JavaScript gestiona el relleno de los extremos de cada clip, incluidos clips de menos de cinco fotogramas.

El entrenamiento parte del dataset emparejado de v1, con 553 segmentos de entrenamiento y 105.391 fotogramas originales, a los que se añaden dos variantes de velocidad (re-codificación de audio a 15/16 y 17/16) que aportan 112.414 y 99.172 fotogramas, sumando 316.977 fotogramas de entrenamiento. Las llamadas de entrenamiento, validación y test se mantienen disjuntas. Los objetivos FLAME 2023 Open provienen de Callable LipSync Tiny 0.5.0, y como segundo profesor se ejecutó el checkpoint ARTalk wav2vec de 489.538.346 parámetros con estilo natural_0 y sin renderizado. Un análisis de correlación canónica regularizado sobre las llamadas de entrenamiento empareja expresión y movimiento mandibular de ARTalk con coordenadas 3D de diez puntos labiales y la barbilla de Callable, evitando asumir que las bases de expresión coinciden.

Durante el entrenamiento, una cabeza auxiliar predice cuatro coordenadas de movimiento de ARTalk y una segunda pérdida actúa sobre las tres direcciones más correlacionadas directamente sobre la geometría labial del estudiante, con peso decreciente donde los profesores discrepan. La cabeza auxiliar se descarta en inferencia. Se entrenaron tres configuraciones, cada una con un control emparejado de misma semilla, tasa de aprendizaje, objetivo geométrico, aumento de velocidad y EMA, pero con pérdida de ARTalk cero. El dropout de atención de Kanade fue cero y cada lote nuevo debía producir identificadores de token idénticos dos veces sin re-sembrar.

## Capacidades

- Predicción de animación facial a 25 Hz a partir de identificadores de contenido de audio de Kanade Clean en el rango [0, 12799]; la tokenización de audio es externa al modelo.
- Generación de 100 coeficientes de expresión FLAME 2023 Open y tres componentes de eje-ángulo de mandíbula (X variable; Y y Z constantes).
- Inferencia en navegador mediante ONNX Runtime Web 1.22.0 con WebAssembly, con un hilo y adaptador JavaScript incluido.
- Inferencia en PyTorch mediante checkpoint `best.pt`.
- Procesamiento en streaming con ventana deslizante de 21 fotogramas y relleno automático de extremos de clip.
- No predice rotación de cabeza, ojos ni lengua.
- No incluye capacidades de texto, código, matemáticas, visión, tool calling ni agentes: es un modelo específico de animación facial.
- Capacidad multilingüe no demostrada: solo evaluado en inglés con una hablante.

## Casos de uso

- Avatares en navegador en tiempo real: el modelo se integra con ONNX Runtime Web y el adaptador `student.mjs` para animar un avatar FLAME a partir de audio tokenizado, con 0,398 ms de media por fotograma en Chromium 140 con un hilo WASM, lo que deja margen para renderizado y tokenización.
- Aplicaciones web de bajo consumo: al ocupar 206.117 parámetros y ejecutarse en WebAssembly, es adecuado para clientes donde no se puede desplegar un modelo grande de lip-sync en servidor.
- Telefonía o VoIP con animación de avatar: la ventana de 21 fotogramas (160 ms de futuro) permite generar animación con latencia acotada y streaming secuencial de tokens.
- Doblaje y post-producción asistida: se puede usar como generador rápido de curvas de expresión FLAME para previsualizar sincronización labial antes de un renderizado final con un modelo mayor.
- Integración en pipelines de motores de juego o WebGL: la salida de 100 coeficientes de expresión más mandíbula encaja directamente en plantillas FLAME y puede alimentar blendshapes o huesos de mandíbula.
- Evaluación comparativa de destilación: el repositorio incluye `evaluation.json`, `wasm.json` y señales de proyección, útil como referencia reproducible para estudiar destilación multi-profesor en animación facial.
- Herramienta educativa o de investigación sobre FLAME: permite experimentar con coeficientes de expresión y mandíbula sin depender de los profesores de 489 millones de parámetros.

## Benchmarks y rendimiento

Resultados en el split de test (26.277 fotogramas de 147 segmentos de una conversación separada con la misma hablante). Las distancias miden acuerdo con Callable Tiny sobre una plantilla FLAME fija; la última fila mide acuerdo con ARTalk mediante cuatro coordenadas de movimiento estandarizadas. Ninguno de los profesores aporta un escaneo facial de referencia real.

| Metrica | v1 | Fine-tuning sin perdida ARTalk | v2 |
|---|---:|---:|---:|
| Distancia 3D de puntos labiales, mm (menor mejor) | 0,996 | 0,948 | **0,943** |
| MAE de apertura labial central, mm (menor mejor) | 1,162 | 1,105 | **1,093** |
| MAE de apertura central en fotogramas casi cerrados, mm (menor mejor) | 0,928 | 0,837 | **0,829** |
| MAE de mandibula X, grados (menor mejor) | 0,490 | 0,470 | **0,467** |
| Error absoluto p95 de apertura central, mm (menor mejor) | 3,832 | 3,690 | **3,661** |
| F1 de fotogramas de casi cierre (mayor mejor) | 0,767 | 0,781 | **0,782** |
| Referencias casi cerradas predichas por encima de 4 mm (menor mejor) | 296 | **256** | 258 |
| MAE de movimiento compartido ARTalk (menor mejor) | 0,511 | 0,499 | **0,473** |

"Casi cerrado" significa un hueco central de 2 mm o menos; hay 2.754 fotogramas de referencia de este tipo. La model card advierte de que la mayor parte de la mejora en error de posición labial también se produjo en el control emparejado, y que añadir ARTalk mejoró esa métrica alrededor de un 0,5 % relativo frente al control. El control cometió dos fallos grandes menos en fotogramas casi cerrados.

Rendimiento en navegador (Chromium 140, un hilo WASM, 1.000 llamadas secuenciales tras calentamiento): 0,398 ms de media y 0,500 ms p95. La diferencia absoluta máxima frente a PyTorch en la comprobación de streaming fue de 1,91e-6. Estos tiempos excluyen tokenización, carga y gráficos.

## Requisitos de hardware

- VRAM: el modelo tiene 206.117 parámetros en FP32, aproximadamente 0,8 MB de pesos; cabe en cualquier GPU, CPU o incluso en memoria de navegador.
- GPU recomendadas: no requiere GPU; funciona en CPU y en WebAssembly. Cualquier GPU consumer (RTX 4090, RTX 3060, integradas) es sobrada.
- Cabe en GPU consumer: sí, en todas, y también en CPU y navegador.
- Opciones de despliegue: ONNX Runtime Web 1.22.0 (WASM, con `ort.wasm.min.mjs`, `ort-wasm-simd-threaded.mjs` y `ort-wasm-simd-threaded.wasm`), PyTorch con `best.pt`, y cualquier runtime compatible con ONNX en servidor.
- Latencia y throughput: 0,398 ms de media y 0,500 ms p95 por fotograma en Chromium 140 con un hilo WASM; equivale a más de 2.500 fotogramas por segundo en ese entorno, muy por encima de los 25 Hz necesarios.
- Integración: descarga con `hf download mmalicki/kanade-flame-25hz-v2 student.onnx.xz best.pt.xz SHA256SUMS student.mjs --local-dir kanade-v2`, descompresión con `xz -dk` y verificación con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanade Clean → FLAME v2 (este) | 206.117 | 21 fotogramas (160 ms de futuro) | 0,398 ms/fotograma en WASM; MAE apertura 1,093 mm | no disponible | Hugging Face, ONNX + PyTorch + JS |
| Kanade Clean → FLAME v1 | 206.117 (misma arquitectura) | 21 fotogramas | MAE apertura 1,162 mm; 3D labial 0,996 mm | no disponible | Hugging Face, preservado en época 33 |
| Callable LipSync Tiny 0.5.0 | no disponible | no disponible | Profesor de referencia para objetivos FLAME | no disponible | GitHub callabledev/callable-lipsync |
| ARTalk wav2vec | 489.538.346 | no disponible | Profesor de movimiento; MAE compartido 0,473 (v2) | no disponible | Hugging Face xg-chu/ARTalk |

## Limitaciones y advertencias

- Solo evaluado con una hablante y en inglés; otros hablantes e idiomas quedan sin probar según la model card.
- No predice rotación de cabeza, ojos ni lengua; los componentes Y y Z de la mandíbula son constantes heredadas del profesor.
- Ninguno de los profesores aporta un escaneo facial de referencia real: las métricas miden acuerdo con profesores, no fidelidad a movimiento facial real.
- La mejora de v2 sobre el control sin pérdida ARTalk es pequeña en algunas métricas (alrededor de 0,5 % relativo en error de posición labial) y el control cometió dos fallos grandes menos en fotogramas casi cerrados.
- El modelo depende de la tokenización externa de audio con Kanade Clean 25 Hz en el rango [0, 12799]; no incluye el tokenizador.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio figura con 0,0 GB y 0 descargas, lo que sugiere un modelo muy reciente o poco difundido; conviene verificar la integridad con SHA256SUMS.
- Los tiempos de navegador excluyen tokenización, carga y gráficos, por lo que la latencia real de una aplicación será mayor.
- Requiere emparejar el adaptador `student.mjs` con los assets WASM exactos de onnxruntime-web 1.22.0.

## Enlaces

- Hugging Face: https://huggingface.co/mmalicki/kanade-flame-25hz-v2
- Modelo base (v1): https://huggingface.co/mmalicki/kanade-flame-25hz
- v1 preservado en época 33: https://huggingface.co/mmalicki/kanade-flame-25hz/tree/b3c6cfac5cc6fa79138733ce8f22fbb51c0263a6
- Grafo ONNX FP32: https://huggingface.co/mmalicki/kanade-flame-25hz-v2/resolve/main/student.onnx.xz
- Checkpoint PyTorch: https://huggingface.co/mmalicki/kanade-flame-25hz-v2/resolve/main/best.pt.xz
- Adaptador JavaScript: https://huggingface.co/mmalicki/kanade-flame-25hz-v2/blob/main/student.mjs
- Evaluación: https://huggingface.co/mmalicki/kanade-flame-25hz-v2/blob/main/evaluation.json
- Tiempos en navegador: https://huggingface.co/mmalicki/kanade-flame-25hz-v2/blob/main/wasm.json
- Dataset v1: https://huggingface.co/datasets/mmalicki/kanade-flame-25hz/tree/b8056e34bf7d9c6673a0f0ab4286105dd8b56c91
- Kanade Clean 25 Hz: https://huggingface.co/frothywater/kanade-25hz-clean/tree/cb2c8f10959ff0e5d3e97c9b82fcc3779c9532a5
- Callable LipSync: https://github.com/callabledev/callable-lipsync
- ARTalk wav2vec: https://huggingface.co/xg-chu/ARTalk/tree/6fbead6606ecd147865a9f7e1bc3f02940fdd78c
- Dataset open-yap-1k: https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k
