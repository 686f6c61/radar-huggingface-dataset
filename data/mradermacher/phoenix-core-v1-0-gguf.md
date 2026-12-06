# mradermacher/phoenix-core-v1.0-GGUF

## Resumen

phoenix-core-v1.0-GGUF es una colección de cuantizaciones GGUF del modelo base hihellofine/phoenix-core-v1.0, publicada por mradermacher, un conocido generador de cuantizaciones de la comunidad de Hugging Face. El modelo base cuenta con 11.766.034.176 parámetros (aproximadamente 11,8 mil millones) según los datos reales de safetensors, lo que lo sitúa en la categoría de modelos de tamaño medio, adecuado para despliegue en hardware de gama alta de consumo y en GPUs profesionales.

El repositorio incluye cuantizaciones estáticas que van desde Q2_K (4,9 GB) hasta Q8_0 (12,6 GB), además de suplementos multimodales mmproj en Q8_0 y f16, lo que indica que el modelo base incorpora capacidades de visión. La información disponible sobre el modelo base es muy limitada: la model card del repositorio GGUF no documenta arquitectura, datos de entrenamiento, benchmarks ni licencia, y el modelo solo declara soporte para inglés.

La relevancia de esta ficha radica en que permite evaluar rápidamente las opciones de cuantización disponibles y el hardware necesario, aunque el desconocimiento de la licencia y de las capacidades exactas del modelo base limita su adopción en entornos de producción sin una verificación adicional del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, sin detallar) |
| Parametros totales | 11.766.034.176 (11,8 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base hihellofine/phoenix-core-v1.0 en la documentación proporcionada. El recuento de parámetros (11,8 B) y la presencia de suplementos multimodales mmproj sugieren un transformer multimodal con un codificador visual, pero no se confirma ni el tipo de atención, ni la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

El repositorio GGUF es una cuantización estática generada con herramientas de la familia llama.cpp. La model card indica que no se han publicado cuantizaciones ponderadas con imatrix para este modelo, y que las cuantizaciones son estáticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se detalla el número de tokens de entrenamiento ni la composición del corpus.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Capacidades multimodales: la presencia de archivos mmproj-Q8_0 y mmproj-f16 indica soporte de entrada de imágenes en el modelo base.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional en inglés: con la cuantización Q4_K_M (7,4 GB) el modelo cabe en GPUs de consumo con 8-12 GB de VRAM, lo que permite ejecutar un chatbot privado sin conexión a servicios externos.
- Prototipado de aplicaciones multimodales: los suplementos mmproj permiten combinar el modelo con un codificador visual para tareas de descripción de imágenes o respuesta a preguntas sobre imágenes, siempre que se verifique el soporte en llama.cpp.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (de Q2_K a Q8_0) que permite medir el impacto de la compresión en la calidad de salida para un modelo de 11,8 B.
- Investigación sobre eficiencia de inferencia: útil para estudiar el equilibrio entre tamaño de archivo, velocidad y perplejidad en GPUs de gama media.
- Fine-tuning posterior sobre el modelo base: al estar disponible el modelo original en safetensors, se puede partir de él para ajuste supervisado y luego cuantizar a GGUF para despliegue.
- Entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles.
- Pruebas de integración en pipelines de CI: la cuantización Q2_K (4,9 GB) permite incluir el modelo en entornos de test con recursos limitados, aunque con menor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, con overhead de contexto):
  - Q2_K: ~5-6 GB
  - Q3_K_M: ~7 GB
  - IQ4_XS: ~7,5 GB
  - Q4_K_M: ~8-9 GB
  - Q5_K_M: ~9,5-10,5 GB
  - Q6_K: ~11-12 GB
  - Q8_0: ~14-15 GB
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4070 Ti / 4080 para Q5-Q6; RTX 4090 o A100/H100 para Q8_0 y para mayor contexto.
- Cabe en GPU de consumo: sí, desde Q2_K hasta Q6_K en GPUs de 8-12 GB; Q8_0 requiere 16 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). Para el modelo base en safetensors, vLLM o TGI si la arquitectura es compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base, por lo que la comparación se limita a parámetros y formato.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| phoenix-core-v1.0 (este) | 11,8 B | no disponible | no disponible | GGUF / safetensors |
| Llama 3.1 8B | 8 B | 128k | Llama 3.1 Community | safetensors / GGUF |
| Mistral 7B v0.3 | 7,2 B | 32k | Apache 2.0 | safetensors / GGUF |
| Qwen2.5 14B | 14,7 B | 128k | Apache 2.0 (mayoría de variantes) | safetensors / GGUF |

La comparación de rendimiento no es posible sin benchmarks publicados del modelo base.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del modelo base hihellofine/phoenix-core-v1.0 antes de cualquier despliegue en producción.
- Idiomas: solo se declara inglés, por lo que el rendimiento en castellano no está garantizado.
- Contexto desconocido: no se documenta la longitud de ventana, lo que impide planificar aplicaciones con contexto largo.
- Riesgo de alucinación: no evaluado; sin benchmarks ni model card detallada no hay evidencia sobre su fiabilidad.
- Capacidades multimodales no confirmadas en detalle: la presencia de mmproj sugiere visión, pero no se documenta el codificador ni el formato de entrada.
- Repositorio con muy poca tracción (4 descargas, 1 like) y sin cuantizaciones imatrix, lo que puede indicar menor optimización de calidad frente a cuantizaciones ponderadas.
- Al ser una cuantización de la comunidad, la calidad puede diferir de la del modelo base; conviene validar con el modelo original en safetensors.
- No se documentan sesgos conocidos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/phoenix-core-v1.0-GGUF
- Modelo base: https://huggingface.co/hihellofine/phoenix-core-v1.0
- Página de descargas del autor: https://hf.tst.eu/model#phoenix-core-v1.0-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Gráfico de perplejidad por cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
