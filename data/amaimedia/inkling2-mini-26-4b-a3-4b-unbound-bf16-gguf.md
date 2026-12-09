# AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF

## Resumen

Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF es una cuantizacion en BF16 y GGUF del modelo Inkling-2-Mini, un transformer multimodal desarrollado por Thinking Machines Lab. Esta version concreta la publica AMAImedia, que parte de la variante "Unbound" de nokeepai (una version abliterated y sin censura del modelo original) y la redistribuye en formato GGUF para inferencia local. El modelo acepta entradas de texto e imagen y genera texto, y esta pensado para uso conversacional, asistentes de codigo, sistemas con tool calling y pipelines de generacion aumentada por recuperacion.

Arquitectonicamente es un transformer decoder-only de 24 capas con capas de mezcla de expertos (MoE) dispersas: cada token se enruta a 8 de 128 expertos y las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. El checkpoint original pesa unos 20 GB en precisiones mixtas NVFP4 y MXFP8, mientras que esta redistribucion en BF16/GGUF ocupa 59 GB de repositorio. La licencia es Apache 2.0.

La relevancia de esta ficha radica en que combina un modelo multimodal MoE de tamano contenido (26.400 millones de parametros totales) con una variante sin censura, lo que lo hace atractivo para investigacion sobre alineamiento, para despliegues locales en hardware de consumo alto y para casos donde se necesita control total sobre el comportamiento del modelo. Conviene advertir que la ficha del autor esta mayoritariamente en ingles y que los datos de benchmarks no se han publicado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con MoE dispersa y capas centrales reutilizadas (looped) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | 3.400 millones (segun el nombre del repositorio; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (incluye variantes cuantizadas del ecosistema Unsloth/llama.cpp); el checkpoint original usa NVFP4 y MXFP8 |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo multimodal de tipo "looped": consta de 24 capas decoder-only con capas feed-forward de mezcla de expertos dispersas. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa aunque solo existan 24 capas de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion es un hibrido de capas locales y globales, lo que presumiblemente reduce el coste computacional en secuencias largas, aunque la model card no detalla la ventana de contexto resultante.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card original menciona que el modelo se distribuye como un unico checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8, y que puede post-entrenarse con frameworks como Miles y SkyRL. La variante "Unbound" de nokeepai, sobre la que se basa esta redistribucion, es una version abliterated y sin censura, lo que implica que se han eliminado o reducido los mecanismos de rechazo del modelo original; no se detalla la metodologia exacta de esa modificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento y resolucion de tareas de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling para integracion en sistemas agenticos.
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues generales, con ingles como idioma principal.
- Variante sin censura (abliterated) que reduce los rechazos ante peticiones sensibles.
- Compatibilidad con endpoints y despliegue via transformers, SGLang, vLLM, TokenSpeed, llama.cpp, Ollama y Unsloth.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto amplio y, gracias a su soporte de tool calling, consultar sistemas internos (pedidos, incidencias, CRM) durante la conversacion.
- Generacion de codigo en produccion: su capacidad de function calling permite integrarlo en pipelines de CI/CD para autocompletar, revisar diffs o generar pruebas, y su naturaleza MoE reduce el coste de inferencia frente a un modelo denso equivalente.
- Asistentes de codigo locales: al caber en GPUs de consumo alto (32 GB o mas de VRAM) y en Apple Silicon con 32 GB o mas, es viable desplegarlo en estaciones de trabajo sin depender de la nube.
- Procesamiento de documentos con imagenes: al aceptar entradas image-text-to-text, puede extraer informacion de capturas, formularios escaneados o diagramas y devolver texto estructurado.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin los filtros de rechazo, util para analisis de sesgos y robustez.
- Generacion aumentada por recuperacion (RAG): su ventana de contexto (no confirmada) y su capacidad conversacional lo hacen adecuado para responder preguntas sobre corpus documentales recuperados dinamicamente.
- Doblaje y automatizacion de medios: el autor lo enmarca en su plataforma NOESIS de doblaje multilingue, donde el modelo puede generar guiones o traducciones adaptadas a partir de texto e imagenes de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original de unos 20 GB en NVFP4/MXFP8 cabe en 32 GB de VRAM; la redistribucion BF16 completa (26.400 millones de parametros) requiere aproximadamente 53 GB solo para pesos, por lo que necesita 64 GB o mas de VRAM o memoria unificada. Las variantes GGUF cuantizadas reducen este requisito de forma significativa.
- GPUs recomendadas: NVIDIA DGX Spark (soporte oficial), GPUs con 32 GB o mas de VRAM; para BF16 completo, A100 80 GB, H100 o configuraciones multi-GPU.
- Consumer GPU: cabe en GPUs de consumo alto con 32 GB o mas (por ejemplo, RTX 5090) usando cuantizaciones GGUF; en GPUs de 24 GB o menos solo con cuantizaciones agresivas y posible offload a RAM.
- Apple Silicon: soportado en dispositivos con 32 GB o mas de memoria unificada (MacBook, Mac mini, Mac Studio) mediante Ollama, llama.cpp o Exo Labs.
- Opciones de despliegue: transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling2-Mini-26.4B-A3.4B (esta ficha) | 26.400 M totales / 3.400 M activos | no disponible | Apache 2.0 | Hugging Face, GGUF, Tinker | Multimodal, MoE, variante sin censura |
| Inkling-2-Mini (original, Thinking Machines Lab) | 26.400 M totales / 3.400 M activos | no disponible | Apache 2.0 | Hugging Face, Tinker | Version con alineamiento estandar |
| nokeepai/Inkling-2-Mini-Unbound | 26.400 M totales / 3.400 M activos | no disponible | Apache 2.0 | Hugging Face | Base de esta redistribucion, abliterated |
| oracomputing/Inkling-2-Mini-Ora-GGUF | 26.400 M totales / 3.400 M activos | no disponible | Apache 2.0 | Hugging Face | Cuantizacion GGUF alternativa |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante abliterated elimina o reduce los mecanismos de rechazo, por lo que puede generar contenido sensible, ofensivo o inseguro sin filtros; no es recomendable para aplicaciones orientadas al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La model card solo declara ingles como idioma principal, con soporte multilingue general no cuantificado; el rendimiento en castellano no esta verificado.
- La longitud de contexto no se especifica, lo que impide planificar despliegues con documentos largos sin pruebas previas.
- La redistribucion BF16 ocupa 59 GB de repositorio y requiere hardware de gama alta; las cuantizaciones GGUF pueden degradar la calidad de forma no documentada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la naturaleza sin censura del modelo puede entrar en conflicto con politicas de plataformas o requisitos regulatorios.
- La ficha del autor incluye llamadas a donaciones y enlaces externos; conviene verificar la procedencia y la integridad de los pesos antes de usarlos en produccion.
- No se han publicado detalles sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Cuantizacion GGUF alternativa: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- GitHub de Thinking Machines: https://github.com/thinking-machines-lab/tinker-cookbook
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Documentacion de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Documentacion de Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- Documentacion de SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Sitio del autor: https://www.amaimedia.com
