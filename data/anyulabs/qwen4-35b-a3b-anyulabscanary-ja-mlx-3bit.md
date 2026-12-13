# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit es un checkpoint experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por AnyuLabs como parte de su canal "Canary" de versiones rodantes. Se trata de un ajuste fino orientado al japones (post-entrenamiento en literatura, conversacion cotidiana, keigo empresarial y explicaciones tecnicas) empaquetado en formato MLX con cuantizacion de 3 bits para su ejecucion en Apple Silicon.

El modelo parte de una arquitectura Mixture-of-Experts (MoE) con 55.518.000.128 parametros totales segun los pesos safetensors, de los cuales aproximadamente 35B corresponden al nucleo y unos 20B a capas PLE (Per-Layer Embeddings) de n-gramas de nivel 2. La cuantizacion emplea el esquema propietario AnyuLabs-KLC (Kullback-Leibler Calibration), con un ancho efectivo de aproximadamente 3.99 bits por peso, y el paquete completo ocupa 25.85 GiB distribuidos en seis shards safetensors.

Es relevante ahora porque demuestra la viabilidad de ejecutar un MoE de gran tamano en hardware de consumo Apple con memoria unificada, aunque con las limitaciones propias de un snapshot Canary: calidad fluctuante entre versiones, mezcla de idiomas en el bloque de razonamiento y ausencia de vision en este paquete concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con capas PLE de n-gramas |
| Parametros totales | 55.518.000.128 (35B nucleo + ~20B PLE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit (AnyuLabs-KLC, ~3.99 bpw); existe variante MLX-2bit-24GB supeditada a validacion |
| Idiomas soportados | Japones (principal); el modelo base Qwen4 soporta otros idiomas, pero el ajuste esta orientado a ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 6 shards) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con un nucleo de aproximadamente 35B parametros y capas adicionales PLE (Per-Layer Embeddings) de n-gramas que anaden unos 20B parametros. En BF16 el conjunto completo pesa aproximadamente 106 GiB, lo que da idea de la magnitud del modelo original. La variante aqui descrita aplica cuantizacion MLX de 3 bits con calibracion Kullback-Leibler (AnyuLabs-KLC), que preserva la precision de las rutas de inferencia criticas frente a una cuantizacion uniforme de baja profundidad de bits.

El post-entrenamiento de AnyuLabs se centra en japones: literatura, conversacion diaria, keigo empresarial, explicaciones tecnicas y salida de razonamiento. Segun la model card, el checkpoint se basa en un proceso de aprendizaje por refuerzo online continuo, cuyos pasos y trayectorias acumuladas se documentan en el historial de tags rodantes del repositorio (no reproducidos aqui). El paquete incluye el chat template con soporte de modo thinking y niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`, `off`). No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en japones con registro conversacional, literario y empresarial (keigo).
- Razonamiento con modo thinking configurable mediante `enable_thinking` y `reasoning_effort`.
- Generacion de codigo (la model card menciona pruebas unitarias en Python superadas en el smoke test).
- Calculo matematico basico y memoria multi-turno en conversaciones.
- Tool use / function calling (etiqueta `tool-use` en el repositorio).
- Capacidades multilingues limitadas: el ajuste esta orientado a japones y se han observado filtraciones de lexico chino en algunas salidas.
- Texto unicamente: este paquete MLX no incluye codificador visual; para imagen hay que usar la variante GGUF con `mmproj` o el Mainline BF16.

## Casos de uso

- Asistencia conversacional en japones para atencion al cliente: el modelo maneja registro formal (keigo) y conversaciones multi-turno, adecuado para respuestas automatizadas en soporte de nivel 1 con supervision humana.
- Generacion de documentacion tecnica en japones: puede redactar explicaciones y guias, aunque la model card advierte de abuso de encabezados Markdown y truncamientos cerca del limite de salida, por lo que conviene post-procesar.
- Prototipado en Apple Silicon: desarrolladores con Mac de 48 GB o mas pueden ejecutar el modelo localmente con `mlx-lm` para experimentar con un MoE de gran tamano sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: util como caso de estudio de KLC frente a cuantizacion uniforme de 3 bits en modelos MoE con capas PLE.
- Generacion de codigo asistida en entornos locales: el modelo supera pruebas unitarias basicas de Python y admite tool calling, lo que permite integrarlo en flujos de autocompletado o generacion de tests en maquinas Apple.
- Investigacion en ajuste fino multilingue: sirve como referencia de como un post-entrenamiento en japones sobre un base multilingue afecta a la mezcla de idiomas y a la coherencia del razonamiento.
- Experimentacion con modos de razonamiento: los niveles `low`/`high`/`xhigh` permiten estudiar el equilibrio entre latencia y calidad en tareas de razonamiento multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona pruebas de humo (smoke tests) cualitativas sobre conversacion diaria, literatura, keigo, calculo matematico, memoria multi-turno, pruebas unitarias de Python, modo thinking y comprobaciones basicas de seguridad, sin cifras.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o mas para contexto corto-medio; 36 GB solo para contextos cortos y cerrando aplicaciones en segundo plano.
- 32 GB no recomendado: el limite de Metal Wired Memory (~21-24 GiB) se supera solo con los pesos, provocando OOM o swap intenso. En ese caso se sugiere la variante GGUF `IQ2_XS` con PLE en CPU.
- Tamano en disco: 25.85 GiB (6 shards safetensors).
- GPU: exclusivamente Apple Silicon (Metal) via `mlx-lm`; no aplica a CUDA.
- Despliegue: libreria `mlx` / `mlx-lm`; no hay soporte nativo para vLLM, TGI ni llama.cpp en este paquete (para llama.cpp existe la variante GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit | 55.518.000.128 (MoE + PLE) | no disponible | MLX safetensors 3-bit | Apache 2.0 | Snapshot Canary, solo texto, japones |
| Qwen4-35B-A3B-AnyuLabsEdition1.0 (BF16) | mismo base | no disponible | safetensors BF16 | Apache 2.0 | Version estable Mainline, ~106 GiB |
| Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit | mismo base | no disponible | MLX safetensors 3-bit | Apache 2.0 | Version estable MLX del mismo ajuste |
| Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | mismo base | no disponible | GGUF (incluye mmproj) | Apache 2.0 | Variante GGUF con vision y PLE externo |

## Limitaciones y advertencias

- Checkpoint experimental Canary: la calidad puede fluctuar o retroceder entre snapshots; para uso estable se recomienda la linea Mainline (Edition1.0).
- Mezcla de ingles y japones dentro del bloque de razonamiento en modo thinking.
- Filtracion ocasional de lexico chino y giros o neologismos poco naturales en dialogos libres y creativos.
- Tendencia a abusar de encabezados Markdown en respuestas tecnicas largas, truncamiento cerca del limite de salida y bucles de repeticion ocasionales (colapso de tokens).
- Errores de calculo numerico fino al final de conversaciones largas.
- Con `presence_penalty = 0.0` pueden aparecer repeticiones de signos (por ejemplo, puntos suspensivos consecutivos) en ciertas semillas.
- No incluye vision en este paquete; requiere la variante GGUF con `mmproj` o el Mainline BF16 para imagen.
- Uso previsto exclusivamente experimental y de evaluacion; la model card desaconseja produccion y ambititos de alto riesgo (medico, legal, financiero, seguridad) sin verificacion humana.
- La licencia Apache 2.0 no impone restricciones adicionales de campo de uso, pero el autor emite una advertencia tecnica y descargo de responsabilidad sobre los riesgos de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Canary JA GGUF (con mmproj): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Canary KO GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Discusiones del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit/discussions
