# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-Archive es un repositorio de pesos cuantizados en formato MLX del modelo Qwen4-35B-A3B-Uncensored, una variante "sin censura" (fine-tune) del modelo Qwen4-35B-A3B de Qwen. El modelo original es un vision-language model de tipo mixture of experts (MoE) con 40 capas, disenado para documentos largos, programacion y tareas multi-paso. Este repositorio concreto empaqueta tres precisiones MLX (4, 6 y 8 bits) pensadas para ejecutarse en Apple Silicon.

La arquitectura combina atencion lineal y atencion dispersa (sparse attention) para reducir la memoria de la cache en secuencias largas, con una ventana de contexto nativa de 1.048.576 tokens. El backbone de lenguaje tiene 35.000 millones de parametros y activa aproximadamente 3.000 millones por token (de ahi "A3B"), a los que se suman componentes separados de 20.000 millones de parametros para embeddings de n-gramas y 2.000 millones para multi-token prediction (MTP). El resultado es un modelo con capacidad multimodal (texto, imagen y video como entrada; texto o codigo como salida) y una huella de computo por token reducida.

Su relevancia radica en que permite desplegar un modelo de 35B con contexto de un millon de tokens en equipos Apple Silicon mediante cuantizacion MLX, y en que la variante "Uncensored" elimina las restricciones de alineacion del modelo base, algo relevante para investigacion y casos de uso que requieren respuestas sin filtros de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) de 40 capas, con atencion lineal y dispersa alternadas |
| Parametros totales | 35B en el backbone de lenguaje + 20B en embeddings de n-gramas + 2B en MTP (total aproximado 57B) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | MLX 4-bit, 6-bit y 8-bit (tambien existe GGUF y FP8 en repositorios hermanos) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), con shards por precision |
| Tamanos de descarga | 4bit: 30,88 GiB (69 shards + 1 MTP); 6bit: 43,91 GiB (96 + 1 MTP); 8bit: 56,94 GiB (166 + 1 MTP) |
| Tamano total del repositorio | 141,4 GB |
| Modelo base | GCSA-AiLab/Qwen4-35B-A3B-Uncensored (fine-tune de Qwen/Qwen4-35B-A3B-FP8) |
| Modalidad de entrada | Texto, imagenes, video |
| Modalidad de salida | Texto y codigo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 40 capas con atencion hibrida: alterna capas de atencion lineal y capas de atencion dispersa para reducir el coste de la cache KV en secuencias muy largas, lo que hace viable el contexto de 1.048.576 tokens. El backbone de lenguaje tiene 35.000 millones de parametros totales con activacion de aproximadamente 3.000 millones por token. A esto se anaden dos componentes separados: un modulo de embeddings de n-gramas de 20.000 millones de parametros y una cabeza de multi-token prediction (MTP) de 2.000 millones, que permite decodificacion especulativa y genera varios tokens por paso.

El modelo original es un vision-language model entrenado para comparar capturas de interfaz con codigo, procesar documentos largos y ejecutar tareas multi-paso. La variante "Uncensored" es un fine-tune que elimina las restricciones de alineacion del modelo base. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el fine-tune sin censura. El modelo soporta un modo de razonamiento configurable con cuatro niveles (`--thinking off/low/high/xhigh`) que permite ajustar el esfuerzo de razonamiento o solicitar una respuesta directa.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento multi-paso con esfuerzo configurable (off, low, high, xhigh).
- Generacion y analisis de codigo, incluyendo comparacion de capturas de interfaz con CSS.
- Capacidades de vision: procesamiento de imagenes y video como entrada.
- Comprension de documentos largos gracias al contexto de 1M tokens.
- Multi-token prediction (MTP) para decodificacion especulativa y mayor throughput.
- Modo de respuesta directa frente a modo de razonamiento extendido.
- Capacidad de comparar elementos visuales (capturas de pantalla) con codigo fuente.
- Al ser una variante "Uncensored", no aplica filtros de rechazo propios de modelos alineados.

No se especifica en la informacion disponible soporte explicito de tool calling o function calling, ni de agentes autonomos, aunque el modelo esta orientado a "multi-step work".

## Casos de uso

- Revision de interfaz frente a codigo: el modelo puede recibir una captura de pantalla de una aplicacion movil junto con el CSS y detectar por que un elemento (por ejemplo, un boton de pago) queda oculto, sugiriendo el arreglo minimo y un test para pantallas estrechas. Es adecuado por su capacidad de vision combinada con contexto de codigo.
- Analisis de documentos largos: con 1M tokens de contexto nativo, puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada sin trocear, reduciendo perdida de contexto entre fragmentos.
- Asistente de programacion en produccion: genera y revisa codigo en ingles y chino, con modo de razonamiento ajustable para equilibrar latencia y calidad segun la tarea.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura de un modelo de referencia, sirve para estudiar diferencias de comportamiento entre modelos alineados y no alineados.
- Despliegue local en Apple Silicon: las tres precisiones MLX (4/6/8 bits) permiten ejecutar el modelo en Macs con memoria unificada, sin depender de GPU dedicadas, para prototipado y desarrollo offline.
- Procesamiento de video e imagenes descriptivas: al aceptar video como entrada, puede resumir o analizar contenido audiovisual en flujos de trabajo que requieran descripcion textual.
- Generacion de codigo multilingue (en/zh): util en equipos con documentacion o requisitos en chino e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una evaluacion FP8 en el repositorio `Qwen4-35B-A3B-Uncensored` (README_EN.md), pero los numeros concretos no estan incluidos en los datos proporcionados.

## Requisitos de hardware

- VRAM/memoria para inferencia segun la precision MLX descargada: 4bit ~30,88 GiB, 6bit ~43,91 GiB, 8bit ~56,94 GiB (solo pesos; hay que sumar cache de contexto, embeddings de n-gramas y pesos de expertos no activos).
- Disenado para Apple Silicon Macs (formato MLX); requiere memoria unificada suficiente para el shard elegido mas la cache.
- No cabe en GPUs consumer de 24 GB (RTX 4090) en ninguna de las precisiones MLX; en 4bit necesita al menos ~31 GiB de memoria, por lo que encaja en Macs con 48 GB o mas de memoria unificada.
- Opciones de despliegue: MLX (script `chat_mlx.py` incluido), con requisitos en `requirements-mlx.txt`. Existen repositorios hermanos en GGUF y FP8 para otros runtimes.
- Para MTP (multi-token prediction) se requiere un runtime con soporte Qwen4 MTP; los pesos MTP estan en `model-mtp.safetensors` y el indice `model.safetensors.index.json` incluye la cabeza de prediccion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX (este) | 35B MoE (~3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Texto, imagen, video -> texto/codigo | Apache-2.0 | MLX (4/6/8 bit), GGUF, FP8 en repos hermanos |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 35B MoE (~3B activos) | 1.048.576 | Texto, imagen, video -> texto/codigo | Apache-2.0 (segun repo oficial) | FP8 |
| Qwen4-35B-A3B-Uncensored (FP8) | 35B MoE (~3B activos) | 1.048.576 | Texto, imagen, video -> texto/codigo | Apache-2.0 | FP8, GGUF |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes. La diferencia principal entre ellas es la precision/formato y el ajuste "uncensored" frente al modelo oficial alineado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una variante "uncensored", puede producir contenido que modelos alineados rechazarian, lo que exige revision humana en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en tareas de codigo y vision.
- Limitaciones de idioma: solo se declaran ingles (en) y chino (zh); el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base oficial Qwen4-35B-A3B-FP8 y las condiciones del fine-tune.
- El contexto usable real depende de los archivos, el runtime y la memoria disponible, no solo de la especificacion nativa de 1M tokens.
- "A3B" significa que se activan ~3B parametros por token, pero hay que presupuestar memoria para los pesos de expertos no activos, los embeddings de n-gramas y la cache de contexto.
- El repositorio es una coleccion multi-precision (141,4 GB en total): hay que descargar solo el subdirectorio deseado (`4bit/`, `6bit/` u `8bit/`) para evitar descargas completas.
- MTP requiere un runtime con soporte Qwen4 MTP; sin el, no se aprovecha la decodificacion especulativa.
- El modelo esta pensado para Apple Silicon (MLX); en otras plataformas hay que usar los repositorios GGUF o FP8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-Archive
- Modelo base (fine-tune): https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Evaluacion FP8 del modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored/blob/main/README_EN.md
- Repositorio GGUF: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo oficial Qwen4-35B-A3B-FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Configuracion oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/blob/main/config.json
- MLX 4bit dedicado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-4bit
- MLX 6bit dedicado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- MLX 8bit dedicado: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Pesos MTP oQ4e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Pesos MTP oQ6e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Pesos MTP oQ8e: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ8e-mtp
- Guia de uso: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/blob/main/USAGE.md
- Checksums: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/blob/main/SHA256SUMS.json
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/blob/main/LICENSE
