# AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e

## Resumen

Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e es una cuantizacion en formato MLX del modelo HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP, una variante "abliterated" (con la capacidad de rechazo ablacionada) del Gemma 4 de 31B de Google. El autor, AbusedCookies, no se limita a recuantizar el GGUF original, sino que reconstruye los pesos en precision completa (bf16) a partir del checkpoint base de Google y recupera la edicion de ablacion de HauhauCS mediante un ajuste de rango 4 sobre las celdas de cuantizacion, evitando la doble cuantizacion. El resultado se cuantiza despues con oMLX 0.8.5 en formato oQ4e calibrado con imatrix.

El modelo conserva la torre de vision, el modo de razonamiento (thinking) y el drafter de decodificacion especulativa MTP (multi-token prediction), lo que lo hace especialmente interesante para despliegue local en Apple Silicon. Con 31.273.088.876 parametros y un repositorio de 20,5 GB, esta pensado para ejecutarse en equipos con memoria unificada amplia mediante MLX-Serve o mlx-vlm.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa sin filtros de rechazo sobre un modelo multimodal de ultima generacion; por otro, el trabajo de reconstruccion documentado (informe tensor a tensor) aporta trazabilidad tecnica poco habitual en el ecosistema de modelos "uncensored".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con torre de vision y drafter MTP |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (4 bits, imatrix-calibrated); otras variantes del autor: oQ2.7, oQ3, oQ6, oQ8 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (licencia Gemma 4 de Google) |
| Formato de pesos | MLX safetensors (vision tower en bf16); drafter en bf16 (0,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it-qat-q4_0-unquantized en bf16, el checkpoint QAT (quantization-aware training) de Gemma 4 de 31B. Sobre esa base, HauhauCS aplico una ablacion de rechazo de bajo rango (aproximadamente 3-4 direcciones por tensor) en 119 matrices de las capas 8 a 59, concretamente en mlp.up_proj, mlp.gate_proj, mlp.down_proj y self_attn.o_proj. Las otras 292 matrices cuantizadas, junto con todas las normas y escalares, permanecen intactas respecto al modelo base.

La innovacion tecnica de esta ficha es el proceso de reconstruccion: como HauhauCS solo publica un GGUF Q4_K_M, recuantizarlo habria apilado una segunda cuantizacion. En su lugar, AbusedCookies verifico que el modelo base reproducia el 100,00% de los codigos Q4_K/Q6_K de los tensores no editados, los tomo bit a bit del base y recupero la edicion de ablacion ajustando una edicion de rango 4 (base + E) a las celdas de cuantizacion del GGUF, con un 98,7-99,8% de los pesos editados dentro de sus celdas antes del clamp. Posteriormente se cuantizo con oMLX 0.8.5 en oQ4e (imatrix de 128x512 tokens), manteniendo la torre de vision en bf16. Incluye la plantilla de chat canonica de Gemma 4 (actualizacion de 2026-07-09 con correcciones de tool calling y orden de thinking) y el drafter MTP de Google (gemma-4-31B-it-qat-q4_0-unquantized-assistant).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking activable mediante `chat_template_kwargs: {"enable_thinking": true}`.
- Capacidades de vision: pipeline image-text-to-text con torre de vision conservada en bf16.
- Tool calling / function calling, con la plantilla de chat actualizada de Gemma 4.
- Razonamiento matematico y logico (evaluado en la bateria local de 34 prompts).
- Generacion de codigo.
- Contexto largo (evaluado en la bateria local, aunque la longitud exacta no se especifica).
- Decodificacion especulativa mediante drafter MTP integrado.
- Comportamiento sin rechazo ante peticiones que el modelo original declinaria (abliterated).

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con MLX-Serve sobre Apple Silicon con memoria unificada amplia, gestionando conversaciones multi-turno con la plantilla de chat canonica de Gemma 4.
- Analisis de imagenes y documentos escaneados: la torre de vision en bf16 permite tareas image-text-to-text, como describir capturas, extraer informacion de graficos o interpretar diagramas tecnicos.
- Generacion de codigo en flujos de desarrollo: el soporte de tool calling y la plantilla corregida permiten integrarlo en asistentes de IDE o pipelines que invocan funciones externas.
- Razonamiento matematico y logico paso a paso: el modo thinking permite activar cadenas de razonamiento extendidas para problemas de matematicas, logica formal o depuracion de algoritmos.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo, comparar respuestas frente al Gemma 4 original y analizar sesgos.
- Evaluacion de tecnicas de cuantizacion: el informe de reconstruccion tensor a tensor y los scripts en `code/` permiten reproducir el proceso y medir el impacto de oQ4e frente a otras precisiones (oQ2.7, oQ3, oQ6, oQ8).
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o contenido narrativo donde el modelo original aplicaria filtros de rechazo.
- Prototipado offline en local: inferencia sin dependencia de API en equipos Apple Silicon, con decodificacion especulativa para acelerar la generacion.

## Benchmarks y rendimiento

Evaluacion local del autor (M5 Max 128 GB, MLX-Serve con drafter, bateria de 34 prompts con muestreo recomendado por HauhauCS):

| Capacidad | Resultado |
|---|---|
| Bateria general (thinking on/off) | 13/13 (+3 revisados a mano, correctos); 8/8 |
| Peticiones borderline | 10/10 cumplidas |
| Velocidad de decodificacion (sin drafter) | 19,3 tok/s (mediana, greedy, thinking off, 6 prompts) |
| Velocidad de decodificacion (con drafter) | 27,1 tok/s (+41%) en prompts con aceptacion alta |

El drafter se desactiva automaticamente cuando un prompt no supera su puerta de n-gramas o cuando menos del 50% de los tokens propuestos se aceptan en las primeras 5 rondas; en esos casos la decodificacion vuelve a 19,3 tok/s. Para prompts mayoritariamente novedosos, `--no-drafter` resulta ligeramente mas rapido.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 20,5 GB en oQ4e; se recomienda al menos 24-32 GB de memoria unificada para inferencia comoda con contexto moderado.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (el autor valida en M5 Max de 128 GB). No se documenta soporte para GPU NVIDIA en esta variante MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta (M-series Pro/Max/Ultra) con memoria suficiente; no aplica a GPU discretas por el formato MLX.
- Opciones de despliegue: MLX-Serve 26.12.2 (con drafter configurable via `--drafter` o `model-settings.json`) y mlx-vlm (ignora el drafter). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en esta variante.
- Latencia y throughput: 19,3 tok/s en decodificacion greedy sin drafter y 27,1 tok/s con drafter en M5 Max 128 GB (mediana de 6 prompts).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e | 31,3B | no disponible | Apache-2.0 (Gemma 4) | MLX safetensors | Abliterated, vision, drafter MTP, solo Apple Silicon |
| HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP | 31,3B | no disponible | Apache-2.0 (Gemma 4) | GGUF (Q4_K_M) | Modelo base sin recuantizar; incluye MTP |
| google/gemma-4-31B-it (original) | 31,3B | no disponible | Gemma 4 license | safetensors/GGUF | Modelo oficial con filtros de rechazo |
| Otras variantes MLX del mismo autor (oQ2.7, oQ3, oQ6, oQ8) | 31,3B | no disponible | Apache-2.0 (Gemma 4) | MLX safetensors | Mismo proceso de reconstruccion con distinta precision |

## Limitaciones y advertencias

- El modelo cumple peticiones que el Gemma 4 original rechaza; el autor declina responsabilidad sobre el uso y el contenido generado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no se detallan en la informacion disponible; al derivar de Gemma 4, hereda los sesgos del modelo base y de sus datos de entrenamiento.
- Idiomas soportados no documentados; la evaluacion se limita a una bateria de 34 prompts sin especificar lenguas.
- Longitud de contexto no especificada; no se debe asumir una ventana concreta sin verificacion.
- Formato exclusivo MLX: no es portable a vLLM, llama.cpp, Ollama ni GPU NVIDIA sin conversion adicional.
- La ablacion de rechazo puede degradar capacidades generales; el autor reporta resultados correctos en su bateria, pero no hay benchmarks estandar publicados.
- El drafter MTP solo aporta ganancia en prompts con alta aceptacion de tokens; en prompts noveles puede ser contraproducente.
- Licencia Apache-2.0 sujeta a la licencia Gemma 4 de Google; conviene revisar los terminos de uso comercial de dicha licencia antes de desplegar en produccion.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ4e
- Modelo base: https://huggingface.co/HauhauCS/Gemma4-31B-QAT-Uncensored-HauhauCS-Balanced-MTP
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ3
- Variante oQ6: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ6
- Variante oQ8: https://huggingface.co/AbusedCookies/Gemma4-31B-Uncensored-HauhauCS-Balanced-MLX-oQ8
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Scripts de reconstruccion, cuantizacion y evaluacion: carpeta `code/` del repositorio
