# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw es una cuantización de 4 bits por peso (4bpw) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario hletrd el 6 de diciembre de 2026 y actualizada el 30 de diciembre de 2026. El resultado es un checkpoint en formato safetensors, orientado a Apple Silicon, que mantiene la arquitectura `qwen4_moe` del modelo base pero reduce el espacio en memoria para facilitar la inferencia local.

El modelo deriva de un proceso de "abliteration" (eliminación de rechazos) y se distribuye como "uncensored", de modo que no aplica las capas de rechazo típicas del modelo original. La cuantización emplea el esquema STQ (Sushi) a 4 bits por peso, etiquetado como 8-bit en los metadatos. Se trata de un pipeline image-text-to-text, por lo que admite entradas de texto e imagen.

Actualmente cuenta con 498 descargas y 2 "likes", y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0. El tamaño del repositorio es de 61,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, segun metadatos) |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits por peso (STQ, Sushi); etiquetado como 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos según la nomenclatura del identificador. La variante aquí publicada conserva la arquitectura `qwen4_moe` del original y ha sido cuantizada a 4 bits por peso mediante el esquema STQ (Sushi), con etiqueta de 8-bit en los metadatos. El checkpoint incorpora además un proceso de abliteration que elimina los mecanismos de rechazo del modelo base.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas del modelo base en la información proporcionada. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada.

## Capacidades

- Generación de texto conversacional (pipeline: conversational).
- Entrada multimodal de imagen y texto (pipeline: image-text-to-text).
- Razonamiento y generación de código: capacidades esperables del modelo base Qwen4, aunque no verificadas en la información disponible.
- Comportamiento "uncensored"/abliterated: no aplica rechazos estándar ante solicitudes sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4-35B-A3B original en tareas de evaluación de rechazo y sesgo.
- Evaluación de esquemas de cuantización: sirve para medir la degradación de calidad de STQ a 4bpw frente al modelo base en benchmarks de razonamiento y generación de código.
- Inferencia local en Apple Silicon: al estar orientado a Apple Silicon y cuantizado a 4bpw, permite ejecutar un MoE de 35B en equipos con memoria unificada, aunque el tamaño del repo (61 GB) condiciona el hardware necesario.
- Experimentos de visión-lenguaje: el pipeline image-text-to-text permite probar descripción de imágenes y preguntas visuales en entornos de investigación con acceso controlado.
- Generación de texto sin filtros editoriales: útil en proyectos creativos o de análisis donde los rechazos del modelo base resultan limitantes, siempre bajo responsabilidad del usuario.
- Base para fine-tuning: el checkpoint en safetensors puede servir como punto de partida para ajustes específicos en dominios donde se requiera un modelo sin rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir del nombre del modelo. Como referencia, el repositorio ocupa 61,0 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no disponible. El modelo está etiquetado para Apple Silicon, por lo que el escenario previsto es memoria unificada de Apple (Mac con chip M-series) en lugar de GPU dedicada.
- Cabe en GPU de consumo: no disponible; la cuantización a 4bpw sugiere que puede caber en GPUs de consumo con suficiente VRAM, pero no hay datos verificados.
- Opciones de despliegue: no disponible en la información proporcionada. El formato safetensors es compatible con frameworks estándar como vLLM o TGI, pero no se confirma soporte para esta arquitectura cuantizada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw (este) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | Apache 2.0 | Gated |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de contexto que permitan una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Sin rechazos de seguridad: al ser "uncensored" y "abliterated", el modelo puede producir contenido sensible, dañino o inapropiado sin filtros; no se recomienda su uso directo en producción orientada al público sin moderación adicional.
- Sesgos conocidos: no disponibles en la información proporcionada, pero, al derivar de un proceso de abliteration, es esperable una alteración de la distribución de respuestas en temas sensibles.
- Riesgo de alucinación: no cuantificado; los modelos cuantizados a 4bpw suelen presentar degradación adicional en tareas de razonamiento y matemáticas.
- Contexto e idiomas: no disponibles; no se puede confirmar la longitud de ventana ni los idiomas soportados.
- Calidad de la cuantización: no hay evaluaciones publicadas que validen la fidelidad de STQ 4bpw frente al modelo base.
- Recuento de parámetros sin verificar: el nombre del modelo indica 35B-A3B, pero la propia ficha advierte de que no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Licencia: Apache 2.0 en los metadatos; conviene verificar que el modelo base Qwen4-35B-A3B permite la redistribución de derivados cuantizados bajo esa misma licencia.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
