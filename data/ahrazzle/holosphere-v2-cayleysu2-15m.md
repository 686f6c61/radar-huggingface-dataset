# ahrazzle/holosphere-v2-cayleysu2-15m

## Resumen

HoloSphere-V2-CayleySU2-15M es un modelo de lenguaje byte-level entrenado desde cero por Moissanite Labs / Foundation-0 (publicado bajo el usuario `ahrazzle` en Hugging Face). Con 14,98 M de parámetros totales (14,90 M sin embeddings), su objetivo no es la conversación ni el seguimiento de instrucciones, sino la investigación sobre extrapolación de contexto mediante una codificación posicional geométrica: en lugar de usar posiciones fijas o RoPE, el modelo propaga el estado de posición como una rotación de cuaternión unitaria sobre la esfera S³, aplicando en cada byte una pequeña rotación SU(2) cuyo producto acumulado actúa como estima de posición.

La innovación técnica principal es el uso de un mapa de Cayley puramente racional y libre de funciones trigonométricas, δu_t = (1 − ‖ω_t‖², 2ω_t) / (1 + ‖ω_t‖²), que evita llamadas a `sin` y `cos` y preserva la norma unitaria a lo largo de escaneos de prefijo largos. El checkpoint está pensado para estudiar comportamiento en contexto largo y kernels reproducibles, y se ejecuta en una única GPU de consumo (NVIDIA RTX 3080 Laptop, 8 GiB) o en CPU mediante el backend de PyTorch.

El compromiso declarado por el autor es explícito: obtiene la mejor extrapolación de contexto 4x a T=2048 (2,5697 BPB frente a 2,9428 del baseline RoPE-2D-nGPT), pero un modelo pre-norm con RoPE sigue siendo mejor en distribución a T=512 (2,5846 frente a 2,6295 de este checkpoint) y consume menos energía. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphereTransformer (`d_model=320`, `n_heads=8`, `n_layers=12`, `base_d_ff=784`, residual SLERP) |
| Parametros totales | 14.979.137 (14,90 M sin embeddings; 83.200 de embedding; 158 tensores FP32) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado y evaluado hasta T=2048 (extrapolacion 4x desde T=512) |
| Tipos de cuantizacion | No disponible (checkpoint en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`holosphere_v2_15m_best.pt`, 59.967.263 B, SHA-256 `3194cea40c305b47fcf539f58822b3a669c27965f287c1d45429fd960e29adb8`) |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas con dimensión de modelo 320 y 8 cabezas de atención, con una dimensión feed-forward base de 784 y una conexión residual basada en interpolación esférica (SLERP). La tokenización es byte-level sobre UTF-8 crudo: 256 tokens de byte más BOS=256, EOS=257 y PAD=258, para un vocabulario de 260 entradas. La codificación posicional se sustituye por un escaneo de holonomía SU(2) ≅ S³ con orden de camino dependiente de los datos: cada byte aplica una rotación pequeña y el producto acumulado de esas rotaciones transporta la posición, análogo a una estima por rumbo en lugar de leer señales de posición fijas.

El mapa de Cayley empleado es trig-free y puramente racional, de modo que el código no invoca `sin` ni `cos` y la norma unitaria se conserva de forma exacta durante el escaneo de prefijo. El entrenamiento se realizó sobre un corpus UTF-8 disjunto de 2.570.357 bytes para train y 1.662.594 bytes para evaluación. No se documenta en la model card el uso de RLHF, DPO ni datos sintéticos. La pila de kernels CUDA/PTX para Ampere `sm_86` consta de 27/27 kernels sin derrames a memoria local (0 `ld/st.local` en PTX, 0 `LDL`/`STL` en SASS) y 24/24 comprobaciones de paridad en CPU en tres modos. El álgebra de cuaterniones está verificada formalmente con Lean 4.36.0: 36/36 teoremas en `Init` puro sobre cuaterniones enteros `QuatZ` (51/51 en la rama `main` más reciente del repositorio).

## Capacidades

- Generación de texto a nivel de byte (predicción del siguiente byte UTF-8).
- Modelado de lenguaje y evaluación de perplejidad/BPB en contexto largo.
- Extrapolación de contexto hasta 4x la longitud de entrenamiento (T=2048).
- Ejecución en GPU de consumo (RTX 3080 Laptop, 8 GiB) y en CPU vía PyTorch.
- No soporta tool calling ni function calling (no documentado).
- No soporta modo agente ni razonamiento multi-paso (checkpoint de investigación, no instruccional).
- Multilingüe: no; entrenado únicamente en inglés.
- No dispone de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Investigación en codificaciones posicionales geométricas: el modelo sirve como banco de pruebas reproducible para comparar holonomía SU(2) frente a RoPE en tareas de extrapolación de contexto, con métricas BPB a T=512 y T=2048 y paridad de parámetros controlada (±0,18 %).
- Validación de kernels CUDA sin derrames: los 27 kernels `sm_86` documentados permiten estudiar el impacto de la ausencia de `ld/st.local` en rendimiento y consumo energético (0,57368 mJ/tok bruto a T=512).
- Verificación formal de álgebra numérica: los teoremas Lean sobre `QuatZ` permiten auditar independientemente las identidades de cuaterniones usadas en el entrenamiento y la inferencia.
- Experimentos de eficiencia energética: con 180.651,8 tok/s de inferencia a T=512 en una GPU de portátil, es adecuado para medir coste energético por token en arquitecturas alternativas.
- Docencia y prototipado de modelos byte-level: su tamaño de 14,98 M de parámetros y su tokenizador de 260 entradas lo hacen manejable para estudiar tokenización sin subpalabras y dinámica de estados recurrentes geométricos.
- Reproducción de checkpoints: el SHA-256 verificado y el tamaño exacto del artefacto (59.967.263 B) permiten integrarlo en pipelines de evaluación reproducibles con semillas fijas (42, 137, 2026).

## Benchmarks y rendimiento

Evaluaciones realizadas en NVIDIA GeForce RTX 3080 Laptop GPU (GA104M, 8 GiB, driver 615.78.08) con telemetría aislada, 3 semillas {42, 137, 2026}, orden de brazos rotado por semilla y paridad de parámetros no-embedding de ±0,18 % (14,88 M–14,92 M).

| Modelo (14,88M–14,92M no-emb) | T=512 BPB | T=2048 BPB (4x OOD) | Notas |
|---|---|---|---|
| HoloSphere-V2-CayleySU2-15M (seed 42, este checkpoint) | 2,6295 | 2,5697 | Mejor 4x OOD a igual reloj de pared; media de 3 semillas 2,6098 a T=2048 |
| HoloSphere-V2-SU2-Unlooped (brazo primario preregistrado) | 2,6545 | 2,6484 | Superó las tres puertas: −10,00 % vs RoPE-2D-nGPT a T=2048 (p_t=0,00076) y p_t=0,00823 a T=512 |
| RoPE-2D-nGPT (baseline) | No disponible | 2,9428 | Baseline de comparación para extrapolación |
| RoPE-2D-Std (baseline) | 2,5846 | No disponible | Mejor en distribución a T=512 que este checkpoint |

| Métrica adicional | Valor |
|---|---|
| Velocidad de inferencia | 180.651,8 tok/s a T=512 |
| Energía bruta | 0,57368 mJ/tok a T=512 |
| Corpus de entrenamiento | 2.570.357 bytes UTF-8 (train) / 1.662.594 bytes (eval) |

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 59.967.263 B en FP32 (≈57 MiB de pesos), por lo que la inferencia cabe holgadamente en cualquier GPU con 1–2 GiB libres, incluyendo activaciones para T=2048.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (8 GiB, GA104M) es el hardware de referencia validado; cualquier GPU Ampere `sm_86` o superior es compatible con los kernels CUDA/PTX documentados.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 2 GiB de VRAM; también en CPU mediante el backend de PyTorch (se documentan 24/24 comprobaciones de paridad en CPU en tres modos).
- Opciones de despliegue: PyTorch nativo (formato `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput: 180.651,8 tok/s de inferencia a T=512 en RTX 3080 Laptop; consumo bruto de 0,57368 mJ/tok a T=512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V2-CayleySU2-15M | 14,98 M (14,90 M no-emb) | Hasta T=2048 (4x extrapolación) | 2,6295 BPB a T=512; 2,5697 BPB a T=2048 | Apache 2.0 | Hugging Face (`ahrazzle/holosphere-v2-cayleysu2-15m`), PyTorch |
| HoloSphere-V2-SU2-Unlooped | 14,88M–14,92M no-emb | Hasta T=2048 | 2,6545 BPB a T=512; 2,6484 BPB a T=2048 | Apache 2.0 (según colección del autor) | Colección Aletheia del autor |
| RoPE-2D-nGPT (baseline) | ~14,9 M no-emb | T=2048 evaluado | 2,9428 BPB a T=2048 | No disponible | Baseline interno de la evaluación |
| RoPE-2D-Std (baseline) | ~14,9 M no-emb | T=512 evaluado | 2,5846 BPB a T=512 | No disponible | Baseline interno de la evaluación |

No se dispone de comparación con modelos públicos de terceros de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: no está entrenado para chat, seguimiento de instrucciones ni uso conversacional; no debe desplegarse como asistente.
- En distribución (T=512) rinde peor que un pre-norm RoPE estándar (2,6295 frente a 2,5846 BPB) y consume más energía, según el propio autor.
- Tokenización byte-level: genera secuencias byte a byte, lo que implica secuencias más largas que con tokenizadores BPE y mayor coste por palabra.
- Solo inglés: no hay soporte multilingüe documentado.
- Corpus de entrenamiento muy pequeño (2,57 MB de train), por lo que el conocimiento factual y la generalización fuera de dominio son muy limitados.
- Riesgo de alucinación: no evaluado ni documentado; en un modelo de 15 M de parámetros entrenado en 2,57 MB es esperable una fidelidad factual muy baja.
- Sesgos: no se documentan análisis de sesgos; el corpus es de procedencia no especificada.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo no es apto para producción como generador de contenido.
- Dependencia de kernels `sm_86`: el rendimiento validado se refiere a Ampere `sm_86`; otras arquitecturas no están verificadas en la documentación.
- El mejor resultado 4x OOD (2,5697 BPB) corresponde a la semilla 42; la media de 3 semillas es 2,6098, por lo que conviene no extrapolar el valor puntual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/holosphere-v2-cayleysu2-15m
- Colección Aletheia (arquitecturas geométricas): https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio de arquitectura y pruebas formales: https://github.com/Moissanite-Labs/holosphere
- Kernels CUDA/PTX: https://github.com/Moissanite-Labs/silikernels
- Perfil del autor: https://huggingface.co/ahrazzle
