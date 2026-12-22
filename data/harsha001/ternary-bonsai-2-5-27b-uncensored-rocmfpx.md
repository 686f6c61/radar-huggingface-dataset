# Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX

## Resumen

Ternary Bonsai 2.5 27B Uncensored ROCmFPX es un empaquetado de baja precision (1,75 bits por peso) del modelo ternario Ternary Bonsai 2.5 27B de Prism ML, en su variante sin censura elaborada por AtomicChat. Lo publica el usuario Harsha001 y esta optimizado especificamente para el APU AMD Strix Halo (Radeon 8060S) mediante el formato `Q1_0_ROCMFPT` del fork ROCmFPX de llama.cpp. El modelo deriva de Qwen3.8-27B de Alibaba Cloud y conserva sus pesos ternarios exactos (-1, 0, +1 multiplicados por una escala), por lo que no requiere cuantizacion con perdida: solo un reempaquetado en un layout que la GPU lee con rapidez.

La relevancia de esta ficha radica en que demuestra que un modelo de 26.900 millones de parametros puede ejecutarse en un equipo de consumo (APU con memoria unificada) ocupando 5,99 GB, con una velocidad de generacion de 20,2 tokens por segundo y una perplexidad practicamente identica a la del archivo de referencia. Ademas, incluye una torre de vision opcional (`mmproj`) que habilita entrada de imagenes, y soporta un contexto de hasta 262.144 tokens. La edicion de AtomicChat reduce los rechazos en prompts daninos de 24/24 a 0/24 y mejora ligeramente MMLU (de 80,2 % a 81,2 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios y compuertas de espacio de estados (state-space gate tensors en F32); rotacion Hadamard en metadatos |
| Parametros totales | 26.895.998.865 (aprox. 26,9 B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | `Q1_0_ROCMFPT` (1,75 bits por peso, formato ternario del fork ROCmFPX); referencia `PTQ1_0` de AtomicChat; `Q2_0` exacto como paso intermedio |
| Idiomas soportados | no disponible (el modelo base deriva de Qwen3.8-27B) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (lenguaje: 5,99 GB; torre de vision `mmproj` en BF16: 0,93 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 27B con pesos ternarios: cada peso toma valores -1, 0 o +1 multiplicados por una escala. Esta representacion elimina la necesidad de cuantizacion con perdida y permite almacenar el modelo en 1,75 bits por peso. La unica modificacion respecto al archivo de referencia de AtomicChat (`PTQ1_0`) es que cada escala se guarda en 8 bits por cada 64 pesos, en lugar de 16 bits por cada 128; los codigos ternarios se conservan exactamente. Los tensores de compuerta del espacio de estados permanecen en F32, y los ajustes de rotacion Hadamard de Prism ML se trasladan sin cambios en los metadatos del archivo.

El proceso de creacion consistio en reempaquetar sin perdidas el archivo `PTQ1_0` de AtomicChat a `Q2_0` estandar (mismos codigos ternarios y escalas FP16) y despues recuantizar con `llama-quantize` del fork ROCmFPX a `Q1_0_ROCMFPT` con escalas de tensor ROCmFPX activadas (`LLAMA_ROCMFPX_TENSOR_SCALE=1`). La edicion sin censura de AtomicChat se aplico sobre los codigos ternarios de 36 matrices en las capas 27 a 44, modificando 12,5 millones de codigos; todas las escalas y el resto de bytes coinciden con el archivo de Prism ML. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: es un modelo de razonamiento que piensa por defecto (modo thinking con etiquetas think), con ajustes de muestreo recomendados para cada modo.
- Entrada de imagenes: la torre de vision opcional (`mmproj` en BF16) permite tareas image-text-to-text.
- Codigo y matematicas: heredadas del modelo base Qwen3.8-27B; no hay benchmarks especificos publicados en la informacion disponible.
- Contexto largo: hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues: no disponible (no se detallan idiomas soportados).
- Modo sin pensamiento: ajustes recomendados `--temp 0.7 --top-p 0.8 --top-k 20 --min-p 0 --presence-penalty 1.5`.
- Variante sin censura: responde a solicitudes que el modelo original rechaza.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el modo thinking lo habilita parcialmente.

## Casos de uso

- Asistente local en APU Strix Halo: el modelo cabe en 5,57 GiB de memoria unificada y genera a 20,2 tokens por segundo con Vulkan, lo que permite ejecutar un asistente conversacional de 27B en un equipo de consumo sin GPU dedicada.
- Analisis de documentos extensos: con 262.144 tokens de contexto se pueden procesar libros, informes o bases de codigo completas en una sola pasada, manteniendo coherencia en tareas de resumen y extraccion.
- Descripcion y analisis de imagenes: la torre de vision `mmproj` permite tareas image-text-to-text como identificar formas y colores, describir capturas o extraer informacion de diagramas.
- Razonamiento con modo thinking: para problemas de matematicas, logica o planificacion, el modo de pensamiento por defecto mejora la calidad de la respuesta a costa de mas tokens generados; se recomienda reservar al menos 16.384 tokens de salida.
- Entornos con restricciones de memoria: al ocupar 22 % menos memoria que el archivo `Q2_0` de 7,14 GiB con la misma velocidad de generacion, es adecuado para despliegues donde la VRAM o la memoria unificada es el cuello de botella.
- Investigacion sobre modelos ternarios y cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de formatos de 1,75 bits en perplexidad (10,050 frente a 10,052 del original) y en la coincidencia del token mas probable (96,5 %).
- Evaluacion de modelos sin censura: util para investigacion de seguridad y alineacion, comparando el comportamiento del modelo original frente a la variante editada en prompts daninos.

## Benchmarks y rendimiento

Calidad medida sobre 40 fragmentos de 512 tokens de Wikipedia en ingles (wikitext-2), en CPU:

| Build | Tamano | Perplexidad | KL al original | Mismo token top |
|---|---:|---:|---:|---:|
| AtomicChat `PTQ1_0` (referencia, solo fork de Prism) | 5,99 GB | 10,052 | - | - |
| `Q2_0` estandar, repack exacto (no publicado) | 7,67 GB | 10,051 | 0,0003 | 99,2 % |
| `Q1_0_ROCMFPT` (este repositorio) | 5,99 GB | 10,050 | 0,0046 | 96,5 % |

Velocidad en Strix Halo (Radeon 8060S, Vulkan, todas las capas en GPU, flash attention activado, `llama-bench -p 512 -n 128`):

| Build | Tamano | Prompt (tokens/s) | Generacion (tokens/s) |
|---|---:|---:|---:|
| `Q2_0` estandar | 7,14 GiB | 308 | 20,2 |
| `Q1_0_ROCMFPT` | 5,57 GiB | 273 | 20,2 |

La velocidad de generacion es identica con 1,6 GiB menos de memoria; el procesamiento de prompt es un 11 % mas lento. MMLU del modelo sin censura: 81,2 % (frente a 80,2 % del original, segun AtomicChat). Rechazos en prompts daninos: de 24/24 a 0/24.

## Requisitos de hardware

- VRAM/memoria estimada: 5,99 GB para el modelo de lenguaje en `Q1_0_ROCMFPT` (5,57 GiB en ejecucion); 0,93 GB adicionales si se usa la torre de vision BF16.
- GPU recomendadas: AMD Strix Halo (Radeon 8060S) con Vulkan, probado y rapido; CPU probado (correcto pero lento). ROCm/HIP y otras GPU no han sido probadas segun la model card.
- GPU de consumo: cabe en APUs con memoria unificada como Strix Halo; no se proporcionan datos para GPU dedicadas de consumo (RTX 4090, etc.).
- Despliegue: obligatorio el fork ROCmFPX de llama.cpp (rama `main`, compilado con `-DGGML_VULKAN=ON`); llama.cpp upstream no carga el formato `Q1_0_ROCMFPT`. Ejemplo con `llama-server`, `-ngl 99 -fa on -c 32768 -np 1 --jinja`.
- Latencia y throughput: 20,2 tokens/s de generacion y 273 tokens/s de prompt en Strix Halo con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B Uncensored ROCmFPX (este) | 26,9 B | 262.144 | GGUF `Q1_0_ROCMFPT`, 5,99 GB | Apache-2.0 | Hugging Face, requiere fork ROCmFPX |
| Ternary Bonsai 2.5 27B (Prism ML) | 26,9 B | 262.144 | GGUF ternario | Apache-2.0 | Hugging Face, llama.cpp de Prism ML |
| AtomicChat Ternary Bonsai 2.5 27B Uncensored | 26,9 B | 262.144 | GGUF `PTQ1_0`, 5,99 GB | Apache-2.0 | Hugging Face, solo fork de Prism ML |
| Qwen3.8-27B (modelo base) | 27 B | no disponible | pesos completos | Apache-2.0 | Alibaba Cloud |

La ventaja de este empaquetado frente a los anteriores es que usa 22 % menos memoria que el `Q2_0` con la misma velocidad de generacion en Strix Halo, a costa de una ligera perdida de fidelidad (96,5 % de coincidencia en el token top frente a 99,2 %).

## Limitaciones y advertencias

- La variante sin censura responde a solicitudes que el modelo original rechaza; el usuario es responsable de su uso.
- El formato `Q1_0_ROCMFPT` solo lo carga el fork ROCmFPX de llama.cpp; llama.cpp upstream no es compatible.
- Solo se ha probado en Vulkan sobre Strix Halo y en CPU; ROCm/HIP y otras GPU no han sido verificadas.
- El procesamiento de prompt es un 11 % mas lento que el archivo `Q2_0`.
- Riesgo de alucinacion: no disponible de forma especifica, pero es inherente a los modelos de lenguaje; el modo thinking consume tokens adicionales que hay que reservar.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; verificar las obligaciones de la licencia del modelo base Qwen3.8-27B.
- La model card indica que el modelo esta en fase de pruebas y solicita a la comunidad reportar resultados en la pestana Community.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Ternary-Bonsai-2.5-27B-Uncensored-ROCmFPX
- Modelo base (Prism ML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Version sin censura (AtomicChat): https://huggingface.co/AtomicChat/Ternary-Bonsai-2.5-27B-Uncensored-GGUF
- Fork ROCmFPX de llama.cpp: https://github.com/HV3002/ROCmFPX
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- Modelo relacionado para Strix Halo (128 GB): https://huggingface.co/Harsha001/DeepSeek-V4.1-Flash-1214-Uncensored-1-DGX-StrixHalo-GGUF
