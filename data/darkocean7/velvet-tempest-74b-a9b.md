# DarkOcean7/Velvet-Tempest-74B-A9B

## Resumen
Velvet-Tempest-74B-A9B es un modelo de lenguaje conversacional multimodal (image-text-to-text) publicado por DarkOcean7 el 1 de enero de 2027. Se trata de un fine-tune del modelo base NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, desarrollado por NVIDIA, con arquitectura híbrida Nemotron H Omni (combinación de capas Mamba y atención transformer) y configuración MoE (Mixture of Experts).

El modelo esta orientado a dialogos conversacionales sin filtros ("uncensored"/"abliterated"), con soporte de entrada de imagen y de texto en seis idiomas (en, es, fr, de, it, ja). Su relevancia principal radica en la combinacion de arquitectura hibrida eficiente, vision y capacidad multilingue en un modelo abierto bajo la licencia OpenMDW-1.1, aunque el acceso al repositorio esta restringido y no dispone de descargas ni likes registrados.

La informacion disponible se limita a la metadata de la ficha de Hugging Face: no se han publicado detalles del proceso de entrenamiento, benchmarks ni demos accesibles.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba + transformer (Nemotron H Omni) con MoE |
| Parametros totales | 74B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A9B — 9B aproximados (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (etiqueta adicional: license:other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se basa en la arquitectura Nemotron H Omni de NVIDIA, que combina capas de espacio de estados (Mamba) con capas de atencion de tipo transformer, configuracion conocida como hibrida. Ademas, adopta una estructura Mixture of Experts: el nombre del checkpoint indica 74B parametros totales y aproximadamente 9B activos por token, lo que reduce el coste computacional de inferencia en comparacion con un modelo denso de 74B.

Se trata de un fine-tune sobre NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16, con las etiquetas "uncensored", "abliterated", "conversational" y "image-text-to-text", lo que sugiere un ajuste orientado a dialogos sin filtrado y con entrada de imagen. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del fine-tune.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues en ingles, espanol, frances, aleman, italiano y japones.
- Comportamiento "abliterated"/"uncensored": el modelo ha sido modificado para reducir rechazos en respuestas conversacionales, segun las etiquetas del repositorio.
- Modo "thinking": no disponible.

## Casos de uso
- Asistente conversacional multimodal multilingue: el modelo puede procesar simultaneamente texto e imagenes en conversaciones en seis idiomas, adecuado para aplicaciones de chat que reciben capturas, fotografias o diagramas junto a instrucciones textuales.
- Descripcion y analisis de imagenes en atencion al cliente: gestion de consultas de productos con imagenes adjuntas (por ejemplo, clasificacion de tickets de incidencia fotografiados) mediante su pipeline image-text-to-text.
- Prototipado de aplicaciones "sin filtros": desarrollo de asistentes con menor tasa de rechazos en dominios editoriales, creativos o de investigacion, gracias a su ajuste abliterated.
- Evaluacion comparativa de arquitecturas MoE hibridas: comparacion del rendimiento de Mamba+transformer frente a arquitecturas densas equivalentes en tareas conversacionales.
- Despliegue en entornos con restricciones de memoria: la activacion de ~9B parametros hace viable la inferencia con hardware menos potente que un modelo denso de 74B, siempre que se disponga de cuantizacion compatible (no publicada).
- Fine-tuning sobre dominio propio en catalogo multilingue: el modelo base cubre seis idiomas, lo que facilita adaptaciones para mercados europeos con menos datos de ajuste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El repositorio ocupa 149.8 GB en safetensors (BF16); la cifra es orientativa sobre almacenamiento, no sobre VRAM, y no se infiere requisito de memoria a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: la ficha declara `transformers` como libreria y el tag `endpoints_compatible`; admite `custom_code`, lo que suele requerir `trust_remote_code=True`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| DarkOcean7/Velvet-Tempest-74B-A9B | 74B totales / ~9B activos (segun nombre) | No disponible | Mamba + transformer, MoE | openmdw-1.1 | Fine-tune abliterated del modelo de NVIDIA; acceso restringido (gated) |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales / ~9B activos (segun nombre) | No disponible | Mamba + transformer, MoE | No disponible en esta ficha | Modelo base oficial, sin el ajuste abliterated ni el ajuste conversacional |
| Otros modelos de 70B densos | No disponible | No disponible | Transformer denso | Variable | No disponible evaluacion comparativa en la informacion proporcionada |

La informacion disponible no permite comparar benchmarks ni contextos; la unica comparacion objetiva es que Velvet-Tempest es un fine-tune del Nemotron 3.5 Bolt 74B-A9B BF16.

## Limitaciones y advertencias
- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face antes de descargar.
- Modelo abliterated/uncensored: la eliminacion de barreras de rechazo puede aumentar la probabilidad de respuestas inapropiadas, sesgadas o peligrosas, lo que exige filtros propios en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- Sin datos de contexto maximo: puede limitar casos de uso con documentos extensos o conversaciones largas.
- Licencia OpenMDW-1.1: las condiciones de uso comercial deben verificarse en el articulado de la licencia y en la ficha del modelo base.
- Tag `custom_code`: requiere ejecutar codigo remoto; hay que auditar el repositorio antes de cargarlo en pipelines de produccion.
- Sesgos: no disponible informacion especifica sobre sesgos de idioma o de dominio.
- No hay evidencia de madurez del modelo: 0 descargas y 0 likes en el momento de la consulta.

## Enlaces
- [Hugging Face: DarkOcean7/Velvet-Tempest-74B-A9B](https://huggingface.co/DarkOcean7/Velvet-Tempest-74B-A9B)
- Modelo base: nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 (no se ha proporcionado URL directa; buscarlo en Hugging Face)
- No se han encontrado en la informacion disponible otros enlaces (papers, blogs, repos, demos).
