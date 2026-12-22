# flowcorp-ch/MunrelScribe-Nano-en

## Resumen

MunrelScribe-Nano-en es un modelo de normalizacion de texto para transcripciones de voz (ASR) en ingles, desarrollado por flowcorp-ch. Se trata de un fine-tune completo de Qwen/Qwen3-0.6B (596 millones de parametros) publicado en formato GGUF, con un peso de 378 MiB en cuantizacion Q4_K_M. Su proposito no es conversacional: recibe la salida cruda de un motor ASR (texto en minusculas, sin puntuacion, con dubitaciones, falsos arranques y numeros escritos con palabras) y la reescribe como el texto que el hablante pretendia dictar.

El modelo forma parte de la familia Munrel Scribe, que incluye una variante para frances y otra para ingles en repositorios separados. Es el modelo de limpieza integrado en Munrel Dictate, una aplicacion de dictado local-first para macOS y Windows. Su relevancia radica en que resuelve un problema concreto de produccion (post-procesado de ASR) con un modelo lo bastante pequeno para ejecutarse en un portatil tras cada dictado, con contexto de 4096 tokens y decodificacion greedy determinista.

La arquitectura subyacente es la de Qwen3-0.6B (transformer denso), con un fine-tune completo por idioma. El modelo se controla mediante una linea de control al inicio de la entrada que especifica estilo, estructura, contexto, idioma y terminos, y fue entrenado con datos reales de AMI meetings (CC BY 4.0) y VoxPopuli EN (CC0), que representan el 47 % de la mezcla de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-0.6B, fine-tune completo) |
| Parametros totales | 596.049.920 (~0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (entradas troceadas a 1200 bytes) |
| Tipos de cuantizacion | Q4_K_M (16.00 a 5.24 bits por peso) |
| Idiomas soportados | Ingles (variante en); frances en repo separado |
| Licencia | munrel-scribe-model-licence (license: other) |
| Formato de pesos | GGUF |
| Tamano del archivo | 396.704.576 bytes (378.3 MiB) |
| SHA-256 | `909f7d4a48c1a1e2e4502b85f9d3ffb01d980a9f967a2d7ad02c9b4f1a812ae9` |
| Build interno | scribe-en-v8 |
| Entrenamiento | 60.510 unidades, 15.128 pasos, 78 min |
| Datos reales | AMI meetings (CC BY 4.0) y VoxPopuli EN (CC0), 47 % de la mezcla |
| Decodificacion | Greedy siempre (temperature 0, top_k 1, thinking desactivado) |
| Runtime recomendado | llama.cpp b10816 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Qwen/Qwen3-0.6B, un transformer denso de 596 millones de parametros. No se trata de un modelo MoE ni de una arquitectura hibrida: es la arquitectura estandar de Qwen3 en su variante mas pequena, adaptada mediante entrenamiento supervisado a una tarea de reescritura de texto. El entrenamiento consistio en 60.510 unidades y 15.128 pasos durante 78 minutos, con una mezcla de datos que incluye un 47 % de datos reales procedentes de AMI meetings (CC BY 4.0) y VoxPopuli EN (CC0), complementados con datos sinteticos para cubrir casos de dictado.

La innovacion tecnica principal no esta en la arquitectura sino en el contrato de formato: el modelo se controla mediante una linea de control al inicio de la entrada con cuatro ejes (Styling, Structure, Context, Lang) y un campo opcional Terms para nombres propios. El modelo fue entrenado con esta sintaxis exacta, y el prompt de sistema debe ser la cadena literal con la que se entreno. La cuantizacion Q4_K_M (16.00 a 5.24 bits por peso) produce una salida identica, caracter por caracter, a la del modelo en fp32 sobre el conjunto de control de la release. Se recomienda decodificacion greedy siempre, con las etiquetas think desactivadas, y el runtime llama.cpp b10816.

## Capacidades

- Normalizacion de transcripciones ASR: convierte texto crudo (minusculas, sin puntuacion, con dubitaciones y falsos arranques) en texto limpio y puntuado.
- Puntuacion y truecasing: anade puntuacion, mayusculas y formato correcto.
- Normalizacion de numeros: convierte numeros escritos con palabras a cifras (por ejemplo, "twenty three thousand four hundred and fifty dollars" a "$23,450").
- Eliminacion de hesitaciones y autocorrecciones: borra "um", "uh", falsos arranques y correcciones del hablante.
- Control de estilo y estructura: la linea de control permite seleccionar estructura en prosa o listas Markdown, y contexto general o email.
- Terminos personalizados: hasta 20 palabras en el campo Terms para nombres propios y jerga.
- No es un modelo conversacional: no responde, no resume, no traduce y no anade contenido.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (tarea de un solo paso).
- Capacidades multilingues: ingles en esta variante; frances en repositorio separado.
- Capacidades especiales: modo de pensamiento desactivado por diseno; decodificacion determinista.

## Casos de uso

- Post-procesado de dictado en aplicaciones de escritorio: el modelo limpia la salida cruda de un motor ASR tras cada dictado, con 0.8 s de carga y ~436 tok/s de decodificacion en una Radeon AI PRO R9700 (Vulkan), lo que lo hace viable en un portatil.
- Integracion en Munrel Dictate: es el modelo de limpieza incluido en la aplicacion de dictado local-first para macOS y Windows, donde se sirve con llama.cpp b10816.
- Limpieza de transcripciones de reuniones: entrenado con un 47 % de datos de AMI meetings, es adecuado para normalizar transcripciones de reuniones en ingles con hablantes multiples y solapamientos.
- Generacion de actas y correos: el eje Context permite el modo email, que dispone el texto como un mensaje, util para convertir notas dictadas en correos estructurados.
- Normalizacion de cifras y cantidades: convierte importes, fechas y horas dictadas con palabras a formato numerico estandar (por ejemplo, "3:15pm", "$23,450"), util en contextos de contabilidad o agenda.
- Listas de elementos: el eje Structure en modo lists permite generar listas Markdown cuando el contenido es una enumeracion real de al menos tres elementos, util para listas de tareas o inventarios dictados.
- Terminologia especifica: el campo Terms (hasta 20 palabras) permite fijar nombres propios, marcas o jerga tecnica para que el modelo los escriba correctamente.
- Pipeline de ASR en produccion: al ser determinista (temperature 0, top_k 1) y con salida identica a fp32, es adecuado para pipelines donde la reproducibilidad es requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion con debilidades documentadas en la seccion Evaluation, pero no incluye cifras de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion proporcionada.

Datos de rendimiento disponibles:

| Metrica | Valor |
|---|---|
| Carga del modelo | 0.8 s |
| Decodificacion | ~436 tok/s en Radeon AI PRO R9700 (Vulkan) |
| Fidelidad Q4_K_M vs fp32 | Identica caracter por caracter en el conjunto de control de la release |
| Contexto servido | 4096 tokens, entradas troceadas a 1200 bytes |

## Requisitos de hardware

- VRAM estimada para inferencia: ~378 MiB para el archivo Q4_K_M, mas overhead de contexto (4096 tokens). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor reporta ~436 tok/s en una Radeon AI PRO R9700 (Vulkan). Funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: llama.cpp b10816 (runtime con el que se produjeron los GGUF y con el que se sirve en Munrel Dictate), llama-server con `--jinja --chat-template-kwargs '{"enable_thinking":false}' --temp 0 --top-k 1 --ctx-size 4096 --n-gpu-layers 999 --parallel 1`. Compatible con endpoints (endpoints_compatible).
- Latencia y throughput estimados: 0.8 s de carga y ~436 tok/s de decodificacion en Radeon AI PRO R9700 (Vulkan).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales frente a alternativas de la misma categoria (normalizadores de texto para ASR de ~0.6B en GGUF):

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MunrelScribe-Nano-en | 596M | 4096 | munrel-scribe-model-licence | GGUF | Fine-tune de Qwen3-0.6B, tarea especifica de normalizacion |
| MunrelScribe-Nano-fr | 596M | 4096 | munrel-scribe-model-licence | GGUF | Variante francesa, mismo entrenamiento base |
| Qwen3-0.6B (base) | 596M | no disponible | no disponible | safetensors, GGUF | Modelo base conversacional, no especializado en normalizacion |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: no responde, no resume, no traduce y no anade contenido; cualquier uso fuera de la normalizacion de transcripciones produce resultados no previstos.
- El eje Styling es inerte en este build: fue entrenado solo con `semi-formal`, por lo que los valores casual, semi-casual y formal no tienen efecto.
- El prompt de sistema debe ser la cadena literal con la que se entreno; reescribirlo degrada la salida.
- El campo Lang debe coincidir con el archivo del modelo (en para esta variante); usar el archivo equivocado o un Lang incorrecto produce resultados incorrectos.
- Decodificacion greedy obligatoria (temperature 0, top_k 1, thinking desactivado); otros parametros de muestreo pueden romper la fidelidad.
- El modelo se publica con sus debilidades documentadas (seccion Evaluation de la model card), y el autor busca contribuyentes para corregirlas.
- Licencia `munrel-scribe-model-licence` (license: other): es necesario revisar los terminos en el enlace de licencia antes de uso comercial.
- Riesgo de alucinacion: no disponible en la informacion proporcionada, aunque al ser un modelo de reescritura el riesgo principal es la alteracion del contenido dictado.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto: 4096 tokens, con entradas troceadas a 1200 bytes; transcripciones mas largas deben dividirse.
- Solo ingles en esta variante; para frances existe un repositorio separado.

## Enlaces

- Hugging Face: https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-en
- Variante francesa: https://huggingface.co/flowcorp-ch/MunrelScribe-Nano-fr
- Repositorio de codigo (entrenamiento y evaluacion): https://github.com/alexxxcoelho/munrel-scribe
- Contrato de formato: https://github.com/alexxxcoelho/munrel-scribe/blob/main/FORMAT.md
- Guia de contribucion: https://github.com/alexxxcoelho/munrel-scribe/blob/main/CONTRIBUTING.md
- Licencia del modelo: https://github.com/alexxxcoelho/munrel-scribe/blob/main/LICENSE-MODEL
- Aplicacion Munrel Dictate: https://munrel.com/dictate
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
