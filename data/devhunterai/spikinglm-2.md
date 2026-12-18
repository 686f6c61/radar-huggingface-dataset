# DevHunterAI/SpikingLM-2

## Resumen

SpikingLM-2 es un modelo de lenguaje a nivel de byte desarrollado por DevHunterAI, con 685.000 parámetros, construido sobre un escaneo selectivo complejo acoplado a dt. A pesar de su nombre, no emplea neuronas con picos: la primera generación de la línea SpikingLM demostró que los modelos de lenguaje con picos no necesitan realmente los picos, y la segunda generación se centra en competir directamente con la familia de atención lineal moderna, adoptando mecanismos de la arquitectura Mamba-3.

El modelo destaca por su eficiencia de entrenamiento: alcanza 913 kB/s en estado estacionario en una única GPU de portátil RTX 4050, aproximadamente 10 veces más rápido que Mamba-3 con mejor calidad (2,083 bits por byte frente a 2,134 en Tiny Shakespeare). Esta velocidad se logra mediante un kernel de escaneo personalizado en Triton, fusión con torch.compile y la captura de todo el paso de entrenamiento en un único grafo CUDA.

Es relevante ahora porque demuestra que, a escala pequeña, la latencia de la cadena serial de kernels —y no los FLOPs ni el ancho de banda— domina el rendimiento del entrenamiento, y que un diseño estructural adecuado (expansión de fotogramas K=1 con canales anchos N=8) puede mejorar simultáneamente calidad y velocidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de espacio de estados (SSM) con escaneo selectivo complejo acoplado a dt |
| Parámetros totales | 684.576 (≈685k) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con longitud de secuencia 64) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SpikingLM-2 procesa entrada a nivel de byte (sin tokenizador, vocabulario de 256). Consta de dos bloques pre-LN, cada uno con un bloque de escaneo complejo y una FFN con compuerta SiLU (estilo SwiGLU). El bloque de escaneo calcula un paso temporal dependiente de la entrada `dt = softplus(W_dt x + b_dt)`, con decaimiento `β = exp(−dt·a)` y rotación `φ = dt·θ`, donde `a` y `θ` son parámetros estáticos aprendidos por canal con inicialización de frecuencia geométrica. El mezclado de entrada trapezoidal equivale a una convolución de 2 taps plegada en la recurrencia: `v_t = β·R(φ)·(v_{t−1} + (1−λ)dt·x_{t−1}) + λ·dt·x_t`. La dimensión es D=96, con ancho de escaneo N=8 y 2 capas. La decodificación usa embeddings atados con una proyección aprendida.

El entrenamiento se realizó sobre Tiny Shakespeare con un protocolo controlado (mismos datos, mismos pasos, mismo batch y secuencia) en una RTX 4050 de portátil. La receta final emplea 12.000 pasos, weight decay 0.3, programación coseno y EMA, con semillas 42 y 7 (banda de 3 semillas: 2,083–2,094 bpb). La innovación técnica principal es el kernel de escaneo fusionado en Triton que calcula toda la modulación dependiente de la entrada dentro de la recurrencia, combinado con `torch.compile` (max-autotune-no-cudagraphs) y la captura de todo el paso de entrenamiento (forward, backward, clipping de gradientes y AdamW) en un único grafo CUDA manual. El escaneo está limitado por latencia, lo que motivó la expansión K=1 con canales N=8: reduce la cadena serial de 128 a 64 pasos y mejora la calidad porque el ancho supera a la expansión de fotogramas.

## Capacidades

- Generación de texto a nivel de byte en inglés.
- Modelado de lenguaje autorregresivo con estado recurrente complejo.
- Entrenamiento de alta velocidad en hardware de consumo (GPU de portátil).
- Captura completa del paso de entrenamiento en grafo CUDA.
- Compatible con la librería transformers y endpoints.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Investigación en arquitecturas de espacio de estados: el modelo sirve como banco de pruebas reproducible para comparar mecanismos de atención lineal (Mamba-3, GatedDeltaNet2) a escala controlada, con protocolo idéntico y código de entrenamiento capturable en grafo CUDA.
- Experimentación educativa en modelos de lenguaje a nivel de byte: su tamaño de 685k parámetros y vocabulario de 256 permiten entrenar y analizar el modelo completo en una GPU de portátil en minutos, ideal para cursos y talleres sobre SSM y atención lineal.
- Desarrollo de kernels personalizados: el kernel de escaneo en Triton y la captura en grafo CUDA sirven como referencia para implementar recurrencias complejas de bajo coste de lanzamiento en otros proyectos.
- Prototipado de modelos de lenguaje ultrapequeños: útil para validar pipelines de entrenamiento (EMA, weight decay, programación coseno) antes de escalar a modelos mayores.
- Evaluación de técnicas de fusión con torch.compile: el repositorio demuestra cómo combinar inductor fusion con grafos CUDA manuales sin romper la captura, aplicable a otros modelos recurrentes.
- Generación de texto experimental en inglés a nivel de carácter/byte: puede emplearse para estudiar la calidad de modelos sin tokenizador en dominios pequeños como Tiny Shakespeare.

## Benchmarks y rendimiento

Resultados en Tiny Shakespeare a nivel de byte, protocolo controlado (mismos datos, pasos, batch y secuencia; RTX 4050 de portátil; mejor validación con EMA):

| Modelo | Val bits-per-byte ↓ | Throughput de entrenamiento |
|---|---|---|
| LSTM (128×2) | 2,688 | 394 kB/s |
| GRU + chrono init (128×2) | 2,651 | 363 kB/s |
| Transformer (128×2, 4 cabezas) | 2,447 | 248 kB/s |
| GatedDeltaNet2 (kernel oficial fla) | 2,161 | 34 kB/s |
| Mamba-3 (kernel oficial fla) | 2,134 | 93 kB/s |
| SpikingLM-2 (este modelo) | 2,083 (banda 3 semillas: 2,083–2,094) | 913 kB/s en estado estacionario |

Escalera de calidad a 5.000 pasos (fp32, wd 0.1, EMA, semillas 42/7), luego 12k con la receta final:

| Paso | Val bpb |
|---|---|
| Línea base del escaneo v1 | 2,1505 |
| + acoplamiento dt solo | 2,1643 (peor: pérdida de capacidad) |
| + sesgo B | 2,1537 |
| + trapezoidal (m3t) | 2,1402 |
| → K=1, N=8 ancho sobre fotogramas | 2,115–2,121 |
| → + 12k pasos + wd 0.3 + programación coseno | 2,083–2,094 (3 semillas) |

Notas del autor: todos los números son a 685k parámetros (las líneas base tienen 562–571k, es decir, SpikingLM-2 lleva un 20% más de parámetros, lo que en este régimen limitado por datos es una desventaja); solo Tiny Shakespeare, longitud de secuencia 64. El throughput es batch 32 en estado estacionario (forward+backward+optimizador); el bucle real completo con EMA y evaluación ronda los 700 kB/s. Los kernels oficiales de fla están optimizados por chunks para secuencias largas, no para T=64, y no pueden usar captura de grafo CUDA (los kernels cuDNN/chunked no son seguros para captura), por lo que parte de la brecha de velocidad es estructural y parte es madurez de implementación. Las líneas base se ejecutaron en fp32 eager, el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 685k parámetros en fp32 el modelo ocupa aproximadamente 2,7 MB de pesos, por lo que cabe en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con CUDA; el entrenamiento se validó en una RTX 4050 de portátil.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con CUDA (incluidas RTX 4050 y superiores).
- Opciones de despliegue: transformers (pipeline text-generation), endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: entrenamiento a 913 kB/s en estado estacionario (batch 32) y ~700 kB/s con el bucle completo; no se proporcionan datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Val bpb (Tiny Shakespeare) | Throughput entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpikingLM-2 | 685k | No disponible (seq 64 en entrenamiento) | 2,083 | 913 kB/s | Apache 2.0 | Hugging Face |
| Mamba-3 (kernel oficial fla) | 562–571k | No disponible | 2,134 | 93 kB/s | No disponible | No disponible |
| GatedDeltaNet2 (kernel oficial fla) | 562–571k | No disponible | 2,161 | 34 kB/s | No disponible | No disponible |
| Transformer (128×2, 4 cabezas) | 562–571k | No disponible | 2,447 | 248 kB/s | No disponible | No disponible |
| LSTM (128×2) | 562–571k | No disponible | 2,688 | 394 kB/s | No disponible | No disponible |
| GRU + chrono init (128×2) | 562–571k | No disponible | 2,651 | 363 kB/s | No disponible | No disponible |

## Limitaciones y advertencias

- Escala muy pequeña (685k parámetros) y evaluación únicamente en Tiny Shakespeare con longitud de secuencia 64; el autor no reclama comportamiento a gran escala.
- Solo soporta inglés y entrada a nivel de byte; no hay tokenizador ni capacidades multilingües.
- Riesgo de alucinación y baja calidad de generación fuera del dominio de entrenamiento (Tiny Shakespeare).
- La ventaja de velocidad frente a Mamba-3 y GatedDeltaNet2 es parcialmente estructural (kernels oficiales no capturables en grafo CUDA y optimizados para secuencias largas) y parcialmente debida a la madurez de implementación; no debe extrapolarse a otros regímenes.
- SpikingLM-2 lleva un 20% más de parámetros que las líneas base, lo que en el régimen limitado por datos es una desventaja; escalar el propio modelo a 800k empeoró la calidad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es experimental y no está validado para producción.
- No se documentan resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de cuantización.
- El nombre "SpikingLM" puede inducir a error: no emplea neuronas con picos.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/SpikingLM-2
