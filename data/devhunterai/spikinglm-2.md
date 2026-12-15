# DevHunterAI/SpikingLM-2

## Resumen

SpikingLM-2 es un modelo de lenguaje de nivel byte desarrollado por DevHunterAI, con 684.576 parámetros, construido sobre un mecanismo de scan selectivo complejo acoplado a dt (dt-coupled complex-valued selective scan). A pesar de su nombre, no utiliza neuronas con picos: la línea SpikingLM v1 demostró que los modelos de lenguaje con picos no necesitan sus picos, y v2 se centra en la familia de atención lineal moderna, adoptando mecanismos de la arquitectura Mamba-3 y superándola en calidad y rendimiento de entrenamiento a escala controlada.

El modelo opera sin tokenizador (vocabulario de 256 bytes) y está diseñado para entrenamiento e inferencia de bajo coste en GPU de consumo, con un bucle de optimización completamente capturado en CUDA graphs. Su relevancia radica en demostrar que un scan complejo personalizado puede ser capture-safe, algo que la atención y las RNN cuDNN no pueden lograr, lo que permite reducir la latencia de la cadena de kernels en entrenamiento a escala pequeña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model con scan selectivo complejo acoplado a dt, 2 bloques pre-LN, FFN con puerta SiLU (estilo SwiGLU) |
| Parametros totales | 684.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq len 64) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura consta de dos bloques pre-LN. Cada bloque incluye un scan complejo con timestep dependiente de la entrada `dt = softplus(W_dt x + b_dt)`, decaimiento `β = exp(−dt·a)` y rotación `φ = dt·θ`, con `a` y `θ` aprendidos estáticamente por canal con inicialización de frecuencia geométrica. El mezclado de entrada trapezoidal equivale a una convolución de 2 taps integrada en la recurrencia: `v_t = β·R(φ)·(v_{t−1} + (1−λ)dt·x_{t−1}) + λ·dt·x_t`. Como rotación, decaimiento y ganancia de entrada escalan con el mismo dt, los timesteps pequeños implican ángulos pequeños, garantizando por construcción el régimen de preservación de memoria. El bloque se completa con una FFN con puerta SiLU y decodificación con embeddings atados y proyección aprendida. Dimensiones: D=96, N=8 de ancho de scan, 2 capas.

El entrenamiento se realizó en Tiny Shakespeare a nivel de byte con protocolo controlado (mismos datos, pasos, batch y secuencia, GPU RTX 4050 de portátil, mejor val con EMA). La velocidad se logra mediante un kernel de scan fusionado en Triton (modulación dependiente de la entrada calculada dentro de la recurrencia, exacto frente a autograd con ≤4e-7), `torch.compile` con fusión de inductor pero sin cudagraph interno (`max-autotune-no-cudagraphs`), y captura de todo el paso de entrenamiento (forward, backward, clipping de gradientes, AdamW) en un único CUDA graph manual. La decisión clave fue el diagnóstico de que el scan está limitado por latencia: la expansión de frame K=1 reduce la cadena serial de 128 a 64 pasos y N=8 canales anchos son casi gratuitos en régimen limitado por latencia, mejorando calidad y duplicando throughput.

## Capacidades

- Generación de texto a nivel de byte (sin tokenizador, vocabulario de 256).
- Modelado de lenguaje autorregresivo con estado recurrente complejo.
- Entrenamiento de alto rendimiento en GPU de consumo gracias a CUDA graphs y kernel Triton capture-safe.
- Inferencia con `transformers` (pipeline `text-generation`).
- Capacidad de procesar secuencias mediante scan selectivo con memoria de estado.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito según la información disponible.
- Soporte multilingüe limitado al inglés (`language: en`).

## Casos de uso

- Investigación en arquitecturas state-space: el modelo sirve como banco de pruebas reproducible para comparar scan complejo acoplado a dt frente a Mamba-3, GatedDeltaNet2 y RNN clásicas en Tiny Shakespeare con protocolo controlado.
- Experimentación con CUDA graphs en entrenamiento: su bucle de entrenamiento completamente capturado en un único graph manual es un ejemplo práctico para desarrolladores que quieran reducir la latencia de dispatch de Python en modelos pequeños.
- Prototipado de modelos de lenguaje a nivel de byte: útil para tareas donde no se quiere tokenizador, como modelado de texto crudo, análisis de bytes o investigación de compresión.
- Educación y divulgación: modelo de 685k parámetros entrenable en un portátil con RTX 4050, adecuado para demostrar conceptos de SSM, scan selectivo y optimización de kernels.
- Benchmarking de kernels Triton: el kernel de scan fusionado y su comparación de exactitud frente a autograd (≤4e-7) sirven como referencia para validar implementaciones propias.
- Generación de texto experimental en entornos con recursos muy limitados: al caber en GPU de consumo y tener licencia Apache 2.0, puede integrarse en demos locales de generación de texto a nivel de byte.

## Benchmarks y rendimiento

Resultados en Tiny Shakespeare byte-level, protocolo controlado (mismos datos, pasos, batch y secuencia, RTX 4050 de portátil, mejor val con EMA):

| Modelo | Val bits-per-byte ↓ | Throughput de entrenamiento |
|---|---|---|
| LSTM (128×2) | 2.688 | 394 kB/s |
| GRU + chrono init (128×2) | 2.651 | 363 kB/s |
| Transformer (128×2, 4 heads) | 2.447 | 248 kB/s |
| GatedDeltaNet2 (kernel oficial fla) | 2.161 | 34 kB/s |
| Mamba-3 (kernel oficial fla) | 2.134 | 93 kB/s |
| SpikingLM-2 (este modelo) | 2.083 (banda de 3 semillas 2.083–2.094) | 913 kB/s en régimen estable |

Escalera de calidad a 5000 pasos (fp32, wd 0.1, EMA, semillas 42/7), luego 12k con la receta final:

| Paso | Val bpb |
|---|---|
| Baseline scan v1 | 2.1505 |
| + acoplamiento dt solo | 2.1643 (peor, pérdida de capacidad) |
| + sesgo B | 2.1537 |
| + trapezoidal (m3t) | 2.1402 |
| → K=1, N=8 ancho sobre frames | 2.115–2.121 |
| → + 12k pasos + wd 0.3 + schedule coseno | 2.083–2.094 (3 semillas) |

Notas del autor: frente a Mamba-3 mejora calidad y es ~10x más rápido en entrenamiento; frente a GatedDeltaNet2 mejora 0.08 bpb y ~27x throughput; frente a LSTM/GRU es 2.3-2.5x más rápido con mejor calidad. Todos los números a 685k parámetros (baselines 562-571k), solo Tiny Shakespeare, seq len 64. El throughput indicado es batch32 en régimen estable (forward+backward+optimizador); el bucle real completo con EMA y evaluación ronda ~700 kB/s.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño (685k parámetros); no se proporciona cifra exacta en la información disponible.
- GPU recomendadas: el modelo se entrenó en una RTX 4050 de portátil; por su tamaño cabe en cualquier GPU de consumo moderna.
- Cabe en GPU de consumo: sí, incluida RTX 4050 y superiores; también es viable en CPU por el reducido número de parámetros.
- Opciones de despliegue: `transformers` (pipeline `text-generation`), con soporte de `endpoints_compatible`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: throughput de entrenamiento de 913 kB/s en régimen estable (batch32) y ~700 kB/s en el bucle completo con EMA y evaluación; no se proporcionan cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Val bpb (Tiny Shakespeare) | Throughput entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpikingLM-2 | 685k | 2.083 | 913 kB/s | Apache 2.0 | Hugging Face (DevHunterAI/SpikingLM-2) |
| Mamba-3 (kernel oficial fla) | 562-571k (baseline) | 2.134 | 93 kB/s | no disponible | no disponible |
| GatedDeltaNet2 (kernel oficial fla) | 562-571k (baseline) | 2.161 | 34 kB/s | no disponible | no disponible |
| Transformer (128×2, 4 heads) | 562-571k (baseline) | 2.447 | 248 kB/s | no disponible | no disponible |
| LSTM (128×2) | 562-571k (baseline) | 2.688 | 394 kB/s | no disponible | no disponible |
| GRU + chrono init (128×2) | 562-571k (baseline) | 2.651 | 363 kB/s | no disponible | no disponible |

## Limitaciones y advertencias

- Escala muy pequeña (685k parámetros) y entrenamiento únicamente en Tiny Shakespeare con seq len 64; no hay afirmaciones sobre comportamiento a gran escala.
- Solo soporta inglés (`language: en`) y opera a nivel de byte, sin tokenizador.
- Los baselines tienen 562-571k parámetros frente a los 685k de SpikingLM-2; el autor señala que llevar su propio modelo a 800k empeoró la calidad en este régimen limitado por datos.
- Parte de la ventaja de throughput frente a Mamba-3 y GatedDeltaNet2 es estructural: los kernels oficiales de fla están optimizados para secuencias largas, no para T=64, y no pueden usar CUDA graph capture; los baselines se ejecutaron en eager fp32 con el mismo protocolo.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero un modelo entrenado solo en Tiny Shakespeare no es apto para producción general.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para tareas reales de producción.
- No se han publicado datos de cuantización, contexto máximo ni benchmarks fuera de Tiny Shakespeare.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/SpikingLM-2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
