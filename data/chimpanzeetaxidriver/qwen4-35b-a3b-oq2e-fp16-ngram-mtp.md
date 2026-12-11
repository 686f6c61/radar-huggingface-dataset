# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp es una cuantizacion de precision mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. Se trata de una variante del modelo base de Qwen (familia Qwen4) en formato MLX, pensada para ejecucion en hardware Apple Silicon, que combina pesos cuantizados a 2, 4 y 8 bits con secciones conservadas en FP16 y FP32. El resultado es un checkpoint de 56.823 millones de parametros logicos con un peso efectivo medio de 7,930 bits por parametro, lo que reduce el almacenamiento a unos 52,46 GiB frente a los aproximadamente 113 GB que ocuparia el modelo en FP16.

La particularidad principal de esta publicacion es que conserva la tabla de embeddings n-gram (PLE) a su precision original en lugar de cuantizarla, y ademas incluye las cabeceras MTP (multi-token prediction) actualizadas del modelo base. La tabla n-gram representa por si sola 20.480 millones de parametros y 38,15 GiB de almacenamiento, es decir, el 72,7 por ciento del peso del repositorio. El autor indica que, si se hace offload de la tabla n-gram a SSD, esta deberia ser la opcion de cuantizacion preferida en la mayoria de los casos.

El modelo es multimodal (pipeline image-text-to-text) y esta publicado bajo licencia Apache 2.0. La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion mixta poco comun (oQ de oMLX) aplicada a un modelo MoE multimodal con decodificacion especulativa mediante cabeceras MTP, un caso representativo de las estrategias actuales para desplegar modelos grandes en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con cabeceras MTP y tabla de embeddings n-gram (PLE) |
| Parametros totales | 56.823.261.843 (logicos, incluyendo tabla n-gram) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, 3B activos, pero no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit grupo 64, affine 4-bit grupo 64, affine 8-bit grupo 64 y 128, FP16, FP32; media efectiva de 7,930 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repositorio | 56,3 GB (52,456 GiB de tensores) |
| Parametros del modelo de lenguaje | 35,038B (13,086 GB) |
| Parametros de la tabla n-gram | 20,480B (40,961 GB) |
| Parametros de vision | 0,447B (1,786 GB) |
| Parametros de cabecera MTP | 0,859B (0,492 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, segun indican los tags del repositorio (qwen4_moe, image-text-to-text). La nomenclatura 35B-A3B sugiere 35 mil millones de parametros totales en el modelo de lenguaje y aproximadamente 3 mil millones activos por token, aunque la informacion proporcionada no detalla el numero de expertos ni la configuracion exacta del enrutador. El checkpoint incluye un codificador de vision de 0,447B de parametros y cabeceras MTP (multi-token prediction) de 0,859B, actualizadas respecto a la version original del modelo base.

La innovacion tecnica mas destacable es la estrategia de cuantizacion mixta aplicada con oQ (oMLX v0.8.6rc1). La distribucion de precision asigna 2 bits (grupo 64) al 56,7 por ciento de los pesos logicos, 8 bits al 4,7 por ciento, FP16 al 36,1 por ciento (que corresponde casi integramente a la tabla n-gram) y FP32 al 0,8 por ciento. La tabla de embeddings n-gram se mantiene intacta en su precision original, decision justificada por el autor porque permite hacer offload a SSD sin degradar la calidad de las predicciones n-gram. Las cabeceras MTP habilitan decodificacion especulativa en el propio modelo, lo que puede acelerar la generacion en MLX. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), con un codificador de vision de 0,447B de parametros.
- Decodificacion especulativa mediante cabeceras MTP integradas, que permiten proponer varios tokens por paso.
- Prediccion asistida por tabla de embeddings n-gram (PLE), conservada en precision original.
- Capacidades de codigo y matematicas: no disponible en detalle, aunque son esperables en la familia Qwen4.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio no especifica lenguas.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar un modelo MoE multimodal de 35B (3B activos) en equipos Mac con memoria unificada suficiente, algo inviable con el checkpoint FP16 de aproximadamente 113 GB.
- Despliegue con offload de la tabla n-gram a SSD: dado que la tabla PLE ocupa 38,15 GiB, cargarla bajo demanda desde disco libera memoria para el modelo de lenguaje y el codificador de vision, permitiendo ajustar el uso de RAM al hardware disponible.
- Prototipado de asistentes multimodales: la combinacion de vision y texto permite construir demos de descripcion de imagenes, respuesta a preguntas sobre capturas o extraccion de informacion de documentos escaneados en un entorno local.
- Evaluacion de tecnicas de cuantizacion: investigadores interesados en precision mixta pueden usar este checkpoint como referencia para medir la degradacion de calidad de la cuantizacion 2-bit frente a FP16 en un MoE multimodal.
- Generacion acelerada con decodificacion especulativa: las cabeceras MTP permiten experimentar con decodificacion multi-token en MLX y medir ganancias de throughput frente a decodificacion autoregresiva clasica.
- Investigacion sobre embeddings n-gram: la conservacion de la tabla PLE en FP16 facilita estudiar el impacto de las predicciones n-gram en la calidad de generacion sin el ruido introducido por la cuantizacion.
- Entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion sin las restricciones de otras licencias de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 52,456 GiB para cargar el checkpoint completo en memoria; con offload de la tabla n-gram a SSD, la parte residente en memoria se reduce a unos 14,3 GiB (modelo de lenguaje, vision y cabeceras MTP).
- Hardware objetivo: equipos Apple Silicon con MLX; el formato safetensors MLX no es compatible directamente con CUDA sin conversion.
- Memoria unificada recomendada: 64 GB o superior para carga completa; 24-32 GB si se hace offload de la tabla n-gram.
- GPU CUDA: no disponible de forma nativa; requeriria conversion a otro formato (por ejemplo GGUF o pesos estandar) no documentada en la informacion proporcionada.
- Consumer GPU: no aplicable en su formato actual; en Apple Silicon, los chips M2 Pro/Max, M3 Pro/Max y M4 Pro/Max con 32 GB o mas son los candidatos razonables.
- Opciones de despliegue: libreria MLX y oMLX (oQ); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles. La presencia de cabeceras MTP sugiere mejoras en velocidad de decodificacion, pero no se aportan cifras.
- Requisito adicional: el modelo necesita Trust Remote Code activado, ya que el tokenizador y el renderizado de chat ejecutan codigo Python incluido en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp | 56,823B logicos (35,038B LM) | no disponible | safetensors MLX | Apache 2.0 | Cuantizacion mixta 2/4/8/16/32 bits, tabla n-gram en FP16, cabeceras MTP |
| Qwen/Qwen4-35B-A3B (base) | 35B LM + vision + MTP (no disponible el desglose exacto) | no disponible | safetensors | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | No se dispone de informacion sobre alternativas comparables |

No se dispone de datos de rendimiento del modelo base ni de otras cuantizaciones en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita el codigo antes de cargarlo.
- Cuantizacion agresiva a 2 bits en el 56,7 por ciento de los pesos: es esperable cierta degradacion de calidad frente al modelo base en FP16, aunque no se aportan metricas que la cuantifiquen.
- Tamano efectivo elevado: 52,456 GiB de tensores hacen inviable la carga completa en la mayoria de equipos de consumo sin offload de la tabla n-gram.
- Dependencia de Apple Silicon: el formato MLX limita el uso a hardware Apple; no hay ruta de despliegue documentada para CUDA.
- Idiomas soportados no especificados: no se puede garantizar un rendimiento multilingue concreto sin consultar la model card del modelo base.
- Contexto no documentado: se desconoce la longitud maxima de contexto, lo que dificulta dimensionar casos de uso con documentos largos.
- Riesgo de alucinacion: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad para esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; deben asumirse los del modelo base.
- Licencia Apache 2.0: permisiva para uso comercial, pero el aviso de Trust Remote Code y la procedencia de un autor individual (no oficial de Qwen) aconsejan verificar la integridad del checkpoint antes de usarlo en produccion.
- Sin descargas ni likes en el momento de la ficha: no hay evidencia de comunidad que valide la calidad de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-ngram-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de las cabeceras MTP actualizadas: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
