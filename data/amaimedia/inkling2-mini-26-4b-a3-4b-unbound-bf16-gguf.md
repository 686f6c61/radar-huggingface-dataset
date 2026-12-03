# AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF

## Resumen

Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF es una cuantización en GGUF del modelo multimodal Inkling-2-Mini de Thinking Machines Lab, publicada por AMAImedia a partir de la variante "Unbound" de nokeepai, que a su vez deriva del checkpoint original. El modelo acepta entradas de texto e imagen y genera texto, y está pensado para aplicaciones conversacionales, asistentes de código, sistemas agénticos con tool calling y pipelines de RAG.

La arquitectura es un transformer decoder-only con mezcla de expertos dispersa (MoE) y un esquema de "looping" en el que las 12 capas centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa a partir de 24 capas de pesos. Con 26.388 millones de parámetros totales y aproximadamente 3.4 mil millones activos por token, se sitúa en la gama de modelos MoE ligeros que pueden ejecutarse en hardware de consumo o en una única GPU profesional.

La relevancia de esta ficha concreta radica en que ofrece pesos en BF16/GGUF bajo licencia Apache 2.0, con soporte declarado para llama.cpp, Ollama, vLLM, SGLang y Unsloth, lo que facilita el despliegue local y el ajuste fino. La variante "Unbound" y las etiquetas "abliterated" y "uncensored" indican que se ha aplicado un proceso de eliminación de rechazos sobre el modelo base, un aspecto que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MoE dispersa y capas centrales reutilizadas (looped transformer) |
| Parametros totales | 26.388.646.440 (26,4 B) |
| Parametros activos | 3,4 B (aproximado, segun el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repositorio); GGUF en el repositorio de origen; el checkpoint original se distribuye en NVFP4 y MXFP8 |
| Idiomas soportados | Ingles y soporte multilingue general (etiqueta `en` y `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo multimodal de 24 capas con capas feed-forward de mezcla de expertos dispersa. En cada capa, cada token se enruta a 8 de 128 expertos, y las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que da 48 aplicaciones de capa por token a partir de 24 capas de pesos. La atención combina capas locales y globales, un patrón híbrido habitual para reducir el coste de atención en contextos largos. El checkpoint original se distribuye en precisiones mixtas NVFP4 y MXFP8 con un tamano aproximado de 20 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en la informacion proporcionada. La model card original menciona que el modelo puede post-entrenarse con Miles y SkyRL, y que se ofrece acceso mediante la plataforma Tinker y el paquete `tml-renderers`. Esta variante concreta ha pasado por un proceso de abliteration (eliminacion de rechazos) aplicado por nokeepai sobre el modelo base, y posteriormente ha sido cuantizada a BF16/GGUF por AMAImedia.

## Capacidades

- Generacion de texto y conversacion multi-turno con instrucciones.
- Entrada de imagenes y generacion de texto a partir de ellas (pipeline `image-text-to-text`).
- Razonamiento y resolucion de tareas de codigo en multiples lenguajes de programacion, segun la model card original.
- Soporte de tool calling y function calling, orientado a sistemas agénticos.
- Uso en asistentes de codigo, chatbots y sistemas de recuperacion aumentada (RAG).
- Capacidades multilingues generales, con enfasis declarado en ingles.
- Variante "uncensored"/"abliterated": reduce los rechazos del modelo base, lo que cambia el perfil de respuestas en temas sensibles.
- Compatibilidad con endpoints y frameworks de inferencia habituales (vLLM, SGLang, llama.cpp, Ollama, Unsloth).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno y seguir instrucciones, con la ventaja de que su tamano activo de 3,4 B permite desplegarlo en una sola GPU y mantener costes de inferencia bajos.
- Generacion de codigo en produccion: al soportar tool calling y estar disponible en GGUF para llama.cpp y vLLM, puede integrarse en pipelines de CI/CD o en asistentes de IDE que consulten herramientas externas.
- Procesamiento de documentos con imagenes: su pipeline image-text-to-text permite extraer y resumir informacion de capturas, formularios o diagramas dentro de flujos de digitalizacion.
- RAG sobre base documental: combinado con un motor de recuperacion, puede responder preguntas sobre corpus internos; su naturaleza MoE reduce el coste por token frente a modelos densos del mismo tamano.
- Despliegue local en estaciones de trabajo: al caber en GPUs de consumo con suficiente VRAM y en Apple Silicon con 32 GB o mas, es adecuado para prototipado y herramientas internas sin depender de la nube.
- Ajuste fino y experimentacion: al publicarse con licencia Apache 2.0 y soporte para Unsloth y Miles, sirve como base para adaptaciones a dominios concretos con presupuestos limitados.
- Traduccion y doblaje multilingue: la model card lo enmarca en una plataforma de automatizacion de doblaje, por lo que encaja en tareas de transcripcion, traduccion y generacion de guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint original ocupa unos 20 GB en NVFP4/MXFP8; esta version BF16/GGUF requiere mas memoria, del orden de 50 GB o mas para los pesos completos en BF16, y menos con cuantizaciones GGUF de menor precision.
- GPU recomendadas: NVIDIA DGX Spark, GPUs con 32 GB o mas de VRAM (A100, H100, RTX 5090/A6000 y similares). El autor indica que su equipo local es una RTX 3060 Laptop de 6 GB, insuficiente para el modelo completo y usada solo para trabajo de cuantizacion en RAM.
- Cabe en GPU de consumo: si, en modelos con 24-32 GB de VRAM usando cuantizaciones GGUF agresivas; en Apple Silicon con 32 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, SGLang, TokenSpeed, NVIDIA Dynamo, Unsloth, Llama App y Exo Labs en Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF | 26,4 B | 3,4 B | no disponible | Apache 2.0 | safetensors, GGUF |
| thinkingmachines/Inkling-2-Mini (original) | 26,4 B | 3,4 B | no disponible | Apache 2.0 | NVFP4, MXFP8 |
| nokeepai/Inkling-2-Mini-Unbound | 26,4 B | 3,4 B | no disponible | Apache 2.0 | no disponible |
| oracomputing/Inkling-2-Mini-Ora-GGUF | 26,4 B | 3,4 B | no disponible | Apache 2.0 | GGUF |

No se dispone de datos de rendimiento comparado con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored"/"abliterated" elimina parte de los mecanismos de rechazo del modelo base, lo que puede producir respuestas inapropiadas en dominios sensibles y complica el cumplimiento normativo en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- El modelo esta declarado principalmente para ingles; el rendimiento en castellano y otros idiomas no esta documentado.
- La longitud de contexto no se especifica en la informacion proporcionada, lo que impide planificar cargas con documentos largos.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante derivada de un proceso de abliteration puede requerir revision legal adicional segun el sector.
- El repositorio tiene muy pocas interacciones (1 like) y procede de un cuantizador independiente; conviene validar la integridad de los pesos antes de usarlos en produccion.
- El autor indica que las cuantizaciones de mayor tamano requieren hardware alquilado (H200/Blackwell), por lo que la calidad de las versiones GGUF puede variar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AMAImedia/Inkling2-Mini-26.4B-A3.4B-Unbound-BF16-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- GGUF de origen: https://huggingface.co/oracomputing/Inkling-2-Mini-Ora-GGUF
- Repositorio del cuantizador: https://huggingface.co/AMAImedia/Inkling-2-Mini-Uncensored-BF16-GGUF
- GitHub de Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- Unsloth: https://unsloth.ai/docs/inkling-2-mini
- Llama App: https://llama.app/
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Web del autor: https://www.amaimedia.com
