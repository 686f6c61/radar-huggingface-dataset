# local-inference-lab/GLM-5.3-Flash-NVFP4-CSF-QAD

## Resumen

GLM-5.3-Flash-NVFP4-CSF-QAD es un checkpoint cuantizado del modelo GLM-5.3-Flash, publicado por el usuario local-inference-lab en Hugging Face. Se trata de una variante de precisión reducida (NVFP4 con escalas CSF, atención en MXFP8 y MTP en NVFP4) pensada para inferencia local en hardware con soporte de tipos de 4 bits. El repositorio ocupa 188,9 GB y declara los idiomas inglés y chino.

El repositorio está marcado como **deprecated** y **moved**: sus pesos han sido eliminados y el autor redirige al checkpoint mantenido `local-inference-lab/GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD`, que incluye dos ramas (`main` y `qad2-kda-w8a16-csf`). Por tanto, esta ficha describe un artefacto histórico sin pesos descargables; cualquier evaluación práctica debe hacerse sobre el checkpoint sucesor.

La relevancia de esta ficha es documental: permite entender la nomenclatura de cuantización empleada por la familia (NVFP4, CSF, MXFP8, MTP, KDA) y advertir de que el repositorio no es apto para producción ni para descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la información proporcionada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 con escalas CSF; atención en MXFP8; MTP en NVFP4 (según la model card) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | lil-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | No disponible (pesos eliminados del repositorio) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura base del modelo (número de capas, tipo de atención, si es denso o MoE, ni datos de entrenamiento). La model card únicamente indica que el checkpoint sucesor en la rama `main` combina "QAD NVFP4-CSF + MXFP8 attention + NVFP4 MTP + mixed-precision vision", lo que sugiere: cuantización post-entrenamiento con QAD (quantization-aware distillation), escalas CSF para los pesos en NVFP4, atención en MXFP8, una cabeza o módulo MTP (multi-token prediction) en NVFP4 y una torre de visión en precisión mixta.

La rama `qad2-kda-w8a16-csf` del checkpoint sucesor menciona "QAD v2 con W8A16 KDA y escalas `csf_32x2_v1` lossless para expertos enrutados", lo que apunta a una arquitectura con expertos enrutados (MoE) y a un módulo KDA (kernelized/linear attention o similar) en W8A16. No hay datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés y chino (idiomas declarados en los metadatos).
- Capacidades de visión inferidas de la mención a "mixed-precision vision" en el checkpoint sucesor, no confirmadas para este repositorio.
- Predicción multi-token (MTP) en el checkpoint sucesor, según la model card.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de cuantización: el checkpoint sirve como referencia histórica para comparar NVFP4-CSF frente a MXFP8 en atención y frente a W8A16 en módulos KDA, siempre que se use el checkpoint sucesor.
- Despliegue local en GPUs con soporte NVFP4 (por ejemplo, arquitecturas Blackwell): el formato de 4 bits reduce el espacio de pesos frente a FP16, aunque el tamaño del repo (188,9 GB) indica que sigue requiriendo hardware de gama alta.
- Investigación sobre escalas CSF: el nombre sugiere escalas por bloque para expertos enrutados; útil para estudiar pérdida de precisión en modelos MoE cuantizados.
- Integración en pipelines de inferencia con vLLM o TensorRT-LLM si el runtime soporta NVFP4 y MXFP8 (no confirmado en la información).
- Documentación de linaje de checkpoints: este repositorio permite trazar la evolución GLM-5.3-Flash → NVFP4-MXFP8-CSF-QAD → ramas `main` y `qad2-kda-w8a16-csf`.
- Referencia para auditoría de licencias: útil para revisar las condiciones de `lil-license-1.0` antes de adoptar checkpoints derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio (188,9 GB) incluye pesos en NVFP4/MXFP8, pero no se especifica el desglose ni el pico de memoria en inferencia.
- GPU recomendadas: no disponible. Por el formato NVFP4, se requeriría hardware con soporte nativo de FP4 (familia Blackwell); no confirmado.
- Compatibilidad con GPU de consumo: no disponible; 188,9 GB de pesos exceden la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: no disponible en la información; los pesos están eliminados, por lo que no es desplegable.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-NVFP4-CSF-QAD (este) | No disponible | No disponible | No disponible | lil-license-1.0 | Deprecado, pesos eliminados |
| GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD | No disponible | No disponible | No disponible | lil-license-1.0 (según metadatos del base_model) | Activo, con ramas `main` y `qad2-kda-w8a16-csf` |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos de terceros de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Repositorio deprecado: los pesos han sido eliminados; no es posible descargarlo ni ejecutarlo.
- Riesgo de confusión: el nombre es casi idéntico al del checkpoint sucesor (`NVFP4-CSF-QAD` frente a `NVFP4-MXFP8-CSF-QAD`); verificar siempre el identificador completo.
- Idiomas limitados a inglés y chino según los metadatos; no se declara soporte de español.
- Licencia `lil-license-1.0` (etiquetada como "other"): las condiciones de uso comercial no se detallan en la información proporcionada y deben revisarse en el archivo LICENSE del checkpoint sucesor.
- Sin datos de benchmarks, sesgos, alucinación ni comportamiento en producción; no apto para decisiones de despliegue sin evaluación propia sobre el checkpoint activo.
- La arquitectura exacta (MoE, KDA, MTP) solo se infiere de los nombres de rama del checkpoint sucesor; no está confirmada para este repositorio.

## Enlaces

- Repositorio (deprecado): https://huggingface.co/local-inference-lab/GLM-5.3-Flash-NVFP4-CSF-QAD
- Checkpoint sucesor: https://huggingface.co/local-inference-lab/GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD
- Rama QAD v2: https://huggingface.co/local-inference-lab/GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD/tree/qad2-kda-w8a16-csf
- Modelo base declarado: https://huggingface.co/local-inference-lab/GLM-5.3-Flash-NVFP4-MXFP8-CSF-QAD
