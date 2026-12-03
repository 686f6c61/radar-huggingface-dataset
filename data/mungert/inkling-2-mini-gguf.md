# Mungert/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini es un modelo multimodal de propósito general desarrollado por Thinking Machines Lab, Inc., publicado el 20 de noviembre de 2026 bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera texto, y está pensado para aplicaciones basadas en agentes, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su característica más distintiva es una arquitectura de transformer "looped" (con bucles) con mezcla de expertos dispersa: 24 capas de pesos de las cuales las 12 centrales se ejecutan tres veces, dando 48 aplicaciones de capa por token.

El modelo cuenta con 26.400 millones de parámetros totales y 3.400 millones de parámetros activos por token, aunque cada pasada adicional por las capas en bucle añade aproximadamente 1.000 millones de parámetros activos efectivos, resultando en unos 5.400 millones de parámetros activos efectivos por token. Incorpora además un codificador de visión basado en vision transformer que proyecta imágenes y texto a un espacio oculto compartido, procesado conjuntamente por el decodificador.

Esta ficha documenta la versión GGUF publicada por Mungert, una cuantización del modelo original generada con llama.cpp que emplea una técnica de "elevación de capas" (layer bumping) para mejorar la precisión en cuantizaciones de baja profundidad de bits, especialmente relevante en modelos MoE. El repositorio ocupa 97,5 GB e incluye múltiples variantes de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con bucles (looped) y mezcla de expertos dispersa; multimodal nativo con vision transformer |
| Parametros totales | 26.400 millones (26,07 mil millones segun safetensors) |
| Parametros activos | 3.400 millones por token; 5.400 millones activos efectivos por token (48 aplicaciones de capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en multiples niveles (generados con llama.cpp, con elevacion de capas via --tensor-type); el checkpoint original en NVFP4 y MXFP8 |
| Idiomas soportados | Ingles y soporte multilingue general; multiples lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (esta version); checkpoint original en NVFP4 y MXFP8 |

## Arquitectura y entrenamiento

Inkling 2 Mini es un transformer autorregresivo multimodal con 24 capas de decodificador y capas de feed-forward con mezcla de expertos dispersa. En cada capa, cada token se enruta a 8 de 128 expertos. La innovación principal es el mecanismo de bucle: las 12 capas centrales se ejecutan tres veces con pesos compartidos, lo que proporciona 48 aplicaciones de capa por token a partir de solo 24 capas de pesos. La atención es un híbrido de capas locales y globales. El modelo es multimodal nativo: las imágenes se codifican mediante un vision transformer y tanto las entradas de imagen como las de texto se proyectan a un espacio oculto compartido que el decodificador procesa conjuntamente.

El checkpoint original se distribuye en unas 20 GB con precisiones mixtas NVFP4 y MXFP8. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La versión GGUF de Mungert se generó con llama.cpp en el commit 5b1ba66b5 y aplica una técnica de elevación selectiva de precisión en capas clave mediante la opción --tensor-type, que según el autor mejora la precisión en cuantizaciones de baja profundidad de bits, especialmente en modelos MoE, a costa de aumentar el tamaño del archivo.

## Capacidades

- Generación de texto y conversación multi-turno con instrucciones.
- Procesamiento de imágenes: entrada de imagen y texto con salida de texto (image-text-to-text).
- Razonamiento y resolución de tareas de lenguaje natural.
- Generación de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y uso de herramientas (tool-use), según la model card orientada a aplicaciones agénticas.
- Soporte multilingüe general, con inglés como idioma principal.
- Capacidad de fine-tuning e integración en productos de terceros gracias a los pesos abiertos.
- Ajuste posterior (post-training) soportado mediante plataformas como Miles y SkyRL.

## Casos de uso

- Asistentes de código en producción: el modelo genera código en múltiples lenguajes y puede integrarse en pipelines de CI/CD como revisor o generador de parches, aprovechando su soporte para tool calling y su naturaleza multimodal para interpretar capturas de errores o diagramas.
- Sistemas agénticos con uso de herramientas: su diseño orientado a agentes y tool-use permite construir flujos multi-paso donde el modelo decide qué herramienta invocar, con la ventaja de un tamaño reducido que facilita el despliegue en local.
- Chatbots multimodales de atención al cliente: puede procesar imágenes enviadas por el usuario (capturas, fotos de productos) junto con texto, manteniendo conversaciones multi-turno.
- RAG multimodal: combinación de recuperación de documentos con imágenes y texto, donde el modelo sintetiza respuestas a partir de contexto recuperado que incluye figuras o tablas escaneadas.
- Inferencia en local para desarrolladores: con unas 20 GB en el checkpoint original y soporte para Apple Silicon con 32 GB o más, es viable ejecutarlo en un MacBook, Mac mini o Mac Studio para prototipado y pruebas sin depender de la nube.
- Fine-tuning especializado: gracias a la licencia Apache 2.0 y a plataformas como Tinker, Miles y SkyRL, se puede ajustar el modelo para dominios concretos (legal, médico, atención interna) e integrarlo en productos de terceros.
- Análisis de documentos visuales: extracción de información de imágenes y su combinación con texto para tareas de documentación técnica o informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Checkpoint original: unas 20 GB en precisiones mixtas NVFP4 y MXFP8; se recomiendan 32 GB o más de VRAM.
- GPU recomendadas: 1x NVIDIA DGX Spark; otras GPU con 32 GB o más de VRAM.
- Apple Silicon: dispositivos con 32 GB o más de memoria (MacBook, Mac mini, Mac Studio).
- Consumer GPU: viable en GPU con 32 GB o más de VRAM; el repositorio GGUF de 97,5 GB incluye múltiples cuantizaciones, por lo que las variantes de menor profundidad de bits pueden caber en GPU de consumo con menos memoria (el dato exacto por cuantización no está disponible).
- Opciones de despliegue: Hugging Face, SGLang, vLLM, TokenSpeed, NVIDIA NIM y Dynamo, Unsloth, llama.cpp, Llama App, Ollama y Exo Labs en Apple Silicon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada que permitan una comparación rigurosa. La model card no incluye comparaciones con alternativas.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks que permitan evaluar su rendimiento frente a alternativas.
- El idioma principal es el inglés; el soporte multilingüe es general pero no se detalla su calidad por idioma.
- La longitud de contexto no está especificada en la información disponible, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero existe una Política de Uso Aceptable del modelo que debe consultarse antes de desplegarlo en producción.
- La versión GGUF es una cuantización de terceros (Mungert); la elevación de capas aumenta el tamaño del archivo y puede alterar el comportamiento respecto al checkpoint original.
- El checkpoint original emplea precisiones NVFP4 y MXFP8, lo que puede limitar la portabilidad a hardware que no soporte estos formatos sin conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Mungert/Inkling-2-Mini-GGUF
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Blog de Hugging Face: https://hf.co/blog/inkling2mini
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini
- NVIDIA NIM: https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe
- NVIDIA Dynamo: https://docs.nvidia.com/dynamo/recipes/inkling-2-mini
- Unsloth: https://unsloth.ai/docs/models/inkling-2-mini
- llama.cpp: https://github.com/ggml-org/llama.cpp
- GGUF oficial de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Llama App: https://llama.app/
- Ollama: https://ollama.com/library/inkling-2-mini
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Guia de seleccion de GGUF de Mungert: https://readyforquantum.com/huggingface_gguf_selection_guide.html
- Implementacion de layer bumping: https://github.com/Mungert69/GGUFModelBuilder/blob/main/model-converter/tensor_list_builder.py
- Commit de llama.cpp usado: https://github.com/ggerganov/llama.cpp/commit/5b1ba66b59ef0e53d614ef525e6c1541855d3ca2
