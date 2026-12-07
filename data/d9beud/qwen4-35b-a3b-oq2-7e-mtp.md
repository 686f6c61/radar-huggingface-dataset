# d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp

## Resumen

Qwen4-35B-A3B-oQ2.7e-mtp es una cuantizacion de tipo MLX del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5), que aplica cuantizacion de precision mixta ponderada por matriz de importancia (imatrix). El resultado es un modelo de aproximadamente 4,01 bits efectivos por peso que ocupa unos 28 GB, pensado para ejecutarse en Macs con memoria unificada suficiente (48 GB o mas).

El modelo base es multimodal (pipeline image-text-to-text) y conserva la cabeza de prediccion multi-token (MTP), lo que permite decodificacion especulativa, ademas del encoder de vision y la tabla de embeddings N-gram. La cuantizacion mantiene el tokenizador oficial de Qwen4 con codigo personalizado, por lo que requiere `trust_remote_code=True` al cargarse.

Su relevancia actual radica en que permite desplegar un MoE de gran tamano en hardware de consumo Apple Silicon con una perdida de calidad controlada: el 5,1% de los parametros se mantiene a 8 bits, el 37,8% a 4 bits, el 17,1% a 3 bits y el 40,0% a 2 bits, asignando mayor precision a las capas mas sensibles segun el mapa de sensibilidad medido sobre el checkpoint bf16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen4_moe`), multimodal con encoder de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (56,8 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero el dato exacto de activos no figura en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX oQ 2.7 (precision mixta: 8/4/3/2 bits, grupo 64 por defecto, algunos modulos 32 o 128; ~4,01 bits efectivos por peso) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 para pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atencion estandar, encoder de vision integrado y una cabeza de prediccion multi-token (MTP) de una capa oculta (`mtp_num_hidden_layers: 1`), que habilita decodificacion especulativa. La cuantizacion conserva tanto el encoder de vision como la tabla de embeddings N-gram y el tokenizador oficial de Qwen4 con su plantilla de chat.

El proceso de cuantizacion oQe utiliza una matriz de importancia calculada sobre un conjunto de calibracion llamado `oqe_code_multilingual` (1.024 muestras de 512 tokens, con muestreo adaptativo de 128 a 1.024 muestras en 8 rondas). La recoleccion se hizo capa a capa directamente desde el checkpoint bf16, sin modelo proxy. Se activaron 31.476 de los 31.488 expertos enrutados (99,96%); los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar. El mapa de sensibilidad por capa tambien se midio sobre el checkpoint bf16 original. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala.
- Entrada de imagen (pipeline image-text-to-text) gracias al encoder de vision incluido.
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion (el conjunto de calibracion es multilingue de codigo, pero no se detallan los idiomas soportados).
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el modelo cabe en un Mac con 48 GB de memoria unificada y permite ejecutar un MoE multimodal sin GPU dedicada, usando oMLX v0.8.5 o superior.
- Asistentes de codigo en local: el conjunto de calibracion `oqe_code_multilingual` prioriza la precision en capas relevantes para codigo, lo que lo hace adecuado para autocompletado y generacion en entornos de desarrollo sin conexion.
- Analisis de imagenes con descripcion textual: al conservar el encoder de vision, puede procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas.
- Prototipado de agentes multimodales: la cabeza MTP permite decodificacion especulativa, reduciendo latencia en flujos interactivos de varios pasos.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de la precision mixta ponderada por imatrix frente a la cuantizacion uniforme (existen variantes oQ y oQh comparables).
- Despliegue en estaciones de trabajo sin GPU: con 28 GB de pesos, encaja en equipos con memoria unificada amplia para tareas de generacion de texto e imagen a texto.
- Evaluacion comparativa de tecnicas de cuantizacion: las variantes oQ2.7, oQ2.7e y oQ2.7h permiten medir el efecto de la matriz de importancia y de la rotacion de Hadamard sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: unos 28 GB de pesos; se necesita un Mac con mas de 28 GB de memoria unificada (por ejemplo, 48 GB).
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon.
- Cabe en consumer GPU: no en el sentido habitual (NVIDIA/AMD); requiere Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: oMLX v0.8.5 o superior (motor Qwen4 con texto, imagen y decodificacion especulativa MTP). `mlx-lm` y `mlx-vlm` estandar no soportan esta arquitectura todavia.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.7e-mtp (este) | 56,8 mil millones | no disponible | MLX oQ 2.7 (~4,01 bits efectivos, 28 GB) | Apache 2.0 | Hugging Face, requiere oMLX |
| d9beuD/Qwen4-35B-A3B-oQ2.7-mtp | 56,8 mil millones (base) | no disponible | MLX oQ 2.7 estandar | Apache 2.0 | Hugging Face |
| d9beuD/Qwen4-35B-A3B-oQ2.7h-mtp | 56,8 mil millones (base) | no disponible | MLX oQ 2.7 con rotacion de Hadamard | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 56,8 mil millones | no disponible | bf16 sin cuantizar | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion a ~4,01 bits efectivos introduce perdida de calidad respecto al modelo bf16; el 40% de los parametros queda a 2 bits.
- Requiere oMLX v0.8.5 o superior; `mlx-lm` y `mlx-vlm` estandar no soportan la arquitectura `qwen4_moe`.
- El tokenizador usa codigo personalizado y exige `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- Solo funciona en Apple Silicon con memoria unificada superior a 28 GB (recomendado 48 GB); no es desplegable en GPU NVIDIA/AMD con los formatos habituales.
- Los 12 expertos sin tokens de calibracion usan cuantizacion oQ estandar, lo que puede degradar su comportamiento en dominios poco representados.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene revisar los terminos del modelo Qwen4 original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ estandar: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7-mtp
- Variante oQh con rotacion de Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.7h-mtp
- Herramienta oQe / oMLX: https://github.com/jundot/omlx
