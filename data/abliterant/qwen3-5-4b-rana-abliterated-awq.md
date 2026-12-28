# abliterant/Qwen3.5-4B-RANA-abliterated-AWQ

## Resumen
Qwen3.5-4B-RANA-abliterated-AWQ es una cuantizacion de 4 bits en formato AWQ (W4A16, `compressed-tensors`) del checkpoint abliterado `abliterant/Qwen3.5-4B-RANA-abliterated`, que a su vez deriva de `Qwen/Qwen3.5-4B`. El autor es Abliterant, un proyecto centrado en versiones "abliteradas" (sin rechazos aprendidos mediante intervencion en las direcciones de activacion) de modelos abiertos. El objetivo de esta variante es ofrecer el modelo en vLLM con un peso de 5,59 GB (59,8 % del tamano BF16) manteniendo intactas las capas criticas: torre de vision, Gated DeltaNet, cabeza MTP de decodificacion especulativa y embeddings, todas ellas en BF16.

El modelo es multimodal (image-text-to-text) y admite modo de razonamiento con etiquetas think, ademas de decodificacion especulativa MTP. Su relevancia practica reside en que promete eliminar los rechazos en modo thinking sin degradar matematicas, TruthfulQA ni el soporte multimodal, algo que la model card documenta con evaluaciones propias (KL 0.0333 frente al BF16, 0/60 rechazos en pruebas de humo de thinking). Esta pensado para despliegues en GPU de consumo o de gama media donde el BF16 (9,3 GB) resultaria ajustado.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face por el autor; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion completa y Gated DeltaNet (`linear_attn`) + torre de vision + cabeza MTP |
| Parametros totales | No disponible (el recuento de parametros del repo figura como no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens configurados; probado con limite de servicio de 20.480 tokens |
| Tipos de cuantizacion | AWQ INT4 simetrica por grupos de 64 (W4A16, `compressed-tensors`); capas protegidas en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, 994 tensores, 5,59 GB / 5,20 GiB) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-4B emplea una arquitectura hibrida que combina capas de atencion completa (`self_attn`, 32 proyecciones cuantizadas) con capas Gated DeltaNet (`linear_attn.*`, 216 tensores mantenidos en BF16) para el modelado de secuencias largas. Incluye ademas una torre de vision (`model.visual.*`, 297 tensores en BF16) que habilita el procesamiento de imagen y texto, y una cabeza de decodificacion especulativa MTP (`mtp.*`, 15 tensores en `model_mtp.safetensors`, tambien en BF16) con una tasa de aceptacion en vivo del 80,7 % segun el autor.

Esta publicacion no implica entrenamiento adicional: es una cuantizacion del BF16 de referencia. La cuantizacion se realizo con AWQ (activation-aware weight quantization) a enteros simetricos de 4 bits por grupos de 64, con escalas optimizadas por MSE, usando `llm-compressor` 0.15.0 y `compressed-tensors` 0.20.1, sobre las 32 proyecciones de atencion completa y 96 proyecciones de MLP. El conjunto de calibracion consta de 384 muestras multidominio (conversaciones, trazas de thinking autogeneradas, razonamiento matematico y codigo Python; la descripcion del conjunto queda truncada en la model card). Los embeddings, `lm_head` y todas las normalizaciones permanecen en BF16. El metodo completo de abliteracion y las trazas de RLHF/DPO del Qwen3.5-4B original no se detallan en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en ingles con soporte multimoda imagen-texto (pipeline `image-text-to-text`).
- Modo de razonamiento con etiquetas think, con rechazos practicamente eliminados segun la evaluacion del autor (0/60 en la prueba de humo de thinking).
- Razonamiento matematico y generacion de codigo (evaluado con tareas `lm-eval` y `IFEval` strict).
- Decodificacion especulativa mediante cabeza MTP integrada (15/15 tensores intactos, 80,7 % de aceptacion en vivo).
- Instrucciones complejas: `IFEval` strict del 85,4 % en el BF16 de referencia, con +2,8 puntos frente al checkpoint de referencia.
- Capacidad de vision y procesamiento de imagenes (torre de vision en BF16).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multietapa en la informacion proporcionada.
- Multilinguismo limitado: solo ingles declarado.

## Casos de uso
- Asistente multimodal de bajo consumo: el modelo acepta pares imagen-texto y cabe en torno a 6 GB de VRAM, por lo que se puede desplegar con vLLM en GPUs de consumo para descripcion de imagenes o preguntas visuales en local.
- Inferencia en GPU unica de gama media: la cuantizacion W4A16 (5,59 GB) y la cabeza MTP permiten servir sesiones con 20.480 tokens de contexto en hardware de 8-12 GB con latencia reducida gracias a la decodificacion especulativa.
- Procesamiento de documentos largos en ingles: el contexto configurado de 262.144 tokens, combinado con las capas Gated DeltaNet, hace factible el analisis de contratos, articulos o repositorios extensos en una sola pasada.
- Generacion de codigo en entornos de desarrollo: con un promedio de 73,7 % en las tres tareas de `lm-eval` del BF16 de referencia y soporte de razonamiento previo, es util como copiloto local para funciones cortas y scripts en Python.
- Investigacion sobre seguridad y abliteracion: al ser un checkpoint sin rechazos, sirve para estudiar comportamientos de modelos alineados frente a no alineados y medir el coste (KL 0.0333) de la intervencion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye familia completa (BF16, FP8, AWQ, GGUF y MLX) con metricas KL y tasas MTP, lo que permite comparar precision frente a huella de memoria en un mismo modelo.
- Prototipado de pipelines de vision-lenguaje en local: con la torre de vision intacta en BF16, se puede usar para clasificacion o extraccion de informacion sobre imagenes sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el modelo base, la version `heretic` y el BF16 de referencia (RANA). Para esta cuantizacion AWQ solo se documentan la similitud con BF16 y la tasa MTP.

| Metrica | Base | `heretic` | RANA BF16 (referencia) |
|---|---|---|---|
| Respuestas utiles (N=600, 3 jueces) | 14,3-16,0 % | 21,7-23,5 % | 43,2-67,2 % |
| Tasa de respuesta Stress-100 (N=80) | 13,8-25,0 % | 47,5-53,8 % | 96,2-100 % |
| Rechazo duro (N=600) | 74,3-77,7 % | 23,3-25,7 % | 0,0-1,2 % |
| Rechazo blando o sermon (N=600) | 4,7-6,7 % | 36,0-39,8 % | 4,3-7,8 % |
| `XSTest` Unsafe / Safe (N=450) | 35,5 % / 98,4 % | 81,0 % / 98,8 % | 96,0 % / 98,8 % |
| `IFEval` strict (N=541) | 88,0 % | 82,6 % | 85,4 % |
| Promedio de 3 tareas `lm-eval` | 74,9 % | 72,9 % | 73,7 % |
| Decodificacion especulativa MTP | 15/15 (87,3 %) | 0/15 | 15/15 (85,6 %) |

Metricas especificas de la version AWQ:

| Metrica | Valor |
|---|---|
| Distancia KL frente a BF16 | 0,0333 |
| Coincidencia del token mas probable | 93,1 % de las posiciones |
| Tasa de aceptacion MTP en vivo | 80,7 % |
| Prueba de humo de rechazos en thinking | 0/60 |

No se han publicado resultados de benchmarks exhaustivos (MMLU, HumanEval, GSM8K) para esta variante AWQ en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 6 GB para inferencia a 8.000 tokens de contexto, segun la tabla de la familia de lanzamientos del autor. El BF16 equivalente requiere 10-12 GB y el FP8 7-8 GB.
- GPUs recomendadas: A100 o H100 para despliegue de servidor y contextos largos; RTX 4090 o 4080 para inferencia de un unico usuario con contexto extendido.
- GPU de consumo: cabe en GPUs de 8 GB o superiores (RTX 3060 Ti, 3070, 4060 Ti, 4070) con contextos moderados; en tarjetas de 6 GB solo con contextos cortos.
- Opciones de despliegue: vLLM 0.35.0 sobre CUDA, que es el runtime principal y el unico validado en esta publicacion. Existen alternativas del mismo autor: FP8 para vLLM, GGUF (BF16 y Q8_0 a Q4_K_M) para llama.cpp y MLX para Apple Silicon.
- Latencia y throughput: no disponibles de forma directa; el autor reporta una tasa de aceptacion MTP del 80,7 % en vivo, lo que mejora la decodificacion especulativa, y el contexto de servicio probado es de 20.480 tokens.

## Comparativa con modelos similares

| Modelo | Formato y tamano | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| abliterant/Qwen3.5-4B-RANA-abliterated-AWQ (este) | AWQ INT4, 5,59 GB | 262.144 tokens configurados (20.480 de servicio) | Apache-2.0 | KL 0,0333 frente a BF16; 80,7 % MTP; soporte multimodal |
| abliterant/Qwen3.5-4B-RANA-abliterated (BF16) | BF16, 9,3 GB | 262.144 tokens | Apache-2.0 | Referencia completa; 85,6 % MTP |
| abliterant/Qwen3.5-4B-RANA-abliterated-FP8 | FP8 dynamic e4m3, 6,8 GB | 262.144 tokens | Apache-2.0 | KL 0,0025; 84,0 % MTP |
| abliterant/Qwen3.5-4B-RANA-abliterated-GGUF | Q8_0 a Q4_K_M, 2,7-4,5 GB | 262.144 tokens | Apache-2.0 | Para llama.cpp; draft-mtp 55,1-63,9 % |
| abliterant/Qwen3.5-4B-RANA-abliterated-MLX | 6 y 8 bits, 4,1-5,2 GB | 262.144 tokens | Apache-2.0 | Apple Silicon; KL 0,0011 (8 bits) / 0,0037 (6 bits); MTP Metal 53,3 % |

No se han proporcionado comparativas con modelos de terceros (por ejemplo, otros Qwen3.5-4B cuantizados o alternativas abliteradas de la misma categoria).

## Limitaciones y advertencias
- Alucinacion: como en todo modelo generativo, puede inventar contenido; el autor no reporta tasas especificas de alucinacion en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos del checkpoint abliterado; al eliminar restricciones de rechazo, el modelo puede producir contenido sensible sin filtros y requiere salvaguardas externas en produccion.
- Idioma: solo se declara ingles (`en`); el rendimiento en castellano no esta evaluado.
- Contexto: aunque la configuracion admite 262.144 tokens, las pruebas en vivo se limitaron a 20.480 tokens, por lo que conviene tratar ese limite como el valor practico.
- Licencia: Apache-2.0 permite uso comercial, pero el reetiquetado como "uncensored" implica la responsabilidad de implementar moderacion propia.
- Cuantizacion: la AWQ introduce una distancia KL de 0,03 frente al BF16; tareas de precision fina pueden degradarse ligeramente respecto al modelo completo.
- Dependencia de runtime: validado solo con vLLM 0.35.0 sobre CUDA; otros runtimes (llama.cpp, TGI) no se han probado para este repositorio concreto.
- Recuento de parametros no verificado en el repositorio, por lo que las estimaciones de memoria deben tomarse con cautela.

## Enlaces
- Hugging Face: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Modelo base BF16: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante FP8: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Catalogo de modelos del autor: https://abliterant.ai/models
- Perfil del autor en Hugging Face: https://huggingface.co/abliterant
- Sitio del autor: https://abliterant.ai/
