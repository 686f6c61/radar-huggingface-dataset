# LuffyTheFox/Inkling-2-Mini-Genesis

## Resumen

Inkling-2-Mini-Genesis es un fine-tune del modelo base multimodal Inkling-2-Mini-Base desarrollado por Thinking Machines Lab, publicado por el usuario LuffyTheFox en Hugging Face. Se trata de un modelo de tipo image-text-to-text, es decir, acepta entradas de texto e imagen y genera texto, orientado a aplicaciones conversacionales, agentes, asistentes de código y sistemas de generación aumentada por recuperación (RAG). El modelo base fue publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0.

La arquitectura es un transformer decoder-only con capas de mezcla de expertos (MoE) dispersa y un mecanismo de "looping" en el que las 12 capas centrales se ejecutan tres veces con pesos compartidos, dando lugar a 48 aplicaciones de capa por token a partir de 24 capas de pesos. El modelo cuenta con 26.400 millones de parámetros totales y 3.400 millones activos, con un total efectivo de 5.400 millones de parámetros activos por token debido a las tres pasadas. Incorpora además un codificador de visión que proyecta imágenes y texto a un espacio oculto compartido.

La variante Genesis aplica un algoritmo de reconstrucción de datos desarrollado por el autor que opera sobre los bytes crudos de los pesos en formato GGUF y Safetensors. Según la model card, el algoritmo repara bloques corruptos, ajusta la escala y estabiliza el espectro de los tensores de pesos sin reentrenar el modelo, con el objetivo de mejorar la fidelidad al system prompt y la estabilidad numérica durante la inferencia. Es relevante porque propone una vía de "cirugía numérica" sobre modelos abiertos sin coste de reentrenamiento, aunque el modelo se encontraba marcado como "coming soon" en el momento de la consulta y el repositorio tiene 0 GB de tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas centrales en bucle (looped transformer) |
| Parametros totales | 26,4 mil millones |
| Parametros activos | 3,4 mil millones (5,4 mil millones efectivos por token con las tres pasadas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en NVFP4 y MXFP8 mixtos; versiones GGUF cuantizadas disponibles via Unsloth y llama.cpp |
| Idiomas soportados | Ingles y soporte multilingue general |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint de aproximadamente 20 GB en NVFP4/MXFP8); GGUF disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo multimodal de 24 capas con capas de alimentacion hacia delante de tipo Mixture-of-Experts dispersa. Las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que produce 48 aplicaciones de capa por token. En cada capa, cada token se enruta a 8 de 128 expertos. La atencion es un hibrido de capas locales y globales. El modelo es nativamente multimodal: las imagenes se codifican mediante un vision transformer y tanto imagen como texto se proyectan a un espacio oculto compartido que procesa el decoder de forma conjunta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La variante Genesis no anade conocimiento nuevo segun su autor, sino que aplica un algoritmo de reconstruccion de datos sobre los pesos: restaura bloques corruptos, corrige desajustes de escala, elimina deriva de medias, sustituye bloques de ceros no dispersos y estabiliza el espectro de pesos. El autor afirma que el resultado es una mayor fidelidad a las instrucciones del system prompt y una mayor estabilidad de las operaciones matriciales durante la inferencia, sin reentrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno e instrucciones de sistema.
- Entrada multimodal de imagen y texto con salida de texto (image-text-to-text).
- Razonamiento y respuesta a preguntas sobre contenido visual.
- Soporte de codigo en multiples lenguajes de programacion, segun la model card.
- Capacidades de agentes y uso de herramientas (tool-use), orientado a sistemas agenticos.
- Soporte multilingue general, con ingles como idioma principal.
- Integracion en pipelines de generacion aumentada por recuperacion (RAG).
- Ajuste fino posterior soportado mediante Miles y SkyRL.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entradas de texto e imagen, util para tickets que incluyen capturas de pantalla o documentacion visual.
- Asistentes de codigo: con soporte de multiples lenguajes de programacion y tool calling, puede integrarse en entornos de desarrollo para autocompletado, explicacion y generacion de parches.
- Sistemas agenticos con uso de herramientas: su orientacion a tool-use permite construir agentes que consulten APIs, ejecuten busquedas y encadenen pasos de razonamiento.
- RAG sobre documentacion tecnica: el modelo puede combinarse con un recuperador para responder preguntas sobre manuales, con soporte de contexto visual si la fuente incluye diagramas.
- Analisis de documentos escaneados: al aceptar imagenes como entrada, puede extraer y resumir informacion de facturas, formularios o capturas.
- Despliegue en local para prototipado: su tamano de aproximadamente 20 GB en NVFP4/MXFP8 permite ejecutarlo en un DGX Spark o en Apple Silicon con 32 GB o mas, util para pruebas sin infraestructura en la nube.
- Fine-tuning especifico de dominio: al estar bajo Apache 2.0 y soportar Miles y SkyRL, puede adaptarse a tareas verticales con datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint de aproximadamente 20 GB en precision mixta NVFP4 y MXFP8.
- VRAM recomendada: 32 GB o mas para inferencia.
- Plataformas soportadas oficialmente: 1x NVIDIA DGX Spark y dispositivos Apple Silicon con 32 GB o mas de memoria (MacBook, Mac mini, Mac Studio).
- Otras GPU son posibles con 32 GB o mas de VRAM.
- Frameworks de inferencia: Hugging Face Transformers, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth (incluye GGUF cuantizados), llama.cpp (GGUF), Llama App, Ollama y Exo Labs en Apple Silicon.
- Entrenamiento posterior: Miles y SkyRL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-Genesis | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Repositorio en HF (marcado como proximamente) |
| Inkling-2-Mini-Base | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Pesos en HF (thinkingmachines/Inkling-2-Mini) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio figura como "Coming soon" y con 0 GB de tamano, por lo que los pesos podrian no estar disponibles publicamente en el momento de la consulta.
- El algoritmo Genesis es una contribucion del autor sin validacion independiente publicada; sus afirmaciones sobre mejora de fidelidad al system prompt no estan contrastadas con benchmarks.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad.
- El soporte multilingue es general, con ingles como idioma principal; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta especificada, lo que limita la planificacion de aplicaciones con documentos largos.
- Aunque la licencia es Apache 2.0, el modelo base remite a una politica de uso aceptable de Thinking Machines Lab que conviene revisar para uso comercial.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- La cuantizacion NVFP4/MXFP8 puede introducir perdida de precision frente a pesos en BF16; conviene validar en la tarea concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuffyTheFox/Inkling-2-Mini-Genesis
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
