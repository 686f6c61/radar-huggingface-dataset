# mradermacher/gemma-4-E2B-pro-40L-i1-GGUF

## Resumen

`mradermacher/gemma-4-E2B-pro-40L-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `Firworks/gemma-4-E2B-pro-40L`. No se trata de un modelo entrenado por mradermacher, sino de una redistribucion optimizada para inferencia local con llama.cpp y ecosistemas compatibles (Ollama, LM Studio, etc.). El modelo base pertenece a la familia Gemma 4 en su variante E2B, con 5.290.916.392 parametros totales segun los pesos safetensors del repositorio, lo que lo situa en la franja de modelos medianos aptos para hardware de consumo.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones con imatrix (importance matrix), una tecnica que reduce la perdida de calidad en precisiones bajas al ponderar la importancia de cada peso durante el proceso de cuantizacion. El repositorio incluye un espectro amplio de niveles, desde IQ1_S e IQ2_XXS hasta Q6_K, cubriendo desde entornos con VRAM muy limitada hasta configuraciones que priorizan fidelidad casi completa.

La informacion publica disponible es escasa: no se especifican licencia, idiomas soportados, pipeline ni detalles del entrenamiento del modelo base. La model card se limita a metadatos tecnicos del proceso de cuantizacion y a la referencia al modelo original. Cualquier evaluacion de capacidades debe remitirse al repositorio `Firworks/gemma-4-E2B-pro-40L`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, variante E2B; detalles no publicados) |
| Parametros totales | 5.290.916.392 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |
| Tamano del repositorio | 10,8 GB |
| Metodo de cuantizacion | weighted/imatrix, quantize_version 2, output_tensor_quantised 1, convert_type hf |
| Skip mmproj | si (no incluye proyector multimodal) |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna del modelo base `Firworks/gemma-4-E2B-pro-40L`. Por la nomenclatura de la familia Gemma 4 y el sufijo E2B, cabe esperar un transformer decoder-only, pero no hay confirmacion en la informacion proporcionada sobre si emplea atencion lineal, mezcla de expertos u otras innovaciones. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que si documenta la model card es el proceso de cuantizacion: se han generado pesos GGUF con imatrix (importance matrix) ponderada, usando `quantize_version: 2` y `output_tensor_quantised: 1`, partiendo de pesos en formato Hugging Face (`convert_type: hf`). El flag `skip_mmproj: 1` indica que estas cuantizaciones no incluyen el proyector multimodal, por lo que si el modelo base tuviera capacidades de vision, estas no estarian disponibles en estos ficheros GGUF.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` sugiere uso en dialogos multi-turno, aunque no se detallan capacidades especificas.
- Razonamiento y codigo: no confirmado en la informacion disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponible; el flag `skip_mmproj` excluye el proyector multimodal si existiera.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse mediante infraestructura compatible con la API de Hugging Face.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de ~5,3 mil millones de parametros en GPUs con 6-8 GB de VRAM, habilitando asistentes locales sin dependencia de la nube.
- Prototipado rapido de aplicaciones conversacionales: al estar en formato GGUF, se integra directamente en llama.cpp, Ollama y LM Studio, lo que acelera la experimentacion con interfaces de chat antes de comprometerse con un despliegue mayor.
- Evaluacion comparativa de niveles de cuantizacion: el repositorio ofrece mas de veinte variantes, lo que permite medir empiricamente el impacto de la precision en tareas concretas antes de elegir un nivel para produccion.
- Inferencia en CPU para entornos sin GPU: las variantes IQ2 e IQ3 reducen el peso a unos pocos gigabytes, posibilitando ejecucion en portatiles o servidores sin acelerador, a costa de cierta perdida de calidad.
- Investigacion sobre cuantizacion con imatrix: util como referencia para estudiar como afecta la matriz de importancia a la fidelidad en modelos de ~5B parametros.
- Integracion en pipelines de generacion de texto por lotes: mediante llama.cpp server o wrappers compatibles con la API de Hugging Face (tag `endpoints_compatible`), para tareas de resumen, clasificacion o extraccion sobre volumenes moderados de documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano del modelo de ~5,3B parametros):
  - IQ1_S / IQ2_XXS: en torno a 2-3 GB.
  - Q3_K_M / IQ3_M: en torno a 3-4 GB.
  - Q4_K_M / IQ4_XS: en torno a 4-5 GB.
  - Q5_K_M: en torno a 5-6 GB.
  - Q6_K: en torno a 6-7 GB.
  - Nota: estas cifras son estimaciones basadas en el tamano de parametros; no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para escenarios de mayor concurrencia. Cualquier GPU con 6 GB o mas puede ejecutar las variantes Q4.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 6 GB o mas para cuantizaciones Q4; las variantes IQ2 e IQ3 caben en GPUs de 4 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python, servidores compatibles con la API de Hugging Face (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan conversion a safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus alternativas directas en la informacion proporcionada. Como referencia estructural, se compara con modelos de tamano similar del ecosistema abierto:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| gemma-4-E2B-pro-40L (este, via GGUF) | 5,29B | no disponible | no disponible | GGUF |
| Qwen2.5-7B-Instruct | 7,6B | 32k | Apache 2.0 | safetensors, GGUF |
| Llama 3.1 8B Instruct | 8,0B | 128k | Llama 3.1 Community | safetensors, GGUF |
| Mistral 7B Instruct v0.3 | 7,2B | 32k | Apache 2.0 | safetensors, GGUF |

La comparacion de rendimiento no puede realizarse sin datos de benchmarks publicados para el modelo base.

## Limitaciones y advertencias

- Ausencia de licencia explicita: no se especifica la licencia del modelo base ni de las cuantizaciones, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar el repositorio `Firworks/gemma-4-E2B-pro-40L` antes de cualquier despliegue en produccion.
- Informacion de entrenamiento inexistente: sin datos sobre dataset, tokens, alineamiento o idiomas, no es posible evaluar sesgos conocidos ni el riesgo de alucinacion mas alla de lo esperable en modelos de su tamano.
- Perdida de calidad en cuantizaciones bajas: las variantes IQ1 e IQ2, aunque generadas con imatrix, degradan notablemente la coherencia y el razonamiento. No se recomienda su uso en tareas que requieran precision.
- Sin proyector multimodal: el flag `skip_mmproj` indica que estas cuantizaciones no incluyen capacidades de vision, aunque el modelo base las tuviera.
- Contexto desconocido: no se puede confirmar la ventana de contexto, lo que limita el diseno de aplicaciones que dependan de conversaciones largas o documentos extensos.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad, por lo que conviene verificar la integridad de los ficheros y comparar con el modelo original.
- Fecha de creacion futura (2026-12-09): los metadatos indican una fecha posterior a la actual, lo que puede reflejar un error de catalogacion o un artefacto de la plataforma; conviene tratar la procedencia con cautela.

## Enlaces

- Repositorio Hugging Face de las cuantizaciones: https://huggingface.co/mradermacher/gemma-4-E2B-pro-40L-i1-GGUF
- Modelo base: https://huggingface.co/Firworks/gemma-4-E2B-pro-40L
- llama.cpp (runtime compatible con GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
