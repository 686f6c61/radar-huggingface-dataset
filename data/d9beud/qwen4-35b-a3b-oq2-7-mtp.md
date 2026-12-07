# d9beuD/Qwen4-35B-A3B-oQ2.7-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7-mtp es una cuantizacion MLX del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario d9beuD. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada de imagen y texto, comprimido mediante la tecnica de cuantizacion de precision mixta oQ (oMLX v0.8.5) hasta un tamano efectivo de aproximadamente 4,01 bits por peso y 28 GB en disco.

El objetivo del modelo es hacer viable la inferencia local del checkpoint original en hardware Apple Silicon con memoria unificada limitada, preservando componentes criticos como el cabezal de prediccion multi-token (MTP), el codificador de vision y la tabla de embeddings N-gram. La cuantizacion asigna distintos anchos de bit segun la sensibilidad de cada capa: un 40,0% de los parametros quedan en 2 bits, un 37,8% en 4 bits, un 17,1% en 3 bits y un 5,1% en 8 bits.

Es relevante ahora porque el checkpoint base no cabe en memoria en equipos de 128 GB y porque el ecosistema MLX carece todavia de soporte nativo para la arquitectura qwen4_moe en mlx-lm o mlx-vlm, de modo que esta publicacion ofrece una via concreta para ejecutar el modelo en Macs de 48 GB o mas mediante oMLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe), con cabezal MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, pero la model card no detalla el numero exacto) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 2.7, precision mixta; 2 bits por defecto, grupo 64 (algunos modulos con 32 o 128); efectivo ~4,01 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad de procesamiento conjunto de imagen y texto (pipeline image-text-to-text). Incluye un cabezal de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, pensado para decodificacion especulativa, y una tabla de embeddings N-gram. Esta version cuantizada conserva tanto el codificador de vision como el cabezal MTP y emplea el tokenizador oficial Qwen4 con codificacion de chat personalizada.

La cuantizacion se realizo con oQ (oMLX v0.8.5) en modo de precision mixta. El mapa de sensibilidad por capa se midio sobre el checkpoint d9beuD/Qwen4-35B-A3B-oQ4e-mtp con 128 muestras de 256 tokens del conjunto de calibracion `code_multilingual`, en lugar de sobre el checkpoint bf16 completo, que no cabe en memoria en un Mac de 128 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo de gran escala (56,8 mil millones de parametros totales).
- Procesamiento de imagen y texto de forma conjunta, gracias al codificador de vision incluido.
- Decodificacion especulativa mediante el cabezal MTP preservado, que acelera la generacion en oMLX.
- Uso de tabla de embeddings N-gram incluida en el checkpoint.
- Compatibilidad con la plantilla de chat y el tokenizador oficiales de Qwen4, incluida la codificacion de chat personalizada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac: el modelo permite ejecutar un MoE multimodal de 56,8 mil millones de parametros en un Apple Silicon con 48 GB o mas de memoria unificada, algo imposible con el checkpoint bf16 original.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, sirve para construir demos locales de descripcion de imagenes, respuesta a preguntas visuales o analisis de documentos escaneados sin depender de la nube.
- Desarrollo y pruebas de pipelines de cuantizacion: util como referencia para evaluar el impacto de la precision mixta oQ (2,7) frente al checkpoint completo en tareas de codigo, dado que la calibracion se hizo con el conjunto `code_multilingual`.
- Evaluacion de decodificacion especulativa: el cabezal MTP preservado permite medir en oMLX la ganancia de throughput de la prediccion multi-token frente a la decodificacion autoregresiva clasica.
- Investigacion sobre sensibilidad de capas: el reparto de bits (40,0% en 2 bits, 37,8% en 4 bits, 17,1% en 3 bits, 5,1% en 8 bits) ofrece un caso de estudio para analizar que modulos toleran mayor compresion en arquitecturas MoE multimodales.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local sobre MLX, es adecuado para procesar texto e imagenes sensibles sin salida de datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 28 GB solo para los pesos; se recomienda un Mac con mas de 28 GB de memoria unificada, por ejemplo 48 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior; no se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX safetensors.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (48 GB o mas); no hay datos sobre GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX v0.8.5 o posterior, que sirve qwen4_moe mediante su motor Qwen4 (texto, entrada de imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan todavia esta arquitectura.
- Carga del tokenizador: requiere `trust_remote_code=True` para ejecutar el codigo Python del tokenizador Qwen4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7-mtp (este) | 56,8 mil millones totales | no disponible | oQ 2.7, ~4,01 bits efectivos, 28 GB | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones totales | no disponible | bf16 | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ2.7h-mtp | 56,8 mil millones totales | no disponible | oQ 2.7 con rotacion Hadamard, mismo tamano | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ4e-mtp | 56,8 mil millones totales | no disponible | oQ 4e (mayor precision) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a ~4,01 bits efectivos, con un 40,0% de los parametros en 2 bits, puede degradar la calidad frente al checkpoint bf16 original; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El mapa de sensibilidad se midio sobre un checkpoint ya cuantizado (oQ4e) y no sobre el modelo bf16 completo, lo que puede introducir desviaciones en la asignacion de bits.
- No funciona con mlx-lm ni mlx-vlm estandar; requiere oMLX v0.8.5 o superior y, por tanto, queda restringido al ecosistema Apple Silicon.
- Necesita `trust_remote_code=True` para cargar el tokenizador personalizado, lo que implica ejecutar codigo Python del repositorio.
- El directorio `tokenizer-compat/` solo ofrece compatibilidad retrocedida mediante plantilla Jinja y tokenizador rapido; no sustituye al codificador Python oficial.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y no se detallan restricciones adicionales.
- El repositorio tiene 100 descargas y 0 likes, por lo que no cuenta con validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version con rotacion Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7h-mtp
- Checkpoint usado para el mapa de sensibilidad: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Documentacion del tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp/blob/main/README-tokenizer.md
- Directorio de compatibilidad de tokenizador: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp/tree/main/tokenizer-compat
- Licencia: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp/blob/main/LICENSE
