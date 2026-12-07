# mradermacher/ArchyCore-Msirda-8B-Granite-i1-GGUF

## Resumen

ArchyCore-Msirda-8B-Granite-i1-GGUF es un repositorio de cuantizaciones GGUF generado por mradermacher a partir del modelo base ArchyCore-Msirda-8B-Granite, publicado por el usuario medismera en Hugging Face. No se trata de un modelo original, sino de una distribucion de pesos cuantizados en multiples formatos (Q2_K, IQ3_M, Q4_K_M, Q5_K_M, Q6_K, entre otros) pensada para facilitar la inferencia en hardware con recursos limitados mediante llama.cpp y herramientas compatibles.

El nombre del repositorio sugiere un modelo de aproximadamente 8.000 millones de parametros de la familia Granite, aunque el campo de parametros totales del safetensors asociado indica 2.993.720, un dato inconsistente con la denominacion "8B". Esta discrepancia no puede resolverse con la informacion disponible y debe tratarse con cautela: podria corresponder a un modelo base distinto o a un error en los metadatos.

La relevancia de este repositorio es practica: ofrece variantes cuantizadas con y sin imatrix (matriz de importancia ponderada) para distintos niveles de compresion, lo que permite desplegar el modelo en GPUs de consumo. No obstante, la ausencia de model card descriptiva, licencia explicita, idiomas declarados y benchmarks limita seriamente su evaluacion para entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, familia Granite) |
| Parametros totales | 2.993.720 segun safetensors; el nombre indica 8B (dato inconsistente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ1_S, IQ1_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q4_0, Q4_1, Q4_K_S, Q4_K_M, IQ4_XS, small-IQ4_NL, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base en la documentacion proporcionada. El nombre "Granite" apunta a la familia de modelos de IBM, que emplea arquitecturas transformer decoder-only con entrenamiento sobre grandes corpus de texto y codigo, pero no hay confirmacion en la informacion disponible de que este repositorio corresponda exactamente a esa familia ni de sus detalles de entrenamiento.

El proceso documentado en la model card es exclusivamente de cuantizacion: se indica el uso de quantize_version 2, output_tensor_quantised 1, convert_type hf y la generacion de cuantizaciones ponderadas con imatrix (weighted/imatrix quants). Esto significa que los pesos se han comprimido usando una matriz de importancia calculada a partir de datos de calibracion, lo que habitualmente mejora la calidad de las cuantizaciones de baja precision (IQ1, IQ2, IQ3) frente a la cuantizacion uniforme. No hay informacion sobre el dataset de calibracion ni sobre el entrenamiento original del modelo.

## Capacidades

- Generacion de texto: capacidad presumible por tratarse de un modelo de lenguaje, aunque no se documenta explicitamente.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia local mediante llama.cpp: soportada por el formato GGUF y las cuantizaciones publicadas.

## Casos de uso

- Inferencia local en equipos de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~8B en GPUs con 6-8 GB de VRAM, util para prototipado offline sin depender de APIs.
- Despliegue en entornos con memoria limitada: las variantes IQ2 e IQ3 reducen el peso a un rango de 2-4 GB, adecuadas para dispositivos con poca memoria o para servir multiples instancias en un mismo servidor.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye mas de veinte variantes, lo que permite medir la degradacion de calidad entre Q2 y Q6 sobre una misma tarea y elegir el punto de equilibrio.
- Pruebas de concepto de asistentes conversacionales: con llama.cpp u Ollama se puede montar un chatbot local para validar flujos antes de invertir en infraestructura.
- Investigacion sobre cuantizacion con imatrix: util para estudiar el efecto de las matrices de importancia en modelos de esta familia, comparando variantes ponderadas y no ponderadas.
- Pipelines de generacion de texto por lotes en CPU: las cuantizaciones Q4_0 y Q4_1 estan optimizadas para ejecucion en CPU, lo que permite procesar documentos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~8B, estimacion orientativa):
  - Q2_K / IQ2_XXS: aproximadamente 2,5-3,5 GB.
  - Q3_K_M / IQ3_M: aproximadamente 3,5-4,5 GB.
  - Q4_K_M / IQ4_XS: aproximadamente 4,5-5,5 GB.
  - Q5_K_M: aproximadamente 5,5-6,5 GB.
  - Q6_K: aproximadamente 6,5-7,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor escala.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para cuantizaciones Q4 e inferiores; las variantes Q6 requieren 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF (por ejemplo, text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ArchyCore-Msirda-8B-Granite-i1-GGUF | 8B (segun nombre; safetensors indica ~3M) | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.1 8B Instruct (cuantizado GGUF) | 8B | 128K | Llama 3.1 Community License | GGUF, safetensors | Amplia, con benchmarks publicados |
| Mistral 7B Instruct (cuantizado GGUF) | 7,3B | 32K | Apache 2.0 | GGUF, safetensors | Amplia, con benchmarks publicados |
| Qwen2.5 7B Instruct (cuantizado GGUF) | 7,6B | 128K | Apache 2.0 (mayoria de variantes) | GGUF, safetensors | Amplia, con benchmarks publicados |

La comparacion es limitada: el modelo carece de documentacion sobre contexto, licencia y rendimiento, mientras que las alternativas citadas publican estos datos y cuentan con ecosistemas de evaluacion consolidados.

## Limitaciones y advertencias

- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; debe consultarse el modelo base antes de cualquier despliegue productivo.
- Existe una inconsistencia grave entre el nombre (8B) y los parametros del safetensors (2.993.720); no se puede verificar el tamano real del modelo con la informacion disponible.
- No hay model card descriptiva: se desconocen arquitectura, datos de entrenamiento, idiomas y capacidades reales.
- No se han publicado benchmarks, por lo que no hay evidencia de calidad frente a alternativas.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) degradan notablemente la coherencia y la fidelidad factual; no son recomendables para tareas sensibles.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y no cuantificado para este modelo en concreto.
- Sesgos: no documentados; al no conocerse el dataset de entrenamiento no se pueden evaluar sesgos de genero, idioma o dominio.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- Fecha de creacion indicada como 2026-12-07, posterior a la fecha actual en muchos contextos; conviene verificar la integridad del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ArchyCore-Msirda-8B-Granite-i1-GGUF
- Modelo base: https://huggingface.co/medismera/ArchyCore-Msirda-8B-Granite
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
