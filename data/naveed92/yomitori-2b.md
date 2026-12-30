# naveed92/yomitori-2b

## Resumen

Yomitori-2B es un modelo especializado en extracción de información estructurada a partir de páginas web japonesas: recibe HTML limpio más un JSON Schema y devuelve un objeto JSON con un valor por campo, o `null` cuando la página no declara ese dato. Lo desarrolla naveed92 como un adaptador LoRA entrenado sobre Qwen/Qwen3.5-2B, con 7.828 páginas web japonesas etiquetadas de doce tipos distintos.

Su relevancia radica en que resuelve una tarea muy concreta (lectura de datos de páginas en japonés hacia JSON) con un modelo pequeño de 2B parámetros y licencia Apache 2.0, lo que permite desplegarlo en hardware modesto. Incluye pesos fusionados en safetensors, el adaptador LoRA aislado (58 MB) y conversiones GGUF para llama.cpp, con precisión de campo del 95,3 % sobre 1.200 páginas de test y JSON válido en el 99,8 % de los casos.

El modelo está pensado para un único prompt de entrenamiento, decodificación greedy y ventana de 6.144 tokens en entrenamiento (página, schema y respuesta combinados).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA fusionado; tipo `qwen3_5_text` |
| Parámetros totales | 2B (tamaño del modelo base; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 6.144 tokens en entrenamiento (página + schema + respuesta); GGUF documentado con `-c 8192` |
| Tipos de cuantización | 16-bit (BF16/FP16), Q8_0, Q4_K_M; también IQ4_XS de terceros (mradermacher) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado y LoRA en `lora/`), GGUF (llama.cpp v1.2.0 o posterior) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y añade un adaptador LoRA entrenado sobre 7.828 páginas web japonesas etiquetadas, cubriendo doce tipos de página. El adaptador pesa 58 MB y puede cargarse sobre el modelo base con PEFT sin descargar los pesos fusionados; el repositorio también incluye la versión fusionada en safetensors y conversiones GGUF.

El entrenamiento se realizó con un único prompt fijo (extracción de campos según JSON Schema, devolviendo solo el objeto JSON y usando `null` para campos no declarados), decodificación greedy y un máximo de 800 tokens nuevos. Las páginas pasaron por un limpiador HTML (`clean_html.py`) que elimina scripts, estilos, navegación y atributos; el modelo solo lee texto, sin imágenes ni PDF. El modo de razonamiento (etiquetas think) permanece desactivado y no puede activarse en la plantilla de chat.

## Capacidades

- Extracción de campos estructurados desde HTML japonés hacia JSON conforme a un JSON Schema.
- Devolución de `null` para los campos que la página no declara.
- Salida de JSON válido conforme al schema en más del 99 % de los casos.
- Lectura de descripciones del schema para inferir el significado de cada campo y el formato de la respuesta.
- Nombres de campo en inglés o japonés.
- Decodificación greedy determinista recomendada (temperatura 0).
- Modo conversacional con plantilla de chat (`apply_chat_template`) y system prompt incluido.
- No soporta imágenes ni PDF; solo texto HTML limpio.
- No soporta activación de modo razonamiento (etiquetas think) en la plantilla de chat ni en los GGUF.

## Casos de uso

- Extracción de datos de páginas de empresas japonesas: el modelo toma HTML limpio y un schema con campos como nombre, fecha de establecimiento y número de empleados, devolviendo JSON listo para insertar en una base de datos.
- Pipeline de scraping a JSON: combinado con `clean_html.py` del benchmark, el modelo convierte cada página descargada en un registro estructurado, con detección de ausencia de datos mediante `null`.
- ETL de catálogos de producto: para páginas de comercio electrónico de uno de los doce tipos, el modelo extrae campos comunes y deja `null` los que no aparecen, lo que facilita deduplicación y validación.
- Despliegue local con llama.cpp: los GGUF Q4_K_M (1,29 GB) permiten inferencia en CPU o GPU de consumo con `llama-server -m yomitori-2b-Q4_K_M.gguf -c 8192`, manteniendo el 95,0 % de precisión de campo.
- Normalización de datos administrativos: campos con formatos como fechas en YYYY-MM-DD se extraen directamente a JSON, reduciendo postprocesado.
- Evaluación continua de modelos: el dataset Yomitori Bench incluye herramientas para descargar páginas y puntuar modelos, útil como referencia en pipelines de regresión de calidad de extracción.

## Benchmarks y rendimiento

Resultados sobre 1.200 páginas de test de Yomitori Bench:

| Archivo | Tamaño | Precisión de campo | Campos declarados correctos | Valores inventados | JSON válido |
|---|---:|---:|---:|---:|---:|
| Este modelo, transformers | 3,76 GB | 95,3 % | 90,8 % | 2,4 % | 99,8 % |
| 16-bit | 3,78 GB | 95,3 % | 90,8 % | 2,4 % | 99,8 % |
| Q8_0 | 2,01 GB | 95,4 % | 90,8 % | 2,4 % | 99,9 % |
| Q4_K_M | 1,29 GB | 95,0 % | 89,8 % | 2,4 % | 99,8 % |

La model card menciona además una comparación con tres modelos grandes sobre el mismo benchmark, pero los datos no están disponibles en la información proporcionada. No se han publicado resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: ~3,8 GB en 16-bit (pesos de 3,78 GB), ~2,0 GB en Q8_0 y ~1,3 GB en Q4_K_M, más overhead de contexto.
- GPU recomendadas: A100, H100, RTX 4090 y cualquier GPU de consumo con ≥4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060) en cuantización Q4_K_M.
- Cabe en GPU de consumo y también en CPU mediante llama.cpp con los GGUF.
- Opciones de despliegue: `transformers` (versión ≥5.27.1 para Qwen3.5), PEFT para el adaptador LoRA, llama.cpp v1.2.0 o posterior, servidor `llama-server`, y build IQ4_XS de terceros (mradermacher/yomitori-2b-GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Yomitori-2B | 2B | 6.144 tokens (entrenamiento) | 95,3 % precisión de campo en Yomitori Bench | Apache 2.0 | HF, LoRA, GGUF |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible | No disponible en la información | HF |
| Modelos grandes comparados en la model card | No disponible | No disponible | Datos no disponibles | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para una comparativa numérica con alternativas de la misma tarea.

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado solo con japonés y doce tipos de página; el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de alucinación: la tasa de valores inventados es del 2,4 %; conviene validar campos críticos.
- La salida es JSON válido según el schema en más del 99 % de casos, no en todos; es necesario comprobar la salida.
- Contexto: la ventana de entrenamiento es de 6.144 tokens combinando página, schema y respuesta; páginas más largas deben recortarse o dividirse.
- El modelo requiere el prompt exacto de entrenamiento; desviarse puede degradar el resultado.
- El modo de razonamiento (etiquetas think) no puede activarse en la plantilla de chat ni en los GGUF.
- Solo texto: no procesa imágenes ni PDF.
- Requiere `clean_html.py` (o un limpiador equivalente) para eliminar scripts, estilos, navegación y atributos antes de la inferencia.
- El schema debe seguir el formato del ejemplo: campos `[tipo, "null"]` con descripción, todos `required`, sin objetos anidados y listas como arrays de strings.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial.
- El repositorio de código `github.com/naveed92/ja-llm-post-training` aún no es público.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naveed92/yomitori-2b
- GGUF de llama.cpp: https://huggingface.co/naveed92/yomitori-2b-GGUF
- Dataset y herramientas de benchmark: https://huggingface.co/datasets/naveed92/yomitori-bench
- Limpiador HTML (`clean_html.py`): https://huggingface.co/datasets/naveed92/yomitori-bench/blob/main/tools/clean_html.py
- Artículo técnico: https://naveedafzal.com/posts/yomitori-2b-japanese-web-pages-to-json/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF de terceros (mradermacher, IQ4_XS): https://huggingface.co/mradermacher/yomitori-2b-GGUF
