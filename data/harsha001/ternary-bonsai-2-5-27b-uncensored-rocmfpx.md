# Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX

## Resumen

Ternary Bonsai 2.5 27B Uncensored ROCmFPX es un empaquetado en formato `Q1_0_ROCMFPT` del modelo Ternary Bonsai 2.5 27B Uncensored, un modelo de lenguaje y vision de 26.900 millones de parametros cuyos pesos son ternarios (valores -1, 0 y +1 multiplicados por una escala). Lo publica el usuario Harsha001 como build especifico para el APU AMD Strix Halo (Radeon 8060S), partiendo del modelo base de Prism ML y de la variante sin censura de AtomicChat.

La relevancia del modelo reside en su eficiencia: al ser pesos ternarios exactos, no requieren cuantizacion con perdida, y el formato ROCmFPX los empaqueta a 1,75 bits por peso, ocupando 5,99 GB frente a los 7,67 GB de un `Q2_0` equivalente. Segun las mediciones del autor, la velocidad de generacion se mantiene (20,2 tokens/s en Strix Halo con Vulkan) mientras se liberan 1,6 GiB para la ventana de contexto, que llega hasta 262.144 tokens.

Incluye una torre de vision opcional (`mmproj`, 0,93 GB) para entrada de imagenes, por lo que cubre tareas de image-text-to-text. El modelo es un derivado de Qwen3.8-27B de Alibaba Cloud y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B, con pesos ternarios y tensores de compuerta de espacio de estados (state-space gate) en F32; rotacion de Hadamard en metadatos |
| Parametros totales | 26.895.998.865 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | `Q1_0_ROCMFPT` (ternario, 1,75 bits por peso); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato `Q1_0_ROCMFPT` de la bifurcacion ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B de Alibaba Cloud y ha sido convertido por Prism ML a pesos ternarios exactos mediante su metodo Bonsai. Los pesos se almacenan como codigos ternarios (-1, 0, +1) junto con escalas: en esta build, una escala de 8 bits cada 64 pesos, frente a 16 bits cada 128 pesos en el formato original de AtomicChat. La torre de vision es el archivo `mmproj` de Prism ML sin modificar.

El proceso de creacion de este repositorio es un reempaquetado sin perdida del archivo `PTQ1_0` de AtomicChat a `Q2_0` estandar, seguido de una recuantizacion con `llama-quantize` de la bifurcacion ROCmFPX con `LLAMA_ROCMFPX_TENSOR_SCALE=1`. Los tensores de compuerta de espacio de estados se mantienen en F32. La edicion de "uncensoring" de AtomicChat modifica los codigos ternarios de 36 matrices en las capas 27 a 44 (12,5 millones de codigos cambiados); el resto de escalas y bytes coincide con el archivo de Prism ML. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" por defecto (etiquetas think), con modo no-thinking disponible mediante ajustes de muestreo alternativos.
- Entrada de imagenes mediante la torre de vision opcional (`mmproj`), con capacidad de describir formas y colores en imagenes de prueba.
- Conversacion multiturno con ventana de contexto de hasta 262.144 tokens.
- Soporte de plantilla Jinja (`--jinja`), lo que habilita el formateo de mensajes y potencialmente tool calling segun la plantilla del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El modelo responde a peticiones que el original rechaza, por la edicion de uncensoring de AtomicChat.

## Casos de uso

- Asistente local en equipos con APU Strix Halo: el modelo cabe en memoria unificada con 5,57 GiB de pesos, dejando espacio para contexto largo en un portatil o mini-PC sin GPU dedicada.
- Analisis de imagenes en local: con el archivo `mmproj` se pueden procesar capturas, diagramas o fotos para descripcion y extraccion de informacion sin enviar datos a la nube.
- Razonamiento de contexto largo: la ventana de 262.144 tokens permite resumir documentos extensos, analizar repositorios de codigo o mantener conversaciones con historial muy largo.
- Generacion de codigo asistida en entornos sin conexion: el modelo base Qwen3.8-27B tiene buen rendimiento en tareas de codigo y puede ejecutarse en local con llama-server.
- Investigacion sobre cuantizacion ternaria: sirve como referencia practica para evaluar formatos de bajo bit (perplejidad 10,050 en wikitext-2, KL 0,0046 frente al original) y comparar backends Vulkan y ROCm.
- Despliegue en entornos con restricciones de memoria: al ocupar 22% menos que el archivo de 2 bits, permite ejecutar un modelo de 27B en GPUs o APUs con 8-16 GB de VRAM o memoria unificada.
- Evaluacion de modelos sin censura para investigacion de seguridad: permite estudiar el comportamiento de modelos con rechazos eliminados en prompts daninos, bajo responsabilidad del usuario.

## Benchmarks y rendimiento

Calidad medida sobre 40 fragmentos de 512 tokens de wikitext-2 en CPU:

| Build | Tamano | Perplejidad | KL al original | Mismo token top |
|---|---:|---:|---:|---:|
| AtomicChat `PTQ1_0` (referencia) | 5,99 GB | 10,052 | - | - |
| `Q2_0` stock (repack exacto) | 7,67 GB | 10,051 | 0,0003 | 99,2% |
| `Q1_0_ROCMFPT` (este repo) | 5,99 GB | 10,050 | 0,0046 | 96,5% |

Velocidad en Strix Halo (Radeon 8060S, Vulkan, todas las capas en GPU, flash attention activado, `llama-bench -p 512 -n 128`):

| Build | Tamano | Prompt (tokens/s) | Generacion (tokens/s) |
|---|---:|---:|---:|
| `Q2_0` stock | 7,14 GiB | 308 | 20,2 |
| `Q1_0_ROCMFPT` | 5,57 GiB | 273 | 20,2 |

La generacion es identica y el procesamiento de prompt es un 11% mas lento. Segun AtomicChat, el MMLU de la version sin censura sube de 80,2% a 81,2% respecto al original. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 5,99 GB para el modelo de lenguaje; 0,93 GB adicionales si se usa la torre de vision; 5,57 GiB en ejecucion segun `llama-bench`.
- GPU recomendadas: APU AMD Strix Halo (Radeon 8060S) con Vulkan, unico backend probado y validado por el autor. ROCm/HIP y otras GPUs no han sido probadas.
- Cabe en GPU de consumo con al menos 8 GB de VRAM o memoria unificada, aunque el formato `Q1_0_ROCMFPT` solo lo carga la bifurcacion ROCmFPX de llama.cpp.
- Opciones de despliegue: llama.cpp de la bifurcacion ROCmFPX (rama `rocmfpx-sub2`, compilada con `-DGGML_VULKAN=ON`); llama-server y llama-cli. El llama.cpp upstream no carga este formato.
- Latencia y throughput: 273 tokens/s de prompt y 20,2 tokens/s de generacion en Strix Halo con Vulkan; en CPU es correcto pero lento (sin cifras publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Uncensored ROCmFPX (este) | 26,9B | 262.144 | GGUF `Q1_0_ROCMFPT` (1,75 bits) | Apache-2.0 | Hugging Face, requiere bifurcacion ROCmFPX |
| AtomicChat Ternary-Bonsai-2.5-27B-Uncensored-GGUF | 26,9B | 262.144 | GGUF `PTQ1_0` | Apache-2.0 | Hugging Face, requiere bifurcacion de Prism ML |
| prism-ml Ternary-Bonsai-2.5-27B-GGUF | 26,9B | 262.144 | GGUF ternario | Apache-2.0 | Hugging Face, version original con censura |
| `Q2_0` stock (repack exacto) | 26,9B | 262.144 | GGUF `Q2_0` | Apache-2.0 | No publicado; 7,67 GB |

## Limitaciones y advertencias

- El formato `Q1_0_ROCMFPT` solo es compatible con la bifurcacion ROCmFPX de llama.cpp; no funciona con llama.cpp upstream ni con Ollama o vLLM sin conversion.
- Solo se ha probado en Vulkan sobre Strix Halo y en CPU; ROCm/HIP y otras GPUs no estan validadas.
- El modelo ha sido editado para eliminar rechazos (24 de 24 rechazos eliminados en prompts daninos segun AtomicChat); respondera a peticiones que el original rechaza y el usuario es responsable de su uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual.
- La edicion de uncensoring modifica 12,5 millones de codigos ternarios en 36 matrices de las capas 27 a 44, lo que puede afectar al comportamiento en dominios sensibles.
- Idiomas soportados no disponibles; las pruebas de calidad se hicieron con texto en ingles (wikitext-2).
- El procesamiento de prompt es un 11% mas lento que el archivo `Q2_0` de referencia.
- El modelo es de razonamiento y piensa por defecto; hay que reservar tokens suficientes para el modo thinking (por ejemplo `-n 16384` en llama-cli).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B y los derivados deben respetar sus condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX
- Modelo base original: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Version sin censura de AtomicChat: https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Bifurcacion ROCmFPX de llama.cpp: https://github.com/HarshaVardhan3002/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Otro modelo del mismo autor para Strix Halo: https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
