# Micrinf/Qwen4-35B-A3B-Trellis-6bit-Mac

## Resumen

Qwen4-35B-A3B-Trellis-6bit-Mac es una cuantizacion de alta fidelidad del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La version aqui descrita la publica el usuario Micrinf (guswns531) como parte de su ecosistema de cuantizacion Trellis, orientado especificamente a Apple Silicon. El objetivo es ofrecer la variante de mayor calidad de la familia Trellis, manteniendo todos los expertos a 6 bits y el resto de capas en INT8 para acercarse lo maximo posible al modelo original en BF16.

El modelo resuelve el problema de ejecutar un MoE de gran tamano en equipos Apple con memoria unificada limitada: requiere un Mac con chip M5 y 48 GB de memoria o mas, y se ejecuta exclusivamente con el runtime Micrinf v0.2.1 o superior. Frente a las variantes 3.8bit y 5.2bit del mismo autor, esta version prioriza la fidelidad sobre la eficiencia de almacenamiento, con un coste de descarga de aproximadamente 50 GB.

Es relevante ahora porque demuestra la viabilidad de desplegar modelos MoE de decenas de miles de millones de parametros en hardware de consumo de gama alta (Apple Silicon), aunque con un ecosistema de ejecucion cerrado y sin soporte para herramientas estandar como LM Studio u Ollama. El modelo es solo texto y esta restringido a coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; cuantizacion Trellis |
| Parametros totales | 35B (segun nombre del modelo base) |
| Parametros activos | 3B (segun nombre A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos a 6 bits (trellis), resto de capas INT8, tabla n-gram en FP8 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Trellis (formato propietario del runtime Micrinf); no compatible con GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por inferencia manteniendo una capacidad de representacion elevada. La model card de esta cuantizacion no detalla los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esa informacion no esta disponible en el material proporcionado.

La innovacion tecnica de esta publicacion es el esquema de cuantizacion Trellis: los expertos se almacenan a 6 bits mediante una representacion trellis (25,35 GB para el conjunto de expertos), mientras que las capas densas, el lm_head, la tabla n-gram (FP8) y el modulo MTP se mantienen en INT8 o FP8. El modelo incluye una tabla n-gram FP8 y un modulo MTP (multi-token prediction), lo que sugiere decoding especulativo o prediccion multi-token para acelerar la generacion. El cuerpo del modelo, sin la tabla n-gram y con MTP, ocupa 29,7 GB.

## Capacidades

- Generacion de texto en coreano e ingles exclusivamente; los tokens de chino y japones se bloquean en la salida.
- Razonamiento y generacion de codigo, segun los conjuntos de evaluacion usados por el autor (documentos de codigo en la medicion KL).
- Prediccion multi-token (MTP) integrada en el runtime.
- Uso de tabla n-gram en FP8, presumiblemente para acelerar o mejorar la decodificacion.
- Modelo solo texto: no soporta vision ni audio.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.

## Casos de uso

- Asistencia en coreano e ingles en local: el modelo permite desplegar un asistente conversacional sin conexion en un Mac M5 con 48 GB, manteniendo la conversacion en el dispositivo y evitando enviar datos a la nube.
- Generacion de codigo en entornos aislados: con documentos de codigo incluidos en la evaluacion de calidad, es adecuado para autocompletado y generacion de fragmentos en flujos de desarrollo que exigen que el modelo corra localmente por motivos de confidencialidad.
- Prototipado de aplicaciones MoE en Apple Silicon: sirve para evaluar el comportamiento de un MoE de 35B/3B activos en hardware de consumo antes de migrar a infraestructura CUDA con la variante 6bit-Cuda.
- Traduccion y redaccion bilingue coreano-ingles: el modelo esta restringido a estos dos idiomas, por lo que encaja en flujos de documentacion tecnica o atencion al cliente en esos mercados.
- Investigacion sobre cuantizacion: al publicar metricas KL frente al BF16 original, es util como referencia para estudiar el impacto de la cuantizacion trellis a 6 bits en la distribucion de siguiente token.
- Procesamiento por lotes de documentos en local: la ventana de contexto no esta documentada, pero el modelo puede emplearse para resumir o clasificar textos en coreano e ingles en pipelines offline ejecutados en el propio Mac.
- Evaluacion comparativa de variantes de cuantizacion: permite contrastar 3.8bit, 5.2bit y 6bit sobre el mismo hardware para elegir el equilibrio calidad/memoria adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente la divergencia KL de la distribucion de siguiente token respecto al modelo BF16 original, medida en Jetson Thor:

| Variante | Coreano | Ingles | Codigo | WikiText-2 |
|---|---|---|---|---|
| 3.8bit | 0,048 | 0,028 | 0,012 | 0,044 |
| 5.2bit | 0,035 | 0,018 | 0,007 | 0,032 |
| 6bit | 0,034 | 0,018 | 0,008 | 0,031 |

La variante 6bit iguala practicamente a la 5.2bit en coreano, ingles y WikiText-2, y es ligeramente peor en codigo (0,008 frente a 0,007).

## Requisitos de hardware

- VRAM/memoria unificada: 48 GB o mas en Apple Silicon; no funciona en Mac de 32 GB porque supera el limite de memoria de GPU.
- Chip recomendado: Apple M5 (requisito explicito del autor).
- Modelo sin tabla n-gram y con MTP: 29,7 GB; expertos: 25,35 GB; descarga total: aproximadamente 50 GB.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) con este formato, ya que el runtime es exclusivo de Apple Silicon; para Linux/CUDA existe la variante 6bit-Cuda.
- Despliegue: exclusivamente mediante el runtime Micrinf v0.2.1 o superior (`micrinf download --repo Micrinf/Qwen4-35B-A3B-Trellis-6bit-Mac`). No es compatible con LM Studio, Ollama, vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que la generacion puede ser mas lenta que en 3.8bit y 5.2bit porque cada token lee expertos de mayor tamano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Trellis-6bit-Mac | 35B totales / 3B activos | no disponible | 0,034 (ko) / 0,018 (en) | Apache 2.0 | Micrinf, Apple Silicon |
| Qwen4-35B-A3B-Trellis-5.2bit-Mac | 35B totales / 3B activos | no disponible | 0,035 (ko) / 0,018 (en) | Apache 2.0 | Micrinf, Apple Silicon |
| Qwen4-35B-A3B-Trellis-3.8bit-Mac | 35B totales / 3B activos | no disponible | 0,048 (ko) / 0,028 (en) | Apache 2.0 | Micrinf, Apple Silicon |
| Qwen4-35B-A3B-Trellis-6bit-Cuda | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Micrinf, Linux/CUDA |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo texto y restringido a coreano e ingles; bloquea explicitamente tokens de chino y japones, lo que limita su uso en entornos multilingues.
- Dependencia total del runtime Micrinf: no se puede abrir en LM Studio, Ollama ni otras herramientas estandar, lo que reduce la portabilidad y aumenta el riesgo de dependencia de un unico proveedor.
- Requiere hardware muy especifico (Apple M5 con 48 GB o mas); no funciona en Mac de 32 GB.
- El autor reconoce que la generacion puede ser mas lenta que en las variantes de menor precision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y del runtime Micrinf antes de un despliegue en produccion.
- La cuantizacion introduce una divergencia medible respecto al BF16 original (KL de 0,034 en coreano y 0,018 en ingles), relevante en tareas que exijan maxima fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-6bit-Mac
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 5.2bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-5.2bit-Mac
- Variante 3.8bit: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-3.8bit-Mac
- Variante para Linux/CUDA: https://huggingface.co/Micrinf/Qwen4-35B-A3B-Trellis-6bit-Cuda
- Repositorio del runtime Micrinf: https://github.com/Micrinf/micrinf
- Perfil del autor: https://github.com/guswns531
