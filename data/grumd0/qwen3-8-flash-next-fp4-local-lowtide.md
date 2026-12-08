# grumd0/Qwen3.8-Flash-Next-FP4-Local-Lowtide

## Resumen
Qwen3.8-Flash-Next-FP4-Local-Lowtide es una cuantizacion comunitaria del modelo Qwen3.8-Flash-Next-FP4-Local de NVIDIA, publicada por el desarrollador grumd0. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (mezcla de expertos), cuantizado en formato NVFP4 (FP4 de NVIDIA) y reconvertido al formato FTW para su uso con el motor de inferencia Lowtide, tambien del mismo autor. El objetivo es hacer viable la ejecucion local de un modelo de gran tamano en hardware de consumo modesto, en concreto en GPUs de 20 GB como la RTX 3080.

La modificacion principal respecto al original de NVIDIA consiste en sustituir la tabla PLE (Per-Layer Embeddings) por la tabla en BF16 publicada por Intel en su version W4A16-AutoRound, lo que segun el autor mejora la calidad de la cuantizacion. El repositorio ocupa 186,8 GB y esta pensado para servirse desde disco NVMe rapido, ya que la tabla PLE se lee desde almacenamiento durante la inferencia. La licencia es el NVIDIA Open Model Agreement, con la salvedad de que el modelo base y la tabla PLE de Intel quedan bajo la Qwen Community License 1.0.

Es relevante ahora porque demuestra una via practica para desplegar un MoE multimodal de gran escala en equipos de dos GPUs consumer, con tecnicas de descarga de expertos a RAM y decodificacion especulativa (MTP) para compensar el ancho de banda limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer multimodal image-text-to-text |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona gestion de KV cache con ~32k en VRAM en modo `--kv-tier`) |
| Tipos de cuantizacion | NVFP4 (FP4 de NVIDIA) con tabla PLE en BF16; formato FTW |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (modelo base y tabla PLE bajo Qwen Community License 1.0) |
| Formato de pesos | FTW (formato propio del motor Lowtide); repo de 186,8 GB |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del Qwen3.8-Flash-Next-FP4-Local de NVIDIA, que a su vez es un modelo MoE multimodal orientado a tareas image-text-to-text. La cuantizacion emplea el esquema NVFP4 (4 bits en coma flotante de NVIDIA) mediante ModelOpt, segun las etiquetas del repositorio. La intervencion del autor consiste en reemplazar la tabla PLE cuantizada por la tabla BF16 procedente de la release de Intel (Qwen3.8-Flash-Next-W4A16-AutoRound), buscando reducir la perdida de calidad asociada a la cuantizacion de esa componente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, ya que la model card no los detalla. La innovacion tecnica destacable es el formato FTW y el motor Lowtide, que permiten servir el modelo con descarga de expertos desde RAM/disco (`--moe-decode-fetch`, `--moe-vram-only`), decodificacion especulativa con MTP (`--mtp on`, `--mtp-experts-fp4`, `--mtp-draft-tokens`) y gestion por niveles del KV cache (`--kv-tier`). Segun el autor, la calidad medida como divergencia KL frente al modelo BF16 es de 0,096 con un 91,4% de coincidencia top-1, ligeramente mejor que el original de NVIDIA (0,109 y 91,0%).

## Capacidades
- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y respuesta en formato conversacional.
- Decodificacion especulativa mediante MTP para acelerar la generacion.
- Gestion de contexto largo con KV cache por niveles (parte en VRAM, parte en RAM).
- Cache de prefijos en RAM (`PREFIX_CACHE_RAM_GB`) para reutilizar conversaciones anteriores.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso
- Asistente conversacional local con imagenes: el modelo puede mantener dialogos multi-turno en los que el usuario adjunta imagenes y recibe descripciones o respuestas contextualizadas, aprovechando el pipeline image-text-to-text y la cache de prefijos para conservar el historial.
- Despliegue en estaciones de trabajo con dos RTX 3080 de 20 GB: gracias a la descarga de expertos a RAM (`--moe-decode-fetch 0.5`) y a MTP, es posible servir el modelo en hardware consumer sin GPU de centro de datos.
- Prototipado de aplicaciones multimodales en local: investigadores pueden experimentar con un MoE de gran escala cuantizado en FP4 sin depender de APIs en la nube, manteniendo los datos en su propia maquina.
- Procesamiento por lotes de documentos con imagenes: con `--kv-tier` y contexto largo en RAM, se pueden encadenar peticiones sobre capturas, diagramas o paginas escaneadas manteniendo velocidad de decodificacion razonable.
- Evaluacion comparativa de cuantizaciones: el checkpoint sirve como referencia para medir el impacto de NVFP4 frente a BF16 mediante KLD y coincidencia top-1, util para equipos que investigan tecnicas de cuantizacion.
- Servicio interno de bajo volumen: al caber en una sola GPU de 20 GB con `--mtp-draft-tokens 2`, puede usarse como backend de un asistente para un equipo pequeno con requisitos de privacidad.
- Experimentacion con el motor Lowtide: desarrolladores interesados en motores de inferencia alternativos pueden usar este repositorio como caso de prueba real de descarga de expertos y cache por niveles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas de fidelidad de la cuantizacion:

| Checkpoint | KLD vs BF16 | Coincidencia top-1 con BF16 |
|---|---|---|
| Este checkpoint (Lowtide) | 0,096 | 91,4% |
| Original de NVIDIA | 0,109 | 91,0% |

## Requisitos de hardware
- VRAM estimada: el modelo esta disenado para caber en dos GPUs de 20 GB (por ejemplo, dos RTX 3080) o en una sola RTX 3080 de 20 GB con `--mtp-draft-tokens 2`.
- Almacenamiento: 186,8 GB en disco NVMe rapido, ya que la tabla PLE se lee desde disco durante la inferencia.
- RAM: se recomienda 128 GB o mas para aprovechar `PREFIX_CACHE_RAM_GB=16`; `--moe-vram-only` reduce el uso de RAM en unos 20 GB a cambio de un 5% mas de latencia de decodificacion.
- GPUs recomendadas: RTX 3080 de 20 GB (caso documentado); no se detallan otras configuraciones.
- Opciones de despliegue: exclusivamente el motor Lowtide (scripts `serve.sh`), disponible en el repositorio de GitHub del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras concretas; solo la indicacion cualitativa de que `--kv-tier` mejora la decodificacion en contexto largo y que `--moe-vram-only` penaliza un 5%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP4-Local-Lowtide (este) | no disponible | no disponible | NVFP4 + PLE BF16, formato FTW | NVIDIA Open Model Agreement | Hugging Face (45 descargas) |
| Qwen3.8-Flash-Next-FP4-Local (NVIDIA) | no disponible | no disponible | NVFP4 original | NVIDIA Open Model Agreement | Hugging Face (oficial) |
| Qwen3.8-Flash-Next-W4A16-AutoRound (Intel) | no disponible | no disponible | W4A16 AutoRound | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parametros para una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias
- Dependencia exclusiva del motor Lowtide: no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructuras existentes.
- Requiere hardware especifico: disco NVMe rapido y, en el caso documentado, GPUs de 20 GB; el rendimiento en otras configuraciones no esta verificado.
- Calidad degradada respecto a BF16: la coincidencia top-1 con el modelo de referencia es del 91,4%, por lo que existe una divergencia no trivial en las predicciones.
- Licencia restrictiva: el NVIDIA Open Model Agreement impone condiciones para uso comercial que deben revisarse; ademas, el modelo base y la tabla PLE de Intel estan sujetos a la Qwen Community License 1.0.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento adecuado fuera de los idiomas del modelo base.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de robustez; al ser una cuantizacion de 4 bits, la degradacion puede ser mayor en tareas de razonamiento complejo.
- Proyecto comunitario con 0 likes y 45 descargas: soporte y mantenimiento limitados, sin garantias de actualizaciones.
- El repositorio es de 186,8 GB, lo que exige planificacion de almacenamiento y descarga.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/grumd0/Qwen3.8-Flash-Next-FP4-Local-Lowtide
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Release de Intel con tabla PLE: https://huggingface.co/Intel/Qwen3.8-Flash-Next-W4A16-AutoRound
- Motor Lowtide (GitHub): https://github.com/grumd/lowtide
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
