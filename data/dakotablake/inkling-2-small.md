# dakotablake/Inkling-2-Small

## Resumen

Inkling 2 Small es un modelo multimodal de propósito general desarrollado por Thinking Machines (publicado en Hugging Face bajo el namespace `dakotablake`) que acepta entradas de texto e imagen y genera texto. Se trata de un transformer autoregresivo decoder-only con backbone de mezcla de expertos (MoE) dispersa, con 594.000 millones de parámetros totales y 17.000 millones activos por token, lo que lo sitúa en la categoría de modelos de gran escala con activación eficiente.

El modelo está diseñado para aplicaciones de desarrollo: sistemas agénticos, asistentes de código, chatbots, sistemas RAG y uso conversacional general. Su ventana de contexto alcanza 1 millón de tokens, y es nativamente multimodal gracias a un vision transformer que proyecta imágenes y texto a un espacio oculto compartido procesado conjuntamente por el decoder.

Es relevante porque combina un contexto extremadamente largo con una arquitectura MoE que reduce el coste computacional por token, y se distribuye con pesos abiertos bajo licencia Apache 2.0. No obstante, sus requisitos de hardware son elevados: el checkpoint principal en NVFP4 requiere al menos 500 GB de VRAM agregada, lo que lo aleja del despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de 48 capas con MoE dispersa (8 de 384 expertos por token), atención híbrida local/global y vision transformer para entrada de imagen |
| Parametros totales | 594.050.672.720 (594B) |
| Parametros activos | 17B |
| Longitud de contexto | Hasta 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4 (nativa, recomendada) y MXFP8 |
| Idiomas soportados | Inglés, con capacidades multilingües generales; múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints NVFP4 y MXFP8) |

## Arquitectura y entrenamiento

Inkling 2 Small es un transformer autoregresivo decoder-only de 48 capas con un backbone de mezcla de expertos dispersa: cada token se enruta a 8 de 384 expertos, lo que da lugar a 594B parámetros totales pero solo 17B activos por token. La atención combina capas locales y globales, un patrón habitual para extender el contexto eficientemente hasta 1M tokens. El modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto las representaciones visuales como las de texto se proyectan a un espacio oculto compartido que el decoder procesa de forma conjunta.

El entrenamiento se realizó en tres fases (pretraining, midtraining y post-training) directamente en precisión NVFP4, que es por tanto la precisión nativa del modelo. Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas, de terceros, generadas internamente y sintéticas, con procesos de deduplicación y filtrado. La model card no detalla el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO. Se distribuyen dos checkpoints: NVFP4 (recomendado, ~1–2 puntos porcentuales por debajo en evaluaciones) y MXFP8 (ligeramente superior en evaluaciones pero con mayor requisito de VRAM).

## Capacidades

- Generación de texto y razonamiento de propósito general, con soporte de instrucciones y uso conversacional.
- Comprensión de imágenes (image-text-to-text) mediante vision transformer integrado.
- Generación y asistencia de código en múltiples lenguajes de programación.
- Soporte para sistemas agénticos y de uso de herramientas (tool-use), según la model card.
- Integración en sistemas RAG gracias a la ventana de contexto de hasta 1M tokens.
- Capacidades multilingües generales, con inglés como idioma principal.
- Aceptación de imágenes en cualquier formato basado en píxeles, con dimensiones recomendadas entre 40 px y 4096 px por lado.
- No se documentan en la información disponible capacidades de audio ni un modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y herramientas de desarrollo para generación y revisión de código en múltiples lenguajes, aprovechando su soporte de tool calling.
- Sistemas RAG sobre corpus extensos: con 1M tokens de contexto puede ingerir documentación completa, bases de conocimiento o repositorios enteros sin fragmentación agresiva, reduciendo la pérdida de contexto en la recuperación.
- Agentes multi-paso: su soporte de uso de herramientas y razonamiento multi-step lo hace adecuado para orquestar flujos agénticos que combinan llamadas a APIs, consulta de datos y acciones.
- Atención al cliente automatizada: gestión de conversaciones multi-turno con historial largo gracias a la ventana de contexto extendida.
- Análisis de documentos con imágenes: extracción y razonamiento sobre información en capturas, diagramas o documentos escaneados, combinando entrada visual y textual.
- Fine-tuning especializado: al publicarse con pesos abiertos y licencia Apache 2.0, puede ajustarse con frameworks como Miles, SkyRL o Snowflake Cortex Training para dominios concretos.
- Despliegue vía API gestionada: disponible en proveedores como NVIDIA, Fireworks, Together, Baseten, Nebius, Modal y Cloudflare para evitar la infraestructura propia.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluaciones comparativa (Open Weights Flash / Open Weights Pro), pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks concretos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM agregada mínima: 500 GB para el checkpoint NVFP4; 800 GB para el checkpoint MXFP8.
- Configuraciones de ejemplo para NVFP4: 2x NVIDIA B300 o 4x NVIDIA H200.
- Configuraciones de ejemplo para MXFP8: 4x NVIDIA B300 u 8x NVIDIA H200.
- No cabe en GPU de consumo (RTX 4090, etc.) dado el tamaño del checkpoint (393,5 GB de repo) y los requisitos de VRAM agregada.
- Frameworks de despliegue soportados: SGLang, vLLM, TokenSpeed, Unsloth y Hugging Face Transformers.
- Post-entrenamiento soportado con Miles, SkyRL y Snowflake Cortex Training.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos suficientes de modelos comparables de la misma categoría (MoE multimodal de ~600B parámetros con contexto de 1M tokens) para establecer una comparativa fiable de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Requisitos de hardware muy elevados: no es desplegable en GPU de consumo; exige clústeres con cientos de GB de VRAM agregada.
- Idiomas: el inglés es el idioma principal; las capacidades multilingües se describen como generales pero no se detallan evaluaciones por idioma.
- Riesgo de alucinación: no se documentan en la información disponible medidas específicas de mitigación ni tasas de alucinación.
- Sesgos: la model card no detalla sesgos conocidos; los datos provienen de fuentes públicas de internet, con los sesgos habituales de ese origen.
- La precisión nativa es NVFP4; el checkpoint MXFP8 ofrece solo una mejora marginal (1–2 puntos porcentuales) a cambio de mayor VRAM.
- Licencia Apache 2.0 permite uso comercial, pero existe una política de uso aceptable (Acceptable Use Policy) enlazada por el autor que conviene revisar antes de producción.
- El repositorio asociado (namespace `dakotablake`) muestra 0 descargas y 0 likes, y la fecha de creación es 2026-12-11; conviene verificar la procedencia y el estado del checkpoint antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/dakotablake/Inkling-2-Small
- Checkpoint NVFP4: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Checkpoint MXFP8: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Playground Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook: https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Receta SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Small
- Receta vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Small
- Receta TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2
- Receta Unsloth: https://unsloth.ai/docs/models/inkling-2
- Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-small
- SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Snowflake Cortex Training: https://github.com/snowflakedb/cortex-training
- Together: https://www.together.ai/models/inkling-2-small
- Baseten: https://www.baseten.co/library/inkling-2-small
- Nebius: https://tokenfactory.nebius.com/endpoints/public/thinkingmachines%2FInkling-2-Small
- Modal: https://modal.com/library/thinking-machines/inkling-2-small
- Cloudflare Workers AI: https://developers.cloudflare.com/workers-ai/models/inkling-2-small/
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
