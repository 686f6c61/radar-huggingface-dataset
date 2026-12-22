# nativ-community/NemoChonk-Flash-422B-A24B-Preview-5bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-5bit es una conversión cuantizada a 5 bits en formato MLX del modelo multimodal NemoChonk-Flash-422B-A24B-Preview de Mistral, publicada por la comunidad nativ-community para su ejecución en Apple silicon. El modelo original es un transformer de tipo Mixture-of-Experts (MoE) con 422.000 millones de parámetros totales y 24.000 millones activos por token, diseñado para entrada de texto e imagen (pipeline image-text-to-text) y etiquetado dentro de la familia Mistral 5.

La relevancia de esta versión reside en hacer viable la inferencia local de un modelo de 422B en hardware de Apple mediante una cuantización mixta: las 320 proyecciones del modelo de lenguaje (atención y feed-forward) se almacenan en 5 bits afines con grupos de 64, mientras que los expertos enrutados conservan su formato MXFP4 original con grupos de 32. El codificador de visión, los embeddings, la cabeza de salida, los routers y las normalizaciones se mantienen en precisión nativa. El repositorio incluye además un borrador MTP (multi-token prediction) de Mistral que habilita decodificación especulativa automática en MLX-VLM.

El checkpoint ocupa 241,0 GB en total: 234,43 GB corresponden a los tensores objetivo y 6,52 GB al archivo MTP empaquetado. Se distribuye bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Mistral 5), multimodal texto-imagen |
| Parametros totales | 422B (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | 24B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine (grupos de 64) en proyecciones del modelo de lenguaje; MXFP4 (grupos de 32) en expertos enrutados; precisión nativa en visión, embeddings, cabeza de salida, routers y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | MLX safetensors (mtp-native.safetensors incluido para el borrador MTP) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de la familia Mistral 5, con 422B parámetros totales y 24B activos, capacitado para entrada multimodal de texto e imagen. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; remite a la model card del checkpoint original de Mistral para esos detalles.

La innovación técnica destacable de esta versión es la cuantización mixta: se aplica 5-bit affine con grupos de 64 únicamente a las 320 proyecciones del modelo de lenguaje (atención y capas feed-forward), mientras que los expertos enrutados —que constituyen la mayor parte del peso— permanecen en su MXFP4 nativo con grupos de 32. El codificador de visión, los embeddings, la cabeza de salida, los routers y las normalizaciones se conservan en precisión original. Adicionalmente, el repositorio empaqueta el borrador MTP (multi-token prediction) original de Mistral en `mtp-native.safetensors`, lo que permite decodificación especulativa automática mediante MLX-VLM sin código adicional.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo de razonamiento configurable (`--reasoning-effort`, con valor `low` en el ejemplo de la model card).
- Comprensión de imágenes y respuesta a preguntas visuales (pipeline image-text-to-text, con `--image` en MLX-VLM).
- Decodificación especulativa mediante el borrador MTP incluido, activable o desactivable (`--no-mtp`).
- Generación de código y matemáticas: no confirmado explícitamente en la model card, pero coherente con la familia Mistral 5; no disponible como afirmación verificada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Ejecución en Apple silicon mediante MLX-VLM.

## Casos de uso

- Inferencia local multimodal en Mac de gama alta: ejecutar un modelo de 422B (24B activos) con entrada de imagen y texto directamente en Apple silicon usando MLX-VLM, aprovechando la cuantización mixta para reducir el peso a 234,43 GB más 6,52 GB de MTP.
- Preguntas y respuestas sobre imágenes en estación de trabajo: usar `--image` con MLX-VLM para tareas de descripción, extracción de información o VQA en un entorno local sin depender de la nube.
- Prototipado de razonamiento con presupuesto controlado: ajustar `--reasoning-effort` (por ejemplo, `low`) y `--max-tokens` para equilibrar calidad y latencia en tareas de razonamiento acotado.
- Evaluación comparativa de formatos de cuantización: el repositorio forma parte de una colección de formatos de cuantización de Mistral 5 de nativ-community, útil para medir el impacto de 5-bit affine frente a otras variantes en la misma máquina.
- Decodificación especulativa con MTP: activar el borrador incluido para acelerar la generación autoregresiva en Apple silicon, o desactivarlo con `--no-mtp` para comparar rendimiento.
- Investigación en modelos MoE de gran escala: estudiar el comportamiento de un MoE de 422B/24B activos en un entorno local, con expertos enrutados en MXFP4 y proyecciones en 5 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los tensores objetivo ocupan 234,43 GB y el archivo MTP añade 6,52 GB; la memoria en tiempo de ejecución depende además de la longitud de contexto y de la configuración de caché. No se dispone de cifras de pico de memoria publicadas.
- GPU recomendadas: no disponible. El formato es MLX, orientado a Apple silicon; no hay indicaciones sobre GPU NVIDIA u otras.
- Cabe en consumer GPU: no disponible para GPU de consumo convencionales; el tamaño de pesos (más de 240 GB) excede la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: MLX-VLM (revisión ff87dd13 de Neywa-Labs/mlx-vlm, con MTP automático). En versiones más antiguas de MLX-VLM con soporte de Mistral 5, usar `--draft-model nativ-community/NemoChonk-Flash-422B-A24B-Preview-5bit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-5bit (esta ficha) | 422B / 24B (sin verificar) | no disponible | MLX safetensors, 5-bit affine + MXFP4 | Mistral 5 Ecosystem Open-Weight License | Hugging Face (nativ-community) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (original) | 422B / 24B (sin verificar) | no disponible | Pesos originales de Mistral | Mistral 5 Ecosystem Open-Weight License | Hugging Face (mistralai) |
| Otras variantes de cuantización de Mistral 5 de nativ-community | no disponible | no disponible | MLX, distintos formatos de cuantización | Mistral 5 Ecosystem Open-Weight License | Colección en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las otras variantes para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- Los recuentos de parámetros (422B totales, 24B activos) provienen del nombre del modelo y están marcados como no verificados en la información de Hugging Face; no deben inferirse tamaños de pesos o VRAM a partir de ellos.
- El formato está orientado a Apple silicon mediante MLX; no hay soporte documentado para otras plataformas o runtimes en la información disponible.
- La cuantización a 5 bits en las proyecciones del modelo de lenguaje puede degradar la calidad frente al checkpoint original; no se han publicado evaluaciones comparativas.
- El tamaño del repositorio (241,0 GB) y los tensores (234,43 GB + 6,52 GB MTP) implican requisitos de memoria muy elevados; la memoria real depende de la longitud de contexto y de la configuración de caché.
- La licencia es la Mistral 5 Ecosystem Open-Weight License, con restricciones específicas de uso comercial que deben revisarse en `LICENSE.md`; no es una licencia permisiva estándar.
- Riesgo de alucinación y sesgos: no se documentan en la model card de esta conversión; se remite a la model card del modelo original de Mistral.
- Idiomas soportados y longitud de contexto: no disponibles en la información proporcionada.
- Se requiere una revisión concreta de MLX-VLM (ff87dd13) para el funcionamiento automático del MTP; en versiones anteriores hay que pasar `--draft-model` explícitamente.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/nativ-community/NemoChonk-Flash-422B-A24B-Preview-5bit
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Revisión del checkpoint original citada: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/tree/9f04c09b0444936bcae65aff4709310582a5650a
- Colección de formatos de cuantización de Mistral 5: https://huggingface.co/collections/nativ-community/mistral-5-6b299961ca8bd1ae2182cdea
- MLX-VLM (revisión ff87dd13): https://github.com/Neywa-Labs/mlx-vlm/tree/ff87dd133c86ba61475517a3ef0fd2fa4a0efe54
- Sitio de Nativ: https://runnativ.ai/
- Licencia: LICENSE.md en el repositorio del checkpoint
