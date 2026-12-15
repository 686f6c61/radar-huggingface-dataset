# DevHunterAI/SpikingLM

## Resumen

SpikingLM es un modelo de lenguaje byte-level de 534.048 parámetros desarrollado por DevHunterAI y publicado en Hugging Face bajo licencia Apache 2.0. Nace como resultado de un estudio de ablación sistemático sobre la familia de arquitecturas de redes neuronales con picos (SNN) aplicadas al modelado de lenguaje, partiendo de NeuronSpark (arXiv:2603.16148). La conclusión central del trabajo es que ninguno de los mecanismos de picos aporta beneficio: la arquitectura ganadora es un modelo de espacio de estados (SSM) con scan lineal selectivo dependiente de la entrada, sin picos en ninguna capa.

El modelo procesa bytes directamente (vocabulario de 256, sin tokenizador) y utiliza una recurrencia lineal con dinámica dependiente de la entrada, al estilo de Mamba y S4, junto con una FFN con puerta SiLU. Su relevancia actual es metodológica: documenta con evidencia controlada por qué los picos binarios perjudican la calidad y la velocidad en modelos de lenguaje pequeños, y demuestra que un scan lineal selectivo sin picos alcanza mejor calidad (2,15 bits-per-byte en Tiny Shakespeare) con aproximadamente 10 veces más throughput de entrenamiento que el baseline con picos.

Se trata de un modelo de investigación a escala muy reducida (534k parámetros, contexto de 64 bytes, un único dataset de 1 MB), no de un modelo listo para producción. Su valor reside en la reproducibilidad del estudio de ablación y en el kernel Triton fusionado que acompaña al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model (SSM) con selective linear scan dependiente de la entrada; 2 bloques pre-LN; sin mecanismos de picos |
| Parametros totales | 534.048 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 64 bytes (secuencia de entrenamiento); no se documenta ventana de inferencia mayor |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors, presumiblemente fp32/fp16; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 256 (byte-level, sin tokenizador) |
| Dimensiones | D=96, N=4, K=2, 2 capas |

## Arquitectura y entrenamiento

La arquitectura consta de dos bloques pre-LN. Cada bloque incluye un bloque de scan selectivo con decaimiento dependiente de la entrada β(t) = σ(W_β x + b_β) y ganancia α(t) = softplus(W_α x + b_α), que gobiernan la recurrencia lineal V_t = β_t · V_{t-1} + α_t · I_t sobre un estado oculto expandido D×N con inicialización multi-escala (β ∈ [0,8, 0,99]) y escalado de entrada que preserva la varianza. La salida se calcula como W_out · V ⊙ gate + skip. A esto le sigue una FFN con puerta SiLU (estilo SwiGLU). La lectura final promedia K=2 frames, aplica una proyección de decodificación y usa embeddings atados. La entrada byte-level repite cada embedding de token en K frames.

El entrenamiento se realizó sobre Tiny Shakespeare byte-level (split 90/10, aproximadamente 1 MB), con secuencia de 64, batch 32, AdamW con lr 2e-3 con decaimiento lineal hasta el 10 %, weight decay 0,1, grad clip 1,0 y EMA de pesos con decaimiento 0,999. Se entrenaron 5000 pasos (unos 70 segundos en una RTX 4050 de portátil con el kernel Triton fusionado). El checkpoint publicado corresponde a la semilla 42, con validación de 2,157 bits-per-byte (reproducido a 2,1505 con la ruta de entrenamiento con kernel fusionado).

La innovación técnica destacable es el kernel Triton fusionado (`scan_fused.py`): la modulación dependiente de la entrada (puerta de decaimiento sigmoide, ganancia softplus, escalado de entrada) se calcula dentro del propio kernel de scan, de modo que los intermedios nunca pasan por memoria. El kernel es exacto (validado contra autograd a precisión fp32) y reduce el tiempo de entrenamiento unas 3 veces respecto al scan paralelo de PyTorch.

## Capacidades

- Generación de texto byte-level en inglés, sin tokenizador (vocabulario de 256 bytes).
- Modelado de lenguaje autoregresivo con recurrencia lineal selectiva dependiente de la entrada.
- Scan lineal paralelizable en profundidad log2(T), con kernel Triton fusionado para entrenamiento e inferencia.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (solo inglés, y a escala de juguete).
- No dispone de modo thinking, visión ni audio.
- Capacidad de investigación: reproduce el estudio de ablación sobre mecanismos de picos (PLIF selectivo, reset sustractivo, puerta de picos en la FFN).

## Casos de uso

- Estudio de ablación reproducible: el modelo sirve como referencia controlada para comparar arquitecturas SSM frente a SNN y Transformer a escala pequeña, con protocolo fijo (mismos datos, pasos, batch y secuencia) y métrica bits-per-byte.
- Docencia e investigación en SSM: permite ilustrar en un único archivo de menos de 1 MB cómo funciona un scan lineal selectivo con decaimiento y ganancia dependientes de la entrada, sin la complejidad de un modelo grande.
- Validación de kernels personalizados: el kernel Triton fusionado incluido en el repositorio se puede usar para verificar exactitud frente a autograd en fp32 y medir speedups de entrenamiento en GPUs consumer.
- Generación de texto de juguete en inglés: con contexto de 64 bytes y 534k parámetros, puede generar fragmentos estilo Shakespeare (el autor muestra una muestra de Romeo y Julieta) para demos de bajo coste en portátil.
- Benchmark de throughput en GPUs consumer: al entrenar en unos 70 segundos en una RTX 4050, es útil como caso de prueba para medir rendimiento de frameworks de scan y de compilación Triton.
- Base para experimentos de regularización: el estudio muestra que weight decay 0,1 más EMA igualan o superan el efecto regularizador atribuido al ruido de los picos, lo que permite diseñar experimentos comparativos sobre regímenes de baja capacidad y datos limitados.
- Punto de partida para extensiones byte-level: al no requerir tokenizador, es adecuado para prototipos de modelado de lenguaje sobre bytes en dominios con vocabulario abierto o ruidoso.

## Benchmarks y rendimiento

Resultados publicados por el autor en Tiny Shakespeare byte-level, protocolo controlado (mismos datos, pasos, batch y secuencia, RTX 4050 de portátil):

| Modelo | Val bits-per-byte (↓) | Throughput de entrenamiento |
|---|---|---|
| LSTM (128×2) | 2,688 | 394 kB/s |
| GRU + chrono init (128×2) | 2,651 | 363 kB/s |
| Transformer (128×2, 4 cabezas) | 2,447 | 248 kB/s |
| NeuronSpark-mini (reimplementación fiel) | 2,199 | ~15 kB/s |
| SpikingLM (este modelo) | 2,15 (2 semillas: 2,147 y 2,156) | 153 kB/s |

Cadena de ablación publicada:

| Ablación | Val bpb | Interpretación |
|---|---|---|
| Spiking fiel (PLIF selectivo + reset sustractivo) | 2,20-2,28 | Referencia |
| − reset de picos (scan lineal selectivo puro) | 2,27-2,28 | Calidad preservada; scan paralelizable: 11x de speedup en el scan |
| − puerta de picos en la FFN (sustituida por puerta SiLU) | 2,24 | Las activaciones binarias cuestan calidad real en la FFN |
| + proyección de decodificación + wd 0,1 + receta EMA | 2,15 | El régimen de baja capacidad y datos limitados necesita regularización explícita |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en fp32 (534.048 parámetros); cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU, incluida una RTX 4050 de portátil (el autor entrenó en ella en unos 70 segundos). No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todas las actuales y en integradas; también en CPU.
- Opciones de despliegue: el repositorio usa `transformers` y `safetensors` con una clase `SpikingLM` propia (`model.py`) y un método `generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: throughput de entrenamiento de 153 kB/s en RTX 4050 de portátil con el kernel Triton fusionado; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Val bpb (Tiny Shakespeare) | Throughput entrenamiento | Licencia |
|---|---|---|---|---|---|
| SpikingLM | 534k | 64 bytes | 2,15 | 153 kB/s | Apache 2.0 |
| NeuronSpark-mini | ~600k (escala del estudio) | 64 bytes | 2,199 | ~15 kB/s | No disponible |
| Transformer (128×2, 4 cabezas) | ~600k (escala del estudio) | 64 bytes | 2,447 | 248 kB/s | No disponible |
| GRU + chrono init (128×2) | ~600k (escala del estudio) | 64 bytes | 2,651 | 363 kB/s | No disponible |
| LSTM (128×2) | ~600k (escala del estudio) | 64 bytes | 2,688 | 394 kB/s | No disponible |

## Limitaciones y advertencias

- Escala de juguete: 534k parámetros, un único dataset (Tiny Shakespeare, ~1 MB) y secuencia de 64. El autor declara explícitamente que no hace afirmaciones sobre comportamiento a gran escala.
- Solo inglés y solo byte-level: no hay tokenizador ni soporte multilingüe; la calidad es la de un modelo de demostración.
- Riesgo de alucinación y texto incoherente: con 534k parámetros, la generación es gramaticalmente frágil y no apta para producción.
- Contexto muy corto (64 bytes): inadecuado para conversaciones multi-turno, documentos o cualquier tarea que requiera memoria extensa.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo no ofrece garantías de calidad para producción.
- El nombre "SpikingLM" puede inducir a error: la arquitectura final no contiene mecanismos de picos; es un SSM con scan lineal selectivo.
- No se documentan cuantizaciones ni formatos GGUF; el despliegue fuera de PyTorch/transformers requiere conversión manual.
- El estudio de ablación se limita a una métrica (bits-per-byte) y a una GPU concreta; los speedups pueden variar en otro hardware.
- El kernel Triton fusionado requiere GPU compatible con Triton; no se documenta su funcionamiento en CPU.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/SpikingLM
- Paper de referencia NeuronSpark: arXiv:2603.16148 (https://arxiv.org/abs/2603.16148)
- Repositorio del modelo: no disponible como enlace independiente; el código (`model.py`, `scan_fused.py`) se cita en la model card del Hub.
- Demo: no disponible.
