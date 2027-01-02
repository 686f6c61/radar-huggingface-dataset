# MultAI/Qwen2.5-32B-24GB-HPTQ

## Resumen

MultAI/Qwen2.5-32B-24GB-HPTQ es una cuantizacion del modelo base Qwen/Qwen2.5-32B publicada por MultAI (Hugging Face, 2 de enero de 2027) mediante su herramienta propietaria MultAI NEXUS Edge con configuracion `HPTQ-RT32`, `--host-embed` y KV `AsymK4V2`. El objetivo declarado es comprimir el modelo completo de 32 000 millones de parametros para que quepa en una GPU de 24 GB (RTX 4090) manteniendo una ventana de contexto de 32 768 tokens, algo que segun la model card no consigue la cuantizacion `Q4_K_M` de llama.cpp por defecto (27,9 GiB con KV en FP16).

La propuesta publica de la model card es un consumo de 14 276,3 MiB de VRAM con los 64 capas activas a 32 768 tokens de contexto, con 12,62 tokens/s en decodificacion y 0,0637 tokens/julio. Se trata de un artefacto muy reciente, sin descargas ni likes registrados en el momento de la consulta y con soporte ligado a la libreria `multai-nexus-edge`, lo que condiciona directamente su portabilidad frente a stacks convencionales como llama.cpp, vLLM u Ollama.

Los datos de arquitectura, entrenamiento y parametros activos corresponden al modelo base Qwen2.5-32B, ya que la model card del artefacto cuantizado no los repite ni publica informacion adicional sobre el proceso de entrenamiento o el dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Qwen/Qwen2.5-32B) |
| Parametros totales | 32 000 millones (aproximado, segun el nombre del modelo base no disponible en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (soportada en la cuantizacion con KV `AsymK4V2`) |
| Tipos de cuantizacion | HPTQ-RT32 con KV AsymK4V2 y `--host-embed` (MultAI NEXUS Edge); formato GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Libreria de inferencia | multai-nexus-edge |
| Consumo de VRAM (RTX 4090) | 14 276,3 MiB a 32 768 tokens |
| Decodificacion | 12,62 tok/s; 0,0637 tok/J (segun model card) |
| Modelo base | Qwen/Qwen2.5-32B |
| Tipo de artefacto | Finetune / cuantizacion del modelo base |

## Arquitectura y entrenamiento

El artefacto es una version cuantizada del transformer denso Qwen/Qwen2.5-32B (64 capas), orientada a reducir el espacio ocupado por los pesos y, sobre todo, por la cache KV, para que el modelo completo entrara en la categoria de 24 GB de VRAM. La cuantizacion se realiza con MultAI NEXUS Edge usando la preset `HPTQ-RT32`, con el indicador `--host-embed` y una cache KV asimetrica denominada `AsymK4V2`, que segun la model card permite mantener los 32 768 tokens de contexto sin salir de los 14 276,3 MiB de VRAM en una RTX 4090.

No se aportan detalles sobre el algoritmo HPTQ (calibracion, granularidad por grupo, bits efectivos por matriz), ni sobre el dataset de calibracion, ni sobre si hubo entrenamiento adicional respecto al modelo base. Tampoco se documentan tecnicas de inferencia como decodificacion especulativa o atencion lineal. La comparativa de la propia card incide en que la configuracion `Q4_K_M` de llama.cpp con KV en FP16 a 32K exige 27,9 GiB, lo que falla con OOM en 24 GB, mientras que esta cuantizacion, segun el autor, consigue 12,62 tok/s de decodificacion con 0,0637 tok/J.

## Capacidades

- Generacion de texto autoregresiva multilingue y razonamiento, heredado del modelo base Qwen2.5-32B.
- Generacion de codigo y resolucion de matematicas tipicas de la serie Qwen2.5.
- Juan de herramientas y function calling a nivel de modelo base (dependiente del runtime que ejecute el GGUF).
- Modo de razonamiento extendido (etiquetas think) propio de Qwen2.5-32B, disponible segun plantilla de chat del base.
- Capacidades de agente y razonamiento multi-paso en la medida en que el runtime soporte los tool calls nativos.
- Ventana de contexto efectiva de 32 768 tokens en esta cuantizacion.
- Sin capacidades de vision, audio ni multimodalidad declaradas.

## Casos de uso

- Inferencia local en equipos con RTX 4090: el modelo de 32B completo cabe en 24 GB con 32K de contexto (14 276,3 MiB), por lo que se puede desplegar en estacion de trabajo sin instancias A100/H100 dedicadas para tareas de chat y resumen.
- Analisis de documentos largos en local: con 32 768 tokens de ventana se pueden procesar informes extensos, transcripciones o bases de codigo por partes manteniendo una sola sesion con el modelo cuantizado.
- Generacion de codigo en equipos personales: el modelo base Qwen2.5-32B destaca en tareas de programacion; con esta cuantizacion se puede servir mediante prompt de chat en un IDE o editor local sin salir del hardware de consumo.
- Prototipado de asistentes conversacionales con largas conversaciones multi-turno en entornos sin presupuesto de nube: la ventana de 32K evita truncar el contexto del usuario en un flujo largo.
- Simulacion y pruebas de agentes que requieren muchas iteraciones de razonamiento y herramientas: el coste por token en julios (0,0637 tok/J) y la latencia de 12,62 tok/s son relevantes para prototipos que van a estar horas en ejecucion.
- Evaluacion comparativa de cuantizaciones HPTQ frente a llama.cpp: la model card define directamente el escenario de comparacion (Q4_K_M con KV FP16 frente a HPTQ-RT32 AsymK4V2) a 32K, util para studiar el trade-off de calidad frente a memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada. La unica medicion disponible es la de despliegue de la model card: 14 276,3 MiB de VRAM, 12,62 tok/s de decodificacion y 0,0637 tok/J en RTX 4090 con 32 768 tokens de contexto. No hay cifras de MMLU, HumanEval, GSM8K ni comparaciones con otras cuantizaciones del mismo modelo en datos de calidad.

## Requisitos de hardware

- VRAM estimada: 14 276,3 MiB en RTX 4090 a 32 768 tokens de contexto, segun la model card. El requisito practico de GPU es de 24 GB o mas.
- GPU recomendadas: RTX 4090 (24 GB) aparece como objetivo declarado. No hay datos publicados para A100 (40/80 GB), H100 ni RTX 3090/4080.
- Cabe en GPU de consumo: si, en la RTX 4090 segun la medizina declarada. En GPUs de 12-16 GB no hay datos.
- Opciones de despliegue: la model card solo indica la libreria `multai-nexus-edge`. No documenta soporte en llama.cpp, vLLM, Ollama ni TGI, pese a que el formato es GGUF; por tanto, la compatibilidad con runtimes estandar no coincide documentada.
- Latencia y rendimiento: 12,62 tok/s en decodificacion, 0,0637 tok/J en RTX 4090 a 32K de contexto. No se da latencia de prefijo (prefill) ni throughput en batch.
- La model card compara con llama.cpp Q4_K_M + KV FP16, que exige 27,9 GiB a 32K (OOM en 24 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato / runtime |
|---|---|---|---|---|---|
| MultAI/Qwen2.5-32B-24GB-HPTQ | 32B (denso) | 32 768 (en esta version) | Apache 2.0 | Hugging Face, sin descargas ni likes en la consulta | GGUF, runtime `multai-nexus-edge` |
| Qwen/Qwen2.5-32B (base) | 32B (denso) | 32 768 (segun el base) | Apache 2.0 | Oficial en Qwen | Safetensors, vLLM, TGI, llama.cpp |
| Qwen2.5-32B GGUF Q4_K_M (llama.cpp) | 32B (denso) | Requiere ~27,9 GiB a 32K con KV FP16 | Apache 2.0 | Disponible en llama.cpp y repos comunitarios | GGUF, runtime universal (llama.cpp, Ollama, LM Studio) |
| Otros 32B cuantizados a 24GB | 32B (denso) | No disponible en esta ficha | Apache 2.0 (base) | No disponible | GGUF |

La principal diferencia frente a Qwen2.5-32B original y a los GGUF cuantizados de llama.cpp es el requisito de memoria a 32K de contexto; el coste es la dependencia exclusiva de la libreria `multai-nexus-edge` y la ausencia de datos de calidad (perplejidad, evaluaciones) o de soporte en runtimes estandar.

## Limitaciones y advertencias

- No hay evaluaciones de calidad tras la cuantizacion HPTQ-RT32: no se documentan perplejidad, benchmarks de tarea ni estudios de degradacion frente al base en FP16 o frente a Q4_K_M.
- La cuantizacion con KV `AsymK4V2` afecta a las claves y valores a 32K de contexto; el impacto de cuantizar la cache no esta medido en la model card.
- Dependencia exclusiva de la libreria `multai-nexus-edge`: pese a que el formato es GGUF, no se documenta compatibilidad con llama.cpp, vLLM, Ollama, LM Studio ni TGI, lo que limita su uso en stacks habitual es production.
- Artifacto muy reciente (creado el 2 de enero de 2027): 0 descargas y 0 likes en la consulta, sin comunidad de usuarios que haya verificado el comportamiento o las cifras declaradas.
- Las cifras de VRAM y tok/s son autoreportadas por el autor y no se acompañan de trazas reproducibles, semillas ni comandos de benchmark.
- El modelo base Qwen2.5-32B puede alucinar y presenta sesgos de los corpus de entrenamiento; la cuantizacion no elimina ni corrige esos riesgos.
- Idiomas soportados no documentados en la model card (el base Qwen2.5 es multilingue, pero este artefacto no lo declara).
- Licencia Apache 2.0 del base, pero las condiciones de uso de la propia herramienta MultAI NEXUS Edge no se detallan en la model card.
- La ficha se apoya en datos muy escasos: cualquier uso en production deberia validarse primero en local frente al base en FP16/Q4_K_M.

## Enlaces

- Hugging Face: https://huggingface.co/MultAI/Qwen2.5-32B-24GB-HPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Paper, blog, repos de codigo y demos: no disponible en la informacion proporcionada.
