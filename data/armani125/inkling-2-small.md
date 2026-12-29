# Armani125/Inkling-2-Small

## Resumen

Inkling 2 Small es un modelo multimodal de tipo transformer autorregresivo con backbone de mezcla de expertos (MoE) dispersa, desarrollado por Thinking Machines Lab y publicado con pesos abiertos bajo licencia Apache 2.0. Acepta entradas de texto e imagen y genera salida de texto, con una arquitectura de 48 capas decoder-only en la que cada token se enruta a 8 de 384 expertos y que combina capas de atención local y global. Cuenta con 594 000 millones de parámetros totales, de los cuales 17 000 millones están activos por token.

El modelo está pensado para desarrolladores que construyen aplicaciones de IA, incluyendo sistemas agénticos y de uso de herramientas, asistentes de código, chatbots y sistemas de generación aumentada por recuperación (RAG). Su relevancia actual radica en que ofrece una ventana de contexto de hasta 1 millón de tokens en un formato nativo de precisión NVFP4, además de una variante MXFP8, lo que permite desplegarlo en clústeres multi-GPU de gama alta con pesos abiertos.

Cabe señalar que el repositorio en Hugging Face con identificador `Armani125/Inkling-2-Small` aparece como una réplica con 0 descargas y 0 likes, creada el 29 de diciembre de 2026, mientras que la model card enlaza a los repositorios oficiales de `thinkingmachines/Inkling-2-Small`. Los datos técnicos que se recogen a continuación proceden de esa model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal de 48 capas con backbone MoE disperso; atención híbrida de capas locales y globales; codificador de visión ViT |
| Parametros totales | 594B |
| Parametros activos | 17B (8 de 384 expertos por token) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | NVFP4 (precisión nativa) y MXFP8; soporte numérico nativo de NVFP4 y MXFP8 |
| Idiomas soportados | Inglés, con capacidades multilingües generales en otros idiomas; también múltiples lenguajes de programación |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoints NVFP4 y MXFP8); librería `transformers` |

## Arquitectura y entrenamiento

Inkling 2 Small es un transformer autorregresivo multimodal de 48 capas decoder-only. Su backbone de feed-forward es una mezcla de expertos dispersa: cada token se enruta a 8 de 384 expertos, lo que da 17B de parámetros activos sobre 594B totales. La atención combina capas locales y globales, y el modelo es nativamente multimodal: las imágenes se codifican mediante un vision transformer y tanto las proyecciones de imagen como las de texto se proyectan a un espacio oculto compartido que procesa conjuntamente el decoder. Las imágenes de entrada deben tener cada dimensión preferiblemente entre 40 px y 4096 px para un rendimiento óptimo.

El entrenamiento se realizó en tres fases (pretraining, midtraining y post-training) y en precisión NVFP4, que según el autor es la precisión nativa del modelo. Los datos de entrenamiento incluyen texto, imágenes y vídeo, procedentes de fuentes públicas (internet y repositorios públicos), de terceros, generados internamente y sintéticos o aumentados, con procesos de limpieza, deduplicación y filtrado. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas concretas de alineación como RLHF o DPO. Sí se menciona la disponibilidad de recetas de post-entrenamiento con Miles, SkyRL y Snowflake Cortex Training, y de ajuste fino con el paquete `tml-renderers` y la plataforma Tinker.

## Capacidades

- Generación de texto e instrucciones de propósito general a partir de entradas de texto e imagen.
- Comprensión visual: las imágenes se codifican con un vision transformer y se integran en el mismo espacio oculto que el texto.
- Contexto largo de hasta 1M tokens, apto para tareas con mucha información de entrada.
- Soporte de lenguajes de programación múltiples y asistencia a la programación.
- Orientado a sistemas agénticos y uso de herramientas; la model card lo destina a builds de aplicaciones agénticas y tool-use.
- Capacidades multilingües generales más allá del inglés.
- Conversación multiturno e instrucciones, según las etiquetas de la model card.
- Compatible con endpoints y con despliegues locales en SGLang, vLLM, TokenSpeed, Unsloth y Hugging Face.

## Casos de uso

- Asistente de código en producción: el modelo puede integrarse en pipelines de desarrollo mediante las recetas de vLLM o SGLang y usarse para generación, revisión y refactorización de código en varios lenguajes, aprovechando su orientación a tool calling y la ventana de 1M tokens para incluir el contexto del repositorio.
- Sistemas RAG de documentos extensos: con 1M tokens de contexto puede procesar grandes volúmenes de documentación o informes en una sola pasada, reduciendo la necesidad de troceado agresivo y de pipelines de recuperación complejos.
- Agentes autónomos y multi-paso: su diseño para uso de herramientas y razonamiento multi-paso encaja con flujos que encadenan llamadas a APIs y ejecutan tareas largas.
- Análisis de documentos con imágenes: la combinación de entrada de imagen y texto permite extraer información de capturas, diagramas, formularios o gráficos y producir resúmenes o respuestas textuales.
- Atención al cliente automatizada: modelo conversacional que puede gestionar diálogos multiturno con contexto extenso, lo que permite mantener el historial completo de una conversación y datos de la cuenta.
- Investigación con pesos abiertos: al publicarse bajo Apache 2.0 y en formatos NVFP4/MXFP8, se puede usar para fine-tuning con Tinker o post-entrenamiento con Miles y SkyRL y para integrarlo en productos de terceros.
- Despliegue vía proveedores de inferencia gestionada: el modelo está disponible en NVIDIA, Fireworks, Together, Baseten, Nebius, Modal y Cloudflare, lo que permite probarlo o servirlo sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos en la información disponible. La model card contiene una sección de evaluaciones con una tabla titulada «Open Weights Flash / Open Weights Pro», pero los valores concretos no aparecen en la información proporcionada. El autor indica únicamente que el checkpoint MXFP8 presenta una ganancia marginal de 1 a 2 puntos porcentuales sobre el checkpoint NVFP4 en las evaluaciones, cifra que considera no significativa para casos de uso prácticos.

## Requisitos de hardware

- El checkpoint principal NVFP4 requiere un clúster con al menos 500 GB de VRAM agregada; configuraciones de ejemplo: 2 GPUs NVIDIA B300 o 4 GPUs NVIDIA H200.
- El checkpoint alternativo MXFP8 requiere al menos 800 GB de VRAM agregada; configuraciones de ejemplo: 4 GPUs NVIDIA B300 o 8 GPUs NVIDIA H200.
- El tamaño del repositorio es de 393,5 GB, coherente con un repositorio que distribuye ambos formatos de checkpoint.
- No cabe en GPUs de consumo como RTX 4090: con 594B de parámetros totales, los requisitos mínimos son de escala de centro de datos.
- Framework de despliegue: SGLang, vLLM, TokenSpeed, Unsloth o Hugging Face, con sus dependencias correspondientes.
- Latencia y throughput estimados: no disponibles.
- Recomendación del autor: usar el checkpoint NVFP4 para todos los casos de uso, por ser la precisión nativa con la que se entrenó el modelo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no se puede construir una comparativa cuantitativa fiable con alternativas de la misma categoría (modelos MoE multimodales de escala comparable). La model card solo menciona de forma indirecta los propios checkpoints NVFP4 y MXFP8 de Inkling 2 Small como comparación interna.

## Limitaciones y advertencias

- Precisión de la réplica: el identificador `Armani125/Inkling-2-Small` es un repositorio de terceros con 0 descargas y 0 likes, creado el 29 de diciembre de 2026. Para producción debe verificarse la integridad de los pesos frente a los repositorios oficiales de `thinkingmachines/Inkling-2-Small` (NVFP4 y MXFP8).
- Requisitos de hardware muy elevados: mínimo 500 GB de VRAM agregada en NVFP4 y 800 GB en MXFP8, lo que excluye GPUs de consumo.
- Riesgo de alucinación: la model card no documenta resultados de evaluación de fidelidad ni tasas de alucinación; debe validarse en cada dominio antes de producción.
- Idiomas: el inglés es el idioma principal; el multilingüismo se describe como general pero sin métricas publicadas. No hay evaluaciones de seguimiento para español.
- Sesgos: la model card no detalla análisis de sesgos ni de seguridad, aunque menciona filtrado por objetivos de seguridad durante la curación de datos.
- Licencia: Apache 2.0 permite uso comercial, pero la model card enlaza a una política de uso aceptable adicional de Thinking Machines Lab (`model-acceptable-use-policy`) que debe revisarse si se va a distribuir el modelo en un producto.
- Cifras de parámetros: el recuento de parámetros del repositorio de Hugging Face figura como no verificado; los 594B/17B provienen de la model card del autor.
- Datos de entrenamiento: no se especifican el número de tokens, la composición exacta ni las técnicas de alineación usadas (RLHF, DPO u otras), lo que limita la reproducibilidad y la evaluación de riesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Armani125/Inkling-2-Small
- Checkpoint NVFP4 oficial: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Checkpoint MXFP8 oficial: https://huggingface.co/thinkingmachines/Inkling-2-Small-MXFP8
- Playground de Tinker: https://tinker.thinkingmachines.ai/playground
- Tinker Cookbook (GitHub): https://github.com/thinking-machines-lab/tinker-cookbook
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Small
- Receta de vLLM: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Small
- Receta de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#inkling-2
- Documentación de Unsloth: https://unsloth.ai/docs/models/inkling-2
- Paquete tml-renderers: https://pypi.org/project/tml-renderers/
- Post-entrenamiento con Miles: https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-small
- Post-entrenamiento con SkyRL: https://docs.skyrl.ai/docs/models/inkling2
- Snowflake Cortex Training: https://github.com/snowflakedb/cortex-training
- Together AI: https://www.together.ai/models/inkling-2-small
- Baseten: https://www.baseten.co/library/inkling-2-small
- Nebius: https://tokenfactory.nebius.com/endpoints/public/thinkingmachines%2FInkling-2-Small
- Modal: https://modal.com/library/thinking-machines/inkling-2-small
- Cloudflare Workers AI: https://developers.cloudflare.com/workers-ai/models/inkling-2-small/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
