# Chungulus/Qwen4-35B-A3B-Uncensored-IMATRIX-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-IMATRIX-GGUF es una colección de cuantizaciones GGUF con matriz de importancia (imatrix) generadas por el usuario Chungulus a partir del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored. El modelo base se presenta como una variante "sin censura" de la familia Qwen4, con una arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token (según la nomenclatura A3B), lo que lo sitúa en la categoría de modelos eficientes en inferencia pese a su tamaño total.

El pipeline declarado es image-text-to-text, por lo que el modelo base incorpora capacidades multimodales de visión además de generación de texto. Esta publicación concreta no es un modelo nuevo: es un empaquetado de pesos cuantizados en formato GGUF para su ejecución con llama.cpp, con distintos niveles de compresión (IQ2_XXS, IQ2_XS, IQ3_XXS, IQ3_XS, IQ3_M) pensados para reducir los requisitos de memoria frente a los pesos originales en BF16.

La relevancia de esta ficha es doble: por un lado, documenta un caso real de cuantización imatrix con separación de ficheros PLE (projection language embeddings) y cabezas MTP (multi-token prediction); por otro, advierte de que el modelo es una variante no oficial, sin benchmarks publicados y con muy poca tracción (0 descargas, 0 likes en el momento de la consulta). El dato de parámetros en safetensors (97.310.637) no es coherente con el nombre del modelo (35B-A3B) ni con el tamaño del repositorio (126,5 GB), por lo que debe tratarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con capacidades multimodales (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 35B según nomenclatura del nombre; el campo safetensors del repo indica 97.310.637 (dato inconsistente, tratar con cautela) |
| Parámetros activos | 3B (según nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, IQ3_XXS, IQ3_XS, IQ3_M (imatrix); incluye proyector de visión F16, target Q4_K_M y cabeza MTP Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multishard, 11 shards por cuantización) + ficheros PLE separados (Q4_0 o IQ4_NL según cuantización) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 35B de parámetros totales y 3B activos, según la convención de nombres Qwen (A3B = active 3B). La publicación incluye un proyector de visión en F16, lo que confirma el pipeline multimodal image-text-to-text, y una cabeza MTP (multi-token prediction) cuantizada a Q8_0, un componente típico de las arquitecturas recientes orientadas a decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

La innovación técnica de esta publicación es el proceso de cuantización con matriz de importancia (imatrix) mediante llama.cpp. El autor proporciona el SHA-256 de la matriz de calibración (`d92de10e...a5df`) y conserva en BF16 los tensores que requieren una estadística de importancia y no la tienen, lo que reduce la degradación en capas sensibles. Además, separa los ficheros PLE (projection language embeddings) del resto de shards, un patrón de empaquetado que permite cargar el modelo con `llama-cli -m` indicando el fichero PLE mediante `--shard`.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con proyector de visión incluido en F16.
- Generación de código y matemáticas: capacidad esperable en la familia Qwen, aunque no verificada con benchmarks en esta publicación.
- Decodificación multi-token mediante cabeza MTP cuantizada a Q8_0, orientada a acelerar la inferencia especulativa.
- Ejecución local con llama.cpp y ecosistema GGUF (Ollama, LM Studio, servidores compatibles).
- Variante "uncensored": el modelo base está ajustado para reducir rechazos, lo que amplía el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de consumo: las cuantizaciones IQ2/IQ3 permiten cargar un MoE de 35B totales en equipos con 24-48 GB de VRAM o incluso en configuraciones con memoria unificada, aprovechando que solo 3B de parámetros se activan por token.
- Procesamiento de documentos con imagen: el proyector de visión F16 permite tareas de OCR, descripción de figuras y extracción de información de capturas o escaneos en pipelines locales.
- Generación de código en entornos aislados: al ejecutarse con llama.cpp sin dependencias de API externa, encaja en flujos de autocompletado y revisión de código donde la privacidad es requisito.
- Investigación sobre cuantización: el repositorio sirve como referencia para estudiar el impacto de imatrix y de la separación de ficheros PLE en la calidad de modelos MoE multimodales.
- Experimentación con decodificación especulativa: la cabeza MTP Q8_0 incluida permite probar técnicas de predicción multi-token en llama.cpp.
- Despliegue de asistentes sin filtros para investigación en seguridad: la variante uncensored es útil para estudiar comportamientos del modelo ante prompts sensibles en entornos controlados, nunca en producción orientada a usuarios finales.
- Prototipado multimodal offline: combinación de texto e imagen en aplicaciones de escritorio o edge sin conexión a servicios cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: un MoE de 35B totales en IQ2_XXS ocupa aproximadamente 9-11 GB de pesos, más overhead de contexto y proyector de visión; en IQ3_M se sitúa en torno a 15-17 GB. Estas cifras son estimaciones a partir del tamaño típico de dichas cuantizaciones y no están verificadas en la model card.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para IQ3_M con contexto moderado; A100 40/80 GB o H100 para contextos largos y mayor comodidad; configuraciones multi-GPU para los shards completos.
- GPU de consumo: sí, cabe en RTX 4090 y potencialmente en GPUs de 16 GB con IQ2_XXS y contexto reducido; también en equipos Apple Silicon con memoria unificada de 32 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y LM Studio (con importación manual de GGUF multishard), así como servidores compatibles con llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se recomiendan sin conversión.
- Latencia y throughput: no disponibles. Al activar solo 3B de parámetros por token, el throughput debería ser notablemente superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-IMATRIX-GGUF (esta ficha) | 35B (MoE) | 3B | no disponible | Apache 2.0 | GGUF imatrix | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B (MoE) | 3B | no disponible | Apache 2.0 | safetensors/BF16 | Hugging Face |
| Modelos Qwen MoE oficiales de tamaño comparable | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Variante no oficial: no está publicada por el equipo Qwen ni por OpenUncensored; es una cuantización de terceros sin validación externa.
- Sin benchmarks: no hay evidencia publicada de la degradación de calidad introducida por cada nivel de cuantización.
- Inconsistencia de datos: el campo de parámetros en safetensors (97.310.637) no cuadra con el nombre del modelo ni con el tamaño del repositorio (126,5 GB); conviene verificar los pesos antes de usarlos en producción.
- Modelo "uncensored": el ajuste para reducir rechazos aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no es apto para aplicaciones orientadas a usuarios finales sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta publicación.
- Idiomas y contexto: no documentados; no se puede garantizar un comportamiento multilingüe ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre el modelo base ni sobre la cadena de responsabilidad.
- Empaquetado multishard: requiere cargar el primer shard y pasar el fichero PLE con `--shard`; un uso incorrecto provoca errores de carga.
- Tracción nula: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado su funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-Uncensored-IMATRIX-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Referencia de la revisión de llama.cpp usada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
