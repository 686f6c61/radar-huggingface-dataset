# liodon-ai/Kivilcim-Bilge-9B-Instruct-TR-FP8

## Resumen

Kivilcim-Bilge-9B-Instruct-TR-FP8 es una version cuantizada en FP8 dinamico del modelo merterbak/Kivilcim-Bilge-9B-Instruct-TR, publicada por Liodon AI. El modelo original es un modelo de generacion de texto de 9.031 millones de parametros, aparentemente orientado al idioma turco (el sufijo "TR" y el nombre del modelo lo sugieren), y esta version FP8 reduce el tamano de los pesos de 18,1 GB a 10,2 GB, lo que facilita su despliegue en GPUs con capacidad de computo FP8.

La cuantizacion se ha realizado con llm-compressor usando el esquema FP8_DYNAMIC: los pesos se convierten a FP8 (E4M3) por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. Al no requerir dataset de calibracion, los pesos resultantes son un cast directo de los originales, sin sesgo introducido por el conjunto de calibracion. La capa lm_head se mantiene sin cuantizar.

El modelo es relevante para desarrolladores que necesiten desplegar un modelo de 9B en infraestructura con GPUs Ada, Hopper o Blackwell (RTX 40-series, L4/L40S, H100/H200, B100/B200/GB10), donde la ejecucion FP8 ofrece ventajas de memoria y velocidad. La ficha del modelo no proporciona informacion sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag "qwen3" en el Hub, sin detalle en la model card) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinamico, esquema FP8_DYNAMIC de llm-compressor; lm_head sin cuantizar |
| Idiomas soportados | no disponible (el sufijo "TR" sugiere turco, sin confirmacion en la model card) |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

La model card de esta version cuantizada no describe la arquitectura del modelo base. El tag "qwen3" en el Hub sugiere que el modelo original deriva de la familia Qwen3, pero no se detalla el tipo de transformer, el numero de capas, la dimension de atencion ni si emplea atencion lineal u otras innovaciones. Tampoco se especifica la longitud de contexto maxima.

Respecto al entrenamiento, no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: pesos convertidos a FP8 E4M3 por canal con llm-compressor, activaciones cuantizadas dinamicamente por token en inferencia, sin dataset de calibracion, y lm_head mantenido en precision original. El modelo base es merterbak/Kivilcim-Bilge-9B-Instruct-TR.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el Hub).
- Razonamiento y codigo: no disponible, no se documentan capacidades especificas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el sufijo "TR" sugiere enfasis en turco, sin confirmacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion optimizada en FP8 sobre GPUs con compute capability >= 8.9 (Ada, Hopper, Blackwell).

## Casos de uso

- Atencion al cliente en turco: el modelo, por su denominacion "TR" y su naturaleza instruct, es candidato para conversaciones multi-turno en turco; la cuantizacion FP8 reduce el coste de servir el modelo en produccion. La longitud de contexto no esta documentada, por lo que habria que validarla antes de asumir conversaciones largas.
- Despliegue en GPUs de gama profesional con FP8: en tarjetas L4, L40S o H100, la version FP8 permite servir un modelo de 9B con 10,2 GB de pesos, liberando memoria para el KV cache y aumentando el throughput frente a la version en BF16.
- Generacion de texto en aplicaciones de bajo presupuesto de memoria: con 10,2 GB de pesos, el modelo cabe en GPUs consumer de 16 GB (RTX 4060 Ti 16 GB, RTX 4080) si se ejecuta en precision FP8 nativa o dequantizado en GPUs sin soporte FP8.
- Prototipado de pipelines con vLLM, TGI o SGLang: la model card proporciona comandos de arranque directos para los tres servidores, lo que facilita integrar el modelo en un endpoint compatible con la API de OpenAI.
- Evaluacion comparativa de cuantizacion: al ser un cast directo sin calibracion, sirve como referencia para medir el impacto de FP8 frente al modelo base en tareas de generacion.
- Inferencia en entornos con restricciones de VRAM: el ahorro de 18,1 GB a 10,2 GB permite desplegar el modelo en una unica GPU donde la version BF16 no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,2 GB solo para pesos en FP8; hay que sumar el KV cache, cuyo tamano depende de la longitud de contexto (no documentada) y del batch.
- GPUs recomendadas con soporte FP8 nativo (compute capability >= 8.9): RTX 40-series, L4, L40S, H100, H200, B100, B200, GB10.
- En GPUs anteriores (A100, RTX 30-series), vLLM/TGI dequantizan a un formato soportado, perdiendo la ventaja de memoria y velocidad de FP8.
- Cabe en GPU consumer de 16 GB o superior (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090) si se dispone de soporte FP8 o se acepta la dequantizacion.
- Opciones de despliegue documentadas: vLLM (`vllm serve liodon-ai/Kivilcim-Bilge-9B-Instruct-TR-FP8`), Text Generation Inference (imagen Docker ghcr.io/huggingface/text-generation-inference) y SGLang (`python -m sglang.launch_server --model-path ...`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kivilcim-Bilge-9B-Instruct-TR-FP8 | 9,03B | no disponible | safetensors FP8 | other | Hugging Face (liodon-ai) |
| Kivilcim-Bilge-9B-Instruct-TR (base) | 9,03B | no disponible | safetensors BF16 (18,1 GB) | other | Hugging Face (merterbak) |
| Qwen3 8B (referencia de familia, segun tag) | ~8B | no disponible en esta ficha | safetensors | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; al tratarse de un modelo orientado aparentemente al turco, el rendimiento en otros idiomas es incierto.
- La licencia es "other": no se detallan los terminos, por lo que el uso comercial requiere revisar la licencia del modelo base (merterbak/Kivilcim-Bilge-9B-Instruct-TR) antes de desplegarlo en produccion.
- La cuantizacion FP8 puede introducir degradacion de calidad frente al modelo base; no se publican evaluaciones que cuantifiquen esa perdida.
- En GPUs sin compute capability >= 8.9, vLLM/TGI dequantizan el modelo, con lo que se pierde la ventaja de memoria y velocidad y el rendimiento puede ser inferior al esperado.
- No se documenta la longitud de contexto, lo que impide planificar el tamano del KV cache y el uso en tareas de contexto largo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No hay informacion sobre tool calling ni capacidades de agente, por lo que no debe asumirse su soporte en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/Kivilcim-Bilge-9B-Instruct-TR-FP8
- Modelo base: https://huggingface.co/merterbak/Kivilcim-Bilge-9B-Instruct-TR
- Perfil del cuantizador: https://huggingface.co/liodon-ai
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
