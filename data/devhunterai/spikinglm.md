# DevHunterAI/SpikingLM

## Resumen

SpikingLM es un modelo de lenguaje a nivel de byte de 534.048 parámetros desarrollado por DevHunterAI, construido sobre un escaneo lineal selectivo dependiente de la entrada (input-dependent selective linear scan) y publicado bajo licencia Apache 2.0. Su interés no reside en su capacidad, sino en su metodología: es el resultado de un estudio de ablación sistemático sobre la familia de arquitecturas de redes neuronales de impulsos (SNN) para lenguaje, partiendo de NeuronSpark (arXiv:2603.16148).

La conclusión del estudio es contraintuitiva: eliminar todos los mecanismos de impulsos mejora la calidad, la velocidad, o ambas. La arquitectura ganadora no contiene ningún impulso. El modelo procesa bytes directamente (vocabulario de 256, sin tokenizador), usa 2 capas pre-LN con estado oculto expandido D=96, N=4 y repetición de K=2 frames por token, y alcanza 2,15 bits por byte en Tiny Shakespeare.

Es relevante ahora porque cuestiona empíricamente el paradigma SNN en modelos de lenguaje a pequeña escala y porque demuestra que la recurrencia lineal selectiva (familia Mamba/S4) puede superar a un transformer pequeño en calidad y velocidad de entrenamiento en ese régimen, con un kernel Triton fusionado que paraleliza el escaneo en profundidad log2(T).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model con selective linear scan, 2 bloques pre-LN, FFN con gate SiLU, input a nivel de byte |
| Parametros totales | 534.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con seq len 64 en Tiny Shakespeare) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La entrada es byte a byte (vocabulario de 256, sin tokenizador). Cada embedding de token se repite K=2 frames y una pila de 2 bloques pre-LN procesa la secuencia de frames. El bloque principal es un selective scan con decaimiento dependiente de la entrada β(t) = σ(W_β x + b_β) y ganancia α(t) = softplus(W_α x + b_α), que gobiernan la recurrencia lineal V_t = β_t·V_{t-1} + α_t·I_t sobre un estado oculto expandido D×N. La inicialización de β es multi-escala en [0,8, 0,99] con escalado de entrada que preserva la varianza. La salida es W_out·V ⊙ gate más una conexión skip. Le sigue una FFN con gate SiLU (estilo SwiGLU). La lectura final promedia los K frames, aplica una proyección de decode y usa embeddings atados.

El entrenamiento se realizó sobre Tiny Shakespeare en un protocolo controlado (mismos datos, mismos pasos, mismo batch y secuencia) en una única GPU RTX 4050 de portátil. La receta final incluye proyección de decode, weight decay 0,1 y entrenamiento con EMA, necesarios en un régimen de poca capacidad y datos limitados. El autor incluye un kernel Triton fusionado (`scan_fused.py`) que calcula la modulación dependiente de la entrada dentro del kernel de escaneo, evitando materializar intermedios en memoria; se validó frente a autograd a precisión fp32 y reproduce el resultado publicado (2,1505 bpb) reduciendo el tiempo de entrenamiento unas 3 veces respecto al escaneo PyTorch paralelo.

## Capacidades

- Generación de texto a nivel de byte en inglés (Tiny Shakespeare como dominio de entrenamiento).
- Modelado de lenguaje autorregresivo con recurrencia lineal selectiva O(T) en lugar de atención O(T²).
- Escaneo paralelizable en profundidad log2(T) gracias a la asociatividad de la recurrencia lineal.
- Kernel Triton fusionado para entrenamiento e inferencia con modulación dentro del kernel.
- No dispone de tool calling, function calling, modo de razonamiento multi-paso ni capacidades de agente.
- No dispone de visión, audio ni capacidades multimodales.
- Multilingüe: no; solo inglés (y, por ser byte-level, cualquier secuencia de bytes es representable, aunque el modelo no está entrenado para otros idiomas).
- No usa etiquetas think ni modos de pensamiento.

## Casos de uso

- Investigación sobre arquitecturas SSM y SNN: el modelo sirve como referencia reproducible para comparar recurrencias lineales selectivas frente a transformers y SNN en un protocolo controlado de bajo coste (una GPU de portátil).
- Estudio de ablaciones: el repositorio documenta la cadena de ablaciones (reset de impulso, gate de FFN con impulsos, receta de regularización) y permite reproducir cada variante para validar conclusiones sobre mecanismos concretos.
- Docencia y divulgación: con 534k parámetros y entrenamiento en Tiny Shakespeare, es un ejemplo manejable para explicar state-space models, escaneos selectivos y kernels fusionados en Triton.
- Prototipado de kernels: el kernel Triton fusionado (`scan_fused.py`) puede reutilizarse como base para implementar escaneos selectivos en modelos mayores.
- Generación de texto de dominio restringido: dado su entrenamiento en Tiny Shakespeare, puede generar diálogos con el estilo del corpus, útil como demo de pipeline byte-level sin tokenizador.
- Benchmark de throughput de entrenamiento: sirve para medir y comparar velocidades de entrenamiento (kB/s) entre implementaciones eager, torch.compile y kernels fusionados en GPUs consumer.

## Benchmarks y rendimiento

Resultados publicados por el autor en Tiny Shakespeare byte-level, protocolo controlado (mismos datos, pasos, batch y secuencia, RTX 4050):

| Modelo | Val bits-per-byte ↓ | Throughput de entrenamiento |
|---|---|---|
| LSTM (128×2) | 2,688 | 394 kB/s |
| GRU + chrono init (128×2) | 2,651 | 363 kB/s |
| Transformer (128×2, 4 cabezas) | 2,447 | 248 kB/s |
| NeuronSpark-mini (reimplementación fiel) | 2,199 | ~15 kB/s |
| SpikingLM (este modelo) | 2,15 (2 semillas: 2,147 y 2,156) | 326 kB/s |
| Mamba-3 (flash-linear-attention, eager fp32) | 2,134 | 93 kB/s |
| Gated DeltaNet-2 (flash-linear-attention, eager fp32) | 2,161 | 34 kB/s |

Ablaciones publicadas:

| Ablación | Val bpb | Interpretación |
|---|---|---|
| Spiking fiel (PLIF selectivo + reset sustractivo) | 2,20-2,28 | Referencia |
| − reset de impulso (scan lineal selectivo puro) | 2,27-2,28 | Calidad preservada, escaneo paralelizable: 11x de aceleración del scan |
| − gate de FFN con impulsos (sustituido por gate SiLU) | 2,24 | Las activaciones binarias cuestan calidad real en la FFN |
| + proyección de decode + wd 0,1 + EMA | 2,15 | El régimen de poca capacidad necesita regularización explícita |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (534.048 parámetros, aproximadamente 2,1 MB de pesos en fp32); el consumo real lo domina el runtime, no el modelo.
- GPU recomendadas: cualquier GPU con soporte de PyTorch; el autor entrenó en una RTX 4050 de portátil. El kernel Triton fusionado requiere una GPU compatible con Triton (NVIDIA, o AMD con ROCm).
- Cabe en cualquier GPU consumer, incluida una RTX 3050 o inferior, y también en CPU para inferencia en fp32.
- Opciones de despliegue: PyTorch con `transformers` (el repo usa `library_name: transformers` y está marcado como `endpoints_compatible`), carga directa con `safetensors.torch.load_file` y el código del modelo (`model.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el throughput de entrenamiento publicado es de 326 kB/s en una RTX 4050 (con torch.compile + bf16 autocast y el scan en fp32). No se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Val bpb (Tiny Shakespeare) | Throughput entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SpikingLM | 534.048 | no disponible (entrenado a seq len 64) | 2,15 | 326 kB/s | Apache 2.0 | Hugging Face |
| NeuronSpark-mini (reimpl.) | ~600k (según el autor) | no disponible | 2,199 | ~15 kB/s | no disponible | no disponible (reimplementación) |
| Mamba-3 (flash-linear-attention) | no disponible | no disponible | 2,134 | 93 kB/s | no disponible | no disponible |
| Gated DeltaNet-2 (flash-linear-attention) | no disponible | no disponible | 2,161 | 34 kB/s | no disponible | no disponible |
| Transformer (128×2, 4 cabezas) | ~600k (según el autor) | no disponible | 2,447 | 248 kB/s | no disponible | no disponible |

## Limitaciones y advertencias

- Escala mínima: todos los resultados son a ~600k parámetros y sobre Tiny Shakespeare; el autor declara explícitamente que no hace afirmaciones sobre comportamiento a gran escala.
- Contexto corto: el entrenamiento se realizó con longitud de secuencia 64; no hay evidencia de generalización a contextos largos pese a la complejidad O(T) del scan.
- Solo inglés y dominio restringido: entrenado en Tiny Shakespeare; la generación fuera de ese registro será de baja calidad.
- Riesgo de alucinación y texto incoherente: con 534k parámetros y byte-level, la salida es limitada y puede degradarse fuera de la distribución de entrenamiento.
- Sin tokenizador: al operar a nivel de byte, la secuencia es más larga para el mismo texto, lo que afecta al coste computacional en textos reales.
- Sin capacidades de producción: no hay tool calling, agentes, visión ni modo de razonamiento; no está pensado para despliegue en aplicaciones reales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no tiene utilidad práctica fuera de investigación y docencia.
- Dependencia del kernel Triton: las ventajas de velocidad publicadas asumen GPU compatible con Triton; en CPU o sin el kernel, el rendimiento será distinto.
- Repositorio de tamaño 0.0 GB y solo 1 like y 162 descargas en el momento de la consulta: ecosistema mínimo, sin garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/DevHunterAI/SpikingLM
- Paper de referencia (NeuronSpark): arXiv:2603.16148 (según los metadatos del modelo)
