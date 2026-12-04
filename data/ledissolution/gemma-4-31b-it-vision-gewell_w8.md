# LeDissolution/Gemma-4-31B-it-vision-Gewell_W8

## Resumen

Gemma-4-31B-it-vision-Gewell_W8 es un artefacto de cuantizacion publicado por el usuario LeDissolution bajo el identificador de repositorio `LeDissolution/Gemma-4-31B-it-vision-Gewell_W8`. No se trata de un modelo de lenguaje completo, sino de una torre de vision y un proyector multimodal cuantizados a INT8 para el modelo base `google/gemma-4-31B-it`. El paquete esta pensado para el runtime propio del autor, Gewell, y sustituye los pesos BF16 originales de la parte visual por versiones rotadas y cuantizadas que reducen el peso de 1.098,1 MiB a 575,5 MiB.

La relevancia de esta publicacion es operativa: permite ejecutar la componente de vision de Gemma 4 31B IT en GPUs de consumo con menos VRAM, manteniendo el resto del modelo en su formato original. La cuantizacion es "data-less", es decir, no requiere calibracion con un dataset, y aplica rotaciones Hadamard (H128 y H256) antes de la cuantizacion INT8 para mitigar los valores atipicos.

Conviene subrayar una discrepancia importante: el repo declara 577.629.840 parametros en safetensors y un tamano de 0,6 GB, coherente con los 603.492.576 bytes de la model card, pero muy inferior a los 31B que sugiere el nombre del modelo base. Esto confirma que el artefacto contiene unicamente el subsistema de vision y el proyector, no el modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision y proyector multimodal de Gemma 4, cuantizados en INT8 con rotacion Hadamard; el modelo de lenguaje subyacente es Gemma 4 31B IT (arquitectura no detallada en la informacion disponible) |
| Parametros totales | 577.629.840 (solo el artefacto de vision y proyector) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 con rotacion H128 (163 capas lineales, K=1152) e INT8 con rotacion H256 (27 capas `mlp.down_proj`, K=4304, padding a 4352); patch embedder, embeddings de posicion y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors, formato propietario `gewell-vision-h128-w8-v1` |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de forma independiente, sino una transformacion de los pesos de vision de `google/gemma-4-31B-it`. La model card describe una cuantizacion post-entrenamiento sin datos ("data-less"): se aplica una rotacion Hadamard de bloque (H128 en 163 capas lineales con dimension de entrada 1152, y H256 en 27 capas `mlp.down_proj` con dimension 4304 ampliada a 4352) y despues se cuantiza a INT8. Las capas de patch embedding, los embeddings de posicion y las normas se mantienen en BF16 para preservar precision en los puntos mas sensibles.

El resultado son 603.492.576 bytes frente a los 1.098,1 MiB del equivalente BF16, es decir, aproximadamente la mitad del espacio. La model card indica compatibilidad con Gemma 4 31B tanto en SM86 (RTX 3090) como en SM120 (Blackwell), y menciona bundles G32, G0 y BF16. No se detalla la composicion del dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO, porque esa informacion pertenece al modelo base y no se incluye en la informacion proporcionada.

## Capacidades

- Procesamiento de imagenes como parte del pipeline multimodal de Gemma 4 31B IT: la torre de vision transforma las imagenes en embeddings que el modelo de lenguaje consume.
- Proyector multimodal que alinea el espacio visual con el espacio textual del modelo base.
- Compatibilidad con el runtime Gewell, que expone un servidor HTTP (`gewell serve-http`) y acepta el artefacto mediante el flag `--vision`.
- Ejecucion en GPUs SM86 (RTX 3090) y SM120 (Blackwell), segun la model card.
- Soporte de los bundles G32, G0 y BF16 mencionados por el autor.
- No se documentan capacidades de tool calling, agentes, thinking mode, audio ni multilingues especificas de este artefacto; dependen del modelo base Gemma 4 31B IT, sobre el que no se aporta informacion adicional.

## Casos de uso

- Inferencia multimodal en GPUs de 24 GB: al reducir la torre de vision a la mitad de su peso, un despliegue de Gemma 4 31B IT con vision puede caber en una RTX 3090 (SM86) o en GPUs Blackwell, liberando VRAM para el modelo de lenguaje.
- Servicio HTTP de vision para aplicaciones internas: el binario `gewell serve-http` con `--vision` permite levantar un endpoint que acepta imagenes y devuelve descripciones o respuestas, util para prototipos de clasificacion o captioning.
- Procesamiento por lotes de imagenes en pipelines de datos: al ser un artefacto ligero (0,6 GB), se puede distribuir con el modelo base y procesar lotes de imagenes en entornos con VRAM limitada.
- Evaluacion de cuantizacion: sirve como referencia para medir la perdida de calidad de la rotacion Hadamard + INT8 frente al BF16 en tareas de vision, comparando salidas sobre el mismo conjunto de imagenes.
- Despliegue en estaciones de trabajo con Blackwell: la compatibilidad con SM120 permite usar el artefacto en GPUs de nueva generacion sin recompilar ni recalibrar.
- Integracion en sistemas de accesibilidad: descripcion de imagenes para lectores de pantalla en local, con el modelo ejecutandose en hardware propio y sin enviar datos a la nube.
- Reproduccion de experimentos del runtime Gewell: el repositorio incluye el formato `gewell-vision-h128-w8-v1`, util para validar la implementacion del runtime frente a los pesos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta el tamano del artefacto (603.492.576 bytes frente a 1.098,1 MiB en BF16) y los detalles de la cuantizacion, sin metricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para el artefacto de vision: aproximadamente 0,6 GB en INT8, frente a aproximadamente 1,1 GB en BF16.
- La VRAM total depende del modelo de lenguaje Gemma 4 31B IT, cuyos requisitos no se detallan en la informacion disponible.
- GPUs compatibles segun la model card: SM86 (RTX 3090) y SM120 (Blackwell). No se confirma compatibilidad con otras arquitecturas.
- Cabe en GPU de consumo en lo que respecta a la torre de vision; el conjunto completo depende del modelo de lenguaje.
- Despliegue mediante el runtime Gewell (`build/gewell serve-http --model-dir ... --vision ...`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros del artefacto | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-vision-Gewell_W8 | 577.629.840 (vision + proyector) | no disponible | INT8 con rotacion Hadamard | apache-2.0 | Hugging Face, 0 descargas |
| Torre de vision BF16 de google/gemma-4-31B-it | no disponible (1.098,1 MiB) | no disponible | BF16 | licencia Gemma 4 | Hugging Face (modelo base) |
| Otros artefactos de cuantizacion de vision para Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre alternativas equivalentes de otros autores para la torre de vision de Gemma 4 31B IT.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere el modelo base `google/gemma-4-31B-it` y el runtime Gewell para funcionar.
- La cuantizacion INT8 con rotacion puede introducir degradacion en tareas visuales de precision, como OCR fino o deteccion de detalles pequenos; no se han publicado evaluaciones al respecto.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento multilingue; estos dependen del modelo base.
- La licencia declarada es apache-2.0, pero el enlace apunta a la licencia de Gemma 4 de Google; conviene verificar las condiciones reales de uso comercial del modelo base antes de desplegar.
- El repositorio registra 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-11-30), por lo que no hay validacion comunitaria de su correcto funcionamiento.
- La compatibilidad se limita a SM86 y SM120 segun la model card; otras GPUs no estan confirmadas.
- No se especifican los idiomas soportados ni la longitud de contexto del sistema completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeDissolution/Gemma-4-31B-it-vision-Gewell_W8
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Runtime Gewell: https://github.com/LeDissolution/gewell
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
