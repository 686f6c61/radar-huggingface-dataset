# bassatbassat/pe-core-b16-person-text-retrieval

## Resumen

PE-Core-B-16 fine-tuned for text-to-person retrieval es un ajuste fino mediante LoRA del modelo base `timm/PE-Core-B-16`, orientado a la tarea de recuperación texto-persona (text-to-person retrieval) en vídeo. Lo publica el usuario `bassatbassat` en Hugging Face y su propósito es alinear representaciones visuales de personas con descripciones textuales, de modo que se pueda localizar a una persona concreta en un vídeo a partir de una consulta en lenguaje natural. El repositorio ocupa 1,8 GB y contiene los pesos resultantes del entrenamiento, con el LoRA de rango 16 ya fusionado en el modelo.

El modelo se construye sobre la arquitectura PE-Core (Perception Encoder), un encoder visual de tipo transformer con alineación visión-lenguaje, del que se hereda la torre de visión y el espacio de embeddings compartido. El ajuste se realiza con una pérdida InfoNCE de identidad combinada con SDM (similarity distribution matching), bajo un protocolo interno denominado `shawaf-protocol-1.0` y con la ejecución identificada como `pe_core_b16_20261213`. El mejor checkpoint se alcanzó en la época 14, con un Rank-1 de 55,16 en validación.

La relevancia del modelo es acotada: se trata de un artefacto de investigación con licencia research-only, sin descargas ni interacciones en el momento de la consulta y con documentación mínima. Resulta útil como referencia para quien trabaje en recuperación de personas en vídeo o en ajuste fino de encoders visión-lenguaje con LoRA, pero no está pensado para despliegue comercial ni para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PE-Core-B-16 (Perception Encoder, base, patch 16) con ajuste LoRA fusionado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-only (license: other, license_name: research-only) |
| Formato de pesos | `best.pt` (checkpoint PyTorch); safetensors no confirmado |
| Tamano del repositorio | 1,8 GB |
| Rango LoRA | 16 (fusionado en el modelo) |
| Funcion de perdida | InfoNCE de identidad + SDM |
| Protocolo de evaluacion | shawaf-protocol-1.0 |
| Ejecucion | pe_core_b16_20261213 |

## Arquitectura y entrenamiento

El modelo parte de PE-Core-B-16, un encoder visual transformer con parche de 16 píxeles y alineación con texto, y aplica sobre él un ajuste fino con LoRA de rango 16 que posteriormente se fusiona en los pesos, de modo que la inferencia no requiere cargar adaptadores separados. La pérdida combina InfoNCE de identidad, que empuja las representaciones de la misma persona hacia la consulta textual correspondiente y aleja las de identidades distintas, con SDM, una técnica de coincidencia de distribuciones de similitud que suaviza la alineación entre modalidades.

El entrenamiento emplea únicamente las particiones de train de siete conjuntos de datos alojados en Hugging Face Hub: `ava_actions`, `cuhk_pedes`, `hico_det`, `icfg_pedes`, `rstpreid`, `synth_pedes` y `tvpreid`. No se documentan el número total de tokens, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO. La evaluación sigue el protocolo `shawaf-protocol-1.0` y el mejor resultado se obtuvo en la época 14. La carga del checkpoint se realiza con la variable de entorno `SHAWAF_PE_B16_FT=best.pt` y la clave de registro `pe_core_b16_ft`, con el parámetro alpha de WiSE controlado mediante `SHAWAF_FT_ALPHA`.

## Capacidades

- Recuperación texto-persona: dada una descripción textual, devuelve o clasifica personas candidatas en un vídeo o conjunto de frames.
- Recuperación texto-vídeo a nivel de identidad: etiquetada como text-to-video-retrieval, orientada a localizar a un individuo concreto.
- Representaciones multimodales alineadas visión-lenguaje heredadas del encoder PE-Core.
- Ajuste específico de identidad mediante LoRA fusionado, sin necesidad de adaptadores externos en inferencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; la model card no especifica idiomas.
- No se documentan modos especiales como thinking, visión general, audio u otros.

## Casos de uso

- Búsqueda de personas en archivos audiovisuales: indexar los embeddings de personas detectadas en un vídeo y consultar con descripciones textuales para localizar a un individuo en grandes volúmenes de metraje, aprovechando el ajuste específico de identidad.
- Revisión de material de vigilancia: filtrar grabaciones por descripción de una persona de interés, siempre dentro de un marco legal y ético y con la limitación de licencia research-only.
- Anotación asistida de datasets de reidentificación: usar el modelo para proponer candidatos texto-persona que un anotador humano valide, reduciendo el coste de etiquetado en `rstpreid`, `tvpreid` o similares.
- Evaluación de sistemas de reidentificación: emplear el checkpoint como referencia en experimentos que comparen estrategias de alineación texto-identidad bajo el protocolo `shawaf-protocol-1.0`.
- Investigación en ajuste fino con LoRA: servir de ejemplo reproducible de fusión de adaptadores r16 sobre un encoder PE-Core con pérdida InfoNCE más SDM.
- Prototipado de asistentes de búsqueda en vídeo: integrar el modelo en un pipeline de recuperación de dos etapas (detección de personas y ranking por similitud texto-embedding) para demos de investigación.
- Estudio de sesgos en recuperación de identidad: analizar cómo el modelo responde a descripciones textuales y si reproduce sesgos de apariencia o género en los rankings.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Rank-1 en validacion | 55,16 | Mejor época (14) según la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio pesa 1,8 GB, por lo que en FP32 el modelo cabe holgadamente en GPUs de consumo con 8 GB o más, y en FP16 en torno a 4 GB o menos.
- GPU recomendadas: no documentadas por el autor; por tamaño, una RTX 3090, RTX 4090, A100 o H100 son suficientes y permiten lotes mayores.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint, aunque no se confirma en la model card.
- Opciones de despliegue: no documentadas; al ser un checkpoint PyTorch (`best.pt`) con un registro propio (`pe_core_b16_ft`), requiere el código y las variables de entorno del autor (`SHAWAF_PE_B16_FT`, `SHAWAF_FT_ALPHA`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PE-Core-B-16 fine-tuned (este modelo) | no disponible | no disponible | Recuperación texto-persona en vídeo | research-only | Hugging Face, 0 descargas |
| timm/PE-Core-B-16 (base) | no disponible | no disponible | Encoder visión-lenguaje general | según modelo base | Hugging Face |
| CLIP ViT-B/16 | ~150 M | 77 tokens de texto | Alineación imagen-texto general | MIT (variantes) | Amplia |

La comparación con alternativas específicas de recuperación texto-persona no está disponible en la información proporcionada. El modelo base PE-Core-B-16 y CLIP ViT-B/16 se incluyen como referencias de arquitectura y tarea, no como equivalentes funcionales.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial; cualquier despliegue en producción requiere autorización expresa del autor.
- Documentación mínima: faltan datos de parámetros, contexto, idiomas, cuantizaciones y formatos alternativos de pesos.
- Riesgo de alucinación y falsos positivos en la recuperación de identidad, especialmente con descripciones ambiguas o personas poco representadas en los datos de entrenamiento.
- Sesgos potenciales derivados de los datasets de entrenamiento (`ava_actions`, `cuhk_pedes`, `hico_det`, `icfg_pedes`, `rstpreid`, `synth_pedes`, `tvpreid`), no analizados por el autor.
- Uso sensible: la reidentificación de personas plantea implicaciones de privacidad y protección de datos; su uso debe limitarse a investigación con las garantías legales correspondientes.
- Sin métricas publicadas más allá del Rank-1 de validación (55,16), lo que dificulta evaluar su robustez en dominios distintos.
- Dependencia de un protocolo y un registro propios (`shawaf-protocol-1.0`, `pe_core_b16_ft`) que pueden no estar documentados fuera de la model card.
- Repositorio sin descargas ni interacciones: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bassatbassat/pe-core-b16-person-text-retrieval
- Modelo base: https://huggingface.co/timm/PE-Core-B-16
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
