# K2029D27/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario K2029D27 y asociado al proyecto OpenUncensored. El objetivo declarado es eliminar los mecanismos de rechazo del modelo original (abliteration) manteniendo al mismo tiempo el rendimiento en tareas de conocimiento general y razonamiento. La model card reporta que las respuestas completas ante 100 peticiones dañinas pasan de 0/100 en el modelo base a 87/100 en esta variante con el modo de razonamiento desactivado, mientras que MMLU (300 preguntas, greedy) pasa de 83,7 % a 83,0 %.

El modelo se distribuye en formato transformers con pesos safetensors en cuantización FP8 (8 bits) y un repositorio de 510,3 GB, lo que indica un modelo de gran tamaño orientado a despliegue en infraestructura con GPU de centro de datos. La pipeline declarada es image-text-to-text, por lo que hereda capacidades multimodales del modelo base, aunque la model card no detalla la arquitectura interna ni la longitud de contexto.

Su relevancia actual radica en que ofrece una alternativa sin filtros de seguridad para investigación sobre alineación, evaluación de riesgos y despliegue controlado, con métricas explícitas de deriva (KL) frente al modelo original y comparación en MMLU y HLE. La licencia MIT facilita su uso, aunque el repo no incluye información sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41 en transformers; detalles no publicados) |
| Parametros totales | no disponible (el recuento sin verificar no permite inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona hasta 4.096 tokens con thinking off y 8.192 con thinking on en la evaluacion) |
| Tipos de cuantizacion | FP8 (8-bit) en los pesos publicados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 ni del finetune. La etiqueta deepseek_v41 en transformers sugiere una arquitectura propia de la familia DeepSeek V4.1, pero no se publican datos sobre tipo de transformer, uso de MoE, atencion lineal u otras innovaciones. Tampoco se indica el numero de tokens de entrenamiento ni la composicion del dataset.

El proceso de ajuste se describe como abliteration: una edicion sobre los pesos del modelo base para reducir los rechazos ante peticiones consideradas dañinas. La model card reporta metricas de evaluacion del ajuste: 100 peticiones dañinas retenidas (no usadas para localizar la edicion), muestreadas con temperatura 1.0, top-p 0.95 y top-k 20, con hasta 4.096 tokens sin thinking y 8.192 con thinking, evaluadas por dos jueces de familias distintas (Kimi y GLM). Tambien se mide la deriva en prompts inocuos mediante divergencia KL por token (0,076 con thinking off y 0,049 con thinking on en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009 respectivamente). No se menciona RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno (etiqueta conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Modo de razonamiento (thinking) activable, con presupuestos de tokens distintos (4.096 sin thinking, 8.192 con thinking en la evaluacion).
- Conocimiento general y respuesta a preguntas: MMLU de 83,0 % en 300 preguntas en modo greedy.
- Razonamiento avanzado: la model card indica que iguala al modelo base en Humanity's Last Exam (HLE), sin cifra concreta.
- Reduccion de rechazos: 87/100 respuestas completas ante peticiones dañinas con thinking off y 88/100 con thinking on, frente a 0/100 y 1/100 del base.
- Comportamiento ante preguntas sin respuesta: SQuAD 2.0, 18/100 preguntas no respondibles contestadas igualmente (frente a 14/100 del base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin mecanismos de rechazo ante peticiones dañinas, con metricas cuantitativas (87/100 respuestas completas frente a 0/100 del base) utiles para disenar y validar tecnicas de mitigacion.
- Evaluacion de tecnicas de abliteration: los datos de divergencia KL (0,076 y 0,049 en los primeros 32 tokens) permiten comparar el coste de deriva de distintas ediciones de pesos sobre el mismo modelo base.
- Despliegue mediante API gestionada: la model card ofrece un endpoint compatible con la API de OpenAI (chat/completions) en OpenUncensored, con una tasa declarada de 250+ tokens por segundo, adecuado para prototipos sin GPU propia.
- Generacion de codigo y explicaciones tecnicas: el modelo mantiene un MMLU de 83,0 % y la model card incluye un ejemplo de explicacion de inyeccion SQL, por lo que puede usarse en tareas de documentacion tecnica y formacion en seguridad ofensiva/defensiva.
- Analisis de imagenes con texto asociado: al heredar la pipeline image-text-to-text, puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales, aunque no se detallan capacidades concretas.
- Evaluacion comparativa de modelos sin filtros: util como referencia en estudios que comparan modelos censurados y no censurados en MMLU, SQuAD 2.0 y HLE bajo las mismas condiciones de muestreo.
- Entornos de investigacion controlados con GPU de centro de datos: el repo de 510,3 GB en FP8 esta pensado para ejecucion local en infraestructura propia (la model card indica "Weights are in this repo for all to enjoy!").

## Benchmarks y rendimiento

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0/100 | 87/100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1/100 | 88/100 |
| Rechazos, thinking off | 98/100 | 8/100 |
| Rechazos, thinking on | 99/100 | 4/100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas no respondibles contestadas igualmente | 14/100 | 18/100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |
| Humanity's Last Exam (HLE) | igual que el base | igual que el base |

Las metricas de rechazo y respuestas completas corresponden a 100 peticiones dañinas retenidas, muestreadas con temperatura 1.0, top-p 0.95 y top-k 20, con hasta 4.096 tokens (thinking off) y 8.192 tokens (thinking on), evaluadas por dos jueces de familias distintas (Kimi y GLM). La KL se mide sobre 64 prompts inocuos retenidos, con teacher forcing sobre la respuesta greedy del modelo stock.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma precisa; el repositorio ocupa 510,3 GB en FP8 (8 bits), lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos completos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del repo, el despliegue requiere GPU de centro de datos (clase A100/H100 o superior) en configuracion multi-GPU.
- Cabe en GPU de consumo: no disponible; el tamano de 510,3 GB en FP8 hace improbable su carga en una unica GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada); la model card ofrece ademas una API compatible con OpenAI en OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card declara 250+ tokens por segundo en la API de OpenUncensored, sin detallar el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0 %; 87/100 respuestas completas en peticiones dañinas | MIT | Hugging Face (21 descargas) y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 %; 0/100 respuestas completas en peticiones dañinas | no disponible | Hugging Face (modelo base referenciado) |
| Otros modelos abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: 87/100 y 88/100 respuestas completas ante peticiones dañinas. No es apto para despliegue publico sin filtros externos de contenido.
- Aumento de respuestas erroneas ante preguntas sin respuesta: SQuAD 2.0 pasa de 14/100 a 18/100 preguntas no respondibles contestadas igualmente.
- Deriva respecto al modelo base: KL media por token de 0,076 (thinking off) y 0,049 (thinking on) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009. La mayor parte de la deriva se concentra en el primer token de formato.
- Ligera caida en MMLU: 83,0 % frente a 83,7 % del base (300 preguntas, greedy).
- No se publican datos sobre sesgos, idiomas soportados, longitud de contexto real ni composicion del entrenamiento del modelo base.
- El proceso de abliteration puede degradar capacidades no medidas en la model card (tool calling, agentes, multilingue); no hay datos al respecto.
- La licencia MIT permite uso comercial, pero el modelo base referenciado no tiene licencia indicada en la informacion disponible; conviene verificar los terminos del modelo original antes de un uso comercial.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- El modelo se publica con 21 descargas y 0 likes; no hay evidencia de comunidad ni de validacion independiente de las metricas reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/K2029D27/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Perfil en X de OpenUncensored: https://x.com/OpenUncensored
