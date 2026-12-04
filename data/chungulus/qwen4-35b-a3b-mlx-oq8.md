# Chungulus/Qwen4-35B-A3B-MLX-oQ8

## Resumen

Qwen4-35B-A3B-MLX-oQ8 es una cuantización de 8 bits del modelo Qwen4-35B-A3B, publicada por el usuario Chungulus en Hugging Face. Se trata de una conversión orientada específicamente al ecosistema MLX (el framework de Apple para ejecutar modelos en silicio de la serie M), realizada con la herramienta oMLX Streaming Quantizer. El modelo base es un transformer multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba), con una arquitectura presumiblemente MoE dado el sufijo A3B (3 mil millones de parámetros activos) y un total declarado de 35B en el nombre, aunque el inventario real de safetensors asciende a 56.823.261.843 parámetros.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware Apple mediante cuantización de 8 bits, conservando además la cabeza MTP (Multi-Token Prediction) nativa del modelo original. Esto habilita decodificación especulativa y aceleración de inferencia en Macs con memoria unificada, un nicho en el que las opciones de modelos multimodales cuantizados siguen siendo escasas.

La información pública disponible es muy limitada: el repositorio no incluye benchmarks, no declara idiomas soportados y no documenta los detalles de entrenamiento del modelo base. Esta ficha se limita por tanto a los datos verificables del repositorio y a las inferencias razonables a partir de la arquitectura declarada, marcando explícitamente como "no disponible" todo aquello que no se puede confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE) y cabeza MTP; detalles exactos no disponibles |
| Parametros totales | 56.823.261.843 (inventario safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (según el sufijo A3B del nombre; no confirmado en documentación) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8, precisión por tensor definida en la configuración del modelo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), cuantizado a 8 bits |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer multimodal que acepta entradas de imagen y texto, según el pipeline_tag image-text-to-text declarado en el repositorio. El sufijo A3B sugiere una arquitectura de mezcla de expertos con aproximadamente 3 mil millones de parámetros activos por token, aunque el total real registrado en safetensors (56,8B) difiere del valor de 35B que aparece en el nombre, lo que puede deberse a la inclusión de componentes adicionales como la torre de visión o la cabeza MTP en el recuento.

La conversión oQ8 realizada por Chungulus emplea el oMLX Streaming Quantizer, que aplica una precisión de 8 bits por tensor según la configuración del modelo, y conserva la cabeza MTP nativa. Esta cabeza habilita la predicción de múltiples tokens y puede aprovecharse para decodificación especulativa en el runtime oMLX con soporte de Qwen4. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional y multimodal: acepta pares imagen-texto como entrada y produce texto, según el pipeline declarado.
- Razonamiento y respuesta a instrucciones: capacidades presumibles del modelo base Qwen4, no documentadas en este repositorio.
- Decodificación especulativa mediante la cabeza MTP conservada, que acelera la generación en el runtime oMLX.
- Ejecución en hardware Apple Silicon a través de MLX, con pesos cuantizados a 8 bits.
- Capacidades multilingües: no disponibles en la información del repositorio.
- Soporte de tool calling y agentes: no documentado en este repositorio.

## Casos de uso

- Inferencia local en Macs de gama alta: un Mac Studio o MacBook Pro con memoria unificada de 64 GB o más puede cargar el modelo cuantizado a 8 bits y ejecutar conversaciones multimodales sin conexión a servicios en la nube, aprovechando el runtime MLX optimizado para silicio Apple.
- Prototipado de asistentes visuales: desarrolladores que necesiten probar flujos de image-text-to-text (descripción de imágenes, respuesta a preguntas sobre capturas) pueden usar este checkpoint en local antes de migrar a infraestructura de servidor.
- Investigación en decodificación especulativa: la conservación de la cabeza MTP permite experimentar con técnicas de predicción multi-token y medir su impacto en latencia dentro del ecosistema oMLX.
- Evaluación comparativa de cuantizaciones: sirve como referencia de calidad para comparar la versión oQ8 frente a otras cuantizaciones (4 bits, 6 bits) del mismo modelo base en tareas multimodales.
- Automatización de documentación con imágenes: procesamiento por lotes de capturas o diagramas en un equipo local para generar descripciones textuales, adecuado por la privacidad de no enviar datos a la nube.
- Docencia y demostraciones: al ser un modelo Apache 2.0 y ejecutable en hardware de consumo profesional, es apto para talleres sobre modelos multimodales sin depender de clústeres GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 62,1 GB, por lo que se recomienda un mínimo de 64 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto y el runtime.
- GPU recomendadas: chips Apple M2 Max, M2 Ultra, M3 Max, M3 Ultra y M4 Max con 64 GB o más de memoria unificada. No está diseñado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en configuraciones de Apple Silicon de gama alta; no es compatible con GPUs discretas convencionales (RTX 4090, etc.) sin reconversión de formato.
- Opciones de despliegue: runtime oMLX con soporte de Qwen4 (requerido para aprovechar la cabeza MTP); MLX estándar para carga de pesos; no compatible directamente con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-oQ8 (este) | 56,8B (3B activos) | no disponible | MLX safetensors 8 bits | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (3B activos) | no disponible | safetensors sin cuantizar | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX del mismo base | no disponible | no disponible | MLX 4/6 bits | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: el repositorio no documenta idiomas, contexto, benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Discrepancia en el recuento de parámetros: el nombre indica 35B pero el inventario safetensors registra 56,8B; conviene verificar la configuración antes de asumir requisitos de memoria.
- Dependencia de oMLX: la cabeza MTP solo se aprovecha con el runtime oMLX con soporte de Qwen4; otros runtimes MLX pueden cargar los pesos pero sin la aceleración asociada.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que cuantifiquen este riesgo en la versión cuantizada.
- Sesgos: no documentados en el repositorio; se heredan del modelo base Qwen4, cuyos sesgos no se detallan aquí.
- Licencia Apache 2.0: permite uso comercial y redistribución, pero exige conservar el aviso de licencia y no ofrece garantías; conviene revisar el archivo LICENSE del repositorio.
- Cuantización a 8 bits: puede degradar ligeramente la calidad frente al modelo base en tareas sensibles, aunque el impacto suele ser menor que en cuantizaciones de 4 bits.
- Sin descargas ni likes: el repositorio es reciente (creado en diciembre de 2026) y no ha sido validado por la comunidad, por lo que la fiabilidad de la conversión no está contrastada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-oQ8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base referenciada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
