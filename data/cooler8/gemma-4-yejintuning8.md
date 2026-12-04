# cooler8/Gemma-4-yejintuning8

## Resumen

`cooler8/Gemma-4-yejintuning8` es un modelo multimodal imagen-texto de aproximadamente 29.900 millones de parámetros (29,9014B) publicado por el usuario cooler8 en Hugging Face. Deriva de la familia Gemma 4 de Google (concretamente de `google/gemma-4-31B-it`) y de tres variantes comunitarias de la misma línea: `VIDraft/JGOS-31B-Think`, `VIDraft/JGOS-31B-VID` y `FINAL-Bench/JGOS-31B-Citizen-R`. El autor lo presenta como un modelo especializado en coreano nativo, con un pipeline de entrenamiento y compresión poco convencional que combina fusión selectiva de capas, destilación de vectores de tarea y cuantización FP8 dinámica.

La propuesta técnica del modelo es un ejercicio de "crianza quirúrgica" de capas: las capas 0 a 33 se toman íntegramente del modelo base de razonamiento, las capas 34 a 41 se interpolan con una rampa coseno y las capas 42 a 59 mezclan un 75% del modelo de razonamiento con un 25% del modelo orientado a ciudadanía. Sobre esa mezcla se aplica una compresión Cholesky-Wanda en float64 que ajusta el `intermediate_size` a 20.608 y deja el recuento exacto por debajo de los 30.000 millones de parámetros. El resultado se publica en formato `compressed-tensors` con cuantización FP8 dinámica.

El modelo es relevante para quien necesite un modelo de ~30B con foco en coreano, capacidades de razonamiento y visión, y un peso de 31,4 GB que facilita el despliegue en una sola GPU de 40-80 GB. Su licencia Apache 2.0 y su compatibilidad con vLLM lo hacen directamente utilizable en producción, aunque su naturaleza comunitaria y la ausencia de benchmarks independientes exigen validación propia antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión), 60 capas de transformer de texto, `vision_config.num_hidden_layers = 2`, `lm_head` atado (weight tying) |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso fija `max_model_len=8192`, pero no se especifica el máximo nativo) |
| Tipos de cuantizacion | FP8 dinámica (`FP8_DYNAMIC`) mediante `compressed-tensors`; el repo contiene pesos ya cuantizados |
| Idiomas soportados | Coreano (ko) y inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards), `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 multimodal, con 60 capas de transformer de texto y una torre de visión de 2 capas. La innovación principal está en la construcción por capas: las capas 0 a 33 son copia pura de `VIDraft/JGOS-31B-Think`; las capas 34 a 41 se obtienen por interpolación coseno entre los modelos padre; y las capas 42 a 59 resultan de una mezcla 75/25 entre el modelo de razonamiento y `FINAL-Bench/JGOS-31B-Citizen-R`. Sobre esta geometría se aplica una compresión Cholesky-Wanda en float64 que adapta el ancho de las capas (`intermediate_size` pasa a 20.608) usando 86.302 tokens coreanos con balance de licencias, manteniendo el recuento exacto por debajo de 30B sin eliminar ninguna capa.

El post-entrenamiento incluye una fusión selectiva de vectores de tarea con rampa coseno y un ajuste DPO anclado (`anchored-dpo`) con `beta_ln = 18.0`, aplicado de forma diferenciada por tramos de capas (`v4R2B_dpo_r16` en las capas bajas y `v4R2A_lndpo_r32` en las altas). El autor declara cero contaminación verificada contra un índice de 13-gramas de 1.170.030 entradas que cubre 14 benchmarks de evaluación. La plantilla de chat desactiva el modo de razonamiento por defecto (`enable_thinking=false`), lo que según el autor evita truncamientos en modo nativo.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento multietapa y resolución de problemas STEM, con un modo de razonamiento opcional activable mediante la plantilla de chat.
- Comprensión de imágenes (pipeline `image-text-to-text`), aunque el ejemplo de uso desactiva las entradas multimodales.
- Instrucciones estrictas y formato controlado: el autor reporta resultados en `IFEval-Ko` y en `Multi-Marker-600`.
- Razonamiento matemático de múltiples pasos (`Ko-MuSR`).
- Conocimiento específico de Corea: evaluación en `KMMLU-Pro`, `CLIcK`, `Com2` y `HAE-RAE`.
- Soporte de plantilla de chat con roles y `add_generation_prompt`.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistencia conversacional en coreano: el modelo está entrenado con foco en coreano nativo (el autor declara 0% de "translationese"), por lo que es adecuado para atención al cliente y asistentes virtuales dirigidos a usuarios surcoreanos.
- Razonamiento STEM en producción: sus resultados en `Hard-STEM-500` (0,7920) y `Ko-MuSR` (0,7653) lo hacen útil para tutores automáticos o resolución de problemas técnicos en coreano.
- Cumplimiento estricto de instrucciones: con 0,8392 en `IFEval-Ko` (strict), encaja en pipelines que exigen formato de salida controlado, como generación de informes estructurados o extracción de datos.
- Procesamiento de documentos con imagen: al ser un modelo `image-text-to-text`, puede emplearse en digitalización y comprensión de documentos escaneados, siempre que se activen las entradas multimodales (el ejemplo del autor las desactiva).
- Evaluación de conocimiento normativo y cívico: su linaje incluye un modelo orientado a "ciudadanía" (`Citizen-R`), lo que lo hace candidato para asistentes de información administrativa o legal coreana, con validación humana obligatoria.
- Despliegue en una sola GPU: con 31,4 GB en FP8 cabe en una A100 40GB o H100, lo que permite servir el modelo en infraestructura modesta comparado con alternativas de mayor tamaño.
- Investigación en técnicas de fusión de modelos: la receta de mezcla por capas y Cholesky-Wanda es reproducible y sirve como referencia para experimentos de compresión por debajo de umbrales de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor en su evaluación local (`eval8`, 8.209 ítems). No son benchmarks independientes.

| Benchmark | Items | Score |
|---|---|---|
| KMMLU-Pro | 2.822 | 0,7066 |
| CLIcK | 1.995 | 0,9830 |
| Ko-MuSR | 750 | 0,7653 |
| Com2-main (ko) | 500 | 0,7800 |
| KoBALT-700 (strict / relaxed) | 700 | 0,6571 / 0,6586 |
| IFEval-Ko (prompt_strict / mean4) | 342 | 0,8392 / 0,8657 |
| Hard-STEM-500 | 500 | 0,7920 |
| Multi-Marker-600 | 600 | 0,8200 |
| Common-5 `kai5` / `mean4` | 6.067 | 0,6590 / 0,8087 |
| Composite 7-Subject `kai7_strict` / `kai7_mean4` | 8.209 | 0,6844 / 0,6882 |

El autor afirma mejoras de +0,84 puntos porcentuales en `kai7` frente a su versión anterior (`v2`), +3,42 pp en `KoBALT-700`, +2,63 pp en `IFEval-Ko` y +1,33 pp en `Ko-MuSR`. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 31,4 GB en FP8, por lo que la inferencia requiere al menos ~32 GB de VRAM más margen para el contexto y el tokenizador.
- GPU recomendadas: A100 40GB, A100 80GB, H100 80GB; en consumer, RTX 4090 (24 GB) no es suficiente para FP8 completo sin offloading.
- Despliegue: el autor proporciona ejemplo con vLLM (`max_model_len=8192`, `gpu_memory_utilization=0.90`, `limit_mm_per_prompt` a cero para desactivar modalidades). No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning8 | 29,9B | No disponible | Apache 2.0 | FP8, foco coreano, multimodal |
| google/gemma-4-31B-it | ~31B (no confirmado) | No disponible | Términos de Gemma (no Apache) | Modelo base oficial de Google |
| VIDraft/JGOS-31B-Think | ~31B (no confirmado) | No disponible | No disponible | Padre de razonamiento del modelo |
| FINAL-Bench/JGOS-31B-Citizen-R | ~31B (no confirmado) | No disponible | No disponible | Padre orientado a ciudadanía |

La comparación cuantitativa con alternativas de la misma categoría (modelos ~30B para coreano) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son evaluaciones locales del propio autor ("official-proxy"), no resultados de terceros; deben tratarse con cautela.
- El modelo solo declara soporte de coreano e inglés; el rendimiento en otros idiomas no está documentado.
- Aunque es multimodal, el ejemplo de uso desactiva imagen, vídeo y audio; las capacidades de visión no están validadas en la model card.
- La longitud máxima de contexto no se especifica; el ejemplo fija 8.192 tokens, lo que puede limitar casos de contexto largo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines de automatización complejos.
- Riesgo de alucinación inherente a los modelos de ~30B, especialmente en conocimiento factual específico y en dominios legales o administrativos.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Gemma 4 conviene verificar la compatibilidad de las obligaciones de la licencia original de Google.
- El pipeline de entrenamiento (mezcla por capas, Cholesky-Wanda, DPO anclado) es poco convencional y no ha sido replicado de forma independiente; la reproducibilidad no está garantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning8
- Modelo base oficial: https://huggingface.co/google/gemma-4-31B-it
- Padre de razonamiento: https://huggingface.co/VIDraft/JGOS-31B-Think
- Padre multimodal: https://huggingface.co/VIDraft/JGOS-31B-VID
- Padre de ciudadanía: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
