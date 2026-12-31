# hletrd/gemma-4-31B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-GGUF` es una cuantizacion en formato GGUF del modelo `google/gemma-4-31B-it`, publicada por el usuario hletrd. Se trata de una variante "abliterated" o "uncensored", es decir, con las capas de rechazo del modelo base parcialmente eliminadas o moduladas, orientada a usuarios que necesitan respuestas sin las negativas por defecto del modelo original. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo conserva capacidad multimodal de entrada (imagen y texto).

El modelo base pertenece a la familia Gemma 4 de Google, con aproximadamente 30.700 millones de parametros segun los metadatos del Hub (30.697.345.596). La publicacion ofrece pesos cuantizados compatibles con llama.cpp y otros runners GGUF, con tecnicas de cuantizacion basadas en imatrix, lo que permite ejecutar el modelo en hardware mas modesto que los pesos en precision completa (el repositorio ocupa 183,5 GB, coherente con multiples variantes de cuantizacion).

Es relevante porque combina tres elementos poco frecuentes en un mismo artefacto: un modelo de ~31B con capacidad multimodal, una modificacion de alineacion (abliteration) y una distribucion en GGUF lista para inferencia local. La licencia declarada es Apache 2.0 y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4; familia transformer multimodal segun el pipeline `image-text-to-text`, detalle de capas no disponible) |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado con imatrix; variantes concretas (Q4_K_M, Q5_K_M, Q8_0, etc.) no detalladas en la informacion disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/gemma-4-31B-it` mas alla de su naturaleza multimodal (pipeline `image-text-to-text`) y su pertenencia a la familia Gemma 4. El tag `arxiv:2607.02770` sugiere la existencia de un articulo asociado, pero su contenido no se ha proporcionado. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica principal de esta publicacion es la modificacion "abliterated/uncensored" sobre el modelo base, que altera la direccion de las activaciones asociadas a los rechazos, junto con la cuantizacion GGUF mediante imatrix (matriz de importancia) para preservar calidad en precision reducida. No se especifica el metodo exacto de abliteracion, el numero de capas intervenidas ni el impacto medido sobre benchmarks. El repositorio incluye multiples archivos de cuantizacion (183,5 GB en total) y es compatible con endpoints y con llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato chat (`conversational`).
- Entrada multimodal imagen-texto (`image-text-to-text`): interpretacion de imagenes junto a texto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Gemma 4, aunque sin datos cuantitativos disponibles en esta ficha.
- Comportamiento "uncensored": respuestas con menor tasa de rechazo ante peticiones sensibles, segun la intencion declarada de la modificacion.
- Compatibilidad con llama.cpp y runners GGUF, lo que habilita despliegue local y en endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con las del modelo base `google/gemma-4-31B-it`, util para analizar tasas de rechazo y deriva de comportamiento.
- Despliegue local en estaciones de trabajo con GPU consumer o profesional: al estar en GGUF cuantizado con imatrix, puede ejecutarse con llama.cpp en equipos con 24-48 GB de VRAM segun la cuantizacion elegida, sin depender de la API de Google.
- Analisis de imagenes en entornos privados: el pipeline `image-text-to-text` permite describir, clasificar o extraer informacion de imagenes en local, evitando enviar datos a servicios externos.
- Prototipado de asistentes conversacionales sin filtros por defecto: util en entornos de investigacion creativa, redaccion o generacion de escenarios donde los rechazos del modelo base resultan limitantes.
- Evaluacion comparativa de cuantizaciones: el repositorio con multiples variantes GGUF (183,5 GB) permite medir el trade-off entre tamano, latencia y calidad en un mismo modelo.
- Integracion en pipelines con endpoints compatibles: el tag `endpoints_compatible` facilita servirlo detras de una API estilo OpenAI mediante runners GGUF, para pruebas internas de aplicaciones conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~30,7B en GGUF, una cuantizacion Q4_K_M ronda los 18-20 GB de VRAM; Q5_K_M ~21-23 GB; Q8_0 ~32-34 GB. Son estimaciones basadas en el tamano de parametros, no datos publicados en la ficha.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo con cuantizaciones muy agresivas o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (tras convertir o importar el GGUF), servidores compatibles con GGUF y endpoints compatibles; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-31B-it-Uncensored-GGUF | ~30,7B | No disponible | Si (image-text-to-text) | Apache 2.0 | GGUF, acceso restringido |
| google/gemma-4-31B-it (base) | ~30,7B | No disponible | Si | Apache 2.0 (segun este repo) | Modelo original de Google |
| Gemma 3 27B IT (familia previa) | ~27B | No disponible en esta ficha | Si (vision en variantes) | Gemma Terms | Pesos abiertos en Hugging Face |
| Llama 3.1 70B Instruct (referencia de tamano superior) | ~70B | 128K | No | Llama Community License | Pesos abiertos |

Nota: los datos de contexto y benchmarks de los modelos comparados no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria.

## Limitaciones y advertencias

- La modificacion "uncensored/abliterated" puede degradar la calidad del modelo en tareas que requieren matices de seguridad, y aumenta el riesgo de generar contenido inapropiado o dañino; no se han publicado evaluaciones de seguridad sobre esta variante.
- Riesgo de alucinacion: inherente a los modelos de ~30B; la cuantizacion GGUF puede incrementarlo ligeramente respecto a los pesos en precision completa.
- No hay datos sobre idiomas soportados ni sobre el impacto de la abliteracion en el rendimiento multilingue.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar, lo que puede limitar su uso automatizado en CI/CD.
- La licencia Apache 2.0 declarada en este repo debe contrastarse con los terminos del modelo base de Google; el usuario es responsable de verificar que la redistribucion y el uso comercial cumplen con las condiciones originales.
- El repositorio ocupa 183,5 GB, lo que exige espacio en disco considerable si se descargan todas las cuantizaciones.
- No se especifica la longitud de contexto soportada, un dato critico para aplicaciones de contexto largo.
- No se detalla el metodo de abliteracion ni las capas afectadas, lo que dificulta reproducir o auditar la modificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Articulo referenciado (tag arxiv): https://arxiv.org/abs/2607.02770
