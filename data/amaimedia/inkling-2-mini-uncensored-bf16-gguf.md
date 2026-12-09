# AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF

## Resumen

Inkling-2-Mini-Uncensored-BF16-GGUF es una cuantizacion no oficial en formato GGUF del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, publicada por AMAImedia. El modelo original es un transformer decoder-only de 24 capas con capas de mezcla de expertos (MoE) dispersas y una innovacion estructural: las 12 capas intermedias se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. Acepta entradas de texto e imagen y genera texto.

El modelo base pesa aproximadamente 26.400 millones de parametros totales (segun los safetensors del repositorio) y se distribuye originalmente como un unico checkpoint de unos 20 GB en precisiones mixtas NVFP4 y MXFP8. Esta version concreta es una cuantizacion BF16/GGUF orientada a inferencia local, derivada de la variante "Unbound" (abliterated/uncensored) de nokeepai, que a su vez parte del modelo original. La licencia es Apache 2.0.

Su relevancia actual radica en que permite ejecutar un modelo multimodal con arquitectura MoE en hardware de consumo y en equipos Apple Silicon con 32 GB o mas de memoria, algo poco habitual en modelos de este tamano. El repositorio acumula mas de 12.600 descargas, lo que indica un interes practico considerable pese a tener un solo "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y bucle de capas (looped transformer); atencion hibrida local/global |
| Parametros totales | 26.388.646.440 (segun safetensors) |
| Parametros activos | no disponible (se enrutan 8 de 128 expertos por capa y token; el numero exacto de parametros activos no se especifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y GGUF (repositorio etiquetado como 8-bit y modelopt); el checkpoint original usa NVFP4 y MXFP8 |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

Inkling-2-Mini es un transformer autoregresivo multimodal con 24 capas decoder-only y capas feed-forward de tipo MoE dispersa. La particularidad estructural es que las 12 capas centrales se reutilizan tres veces con pesos compartidos, de forma que cada token recibe 48 aplicaciones de capa efectivas a partir de solo 24 conjuntos de pesos. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion combina capas locales y globales, un diseno habitual para equilibrar coste computacional y alcance de contexto.

El modelo acepta texto e imagen como entrada y produce texto. La model card original lo describe como modelo de proposito general orientado a aplicaciones agenticas, uso de herramientas, asistentes de codigo, chatbots y sistemas de generacion aumentada por recuperacion (RAG), con soporte para instrucciones y tareas naturales y visuales. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa. La variante "Unbound" de la que deriva esta cuantizacion es una version abliterated/uncensored, es decir, con las capas de rechazo atenuadas mediante tecnicas de modificacion de pesos.

## Capacidades

- Generacion de texto conversacional multi-turno con soporte de instrucciones.
- Comprension de imagenes combinada con texto (pipeline image-text-to-text).
- Razonamiento y respuesta a preguntas en contextos de codigo y lenguajes de programacion multiples.
- Soporte de tool calling y function calling, segun la orientacion del modelo original hacia sistemas agenticos.
- Uso en sistemas de agentes y razonamiento multi-paso.
- Capacidades multilingues generales, con ingles como idioma principal.
- Variante uncensored/abliterated: menor tendencia a rechazar peticiones, orientada a usos de investigacion y contenido sin filtros.
- No se documentan modos especiales como thinking mode, audio o video en la informacion disponible.

## Casos de uso

- Asistentes conversacionales autoalojados: al caber en equipos con 32 GB de memoria, permite desplegar un chatbot multimodal en local sin depender de APIs externas, con control total sobre los datos.
- Procesamiento de documentos con imagenes: extraccion y descripcion de contenido visual combinado con texto para digitalizacion de facturas, formularios o capturas, usando la entrada image-text-to-text.
- Automatizacion de agentes con herramientas: integracion en flujos que requieren function calling para consultar APIs, ejecutar busquedas o encadenar pasos de razonamiento.
- Asistencia de codigo en local: generacion y explicacion de codigo en multiples lenguajes dentro de entornos de desarrollo con requisitos de privacidad.
- Investigacion sobre alineacion y censura: la variante abliterated permite estudiar el comportamiento del modelo sin capas de rechazo, comparandolo con el modelo original.
- Fine-tuning y experimentacion: al estar bajo Apache 2.0 y en formato GGUF, sirve como base para ajuste fino con Unsloth o Miles en proyectos de investigacion.
- Prototipado rapido en Apple Silicon: uso con Ollama o llama.cpp en MacBooks y Mac mini para demos y pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original de unos 20 GB en NVFP4/MXFP8 requiere al menos 32 GB de memoria o VRAM recomendada; las cuantizaciones GGUF reducen el requisito, aunque el tamano exacto por nivel de cuantizacion no se detalla.
- GPU recomendadas: NVIDIA DGX Spark para el checkpoint original; otras GPU con 32 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en modelos con 24-32 GB de VRAM (por ejemplo, RTX 3090/4090 de 24 GB con cuantizaciones agresivas) y en Apple Silicon con 32 GB o mas.
- Equipos Apple Silicon: soportado en MacBooks, Mac mini y Mac Studio con 32 GB o mas, via Ollama y Exo Labs.
- Opciones de despliegue: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs. Post-entrenamiento con Miles y SkyRL.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (esta ficha) | 26.400 M aprox. | no disponible | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Inkling-2-Mini (original, Thinking Machines Lab) | 26.400 M aprox. | no disponible | Apache 2.0 | Checkpoint original en Hugging Face y Tinker |
| Inkling-2-Mini-Unbound (nokeepai) | no disponible | no disponible | no disponible | Hugging Face (variante abliterated) |
| Inkling-2-Mini-Ora-GGUF (oracomputing) | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La variante uncensored/abliterated elimina o atenua las capas de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, danino o sesgado; no es apta para produccion sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la ausencia de benchmarks publicados que permitan calibrar su fiabilidad.
- El idioma principal es el ingles; el soporte multilingue es general y no esta cuantificado, por lo que el rendimiento en castellano puede ser inferior.
- La longitud de contexto no esta documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- Aunque la licencia es Apache 2.0, el modelo deriva de una cadena de variantes de terceros; conviene verificar los terminos de cada eslabon antes de un uso comercial.
- La cuantizacion BF16/GGUF puede introducir perdida de calidad respecto al checkpoint original en NVFP4/MXFP8.
- El repositorio tiene un solo "like" y procede de un autor independiente; no hay garantia de mantenimiento ni de soporte.
- No se documentan los datos de entrenamiento ni los procesos de alineacion, lo que limita la evaluacion de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de oracomputing: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- GitHub Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Tinker Playground: https://tinker.thinkingmachines.ai/playground
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Web del autor: https://www.amaimedia.com
