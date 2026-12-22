# nativ-community/NemoChonk-Flash-422B-A24B-Preview-mxfp8

## Resumen

NemoChonk Flash 422B A24B Preview (MXFP8) es una conversión cuantizada en formato mixto del modelo multimodal de Mistral AI NemoChonk Flash 422B A24B Preview, publicada por la comunidad nativ-community para su ejecución en Apple silicon mediante MLX. El modelo base es un transformer multimodal de tipo mixture-of-experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, capaz de procesar entradas de texto e imagen (pipeline `image-text-to-text`).

La conversión aplica cuantización MXFP8 (grupos de 32) a 320 proyecciones del modelo de lenguaje, incluidas atención y capas feed-forward, mientras conserva los expertos enrutados en su formato original MXFP4 (grupos de 32). El codificador visual, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen en precisión nativa. Los tensores objetivo ocupan 238,96 GB y el archivo MTP incluido añade 6,52 GB, lo que da un tamaño de repositorio de 245,5 GB.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo MoE multimodal de 422B con decodificación especulativa integrada (multi-token prediction) sin infraestructura de servidor, algo inédito para esta escala de pesos. No obstante, su tamaño hace que solo sea viable en configuraciones de memoria unificada muy alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (base Mistral 5), con codificador visual y cabeza MTP |
| Parametros totales | 422B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 24B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (grupos de 32) en 320 proyecciones del LM; MXFP4 (grupos de 32) en expertos enrutados; precisión nativa en visión, embeddings, cabeza, routers y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (MLX), con archivo adicional `mtp-native.safetensors` para el drafter MTP |
| Tamano del repo | 245,5 GB (238,96 GB tensores objetivo + 6,52 GB MTP) |
| Libreria / runtime | mlx, mlx-vlm (revisión ff87dd13 o superior para MTP automático) |
| Modalidades | texto e imagen (image-text-to-text) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Mistral AI (familia Mistral 5), con 422B parámetros totales y 24B activos por token, lo que implica enrutamiento disperso sobre un gran número de expertos. La conversión de nativ-community mantiene la arquitectura intacta y solo modifica la precisión numérica de determinados tensores: las 320 proyecciones de atención y feed-forward del modelo de lenguaje pasan a MXFP8 con grupos de 32, mientras que los expertos enrutados —que concentran la mayor parte de los pesos— permanecen en su MXFP4 original. Los componentes sensibles a precisión (codificador visual, embeddings, cabeza de salida, routers y normalizaciones) se preservan en precisión nativa para evitar degradación.

El checkpoint incluye además un drafter de multi-token prediction (MTP) en `mtp-native.safetensors`, con los tensores originales de Mistral, incluidos los expertos en MXFP4. Este drafter habilita decodificación especulativa automática en MLX-VLM (revisión ff87dd13 o posterior), acelerando la generación sin código adicional; puede desactivarse con `--no-mtp`. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO, ya que la model card remite a la ficha del modelo original de Mistral.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta prompts de texto e imagen (`image-text-to-text`), con modo de razonamiento configurable mediante `--reasoning-effort` (valores como `low`).
- Comprensión visual: preguntas y respuestas sobre imágenes mediante el parámetro `--image`.
- Decodificación especulativa integrada: drafter MTP incluido en el repositorio para acelerar la inferencia en Apple silicon.
- Generación de código y matemáticas: capacidades esperables del modelo base Mistral 5, aunque no se documentan benchmarks específicos en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de alta gama: ejecutar un modelo MoE multimodal de 422B en Apple silicon con memoria unificada muy alta (por encima de 256 GB) usando MLX-VLM, evitando costes de GPU en la nube para prototipado y evaluación.
- Análisis de documentos con imágenes: el pipeline `image-text-to-text` permite extraer información de capturas, diagramas o páginas escaneadas combinando texto e imagen en una sola pasada.
- Asistente de razonamiento con modo de esfuerzo configurable: usar `--reasoning-effort low` para respuestas rápidas o niveles superiores para tareas complejas, ajustando latencia y calidad según el caso.
- Evaluación comparativa de cuantizaciones: la colección de nativ-community permite comparar MXFP8 frente a otros formatos de cuantización del mismo modelo base para medir impacto en calidad y memoria.
- Desarrollo de aplicaciones de visión por computador asistida por LLM: preguntas abiertas sobre imágenes (descripción, detección de elementos, lectura de texto en imagen) integradas en scripts Python con MLX-VLM.
- Investigación sobre decodificación especulativa: el drafter MTP incluido permite estudiar el rendimiento de multi-token prediction en modelos MoE de gran escala sobre hardware Apple.
- Fine-tuning o destilación experimental: servir como punto de partida cuantizado para experimentos que requieran un modelo multimodal de gran capacidad en entornos con memoria unificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores del checkpoint ocupan 238,96 GB más 6,52 GB del drafter MTP (245,5 GB en disco). La memoria en tiempo de ejecución depende además de la longitud de contexto y de la configuración de caché, por lo que se necesita un equipo con memoria unificada sustancialmente superior a 245 GB.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está convertido para MLX y Apple silicon. No hay información sobre ejecución en GPU NVIDIA.
- Cabe en GPU de consumo: no. Ni siquiera en configuraciones multi-GPU de consumo convencionales; requiere Apple silicon con memoria unificada de gama muy alta (Mac Studio / Mac Pro con 256 GB o más, según la información disponible).
- Opciones de despliegue: MLX-VLM (revisión ff87dd13 o posterior para MTP automático; revisiones anteriores con `--draft-model`). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El drafter MTP integrado está diseñado para reducir la latencia mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Flash 422B A24B Preview (MXFP8, este) | 422B totales / 24B activos (no verificado) | no disponible | Texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face, formato MLX |
| NemoChonk Flash 422B A24B Preview (original Mistral) | 422B totales / 24B activos | no disponible | Texto + imagen | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otras cuantizaciones de nativ-community | 422B totales / 24B activos | no disponible | Texto + imagen | mistral-5-ecosystem-open-weight-license | Colección en Hugging Face |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; se remite a la model card del modelo original de Mistral.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales de modelos generativos de gran escala.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que puede imponer condiciones específicas de atribución o uso.
- Cuantización mixta: la conversión a MXFP8/MXFP4 puede degradar la calidad respecto al modelo original en precisión completa; no se han publicado evaluaciones comparativas.
- Requisitos de memoria extremos: 245,5 GB de pesos hacen inviable su ejecución en la mayoría de equipos; solo es práctico en Apple silicon con memoria unificada muy alta.
- Dependencia de runtime: requiere una revisión concreta de MLX-VLM (ff87dd13 o posterior) para el MTP automático; versiones anteriores necesitan `--draft-model`.
- Recuento de parámetros no verificado: el tamaño 422B/24B proviene del nombre del modelo y no ha sido validado en la información disponible.
- Modelo en estado "Preview": puede no ser apto para producción sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-mxfp8
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión concreta del modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Colección de cuantizaciones de nativ-community: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revisión ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Plataforma Nativ: https://runnativ.ai/
