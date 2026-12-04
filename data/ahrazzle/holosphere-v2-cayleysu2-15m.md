# ahrazzle/holosphere-v2-cayleysu2-15m

## Resumen

HoloSphere-V2-CayleySU2-15M es un modelo de lenguaje de 14,98 millones de parámetros (14,90 M sin embeddings) desarrollado desde cero por Moissanite Labs / Foundation-0 (autor `ahrazzle`). Se trata de un modelo byte-level que opera sobre una arquitectura propia denominada `HoloSphereTransformer`, en la que el mecanismo de atención se sustituye por un escaneo de prefijo basado en holonomía SU(2) sobre la 3-esfera, parametrizada mediante el mapa de Cayley racional. El modelo se distribuye bajo licencia Apache 2.0 y está orientado exclusivamente al inglés.

La relevancia del modelo no reside en su capacidad de generación —es un modelo de juguete de 15 M de parámetros entrenado con apenas 2,57 MB de texto—, sino en su propuesta arquitectónica: demuestra que es posible obtener extrapolación de contexto 4x (de 512 a 2048 tokens) con una degradación de perplejidad muy inferior a la de baselines RoPE, y todo ello sin llamadas trascendentales `sin`/`cos` en el kernel. El checkpoint incluye kernels CUDA/PTX verificados sin spill para arquitecturas Ampere `sm_86` y demostraciones formales en Lean 4 de los invariantes algebraicos del modelo.

Se publica como artefacto de investigación exploratorio (semilla 42) dentro de la colección Aletheia de arquitecturas geométricas, con telemetría energética medida por NVML sobre una RTX 3080 Laptop. No está pensado para uso en producción ni para tareas reales de generación de texto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `HoloSphereTransformer` (holonomía SU(2) con mapa de Cayley racional, residual SLERP) |
| Parametros totales | 14.979.137 (14.895.937 sin embedding; 83.200 en embedding; 158 tensores FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de entrenamiento; extrapolación verificada a 2048 tokens (4x) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en `.pt`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`holosphere_v2_15m_best.pt`, 59.967.263 bytes) |

Otros datos técnicos: `d_model=320`, `n_heads=8`, `n_layers=12`, `base_d_ff=784`, `vocab_size=260` (bytes UTF-8 0..255 más `BOS=256`, `EOS=257`, `PAD=258`). SHA-256 del checkpoint: `3194cea40c305b47fcf539f58822b3a669c27965f287c1d45429fd960e29adb8`.

## Arquitectura y entrenamiento

El modelo abandona la atención estándar y la sustituye por un escaneo de prefijo con holonomía SU(2) ≅ S³ dependiente de los datos. Cada paso actualiza un cuaternión unitario mediante el mapa de Cayley racional δu_t = (1 − ‖ω_t‖², 2ω_t) / (1 + ‖ω_t‖²), que es una retracción exacta sobre S³ y elimina por completo las llamadas a `sin`/`cos` en el kernel. Esto preserva la norma unitaria a lo largo de escaneos de prefijo largos, lo que se traduce en estabilidad numérica y en la extrapolación de contexto observada. La variante es "unlooped" (sin bucle de refinamiento) y utiliza una conexión residual basada en SLERP.

El entrenamiento se realizó desde cero sobre un corpus disjunto de 2.570.357 bytes UTF-8 de entrenamiento (hash `505a4b67...`) y 1.662.594 bytes de evaluación (`522a66e9...`), es decir, un dataset extremadamente pequeño orientado a validar la arquitectura, no a competir en capacidad. No se documenta número de tokens procesados, composición del dataset ni fases de RLHF/DPO. La innovación técnica destacable, además del mapa de Cayley, es el stack de kernels: 27/27 kernels CUDA/PTX verificados sin spill en Ampere `sm_86` (0 `ld/st.local` en PTX, 0 `LDL`/`STL` en SASS) y 24/24 comprobaciones de paridad CPU en 3 modos, junto con 36/36 invariantes algebraicos exactos sobre cuaterniones enteros `QuatZ` verificados en Lean 4.36.0.

## Capacidades

- Generación de texto byte-level en inglés, sin tokenizador BPE: el modelo procesa directamente bytes UTF-8.
- Modelado de lenguaje autorregresivo con contexto efectivo de 512 tokens y extrapolación verificada hasta 2048.
- Razonamiento de prefijo mediante holonomía SU(2): la actualización de estado es determinista y numéricamente estable.
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidad multilingüe: únicamente inglés; el vocabulario byte-level permitiría en teoría otros idiomas, pero no hay evidencia de entrenamiento en ellos.
- No dispone de modo thinking, visión ni audio.
- Inferencia energéticamente eficiente: 0,5733 mJ/token bruto y 0,4562 mJ/token neto a T=512 (0,80x respecto al baseline nGPT).

## Casos de uso

- Investigación en arquitecturas de atención alternativas: el modelo sirve como banco de pruebas reproducible para estudiar holonomías SU(2) como sustituto de la atención, con kernels y demostraciones Lean publicados.
- Validación de extrapolación de contexto: permite reproducir el experimento de extrapolación 4x (512 → 2048 tokens) y comparar BPB frente a baselines RoPE-2D en igualdad de condiciones de hardware.
- Estudio de eficiencia energética en inferencia: la telemetría NVML publicada permite analizar el coste por token de arquitecturas geométricas frente a transformers convencionales en GPUs de consumo.
- Docencia y divulgación: modelo lo bastante pequeño (15 M parámetros, 60 MB) para ejecutarse en cualquier GPU consumer y explicar conceptos de holonomía, cuaterniones y retracciones de Cayley.
- Verificación formal de kernels: el stack Lean 4 y los chequeos de paridad CPU/GPU sirven como referencia para proyectos que necesiten validar kernels CUDA numéricamente.
- Benchmarking de kernels sin spill: los 27 kernels `sm_86` publicados permiten medir el impacto del spill de registros en arquitecturas Ampere dentro de pipelines de compilación PTX/SASS.
- Prototipado de modelos byte-level: útil para experimentar con vocabularios de 260 entradas y comparar con tokenizadores BPE en tareas de modelado de lenguaje a pequeña escala.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre NVIDIA GeForce RTX 3080 Laptop (GA104M, 8 GiB) con 3 semillas {42, 137, 2026} y paridad de parámetros no-embedding de ±0,18%:

| Modelo (14,88M–14,92M no-emb) | Pasos eq-WC | BPB T=512 | BPB T=2048 (4x OOD) | vs RoPE-2D-nGPT (p_t) | mJ/tok T=512 bruto/neto | mJ/tok T=2048 bruto/neto |
|---|---|---|---|---|---|---|
| **HoloSphere-V2-CayleySU2 (3 semillas)** | 887,0 | 2,6203 | **2,6098** | **−11,31%** (t=−15,43; p=0,00418) | 0,5733 / 0,4562 (0,80x) | 0,6789 / 0,5361 (0,84x) |
| **Este checkpoint (semilla 42)** | 888 | 2,6295 | **2,5697** | −20,16% (3 semillas vs RoPE-2D-Std) | 0,5737 / 0,4629 | 0,6927 / 0,5562 |
| HoloSphere-V2-SU2-Unlooped (ancla) | 886,3 | 2,6545 | 2,6484 | −10,00% (t=−36,22; p=0,00076) | 0,5478 / 0,4322 (0,76x) | 0,6701 / 0,5273 (0,83x) |
| HoloSphere-V2-Stage1a-Cayley2x2 | 848,3 | 2,6495 | 2,6245 | −10,81% (t=−25,38; p=0,00155) | 0,5714 / 0,4512 | 0,6897 / 0,5396 |
| HoloSphere-V2-Full-Entity (r=3+MTP8) | 519,3 | 2,7282 | 2,6963 | −8,38% (t=−16,42; p=0,00369) | 0,9384 / 0,7582 | 1,0936 / 0,8770 |
| RoPE-2D-nGPT (ancla) | 600,0 | 2,7525 | 2,9428 | 0,00% (ancla) | 0,7178 / 0,5596 (1,00x) | 0,8056 / 0,6235 (1,00x) |
| RoPE-2D-nGPT+MarkovMTP8 (control) | 572,0 | 2,7388 | 2,9623 | +0,66% | 0,7413 / 0,5824 | 0,8448 / 0,6618 |
| RoPE-2D-Std (pre-norm) | 1.173,0 | **2,5846** | 3,2687 | +11,08% (blowup 4x) | **0,4755 / 0,3831** (0,66x) | **0,6102 / 0,4867** (0,76x) |

Paridad a igual número de pasos (600): T=2048 2,7328 BPB (−7,14% vs RoPE-2D-nGPT 2,9428; t=−21,59; p_t=0,00214); T=512 2,7544 BPB. Perfil energético a T=512: 103,64 W medios, 0,00057368 J/token, 180.651,8 tok/s, con P_idle = 20,01 W y 0 throttles térmicos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (60 MB de pesos más activaciones y buffers de contexto); holgadamente por debajo de 2 GB incluso con contexto de 2048 tokens.
- GPU recomendadas: cualquier GPU CUDA con compute capability ≥ 8.6 para aprovechar los kernels `sm_86` verificados (RTX 30xx, RTX 40xx, A100, H100). En GPUs anteriores funcionaría en modo fallback no verificado.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3050 o superiores; también en CPU para pruebas de paridad.
- Opciones de despliegue: el autor solo publica pesos PyTorch (`.pt`) y kernels propios; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que la arquitectura no es un transformer estándar y requeriría portar los kernels de holonomía.
- Latencia y throughput: 180.651,8 tok/s medidos a T=512 en RTX 3080 Laptop; 103,64 W de consumo medio; 0,57368 mJ/token bruto y 0,4562 mJ/token neto.

## Comparativa con modelos similares

La comparativa directa solo es posible frente a los baselines internos del propio autor, ya que no existen modelos públicos de 15 M con arquitectura de holonomía SU(2):

| Modelo | Parámetros | Contexto | BPB T=2048 (4x OOD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V2-CayleySU2-15M (este) | 14,98 M | 512 (extrapola a 2048) | 2,5697 | Apache 2.0 | Hugging Face |
| HoloSphere-V2-SU2-Unlooped | 14,9 M | 512 (extrapola a 2048) | 2,6484 | Apache 2.0 | Hugging Face (colección Aletheia) |
| RoPE-2D-nGPT | 14,9 M | 512 | 2,9428 | no disponible | Baseline interno del paper |
| RoPE-2D-Std | 14,9 M | 512 | 3,2687 | no disponible | Baseline interno del paper |

Frente a modelos de propósito general de tamaño similar (p. ej. GPT-2 small de 124 M o TinyLlama de 1,1 B), no hay comparación publicada: el corpus de entrenamiento de 2,57 MB y el vocabulario byte-level hacen que las cifras de BPB no sean trasladables a benchmarks estándar como MMLU o HumanEval.

## Limitaciones y advertencias

- Modelo de investigación: 15 M de parámetros y 2,57 MB de corpus de entrenamiento implican una capacidad de generación muy limitada y propensa a incoherencias.
- Riesgo elevado de alucinación y de texto degenerado fuera de distribuciones similares al corpus de entrenamiento.
- Sesgos conocidos: no documentados por el autor; al entrenarse en un corpus mínimo en inglés, probablemente herede sesgos del mismo, pero no hay análisis publicado.
- Limitación idiomática: solo inglés; el vocabulario byte-level no garantiza un comportamiento correcto en otros idiomas.
- Contexto efectivo limitado a 512 tokens de entrenamiento; la extrapolación a 2048 está verificada en BPB, no en calidad de generación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es apto para producción por su tamaño y calidad.
- Dependencia de kernels CUDA `sm_86` propios: no hay integración con ecosistemas estándar (transformers, vLLM, llama.cpp), lo que complica el despliegue.
- El checkpoint es exploratorio (semilla 42) y el autor lo distingue del brazo primario preregistrado (`HoloSphere-V2-SU2-Unlooped`); no debe citarse como resultado principal del paper.
- No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/holosphere-v2-cayleysu2-15m
- Colección Aletheia: https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio GitHub (modelo y pruebas Lean 4): https://github.com/Moissanite-Labs/holosphere
- Repositorio GitHub (kernels CUDA/PTX): https://github.com/Moissanite-Labs/silikernels
- Perfil del autor: https://huggingface.co/ahrazzle
