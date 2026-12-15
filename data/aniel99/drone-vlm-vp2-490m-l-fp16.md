# Aniel99/drone-vlm-vp2-490m-L-fp16

## Resumen

`drone-vlm-vp2-490m-L-fp16` es un fine-tune completo del modelo vision-language `qvac/VisionPsy2-490M`, publicado por el usuario Aniel99, orientado a preguntas de opción múltiple (una letra: A/B/C/D) sobre imágenes de cámara de dron. Cubre cuatro tareas concretas: profundidad de campo cercano (0-10 m), relaciones espaciales, clasificación de entorno (agua, inundaciones, terreno) y dirección de giro a partir de fotogramas recientes.

El modelo tiene 487.670.592 parámetros (aproximadamente 490 M) en precisión FP16, con un tamaño de repositorio de 1,4 GB, y se distribuye en formato `safetensors` y `onnx` bajo la librería `transformers`. Su interés radica en que es un VLM muy compacto (sub-500 M) diseñado para inferencia en el borde (edge), con métricas publicadas en Jetson Orin Nano 8 GB: 59,7 ms por pregunta (unas 14,4 preguntas/s) en FP16 y 1,66 GB de RAM pico con los motores de LLM, visión y movimiento cargados.

La licencia es `research-only`: aunque el modelo base es Apache-2.0, la mezcla de fine-tuning incluye datasets de investigación/no comerciales y datos de simulador, por lo que el uso comercial queda restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base `qvac/VisionPsy2-490M`, familia `qwen3_5` segun tags), con rama de movimiento opcional basada en V-JEPA 2.1 ViT-B |
| Parametros totales | 487.670.592 (~490 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (publicado); el autor reporta INT4 AWQ para el LLM en el benchmark de velocidad |
| Idiomas soportados | No disponibles (las tareas son de respuesta de una letra A/B/C/D) |
| Licencia | `research-only` (modelo base Apache-2.0; fine-tune restringido a investigación) |
| Formato de pesos | `safetensors` (FP16) y `onnx` (`motion.onnx`); artefactos adicionales `token_pool.pt` y `motion_fusion.pt` |
| Resolucion de entrenamiento | 576x320 |
| Pooling de tokens de imagen recomendado | Factor 2 (45 tokens de imagen a 576x320) |
| Modelo base | `qvac/VisionPsy2-490M` |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) del checkpoint BF16 de `qvac/VisionPsy2-490M`, convertido a FP16 sin que ningún tensor exceda el rango de FP16. La arquitectura subyacente es un vision-language model de tipo transformer con un merger de tokens de imagen; los tags del Hub lo asocian a la familia `qwen3_5`. El entrenamiento se realizó a 576x320 con factores de pooling de tokens de imagen 1, 2, 4 y global, recomendándose el factor 2 en inferencia (un promedio 2x2 simple que deja 45 tokens de imagen).

El modelo incorpora dos componentes externos que `transformers` no carga automáticamente. Por un lado, `token_pool.pt` + `code/token_pool.py` aplican el average-pooling de tokens de imagen tras el merger y ajustan los placeholders de imagen y la rejilla M-RoPE. Por otro, `motion_fusion.pt` + `code/motion.py` (+ `code/vjepa21.py`) implementan una rama de movimiento para preguntas de giro: un V-JEPA 2.1 ViT-B congelado codifica un clip de 4 fotogramas (t-3, t-2, t-1, t a 256x448) y un pequeño adaptador lo proyecta a un vector de 2048 dimensiones que se suma a cada token de imagen del fotograma actual. La misma rama se exporta como grafo ONNX (`motion.onnx`, con coseno 0,99999 frente a PyTorch). Sin la rama de movimiento, el modelo sigue respondiendo con normalidad a preguntas de un solo fotograma.

El modo de respuesta es de opción múltiple de una letra: se desactiva el razonamiento (bloque think vacío en la plantilla de chat) y se leen los logits de las letras A/B/C/D en la posición de respuesta. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificación de profundidad de campo cercano (0-10 m) y profundidad "Mid-Air" a partir de imágenes de cámara de dron.
- Razonamiento de relaciones espaciales entre elementos de la escena.
- Clasificación de entorno: agua, inundaciones, tipo de terreno.
- Predicción de dirección de giro a partir de un par de fotogramas o de un flujo de vídeo (requiere la rama de movimiento V-JEPA 2.1).
- Respuesta en formato de opción múltiple de una letra (A/B/C/D) mediante lectura de logits.
- Funcionamiento en modo "thinking off" (bloque think vacío en la plantilla de chat).
- Capacidad de un solo fotograma sin la rama de movimiento (preguntas de profundidad, espaciales y de entorno).
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas, generación de código ni otros idiomas.

## Casos de uso

- Navegación asistida de UAV en campo cercano: el modelo responde a preguntas de profundidad 0-10 m con un 76,5 % de acierto en el conjunto de test, lo que permite usarlo como módulo de percepción ligero en bucles de control de altitud o proximidad a obstáculos.
- Detección de inundaciones y clasificación de terreno en misión: con un 86,4 % de acierto en la tarea de entorno, puede etiquetar fotogramas de cámara para priorizar zonas de interés en tareas de inspección o respuesta ante desastres.
- Estimación de dirección de giro en seguimiento de trayectoria: usando la rama de movimiento sobre 4 fotogramas, alcanza un 94,6 % en modo stream, adecuado para corregir el rumbo en lazos de navegación visual.
- Razonamiento espacial para planificación de movimiento: el 90,7 % en relaciones espaciales permite responder consultas del tipo "¿qué hay a la izquierda del objetivo?" en pipelines de evitación de colisiones.
- Inferencia en el borde sobre Jetson Orin Nano 8 GB: con 59,7 ms por pregunta en FP16 (14,4 preguntas/s) y 1,66 GB de RAM pico, encaja en drones con cómputo embarcado limitado donde no cabe un VLM de miles de millones de parámetros.
- Despliegue con cuantización INT4 AWQ: el autor reporta 58,0 ms y 1,15-1,27 GB de RAM pico, útil para plataformas con restricciones térmicas o de memoria más estrictas.
- Evaluación comparativa de VLM pequeños para robótica aérea: el modelo sirve como referencia reproducible (conjuntos de test held-out y métricas publicadas) para investigar VLM sub-500 M en tareas de percepción UAV.
- Filtrado automático de fotogramas en misiones de búsqueda: la clasificación de entorno y profundidad permite descartar fotogramas irrelevantes antes de enviarlos a un modelo mayor o a un operador humano.

## Benchmarks y rendimiento

Precisión en conjuntos de test held-out, con pool 2 (porcentaje):

| Tarea | Precision (%) |
|---|---|
| Profundidad 0-10 m | 76,5 |
| Profundidad Mid-Air | 77,0 |
| Espacial | 90,7 |
| Entorno | 86,4 |
| Giro (par de fotogramas) | 90,3 |
| Giro (stream) | 94,6 |

Velocidad en Jetson Orin Nano 8 GB Super con TensorRT Edge-LLM 0.12.1, pool 2, 576x320:

| Configuracion | Latencia | Throughput / RAM |
|---|---|---|
| FP16, imagen + pregunta a respuesta | 59,7 ms | ~14,4 preguntas/s; 1,66 GB RAM pico (LLM + visión + movimiento) |
| FP16, pregunta de giro con movimiento | 130,6 ms | No disponible |
| INT4 AWQ (LLM) | 58,0 ms | 1,15-1,27 GB RAM pico |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 1,4 GB en FP16; el autor reporta 1,66 GB de RAM pico en Jetson Orin Nano 8 GB con los motores de LLM, visión y movimiento, y 1,15-1,27 GB con el LLM en INT4 AWQ.
- GPU recomendadas: el benchmark publicado usa Jetson Orin Nano 8 GB Super con TensorRT Edge-LLM 0.12.1. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño (sub-500 M en FP16, ~1 GB de pesos) es apto para GPUs de consumo con al menos 2-3 GB de VRAM libres, aunque no hay cifras publicadas para esas tarjetas.
- Opciones de despliegue: `transformers` (carga estándar del modelo), ONNX Runtime para la rama de movimiento (`motion.onnx`), y TensorRT Edge-LLM 0.12.1 según el benchmark del autor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59,7 ms por pregunta en FP16 (14,4 preguntas/s) y 130,6 ms en preguntas de giro con movimiento, en Jetson Orin Nano 8 GB Super.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia directo es su modelo base `qvac/VisionPsy2-490M` (mismo tamaño, Apache-2.0), del que este fine-tune hereda la arquitectura y añade la rama de movimiento y el ajuste a tareas de dron.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `Aniel99/drone-vlm-vp2-490m-L-fp16` | ~490 M | No disponible | research-only | Fine-tune para VQA de dron; métricas en Jetson Orin Nano |
| `qvac/VisionPsy2-490M` | ~490 M | No disponible | Apache-2.0 | Modelo base; sin rama de movimiento ni ajuste a dron |
| Otros VLM de tamano similar | No disponible | No disponible | No disponible | No se han encontrado datos en la información proporcionada |

## Limitaciones y advertencias

- Licencia `research-only`: el fine-tune no puede usarse comercialmente, aunque el modelo base sea Apache-2.0, porque la mezcla de entrenamiento incluye datasets de investigación/no comerciales y datos de simulador.
- Formato de respuesta restringido a opción múltiple de una letra (A/B/C/D); no es un modelo de generación libre de texto.
- Las métricas de precisión son moderadas en profundidad (76,5 % y 77,0 %), lo que implica un riesgo no trivial de error en tareas de navegación si se usa sin validación adicional.
- La rama de movimiento (V-JEPA 2.1 ViT-B + adaptador) es necesaria para preguntas de giro; sin ella el modelo solo responde preguntas de un solo fotograma.
- Los archivos de código (`token_pool.py`, `motion.py`, `vjepa21.py`) están copiados de un codebase de investigación e importan helpers de ese codebase: son referencia, no un paquete listo para usar.
- `transformers` no carga automáticamente `token_pool.pt` ni `motion_fusion.pt`; hay que integrarlos manualmente.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; la ausencia de datos de idioma impide asumir capacidades multilingües.
- Riesgo de alucinación en la clasificación de entorno y profundidad no cuantificado en la información disponible; no hay evaluación de calibración ni de robustez ante condiciones de iluminación o meteorología adversas.
- El modelo está especializado en imágenes de cámara de dron; su comportamiento fuera de ese dominio no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Aniel99/drone-vlm-vp2-490m-L-fp16
- Modelo base: https://huggingface.co/qvac/VisionPsy2-490M
