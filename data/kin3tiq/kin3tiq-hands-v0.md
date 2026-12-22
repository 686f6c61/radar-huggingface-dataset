# kin3tiq/kin3tiq-hands-v0

## Resumen

Kin3tiq Hands v0 es un modelo de clasificacion de video muy ligero (repo de 0,1 GB) desarrollado por kin3tiq que identifica tareas de manipulacion manual a partir de clips de video en primera persona (egocentricos) grabados con moviles. El modelo se distribuye en formato ONNX y esta orientado a robotica y embodied AI, concretamente a reconocimiento de acciones sobre manos humanas.

Tecnicamente no es un transformer de extremo a extremo, sino un pipeline de dos etapas: un codificador de imagen CLIP ViT-B/32 cuantizado que extrae un embedding de 512 dimensiones por fotograma, y una cabeza lineal entrenada sobre esos embeddings que produce probabilidades sobre 8 clases de tarea. El modelo se entreno exclusivamente con 715 clips verificados de 88 contribuyentes del dataset kin3tiq/kin3tiq-hands.

Su relevancia radica en que demuestra un enfoque reproducible y de bajo coste para reconocimiento de acciones: scripts de entrenamiento publicados, evaluacion por contribuyente (evitando fuga de identidad) y ejecucion en navegador sin enviar el video fuera del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP ViT-B/32 (codificador de imagen cuantizado) + cabeza lineal sobre pooling concat(mean, max) de embeddings |
| Parametros totales | no disponible (el codificador es CLIP ViT-B/32; la cabeza es una capa lineal de 1024 x 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 8 fotogramas de 224 x 224 px |
| Tipos de cuantizacion | codificador de imagen cuantizado (tipo exacto no disponible); pesos de la cabeza en JSON (float) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT (cabezas y scripts); codificador CLIP ViT-B/32 MIT; clips de entrenamiento CC BY 4.0 |
| Formato de pesos | ONNX (vision_encoder.onnx) y JSON (head.json con coef, intercept, mean, std, titles) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de extraccion de caracteristicas congeladas mas clasificador lineal. Para cada clip se muestrean 8 fotogramas de forma uniforme, se redimensionan para que el lado corto mida 224 px y se recortan al centro a 224 x 224. Cada fotograma pasa por vision_encoder.onnx (CLIP ViT-B/32 cuantizado) para obtener un embedding de 512 numeros, que se normaliza L2. Los embeddings se agregan mediante concat(mean, max), produciendo un vector de 1024 dimensiones que alimenta una capa lineal (coef e intercept en head.json). Una softmax convierte las puntuaciones en probabilidades por tarea.

El entrenamiento se realizo con 715 clips de 88 contribuyentes distintos, cubriendo 8 tareas con al menos 30 clips verificados cada una. La evaluacion usa validacion cruzada de 5 pliegues separada por contribuyente, de modo que el modelo siempre se prueba con personas cuyos clips no vio durante el entrenamiento. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias; los scripts train.py y embed.py se publican como los exactos usados en esta version.

## Capacidades

- Clasificacion de video en primera persona para reconocimiento de acciones de manipulacion manual.
- Identificacion de 8 tareas concretas: cap-pen, flip-switch, fold-trousers, pour-water, shake-bottle, stack-cups, tie-shoelace y water-plant.
- Salida de probabilidades por clase (softmax) con etiquetas legibles en head.json.
- Ejecucion local en navegador (kin3tiq.network/model) sin salida del clip del dispositivo.
- Inferencia en Python via onnxruntime con el codigo de ejemplo publicado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible (no hay componente de lenguaje).
- Capacidades especiales: no disponible (sin modo thinking, vision general, audio ni otras).

## Casos de uso

- Anotacion automatica de datasets de robotica: el modelo etiqueta clips egocentricos de manipulacion para construir corpus de entrenamiento de politicas de imitacion, aprovechando su coste computacional minimo y su ejecucion local.
- Verificacion de calidad en pipelines de datos: al clasificar clips con probabilidades, se pueden filtrar grabaciones mal etiquetadas o fuera de las 8 clases (umbral de 0,6 recomendado por el autor).
- Demos interactivas en navegador: el modelo cabe en 0,1 GB y se ejecuta en cliente, lo que permite demos de reconocimiento de acciones sin subir video a servidores.
- Prototipado de interfaces para gafas o camaras corporales: clasificacion rapida de actividades manuales en tiempo casi real sobre fotogramas muestreados.
- Investigacion en embodied AI: linea base reproducible para comparar enfoques de reconocimiento de acciones con evaluacion por contribuyente.
- Automatizacion de tareas asistidas: deteccion de acciones como verter agua o atar cordones para disparar avisos o registros en aplicaciones de asistencia.
- Control de calidad en entornos industriales ligeros: monitorizacion de secuencias manuales especificas (apilar vasos, encender interruptores) con un modelo de bajo coste.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (accuracy) | 98,6% |
| Precision balanceada | 97,5% |
| Metodo de evaluacion | Validacion cruzada de 5 pliegues separada por contribuyente |
| Clips de entrenamiento | 715 |
| Contribuyentes | 88 |
| Tareas | 8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores son las unicas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repo completo ocupa 0,1 GB y el codificador CLIP ViT-B/32 cuantizado cabe holgadamente en menos de 1 GB.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con onnxruntime. Cualquier GPU consumer (por ejemplo RTX 3060 o superior) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU y navegador.
- Opciones de despliegue: onnxruntime (Python), ejecucion en navegador via ONNX Runtime Web (demo en kin3tiq.network/model), integracion en pipelines propios con los scripts embed.py y train.py.
- Latencia y throughput estimados: no disponibles; al procesar 8 fotogramas de 224 x 224 con un ViT-B/32 cuantizado, la inferencia es del orden de decenas de milisegundos en GPU y de cientos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Kin3tiq Hands v0 | CLIP ViT-B/32 + cabeza lineal | no disponible (repo 0,1 GB) | 8 fotogramas 224 x 224 | 98,6% accuracy (5-fold por contribuyente, 8 clases) | MIT | ONNX en Hugging Face |
| Alternativas de reconocimiento de acciones (por ejemplo, modelos de video-classification de Hugging Face) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de modelos comparables con metricas equivalentes; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Solo reconoce las 8 tareas listadas; cualquier otra accion se asigna a la clase mas cercana, por lo que el autor recomienda tratar probabilidades maximas inferiores a 0,6 como "ninguna de estas".
- El entrenamiento procede de 715 clips de 88 contribuyentes grabados con moviles, lo que limita la diversidad de condiciones de iluminacion, camaras y entornos.
- Riesgo de sobreajuste a las condiciones de grabacion del dataset; no hay evaluacion en dominios externos.
- Riesgo de alucinacion en el sentido de asignar una clase incorrecta con alta confianza cuando la accion no pertenece al conjunto conocido.
- No hay componente de lenguaje ni capacidades multilingues; es exclusivamente un clasificador de video.
- Licencia MIT para cabezas y scripts, pero los clips de entrenamiento estan bajo CC BY 4.0, lo que exige atribucion si se redistribuyen.
- El codificador CLIP ViT-B/32 cuantizado puede degradar ligeramente la precision frente a la version sin cuantizar; no se reporta la diferencia.
- Version v0 con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kin3tiq/kin3tiq-hands-v0
- Dataset de entrenamiento: https://huggingface.co/datasets/kin3tiq/kin3tiq-hands
- Demo en navegador: https://kin3tiq.network/model
