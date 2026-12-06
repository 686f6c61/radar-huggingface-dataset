# FedericoFB/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion en formato NVFP4 (FP4 de 4 bits con escalado de bloque, orientado a hardware NVIDIA Blackwell) del modelo Qwen4-35B-A3B, publicado por el usuario FedericoFB en Hugging Face. El modelo base lo desarrolla Qwen (Alibaba) y, por su nomenclatura, se trata de una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y en torno a 3.000 millones de parametros activos por token. La cuantizacion esta empaquetada con `compressed-tensors` y orientada a su uso en llama.cpp y LM Studio.

El interes de esta ficha es doble: por un lado, documenta una variante de muy baja precision (4 bits) de un modelo multimodal de tipo image-text-to-text, lo que permite desplegar un MoE grande en GPU con memoria limitada; por otro lado, advierte de que se trata de un repositorio con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva, por lo que la mayor parte de los datos tecnicos no esta verificada.

El repositorio ocupa 64,8 GB y las safetensors declaran 56.823.261.843 parametros, cifra que no coincide con los 35.000 millones que sugiere el nombre del modelo base. Esta discrepancia es relevante y debe tratarse con cautela: puede deberse a que el checkpoint incluye pesos adicionales (por ejemplo, modulo MTP, cabezas multimodales o tensores de escalado) o a que el nombre comercial del modelo base no refleja el recuento real de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo transformer, con modulo MTP; familia Qwen4 (no confirmado en detalle) |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre del modelo base indica 35B |
| Parametros activos | aproximadamente 3B (deducido del sufijo A3B del modelo base; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits con escalado de bloque), etiquetado tambien como 8-bit y compressed-tensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 64,8 GB); etiquetas para llama.cpp y LM Studio |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un modelo de la familia Qwen4 con arquitectura MoE (sufijo A3B, es decir, aproximadamente 3.000 millones de parametros activos sobre un total nominal de 35.000 millones) y que incorpora un modulo MTP (multi-token prediction), segun las etiquetas del repositorio. La model card no incluye detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o aprendizaje por refuerzo con verificadores.

La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento, sino en la cuantizacion: NVFP4 es un formato de 4 bits con escalado por bloques y un formato de escala FP8, disenado para explotar los tensor cores FP4 de las GPU NVIDIA de arquitectura Blackwell. El autor empaqueta los pesos con `compressed-tensors` y anade etiquetas para llama.cpp y LM Studio, lo que sugiere la intencion de ofrecer una variante ejecutable en herramientas de inferencia local, aunque no se documenta el proceso de calibracion ni las recetas de cuantizacion empleadas.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es de proposito general, aunque no se documentan capacidades especificas en la model card.
- Procesamiento multimodal image-text-to-text: el pipeline declarado es image-text-to-text, por lo que se espera entrada de imagen y texto, aunque no se detalla la resolucion ni el numero de imagenes por prompt.
- Prediccion multi-token (MTP): la etiqueta `mtp` indica soporte de decodificacion especulativa o prediccion de varios tokens, lo que puede mejorar el throughput en inferencia.
- Tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible; el campo de idiomas del repositorio esta vacio.
- Modo thinking: no disponible (no documentado).

## Casos de uso

- Despliegue local de un MoE multimodal en GPU Blackwell: la cuantizacion NVFP4 reduce el peso del checkpoint a 64,8 GB, lo que permite cargar el modelo en una unica GPU de 80 GB (H100 NVL, H200, B200) o en dos GPU de 48 GB, algo inviable con pesos en BF16.
- Prototipado de asistentes sobre imagen y texto: al declarar el pipeline image-text-to-text, puede emplearse para tareas de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de documentos escaneados, siempre que se valide la calidad tras la cuantizacion.
- Evaluacion comparativa de precision 4 bits: util para investigar la degradacion de calidad de NVFP4 frente a BF16 o FP8 en un MoE de ~35B, midiendo perplejidad y exactitud en tareas de razonamiento.
- Inferencia con llama.cpp o LM Studio: las etiquetas del repositorio apuntan a estos runners, por lo que puede integrarse en flujos de trabajo de escritorio o en servidores con GPU NVIDIA recientes.
- Generacion de codigo asistida: si el modelo base conserva las capacidades de la familia Qwen en programacion, podria usarse en pipelines de autocompletado, aunque no hay evidencia publicada que lo confirme en esta cuantizacion.
- Banquito de pruebas de decodificacion especulativa: el modulo MTP permite experimentar con tecnicas de aceleracion de inferencia y medir su impacto en latencia sobre pesos FP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de calidad tras la cuantizacion, y el repositorio registra cero descargas, por lo que no existen evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 64,8 GB en disco; en NVFP4 se necesita aproximadamente esa cifra mas overhead de KV cache y buffers, por lo que se recomienda un minimo de 72-80 GB de VRAM.
- GPU recomendadas: NVIDIA B200, H200 o H100 NVL (80 GB) para una sola tarjeta; dos RTX 6000 Ada (48 GB) o dos A100 (80 GB) en configuracion multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090 (32 GB) con esta cuantizacion; seria necesario dividir el modelo entre varias GPU o recurrir a offload a RAM, con la consiguiente penalizacion de latencia.
- Opciones de despliegue: llama.cpp y LM Studio segun las etiquetas del repositorio; vLLM y TGI no estan confirmados para NVFP4 en esta publicacion.
- Latencia y throughput: no disponibles. El soporte de MTP podria mejorar el throughput, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8B declarados / ~35B nominales, ~3B activos | no disponible | NVFP4 | apache-2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | ~35B, ~3B activos | no disponible | BF16 | apache-2.0 | Hugging Face (oficial) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables verificados en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Repositorio sin validacion: cero descargas y cero likes en el momento de la consulta, sin model card sustantiva; no hay evidencia de que la cuantizacion haya sido evaluada.
- Discrepancia de parametros: las safetensors declaran 56,8B frente a los 35B del nombre del modelo base; conviene verificar el recuento real antes de planificar el despliegue.
- Degradacion por cuantizacion: NVFP4 introduce perdida de precision frente a BF16 o FP8; no se han publicado metricas de perplejidad ni de exactitud que cuantifiquen el impacto.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones publicadas no puede acotarse en esta variante.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen4, que no se detallan en la informacion disponible.
- Idiomas: el campo de idiomas esta vacio, por lo que no puede confirmarse el soporte multilingue ni el rendimiento en castellano.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantiene esa misma licencia y que la cuantizacion no anade terminos adicionales.
- Compatibilidad de hardware: NVFP4 requiere GPU NVIDIA Blackwell o soporte explicito en el runner; en arquitecturas anteriores puede no ejecutarse o degradarse a otra precision.
- Contexto: se desconoce la longitud de contexto soportada, lo que impide garantizar casos de uso con ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FedericoFB/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de modelos de Epoch AI (referencia cruzada): https://epoch.ai/data/all_ai_models.csv
