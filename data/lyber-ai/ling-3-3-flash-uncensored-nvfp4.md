# lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4

## Resumen

Ling-3.3-flash-UNCENSORED-NVFP4 es un checkpoint multimodal de tipo image-text-to-text derivado de inclusionAI/Ling-3.3-flash (familia Ling 3.3, arquitectura Bailing MoE V3 VL) y publicado por lyber-ai el 26 de diciembre de 2026. Se trata de una version cuantizada en NVFP4/MXFP8 con tecnicas de desalineacion de seguridad ("uncensored", etiquetada dealignai), orientada a inferencia con SGLang y a flujos de trabajo agenticos con tool calling y contexto declarado de 1M tokens.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamano en hardware GPU moderno, reduciendo el peso en disco y en VRAM mediante cuantizacion de 4/8 bits mixta (NVFP4 + MXFP8/FP8) generada con ModelOpt. Su relevancia actual reside en la combinacion de contexto extenso, capacidades de razonamiento, vision, agentes y tool calling en un checkpoint consumible por frameworks de servido de alto rendimiento.

No obstante, conviene ser cauto: el repositorio ocupa 601.1 GB, el acceso es restringido (gated), la licencia es "other" (lyber-community-model-license-1.0) y no se han publicado en la informacion disponible datos verificables de parametros, contexto efectivo ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE V3 VL (MoE multimodal; tags: `bailing_moe_v3_vl`, `bailing-moe-v3`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (segun tag `1m-context`; no verificado con documentacion) |
| Tipos de cuantizacion | NVFP4, MXFP8, FP8 (cuantizacion generada con ModelOpt; pesos etiquetados como 8-bit) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | lyber-community-model-license-1.0 (licencia "other" alojada en el repo) |
| Formato de pesos | safetensors (libreria de inferencia: SGLang) |
| Modelo base | inclusionAI/Ling-3.3-flash y inclusionAI/Ling-3.3-flash-dspark |
| Tamano del repo | 601.1 GB |
| Pipeline | image-text-to-text |
| Tipo de acceso | Restringido (gated) en Hugging Face |
| Codigo personalizado | Si (`custom_code`, requiere `trust_remote_code`) |
| Framework recomendado | SGLang |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Bailing MoE V3 VL, una arquitectura de mezcla de expertos (MoE) con capacidad de vision-lenguaje (VL), segun las etiquetas del repositorio (`moe`, `bailing_moe_v3_vl`, `vision-language`, `multimodal`). El checkpoint deriva de inclusionAI/Ling-3.3-flash y tambien referencia inclusionAI/Ling-3.3-flash-dspark, lo que sugiere soporte o relacion con decodificacion especulativa del tipo DSPark, aunque no hay informacion detallada en la ficha proporcionada.

Se trata de un checkpoint cuantizado, no de un entrenamiento original: los pesos se han convertido a formatos NVFP4/MXFP8/FP8 mediante ModelOpt, lo que reduce huella de memoria frente al modelo base. La variante "UNCENSORED" implica un proceso de desalineacion de seguridad (dealignai), del cual no se documentan datos internos como volumen de tokens, composicion del dataset, uso de RLHF/DPO o metodos especificos de ajuste. No hay informacion sobre la innovacion tecnica del entrenamiento subyacente mas alla de los tags proporcionados.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada multimodal image-text-to-text (vision-lenguaje).
- Razonamiento con modo de pensamiento, indicado por la etiqueta `reasoning` (etiquetas think).
- Generacion de codigo y soporte de tool calling / function calling.
- Uso agentico y razonamiento multi-paso, segun la etiqueta `agentic`.
- Capacidades multilingues limitadas a ingles y chino.
- Contexto declarado de 1M tokens (tag `1m-context`), adecuado para documentos extensos.
- Compatibilidad con SGLang como framework de inferencia y con codigo personalizado.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a la ventana declarada de 1M tokens, manteniendo historico completo sin resumen compresivo; su licencia restringida exige revisar terminos antes de produccion.
- Analisis de documentos extensos y contratos: la combinacion de vision y contexto de 1M permite procesar PDFs escaneados y texto junto con preguntas de sintesis, usando el pipeline image-text-to-text.
- Generacion de codigo asistida: el soporte de tool calling y razonamiento multi-paso permite integrar el modelo en asistentes de IDE o pipelines de revision que consultan herramientas y ejecutan comprobaciones.
- Agentes automatizados de extraccion de datos: la etiqueta `agentic` y el tool calling permiten construir agentes que navegan fuentes, extraen datos de imagenes y llaman a APIs en secuencia.
- Asistentes de soporte tecnico con documentacion visual: el modelo puede interpretar capturas de pantalla o diagramas (vision) y responder en ingles o chino con citas del contexto de 1M tokens.
- Investigacion sobre desalineacion y red teaming: al ser una variante "uncensored" (dealignai), puede emplearse en entornos controlados para estudiar comportamiento de modelos sin filtros, siempre que se cumplan las restricciones de la licencia lyber-community-model-license-1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificable. El recuento de parametros esta sin verificar y el repo ocupa 601.1 GB en disco, por lo que no se debe inferir a partir de ese dato; en cuantizacion 4/8 bits mixta se requiere hardware que soporte NVFP4/MXFP8.
- GPU recomendadas: se requiere soporte de NVFP4/MXFP8/FP8, propio de GPUs de ultima generacion (serie Blackwell y posteriores); no hay recomendaciones oficiales en la informacion disponible.
- GPU de consumo: no confirmable con los datos disponibles. NVFP4/MXFP8 no estan soportados en generaciones anteriores, por lo que su uso en RTX 4090 (Ampere/Ada) no es directo segun el formato de pesos.
- Opciones de despliegue: SGLang (framework declarado y etiqueta oficial), con `trust_remote_code` obligatorio por `custom_code`; llama.cpp, Ollama o TGI no estan indicados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4 | no disponible | 1M tokens (declarado) | safetensors, NVFP4/MXFP8/FP8 | lyber-community-model-license-1.0 | Acceso gated; multimodal; inferencia SGLang |
| inclusionAI/Ling-3.3-flash | no disponible | no disponible | no disponible en la informacion | no disponible | Modelo base original |
| inclusionAI/Ling-3.3-flash-dspark | no disponible | no disponible | no disponible en la informacion | no disponible | Variante con referencia a DSPark |

No hay datos suficientes para comparar rendimiento, tamano o contexto frente a alternativas reales de la misma categoria.

## Limitaciones y advertencias

- Es una variante "uncensored" (dealignai): los filtros de seguridad han sido alterados, con el consiguiente riesgo de genera contenido inapropiado; no es adecuada para produccion orientada al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks ni evaluaciones disponibles.
- La etiqueta de contexto de 1M tokens no esta respaldada por documentacion publicada en la informacion disponible; conviene validar la ventana efectiva.
- Idiomas limitados a ingles y chino: no se garantiza calidad en castellano u otros idiomas.
- Licencia "other" (lyber-community-model-license-1.0): deben revisarse las condiciones de uso comercial, redistribucion y atribucion; el repositorio es gated.
- Modelo cuantizado a 4/8 bits: puede haber perdida de calidad frente al modelo base, y el formato NVFP4/MXFP8 depende de hardware que lo soporte, limitando la portabilidad.
- Requiere `trust_remote_code` por `custom_code`, lo que implica ejecutar codigo del repositorio; hay que auditar el codigo antes de desplegar.
- El tamano del repo (601.1 GB) y el recuento de parametros sin verificar impiden estimar con fiabilidad los requisitos de memoria y coste de servido.
- Descargas (2) y likes (0) muy bajos: no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lyber-ai/Ling-3.3-flash-UNCENSORED-NVFP4
- Modelo base: inclusionAI/Ling-3.3-flash (referencia en metadatos; no se proporciona URL directa)
- Modelo base: inclusionAI/Ling-3.3-flash-dspark (referencia en metadatos; no se proporciona URL directa)
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
