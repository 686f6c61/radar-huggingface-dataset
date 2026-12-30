# goldnode/Nemotron-3.5-Bolt-E2B-gnde-GGUF

## Resumen

Nemotron 3.5 Bolt E2B es un modelo de lenguaje de NVIDIA derivado de Gemma 4 E2B, reentrenado para asistentes de voz y dispositivo, uso de herramientas (tool calling) y seguimiento de instrucciones. Esta ficha cubre la cuantizacion GGUF "gnde" publicada por el usuario goldnode, que ofrece dos variantes optimizadas para equilibrar velocidad y fidelidad respecto al modelo original en BF16.

El repo contiene dos ficheros GGUF: Q4_K_S (2,45 GB) orientado a velocidad y Q4_K_M (3,35 GB) orientado a precision. Ambos son mas pequenos que las cuantizaciones estandar con la misma denominacion (3,37 GB y 3,43 GB) y que la cuantizacion oficial de NVIDIA (4,09 GB), pero mantienen una divergencia KL menor y una mayor tasa de coincidencia en el siguiente token respecto al modelo completo.

El modelo trabaja exclusivamente con texto, segun la model card, y esta pensado para ejecutarse en CPU o en GPU consumer de 4 GB o mas mediante llama.cpp, LM Studio, Ollama o tensrun. Su relevancia actual radica en que permite desplegar un modelo conversacional derivado de Gemma 4 con tool calling y calidad cercana al BF16 en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Gemma 4 E2B, tag `gemma4`; el repo incluye tensores `embed_tokens_per_layer`, `per_layer_input_gate` y `per_layer_projection`) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se midio con ventanas de 512 tokens y 8k de contexto en las pruebas de memoria) |
| Tipos de cuantizacion | GGUF mixta con matriz de importancia (`imatrix`): Q4_K_S (gnde) y Q4_K_M (gnde); internamente mezcla Q8_0, Q6_K, Q5_K e IQ4_XS por tensor |
| Idiomas soportados | no disponible (las pruebas incluyen conocimiento general en espanol) |
| Licencia | openmdw-1.1 (`other` en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Los metadatos y el script de cuantizacion indican que procede de Gemma 4 E2B y que NVIDIA lo sometio a un entrenamiento adicional ("further training") orientado a asistentes de voz y dispositivo, tool use y seguimiento de instrucciones. El modelo base indicado es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` (9,28 GB en BF16). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

La innovacion principal de esta publicacion es la metodologia de cuantizacion: los formatos de cada tensor se eligieron mediante medicion sobre Gemma 4 E2B y se validaron sobre Nemotron 3.5 Bolt E2B, usando una matriz de importancia (`Nemotron-3.5-Bolt-E2B-gnde.imatrix.gguf`) que indica que numeros importan mas. El resultado es una mezcla por bloques (por ejemplo, Q6_K en `q_proj` de los bloques 0-3 y 4-12, Q6_K en `gate_proj` de los bloques 13-21, y Q6_K en las cuatro proyecciones de los bloques 22-34) con Q8_0 como formato por defecto, `embed_tokens` en Q6_K y `embed_tokens_per_layer` en IQ4_XS. La model card advierte de que aproximadamente 1 GB de cada fichero corresponde a una tabla de la que solo se lee una pequena parte por token, por lo que el tamano del fichero no predice directamente la velocidad.

## Capacidades

- Generacion de texto conversacional en modo chat.
- Seguimiento de instrucciones y respuesta a preguntas con respuesta verificable (la evaluacion incluye 400 preguntas de instrucciones).
- Aritmetica y conocimiento general (400 preguntas de cada tipo en la evaluacion del autor).
- Conocimiento general en espanol (400 preguntas en la evaluacion).
- Uso de herramientas y llamadas a funciones, segun la descripcion de NVIDIA del modelo base ("tool use").
- Orientado a asistentes de voz y dispositivo, aunque esta variante GGUF procesa solo texto ("The model takes text only").
- Modo de razonamiento (thinking) desactivable: la evaluacion del autor se hizo "with thinking off".
- Capacidades multilingues: no disponibles como lista oficial; el autor solo documenta pruebas en espanol.

## Casos de uso

- Asistente de voz en dispositivo local: el fichero Q4_K_S (2,45 GB) genera 19 tokens/s en CPU sin GPU (i7-10700K, 8 hilos) y 203 tokens/s en RTX 5060 Ti, lo que permite respuestas de baja latencia en un asistente embebido o de escritorio.
- Atencion al cliente conversacional en hardware modesto: el modelo base esta entrenado para conversacion y seguimiento de instrucciones, y el Q4_K_M conserva el 97,7% de coincidencia en el siguiente token respecto al BF16 con solo 3,35 GB.
- Agente con tool calling en entornos con GPU de 4 GB: la descripcion de NVIDIA del modelo base incluye tool use; el Q4_K_M usa 2,2 GB de memoria con contexto de 8k, dejando margen para otras tareas en la misma GPU.
- Extraccion y respuesta a preguntas de conocimiento general, incluido en espanol: la evaluacion del autor cubre 400 preguntas de conocimiento general y 400 en espanol, con un 75,9% de acierto para Q4_K_M frente al 76,5% del BF16.
- Prototipado rapido en portatil o estacion sin GPU: Q4_K_S a 19 tokens/s en CPU permite iterar en prompts y flujos conversacionales sin infraestructura.
- Integracion en pipelines locales con Ollama o LM Studio: el repo es compatible con endpoint y se carga con `ollama run hf.co/goldnode/Nemotron-3.5-Bolt-E2B-gnde-GGUF:Q4_K_M` o `llama-server -hf ...`, lo que facilita pruebas A/B de cuantizacion en desarrollo.
- Evaluacion comparativa de calidad de cuantizacion: util para investigadores que quieran reproducir la comparativa (KL 0,006 y 0,043 frente a 0,065 de las Q4_K estandar) o generar sus propios ficheros con `tenspile`.

## Benchmarks y rendimiento

Datos publicados en la model card del repo (no son resultados de benchmarks estandar tipo MMLU o HumanEval, sino evaluaciones propias del autor).

Fidelidad frente al modelo BF16 (120 conversaciones propias, ventanas de 512 tokens):

| Fichero | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|
| gnde Q4_K_S (rapida) | 2,45 GB | 0,043 | 93,3% |
| gnde Q4_K_M (mas precisa) | 3,35 GB | 0,006 | 97,7% |
| Q4_K_S estandar | 3,37 GB | 0,073 | 91,8% |
| Q4_K_M estandar | 3,43 GB | 0,065 | 92,3% |
| Q4_K_M de NVIDIA | 4,09 GB | 0,065 | 92,1% |

Precision en 1.600 preguntas con respuesta verificable (400 de aritmetica, 400 de conocimiento general, 400 de conocimiento general en espanol y 400 de seguimiento de instrucciones, con thinking desactivado):

| Fichero | Tamano | Correctas |
|---|---|---|
| Original (BF16) | 9,28 GB | 76,5% |
| gnde Q4_K_M (mas precisa) | 3,35 GB | 75,9% |
| gnde Q4_K_S (rapida) | 2,45 GB | 75,4% |
| Q4_K_M de NVIDIA | 4,09 GB | 74,2% |

El propio autor advierte de que diferencias inferiores a unos 2 puntos pueden deberse al azar y que estas preguntas cortas no dicen nada sobre conversaciones largas, tool use ni redaccion.

Rendimiento medido en llama.cpp bajo Linux (RTX 5060 Ti y CPU i7-10700K de 8 nucleos con 8 hilos):

| Fichero | Tokens/s sin GPU | Tokens/s con GPU | Memoria GPU con contexto 8k |
|---|---|---|---|
| gnde Q4_K_S | 19 | 203 | 1,6 GB (tensrun: 1,9 GB) |
| gnde Q4_K_M | 14 | 155 | 2,2 GB (tensrun: 2,5 GB) |

## Requisitos de hardware

- VRAM estimada: 1,6 GB con Q4_K_S y 2,2 GB con Q4_K_M para contexto de 8k (en tensrun, 1,9 GB y 2,5 GB respectivamente). Tamanos de fichero en disco: 2,45 GB y 3,35 GB.
- GPU recomendadas: el autor indica que con cualquier GPU de 4 GB o mas ambos ficheros van rapidos y recomienda Q4_K_M; con menos de 4 GB o sin GPU, Q4_K_S. Las mediciones se hicieron en una RTX 5060 Ti.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores ("4 GB" entendido como 4 GiB segun la notacion del autor).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama (`ollama run hf.co/...:Q4_K_M`), tensrun (`tensrun chat -m ... --download`) y cualquier programa compatible con GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: 19 tokens/s (Q4_K_S) y 14 tokens/s (Q4_K_M) en CPU i7-10700K con 8 hilos; 203 y 155 tokens/s en RTX 5060 Ti, medidos escribiendo una respuesta en llama.cpp.
- Almacenamiento: el repo ocupa 5,8 GB en total (incluye ambos ficheros GGUF y la matriz de importancia). No se requiere GPU ni PyTorch para generar cuantizaciones con `tenspile`.

## Comparativa con modelos similares

| Modelo / fichero | Parametros | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gnde Q4_K_S (este repo) | 4.647.450.147 totales | 2,45 GB | no disponible (probado a 8k) | openmdw-1.1 | Hugging Face, 638 descargas, 0 likes |
| gnde Q4_K_M (este repo) | 4.647.450.147 totales | 3,35 GB | no disponible (probado a 8k) | openmdw-1.1 | Hugging Face |
| Q4_K_M oficial de NVIDIA (base) | 4.647.450.147 totales | 4,09 GB | no disponible | openmdw-1.1 | Hugging Face |
| Original BF16 `nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16` | 4.647.450.147 totales | 9,28 GB | no disponible | openmdw-1.1 | Hugging Face |
| Q4_K_S / Q4_K_M estandar | 4.647.450.147 totales | 3,37 GB / 3,43 GB | no disponible | openmdw-1.1 | Generables con la misma receta |

Frente a las mismas cuantizaciones en formato estandar y a la oficial de NVIDIA, las versiones gnde obtienen menor divergencia KL (0,006 y 0,043 frente a 0,065) y mayor coincidencia en el siguiente token (97,7% y 93,3% frente a 92,1-92,3%), con un 75,9% de acierto en la evaluacion de 1.600 preguntas frente al 74,2% de la oficial.

## Limitaciones y advertencias

- El modelo procesa solo texto en esta variante ("The model takes text only"); no hereda capacidades de vision o audio aunque el modelo base este orientado a asistentes de voz.
- La licencia openmdw-1.1 no es una licencia permisiva clasica (Apache 2.0, MIT); conviene revisar sus terminos antes de uso comercial o redistribucion.
- La evaluacion del autor usa ventanas de 512 tokens y preguntas cortas; no hay datos sobre conversaciones largas, tool use ni redaccion de textos largos.
- La model card no detalla datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO), por lo que no se pueden evaluar sesgos ni riesgos de alucinacion con datos concretos.
- Las diferencias de precision de menos de 2 puntos en la tabla de 1.600 preguntas pueden deberse al azar.
- La longitud de contexto real del modelo no figura en la documentacion disponible; solo se documenta que el contexto de 8k consume 1,6-2,5 GB.
- La matriz de importancia y los formatos se ajustaron sobre Gemma 4 E2B y se validaron sobre este modelo; cambios de version del modelo base invalidarian la receta.
- Repositorio con 0 likes y pocas descargas (638); no es una cuantizacion oficial de NVIDIA.

## Enlaces

- Repositorio GGUF: https://huggingface.co/goldnode/Nemotron-3.5-Bolt-E2B-gnde-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Licencia OpenMDW 1.1: https://github.com/OpenMDW/OpenMDW/blob/main/1.1/LICENSE.OpenMDW-1.1
- tensrun (runtime del autor): https://github.com/goldnode/tensrun
- tenspile (generacion de GGUF): https://github.com/tenslib/tenspile-python
