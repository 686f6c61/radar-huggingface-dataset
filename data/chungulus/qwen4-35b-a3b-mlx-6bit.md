# Chungulus/Qwen4-35B-A3B-MLX-6bit

## Resumen

Qwen4-35B-A3B-MLX-6bit es una conversion cuantizada a 6 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). El autor de esta conversion es el usuario Chungulus, que publica el paquete listo para su uso en hardware Apple Silicon mediante la libreria MLX-VLM. El modelo base es un Mixture-of-Experts (MoE) con atencion sobre texto e imagen, orientado a tareas de razonamiento, generacion de codigo y comprension visual.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano (casi 56.000 millones de parametros totales, segun los safetensors) en equipos con memoria unificada, algo impracticable con los pesos en precision completa. La cuantizacion a 6 bits reduce el peso del repositorio a 47,7 GB e incorpora el codificador de vision y el drafter MTP nativo para decodificacion especulativa.

Al tratarse de una conversion y no de un modelo entrenado desde cero, las capacidades, sesgos y limitaciones heredan las del checkpoint original Qwen/Qwen4-35B-A3B. La informacion publica disponible sobre el modelo base en esta ficha es limitada, por lo que varios datos tecnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, con codificador de vision y drafter MTP |
| Parametros totales | 55.964.637.075 (segun safetensors) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); ajustes registrados en `config.json` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con capacidades multimodales (pipeline image-text-to-text), lo que implica un codificador de vision acoplado al tronco de lenguaje. La conversion mantiene dicho codificador y anade el drafter MTP nativo en el directorio `mtp-drafter/`, pensado para decodificacion especulativa y reduccion de latencia en inferencia.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La conversion a 6 bits se limita a transformar los pesos originales; no introduce reentrenamiento ni ajuste fino. El tokenizador proviene del checkpoint fuente fijado y requiere el Python del repositorio original.

## Capacidades

- Generacion de texto y razonamiento multi-turno en conversaciones.
- Comprension de imagen y texto combinados (image-text-to-text), incluyendo descripcion y respuesta sobre contenido visual.
- Generacion de codigo y resolucion de problemas matematicos, heredadas del modelo base.
- Decodificacion especulativa mediante el drafter MTP incluido, orientada a mejorar el throughput.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el paquete MLX permite ejecutar un modelo de vision-lenguaje en un Mac con memoria unificada suficiente, sin depender de la nube.
- Analisis de documentos con imagenes: el modelo puede responder preguntas sobre capturas, diagramas o tablas escaneadas combinando el codificador de vision con el tronco de lenguaje.
- Generacion de codigo en estaciones de trabajo: al ser una conversion fiel del modelo base, conserva la capacidad de generar y explicar codigo, integrable en editores o scripts locales.
- Prototipado de agentes conversacionales: la ventana de contexto (no disponible) y el soporte conversacional permiten construir dialogos multi-turno para pruebas internas.
- Investigacion sobre cuantizacion: sirve como referencia para comparar el comportamiento de un MoE multimodal a 6 bits frente a los pesos originales.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse localmente, los datos de imagen y texto no salen del dispositivo, adecuado para prototipos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 47,7 GB en 6 bits; se recomienda al menos 64 GB de memoria unificada para cargar los pesos con margen para el contexto y el codificador de vision.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4 con memoria unificada alta); no esta pensado para GPUs CUDA por el formato MLX.
- Cabe en GPU de consumo: si, en configuraciones de Apple Silicon con 64 GB o mas de memoria unificada; no es viable en GPUs de consumo con 24 GB.
- Opciones de despliegue: MLX-VLM con soporte Qwen4 (rama indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; el drafter MTP puede reducir la latencia de decodificacion, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit (este) | 55.964.637.075 | no disponible | Apache 2.0 | MLX safetensors 6 bits | Conversion para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | safetensors originales | Pesos sin cuantizar, mayor requisito de memoria |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion |

## Limitaciones y advertencias

- Al ser una cuantizacion a 6 bits, puede presentar una ligera perdida de calidad frente a los pesos originales, especialmente en tareas de precision como matematicas o codigo.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas de esta conversion.
- Sesgos conocidos: no documentados en la informacion disponible, pero heredados del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y los terminos del `LICENSE` incluido.
- Dependencia de una rama concreta de MLX-VLM con soporte Qwen4; versiones sin ese soporte pueden fallar.
- El paquete esta pensado para hardware Apple Silicon; no es portable directamente a CUDA sin reconversion.
- El modelo registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision fijada del checkpoint fuente: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- MLX-VLM con soporte Qwen4: https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
