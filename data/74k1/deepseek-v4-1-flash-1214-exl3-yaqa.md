# 74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-YAQA es una cuantización comunitaria del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario 74k1. Se trata de un modelo de mezcla de expertos (MoE) multimodal de tipo image-text-to-text, con 104.090.635.986 parámetros totales según los metadatos del Hub, empaquetado en formato EXL3 (exllamav3) a una tasa efectiva de 2,86 bits por peso (bpw) mediante la receta Smart-YAQA con EAQ y cuantización selectiva de `H_out` en `w2`.

El objetivo de esta publicación no es ofrecer un modelo nuevo, sino un artefacto de despliegue reproducible para dos nodos NVIDIA DGX Spark (GB10, sm_121) en paralelo de tensores (TP=2), con un peso de 193,98 GiB en disco que se reparte en 96,99 GiB por nodo. La cuantización preserva íntegramente la torre de visión en BF16 (0,97 GB), el alineador 3x3 y los 43 vectores de sesgo de enrutamiento de imagen `gate.bias_vl` en F32, de modo que el modelo mantiene capacidad multimodal real pese a la compresión agresiva del cuerpo.

Su relevancia radica en que demuestra que un MoE de más de 100.000 millones de parámetros con visión puede servirse en hardware de consumo profesional (dos DGX Spark con 128 GiB de RAM unificada cada uno) a velocidades verificadas de 107,5 tok/s con concurrencia C=4, algo que en BF16 o FP8 requeriría infraestructura de centro de datos considerablemente mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con torre de visión BF16 y alineador 3x3; arquitectura base `deepseek_v41` |
| Parametros totales | 104.090.635.986 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 2M tokens (piscina KV compartida de 2M tokens mencionada en la model card) |
| Tipos de cuantizacion | EXL3 híbrido a 2,86 bpw efectivos (Smart-YAQA + EAQ + `w2` `H_out` selectivo), sin capas de 2,0 bits; torre de visión en BF16 y sesgos `gate.bias_vl` en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia DeepSeek V4.1, con capacidad de entrada de texto e imagen (`image-text-to-text`). La model card de esta cuantización no documenta la arquitectura interna del modelo original ni sus datos de entrenamiento: no se indica el número de tokens de preentrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. Tampoco se detalla el número de expertos ni cuántos se activan por token.

La innovación técnica de esta publicación es exclusivamente de cuantización y despliegue. Se aplica EXL3 1.7.4 con la receta Smart-YAQA y EAQ, más una cuantización selectiva de `H_out` en la matriz `w2`, alcanzando 2,86 bpw de media sin ninguna capa a 2,0 bits. La torre de visión y el alineador se mantienen en BF16 para no degradar la modalidad visual. El runtime objetivo es TensorFold en su revisión `0d6f7697` con 11 parches propios que añaden visión CUDA nativa (parche 09, portado de Jay Leaton), chunking adaptativo de prefill, equidad de admisión en decodificación, `TCP_NODELAY`, ritmo SSE acotado, cachés de programas acotadas y correcciones de la API de Anthropic y tool calling (parches 10 y 11, portados de MiaAI-Lab y contribuidores de TensorFold). Se reporta además una superposición opcional de abliteración de 104 tensores en un repositorio separado con control de acceso, que permite servir simultáneamente el modelo original y la variante abliterada en el mismo puerto con una piscina KV compartida.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 2M tokens.
- Comprensión de imágenes en formato PNG, JPEG y WebP, con tipos de entrada `["text", "image"]` expuestos sobre las API de OpenAI y Anthropic.
- Razonamiento y generación de código (capacidades heredadas del modelo base; no se detallan métricas específicas).
- Soporte de tool calling y function calling, con correcciones específicas para la API de Anthropic incluidas en los parches de esta publicación.
- Capacidad de agente y razonamiento multi-paso (heredada del modelo base; no cuantificada en la model card).
- Capacidades multilingües: no disponible en la información proporcionada.
- Servicio concurrente con streaming SSE acotado y estabilidad verificada a C=4.
- Despliegue dual opcional: modelo original y variante abliterada sirviéndose a la vez desde el mismo par de ranks.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo puede gestionar conversaciones multi-turno con capturas de pantalla o fotografías de producto gracias a sus 2M tokens de contexto y a la torre de visión en BF16, manteniendo calidad visual sin degradación por cuantización.
- Análisis de documentos con imágenes: extracción de información de facturas, tickets o formularios escaneados combinando OCR visual y razonamiento textual en una sola pasada, aprovechando el contexto largo para procesar lotes de páginas.
- Asistente de código con contexto de repositorio completo: los 2M tokens de contexto permiten cargar múltiples ficheros y el soporte de tool calling facilita integrarlo en pipelines de CI/CD para revisión de cambios o generación de parches.
- Despliegue on-premise en hardware de consumo profesional: dos DGX Spark con 128 GiB de RAM unificada cada uno permiten servir el modelo a 107,5 tok/s con concurrencia C=4, adecuado para equipos que no tienen acceso a clústeres de B200 o H100.
- Servicio dual con y sin abliteración: el parche `02-concurrent-variants.patch` permite ofrecer simultáneamente el modelo original y la variante abliterada en el mismo puerto con piscina KV compartida, útil para comparar comportamientos o para entornos con requisitos de moderación distintos.
- Investigación sobre cuantización extrema de MoE: el repositorio incluye la receta completa de cuantización (DSQ Docker Kit) y los parches de TensorFold, lo que lo convierte en una referencia reproducible para estudiar el impacto de 2,86 bpw en modelos de más de 100.000 millones de parámetros.
- Evaluación multimodal en entornos aislados: la exposición de `input_types: ["text", "image"]` sobre las API de OpenAI y Anthropic facilita integrar el modelo en herramientas existentes sin adaptadores propios, con 10/10 sondas visuales verificadas en vivo según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de despliegue: 107,5 tok/s con concurrencia C=4, 336 ms de peor intervalo entre chunks y 0 huecos superiores a 500 ms en el par de DGX Spark con TP=2. También se indica que las 10 sondas visuales (10/10) se verificaron en vivo tanto en el modelo original como en la variante abliterada, sin detallar el conjunto de pruebas ni los resultados cualitativos.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 193,98 GiB en disco, repartidos en 96,99 GiB de pesos por nodo en configuración TP=2. Con la superposición abliterada concurrente se añaden aproximadamente 650 MiB por rank.
- GPU recomendadas: 2x NVIDIA DGX Spark (GB10, sm_121, 128 GiB de RAM unificada cada uno) en TP=2, que es el objetivo declarado y verificado de esta publicación.
- ¿Cabe en GPU de consumo?: no en una sola GPU de consumo; el modelo está diseñado para el par de DGX Spark. No se documenta soporte para RTX 4090 ni tarjetas similares.
- Opciones de despliegue: TensorFold en la revisión `0d6f7697` con los 11 parches del repositorio de GitHub del autor, sobre la librería `exllamav3` 1.7.4. Se menciona un carveout opcional de DRM de GB10 (`TF_CUDA_CARVEOUT=1`, `/dev/dri/card0`) que recupera 1.792 MiB por Spark en nodos sin pantalla, de los cuales 1.564 MiB corresponden a la piscina KV en memoria de display.
- Latencia y throughput: 107,5 tok/s a C=4 con 336 ms de peor intervalo entre chunks y 0 huecos superiores a 500 ms, según la verificación reportada en la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de esta cuantización, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-YAQA (este) | 104.090.635.986 | 2M tokens | MIT | EXL3 safetensors, 2,86 bpw | Hugging Face, 488 descargas, 1 like |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible en la información | no disponible | MIT | FP8/MXFP4, ~510 GB | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-YAQA-ablit | no disponible | 2M tokens (piscina compartida) | MIT | EXL3 safetensors | Hugging Face, con control de acceso |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría (MoE multimodal de más de 100.000 millones de parámetros en cuantización EXL3 para DGX Spark).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser una cuantización del modelo base, hereda los sesgos del original, que no se detallan.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización a 2,86 bpw puede degradar la fidelidad en tareas de razonamiento largo respecto al modelo en BF16, aunque la model card no reporta evaluaciones comparativas.
- Limitaciones de contexto o idioma: la lista de idiomas soportados no está disponible. El contexto de 2M tokens se menciona como piscina KV compartida, pero no se detalla el comportamiento en el límite.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución. No obstante, el modelo base es de DeepSeek y la model card no reproduce los términos completos del modelo original; conviene verificar la licencia del base antes de producción.
- Caveats de producción: el despliegue requiere TensorFold con 11 parches propios y `exllamav3` 1.7.4, lo que implica una pila de software no estándar y mantenida por la comunidad. La cuantización es la primera publicación del autor, según su propia declaración. La superposición abliterada está en un repositorio separado con control de acceso y modifica el comportamiento del modelo, por lo que no debe usarse sin evaluar su impacto.
- La torre de visión en BF16 añade 0,97 GB y requiere el parche 09 de visión CUDA nativa para funcionar en rank 0; sin él, las capacidades visuales no están disponibles.
- No se proporcionan datos de entrenamiento ni de evaluación del modelo base, lo que dificulta auditar su comportamiento en dominios sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante abliterada (acceso controlado): https://huggingface.co/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA-ablit
- Repositorio de receta y parches (DSQ Docker Kit): https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA
- Parches de TensorFold: https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA/tree/master/patches/tensorfold
- README de los parches de TensorFold: https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA/blob/master/patches/tensorfold/README.md
- Parche de visión CUDA: https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA/blob/master/patches/tensorfold/09-cuda-vision-tower.patch
- Parche de variantes concurrentes: https://github.com/74k1/DeepSeek-V4.1-Flash-1214-EXL3-YAQA/blob/master/patches/tensorfold/02-concurrent-variants.patch
- Repositorio de Jay Leaton (origen del parche de visión): https://github.com/jayleaton/deepseek-v41-tensorfold-spark
- Repositorio de MiaAI-Lab (origen de los parches 10-11): https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- TensorFold (runtime base): https://github.com/ashhart/TensorFold
- Patrocinio del autor: https://github.com/sponsors/74k1
- Donaciones Liberapay: https://liberapay.com/74k1/
- Artículos referenciados en los tags: arxiv:2505.22988, arxiv:2406.11235, arxiv:2402.04396, arxiv:2210.17323
