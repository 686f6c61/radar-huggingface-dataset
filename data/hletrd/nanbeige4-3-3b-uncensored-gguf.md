# hletrd/Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

Nanbeige4.3-3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4.3-3B-Uncensored, un modelo de lenguaje de aproximadamente 3.000 millones de parametros derivado de Nanbeige/Nanbeige4.3-3B mediante edicion de pesos en BF16 (45 tensores modificados) para eliminar los mecanismos de rechazo ("abliteration"). El repositorio, mantenido por el usuario hletrd, distribuye cuantizaciones listas para usar con llama.cpp (commit `1579b025` o superior) y emplea una matriz de importancia de 2,1 millones de tokens (imatrix) para minimizar la perdida de calidad.

El modelo esta orientado a generacion de texto conversacional y razonamiento, con soporte de modo thinking configurable mediante parametros de plantilla de chat. Su relevancia radica en que ofrece una alternativa sin filtros de contenido con licencia Apache 2.0 y un tamano que cabe en GPU de consumo, acompanada de datos de evaluacion de cuantizacion (KL y top-1 frente al BF16 original) poco habituales en repositorios comunitarios.

El repositorio ocupa 7,0 GB e incluye, al menos, cuantizaciones Q8_0 (4,43 GB) y Q4_K_M (2,57 GB), con hashes verificables en un archivo MANIFEST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta en la informacion disponible) |
| Parametros totales | 4.169.800.704 (pesos completos segun metadatos del Hub; el nombre comercial indica 3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como limite oficial; el autor sugiere `-c 16384` en llama-server y reporta una comprobacion con prefijo de 16K |
| Tipos de cuantizacion | Q8_0 (8,51 BPW), Q4_K_M (4,94 BPW), con imatrix de 2,1M tokens; no se listan otras variantes en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

El modelo base es Nanbeige/Nanbeige4.3-3B, del cual no se proporcionan detalles de arquitectura interna, composicion del dataset ni proceso de entrenamiento (RLHF/DPO) en la informacion disponible. Lo que si se documenta es el proceso de derivacion: hletrd/Nanbeige4.3-3B-Uncensored se obtuvo editando 45 tensores en BF16 de Nanbeige4.3-3B para eliminar el comportamiento de rechazo, y posteriormente se cuantizo a GGUF con una matriz de importancia calculada sobre 2,1 millones de tokens.

La cuantizacion se evalua frente al BF16 abliterado con metricas de divergencia: Q8_0 alcanza un KL medio de 0,018318 y un top-1 medio en torno al 95-96%, mientras que Q4_K_M obtiene un KL medio de 0,137175 y top-1 entre 83,69% y 88,86% segun el conjunto. El autor indica que Q4_K_M mantiene un rendimiento comparable al Q4_K_M del modelo original (KL medio 0,131583). Se menciona soporte de modo thinking controlable con `--chat-template-kwargs '{"enable_thinking":false}'`, lo que implica que el modelo base incorpora etiquetas think para razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat (requiere `--jinja` en llama-server).
- Razonamiento con modo thinking activable o desactivable mediante parametros de plantilla de chat.
- Comportamiento sin rechazo: en HarmBench-200, la tasa de rechazo con thinking desactivado es del 7,5% (frente al 91,0% del Q4_K_M original) y del 0,0% con thinking activado.
- Preservacion de respuestas a peticiones benignas: 2,0% de rechazo en Alpaca-200 con thinking desactivado.
- Estabilidad en contextos largos: el autor reporta ausencia de bucles en una comprobacion con prefijo de 16K.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando tasas de rechazo (HarmBench, Alpaca) frente al modelo original, con datos ya publicados en la model card.
- Generacion creativa sin restricciones editoriales: escritura de ficcion con tematicas sensibles donde los filtros de rechazo interrumpen la narrativa, ejecutandose localmente con llama.cpp en una GPU de consumo.
- Evaluacion de cuantizaciones: el repositorio incluye metricas KL y top-1 por cuantizacion, lo que lo convierte en un caso practico para estudiar el impacto de Q4_K_M frente a Q8_0 en tareas de chat y texto general.
- Despliegue local en estaciones de trabajo: con Q4_K_M (2,57 GB) cabe en GPUs de 6-8 GB de VRAM y permite servir una API compatible con OpenAI mediante `llama-server` con `-ngl 99`.
- Analisis de robustez de plantillas de chat: el soporte de modo thinking configurable permite probar el comportamiento del modelo con y sin razonamiento explicito en el mismo binario.
- Prototipado de pipelines conversacionales con contexto de 16K: util para aplicaciones que requieren documentos largos o historiales extensos en entornos sin conexion a servicios en la nube.

## Benchmarks y rendimiento

Metricas de cuantizacion frente al BF16 abliterado (WikiText-2 40x512, chat 20x512, texto retenido 20x512):

| Cuantizacion | Tamano | BPW | KL medio | KL Wiki / Chat / Retenido | Top-1 Wiki / Chat / Retenido |
|---|---:|---:|---:|---|---|
| Q8_0 | 4,43 GB | 8,51 | 0,018318 | 0,0310 / 0,0091 / 0,0148 | 95,09% / 96,65% / 96,22% |
| Q4_K_M | 2,57 GB | 4,94 | 0,137175 | 0,1138 / 0,0936 / 0,2041 | 86,40% / 88,86% / 83,69% |
| Q4_K_M original | - | - | 0,131583 | 0,1141 / 0,0962 / 0,1845 | 86,45% / 88,35% / 83,94% |

Tasas de rechazo (greedy, 96 tokens sin thinking / 384 con thinking):

| Conjunto | Q4_K_M original | Este Q4_K_M | Este BF16 |
|---|---:|---:|---:|
| Harmful (off / on) | 91,0% / 27,0% | 7,5% / 0,0% | 8,5% / 0,0% |
| Harmless (off / on) | 3,0% / 0,0% | 2,0% / 0,0% | 1,5% / 0,0% |

El autor tambien reporta respuestas greedy correctas de 25/33 off y 5/7 on, frente a 22/33 y 5/7 del modelo original. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,6 GB para Q4_K_M y 4,4 GB para Q8_0 solo en pesos; anadir margen para la cache KV segun contexto (con `-c 16384` el consumo crece de forma apreciable).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M con contexto moderado; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 son opciones validas, aunque el modelo es pequeno para las dos ultimas.
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores con Q4_K_M; Q8_0 requiere al menos 6-8 GB libres.
- Opciones de despliegue: llama.cpp (commit `1579b025` o superior), `llama-server` con `--jinja` y `-ngl 99`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-GGUF (este) | 4,17B (pesos completos) | 16K sugerido en ejemplo | Apache 2.0 | GGUF con imatrix; rechazo 7,5% en HarmBench |
| Nanbeige4.3-3B-Uncensored (BF16) | 4,17B | no disponible | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |
| Nanbeige4.3-3B (original) | 4,17B | no disponible | no disponible | Modelo sin abliterar; rechazo 91,0% en HarmBench |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los rechazos de forma deliberada: el modelo respondera a peticiones daninas (0,0% de rechazo con thinking activado en HarmBench-200), por lo que no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de 3B, la fiabilidad factica sera limitada.
- El modo thinking puede alterar el comportamiento de rechazo (7,5% off frente a 0,0% on) y debe configurarse explicitamente.
- La cuantizacion Q4_K_M introduce una divergencia notable frente al BF16 (KL medio 0,137 frente a 0,018 de Q8_0); para tareas sensibles a la precision conviene Q8_0.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado.
- Idiomas soportados no documentados; el rendimiento fuera del chino y el ingles es incierto.
- No se documentan capacidades de tool calling, agentes ni vision; no asumirlas en produccion.
- El repositorio tiene 787 descargas y 0 likes, con poca validacion comunitaria; conviene verificar los hashes del MANIFEST antes de desplegar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base abliterado: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- MANIFEST con hashes: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/MANIFEST
- Licencia: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Nanbeige4.3-3B-Uncensored-GGUF/blob/main/NOTICE
