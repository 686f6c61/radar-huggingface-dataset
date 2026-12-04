# d9beuD/Qwen4-35B-A3B-oQ2.5e-mtp

## Resumen

Qwen4-35B-A3B-oQ2.5e-mtp es una cuantizacion en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario d9beuD mediante la herramienta oQe (oMLX v0.8.5) con cuantizacion de precision mixta ponderada por matriz de importancia. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 35B parametros nominales y 3B activos por token, orientado a tareas image-text-to-text, es decir, comprension conjunta de imagenes y texto.

El resultado es un artefacto de aproximadamente 28 GB que combina pesos en 2, 3, 4 y 8 bits (con un promedio efectivo de ~3.92 bits por peso) preservando el cabezal de prediccion multi-token (MTP) y el codificador de vision del modelo original. Esta pensado para ejecutarse en Macs con memoria unificada suficiente (48 GB o mas) a traves de oMLX v0.8.5, ya que las librerias estandar mlx-lm y mlx-vlm todavia no soportan la arquitectura qwen4_moe.

La relevancia de esta ficha es doble: por un lado documenta un caso real de cuantizacion agresiva de un MoE multimodal con preservacion de MTP para decodificacion especulativa; por otro, sirve como referencia de las limitaciones practicas (dependencia de un runtime concreto, tokenizer con codigo remoto, ausencia de benchmarks publicados) que un desarrollador debe asumir antes de desplegar este tipo de artefactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (tipo qwen4_moe), con codificador de vision y cabezal MTP |
| Parametros totales | 56.823.261.843 (~56,8B en safetensors; el nombre comercial indica 35B-A3B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX mixed-precision: 2-bit (49,5%), 4-bit (37,8%), 3-bit (7,6%), 8-bit (5,1%); group size 64 por defecto (algunos modulos 32 o 128); ~3,92 bits efectivos por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dtype bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas MoE (tipo qwen4_moe) que combina un codificador de vision con un decodificador de lenguaje, lo que habilita la pipeline image-text-to-text. Incluye ademas un cabezal de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, utilizado para decodificacion especulativa y aceleracion de la generacion. Esta cuantizacion preserva tanto el codificador de vision como el cabezal MTP y la tabla de embeddings N-gram del modelo original. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

El proceso de cuantizacion emplea oQe (oMLX v0.8.5) con una matriz de importancia calculada sobre el checkpoint bf16 original, capa a capa, sin modelo proxy. El conjunto de calibracion es `oqe_code_multilingual` con 1.024 muestras de 512 tokens (adaptativo entre 128 y 1.024 muestras, 8 rondas). La cobertura de expertos enrutados alcanza 31.476 de 31.488 (99,96%); los 12 expertos sin tokens de calibracion reciben cuantizacion oQ estandar. El mapa de sensibilidad por capa se midio directamente sobre el checkpoint bf16, lo que reduce el sesgo de calibracion frente a aproximaciones con modelos sustitutos.

## Capacidades

- Generacion de texto y razonamiento general sobre el modelo base Qwen4.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), incluyendo el codificador de vision preservado.
- Decodificacion especulativa mediante el cabezal MTP conservado, que acelera la generacion en oMLX.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: el conjunto de calibracion es multilingue y orientado a codigo, pero no se especifican los idiomas soportados por el modelo.
- Tokenizer oficial Qwen4 con codificacion de chat propia, que requiere `trust_remote_code=True`.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos de 48 GB o mas y permite ejecutar un MoE multimodal de forma privada, sin depender de APIs externas, usando oMLX v0.8.5.
- Analisis de documentos con imagenes: al combinar vision y texto, puede procesar capturas, diagramas o paginas escaneadas junto con instrucciones textuales en un mismo prompt.
- Asistencia de codigo multilingue: la calibracion se realizo sobre un corpus de codigo multilingue, lo que orienta la preservacion de precision hacia tareas de generacion y comprension de codigo.
- Prototipado de agentes con decodificacion especulativa: el cabezal MTP permite acelerar la generacion en oMLX, util para iterar rapido en flujos de agente con muchas llamadas cortas.
- Investigacion sobre cuantizacion: el artefacto y su informe `oq_imatrix_report.json` sirven como caso de estudio reproducible de cuantizacion mixta ponderada por importancia en MoE multimodales.
- Evaluacion comparativa de niveles de cuantizacion: al existir la variante estandar `oQ2.5-mtp`, permite medir el impacto de la matriz de importancia frente a la cuantizacion uniforme en la misma maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones cuantitativas con el modelo base bf16 o con la variante `oQ2.5-mtp`.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 28 GB solo para los pesos; se recomienda un Mac con memoria unificada superior a esa cifra (por ejemplo, 48 GB).
- GPU: el formato MLX esta orientado a Apple Silicon (M-series); no es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 48 GB o mas de memoria unificada; no aplica a GPUs NVIDIA de consumo por el formato MLX.
- Despliegue: exclusivamente mediante oMLX v0.8.5 o superior (motor Qwen4 con soporte de texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2.5e-mtp (este) | ~56,8B totales / 3B activos | no disponible | MLX mixta 2-8 bits, ~3,92 bits efectivos | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen4-35B-A3B-oQ2.5-mtp | ~56,8B totales / 3B activos | no disponible | MLX mixta oQ estandar | Apache 2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (base) | ~56,8B totales / 3B activos | no disponible | bf16 | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base porque la informacion disponible no incluye datos de rendimiento que permitan contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Dependencia de runtime: solo funciona en oMLX v0.8.5 o superior; mlx-lm y mlx-vlm estandar no soportan qwen4_moe, lo que limita la portabilidad.
- Exclusivo de Apple Silicon: el formato MLX no se ejecuta de forma nativa en GPUs NVIDIA o AMD.
- Cuantizacion agresiva: el 49,5% de los parametros esta en 2 bits, lo que puede degradar tareas sensibles a precision fina pese a la matriz de importancia.
- Tokenizer con codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; conviene auditar `tokenization_qwen4.py` y `encoding_qwen4.py` antes de usarlo en produccion.
- Cobertura de calibracion incompleta: 12 expertos enrutados no recibieron tokens de calibracion y usan cuantizacion oQ estandar, lo que puede introducir degradacion localizada.
- Ausencia de benchmarks: no hay datos publicados de rendimiento que permitan estimar la perdida de calidad frente al modelo base bf16.
- Idiomas no especificados: la model card no detalla los idiomas soportados, por lo que no se puede garantizar calidad multilingue fuera del corpus de calibracion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes al modelo base.
- Uso comercial: permitido bajo Apache 2.0, aunque el autor no ofrece garantias sobre el artefacto cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5e-mtp
- Variante estandar oQ: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2.5-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQe (oMLX): https://github.com/jundot/omlx
- Informe de matriz de importancia: `oq_imatrix_report.json` (en el repositorio del modelo)
- Documentacion del tokenizer: `README-tokenizer.md` (en el repositorio del modelo)
- Compatibilidad de tokenizer: `tokenizer-compat/` (en el repositorio del modelo)
