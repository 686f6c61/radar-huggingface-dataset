# ahrazzle/holosphere-v2-cayleysu2-15m

## Resumen

HoloSphere-V2-CayleySU2-15M es un modelo de lenguaje de 14,98 millones de parámetros desarrollado por Moissanite Labs / Foundation-0 (publicado bajo el usuario de Hugging Face `ahrazzle`). Se trata de un modelo entrenado desde cero a nivel de byte (tokenización UTF-8 cruda, vocabulario de 260 tokens) que sustituye las codificaciones posicionales habituales por un estado geométrico dinámico: un escaneo de holonomía en el grupo SU(2) ≅ S³ que rota un cuaternión unitario a medida que lee cada byte, de modo que la posición emerge como un producto ordenado de rotaciones.

Su interés técnico reside en dos innovaciones: el uso del mapa de Cayley puramente racional (sin llamadas a `sin`/`cos`) para proyectar vectores sobre la esfera S³, y un conjunto de kernels CUDA/PTX para Ampere `sm_86` verificados sin derrames a memoria local, junto con demostraciones formales en Lean 4.36.0 de las identidades cuaterniónicas. El modelo está pensado como checkpoint de investigación para estudiar extrapolación de contexto largo y reproducibilidad de kernels, no para conversación ni seguimiento de instrucciones.

El resultado más destacado es su extrapolación 4x de contexto: 2,5697 BPB a T=2048 frente a 2,9428 del baseline RoPE-2D-nGPT. Como contrapartida honesta, en distribución (T=512) un transformer pre-norm con RoPE estándar obtiene mejor perplejidad (2,5846 frente a 2,6295).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HoloSphereTransformer (transformer con holonomía SU(2) y residual SLERP); `d_model=320`, `n_heads=8`, `n_layers=12`, `base_d_ff=784` |
| Parametros totales | 14.979.137 (14,90M no-embedding; 83.200 de embedding; 158 tensores FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado/evaluado a T=512; extrapolación verificada a T=2048 (4x) |
| Tipos de cuantizacion | No disponible (checkpoint en FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, `holosphere_v2_15m_best.pt`, 59.967.263 bytes) |

## Arquitectura y entrenamiento

HoloSphereTransformer es un transformer de 12 capas con dimensión de modelo 320 y 8 cabezas de atención. La particularidad es el mecanismo posicional: en lugar de RoPE o codificaciones absolutas, cada byte aplica una pequeña rotación y el producto acumulado (holonomía con orden de camino) transporta la posición como estado geométrico sobre S³. La actualización del cuaternión unitario se realiza mediante el mapa de Cayley racional `δu_t = (1 - ||ω_t||², 2ω_t) / (1 + ||ω_t||²)`, que evita por completo funciones trascendentes `sin`/`cos` y preserva la norma unitaria a lo largo de escaneos de prefijo largos. La conexión residual utiliza interpolación esférica (SLERP).

El entrenamiento se realizó desde cero sobre un corpus UTF-8 de 2.570.357 bytes de entrenamiento y 1.662.594 bytes de evaluación (conjuntos disjuntos), con semilla 42. No se documenta el uso de RLHF, DPO ni ajuste por instrucciones. La pila de kernels CUDA/PTX para Ampere `sm_86` está verificada sin derrames (27/27 kernels con 0 `ld/st.local` en PTX y 0 `LDL`/`STL` en SASS), y las identidades algebraicas cuaterniónicas están comprobadas formalmente en Lean 4.36.0 (36/36 teoremas sobre cuaterniones enteros `QuatZ`, 51/51 en la rama `main`).

## Capacidades

- Generación de texto a nivel de byte (predicción del siguiente byte UTF-8).
- Modelado de lenguaje autoregresivo con contexto largo y extrapolación geométrica hasta 4x la longitud de entrenamiento.
- Capacidad de investigación para estudiar dinámicas posicionales y extrapolación de contexto.
- No dispone de modo de razonamiento, tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multimodales (visión, audio).
- Soporte multilingüe limitado al inglés (tokenización por bytes, sin vocabulario multilingüe entrenado).
- Inferencia en GPU consumer (RTX 3080 Laptop, 8 GiB) y en CPU mediante backend PyTorch.

## Casos de uso

- Investigación sobre extrapolación de contexto: el modelo permite comparar directamente mecanismos posicionales geométricos (holonomía SU(2)) frente a RoPE en condiciones controladas, con métricas BPB a T=512 y T=2048 y paridad de parámetros verificada.
- Estudio de kernels CUDA sin derrames: los 27 kernels `sm_86` verificados sirven como referencia reproducible para medir el impacto de la gestión de registros en el rendimiento de atención y escaneos de prefijo.
- Verificación formal de álgebra numérica: los teoremas Lean 4.36.0 sobre cuaterniones enteros permiten auditar independientemente la corrección aritmética del mapa de Cayley frente al código de entrenamiento.
- Benchmarking de eficiencia energética: con 0,57368 mJ/tok brutos a T=512 y 180.651,8 tok/s, es útil como punto de comparación en estudios de coste energético de inferencia en GPU consumer.
- Docencia y divulgación de arquitecturas posicionales: su tamaño reducido (14,98M) y su tokenización por bytes lo hacen manejable para demostrar conceptos de geometría diferencial aplicada a transformers.
- Prototipado de modelos byte-level: sirve como base para experimentos de tokenización sin vocabulario fijo en inglés, con checkpoint de 60 MB fácil de versionar y distribuir.

## Benchmarks y rendimiento

Evaluaciones realizadas en NVIDIA GeForce RTX 3080 Laptop GPU (GA104M, 8 GiB, driver 615.78.08), con 3 semillas {42, 137, 2026}, orden de brazos rotado por semilla y paridad de parámetros no-embedding de ±0,18% (14,88M-14,92M).

| Metrica | HoloSphere-V2-CayleySU2-15M | Baseline RoPE-2D-nGPT | Baseline RoPE-2D-Std |
|---|---|---|---|
| BPB a T=512 (en distribución) | 2,6295 | no disponible | 2,5846 |
| BPB a T=2048 (extrapolación 4x) | 2,5697 (semilla 42) / 2,6098 (media 3 semillas) | 2,9428 | no disponible |
| Velocidad de inferencia (T=512) | 180.651,8 tok/s | no disponible | no disponible |
| Energía bruta (T=512) | 0,57368 mJ/tok | no disponible | no disponible |

El brazo principal preregistrado `HoloSphere-V2-SU2-Unlooped` superó las tres puertas: 2,6484 BPB a T=2048 (-10,00% frente a RoPE-2D-nGPT, p_t=0,00076) y 2,6545 BPB a T=512 (p_t=0,00823). El checkpoint Cayley exploratorio aquí descrito logra la menor perplejidad OOD 4x con igual tiempo de reloj.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 59.967.263 bytes en FP32 (aproximadamente 60 MB), por lo que la inferencia cabe holgadamente en cualquier GPU con más de 1 GiB de VRAM libre.
- GPU recomendadas: NVIDIA RTX 3080 Laptop (8 GiB) es el hardware de referencia validado; cualquier GPU Ampere `sm_86` o superior es compatible con los kernels CUDA/PTX verificados.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, 3080, 4090, etc.) e incluso en iGPU con suficiente memoria.
- Opciones de despliegue: backend PyTorch (GPU CUDA o CPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 180.651,8 tok/s de inferencia a T=512 en RTX 3080 Laptop; consumo de 0,57368 mJ/tok brutos a T=512.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque posicional | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HoloSphere-V2-CayleySU2-15M | 14,98M | T=512 entrenamiento, T=2048 extrapolado | Holonomía SU(2) con mapa de Cayley | Apache 2.0 | Hugging Face, PyTorch |
| RoPE-2D-nGPT (baseline del autor) | ~14,9M no-embedding | no disponible | RoPE 2D | no disponible | no disponible |
| RoPE-2D-Std (baseline del autor) | ~14,9M no-embedding | no disponible | RoPE estándar | no disponible | no disponible |

No se dispone de comparativas frente a modelos públicos de tamaño similar (por ejemplo, GPT-2 small o modelos byte-level de investigación) en la información proporcionada.

## Limitaciones y advertencias

- No está ajustado para chat ni seguimiento de instrucciones; es un checkpoint de investigación.
- En distribución (T=512) rinde peor que un transformer pre-norm con RoPE estándar (2,6295 frente a 2,5846 BPB) y consume más energía.
- Tokenización por bytes sin vocabulario: la generación es más lenta por token semántico y no aprovecha subpalabras.
- Soporte exclusivo de inglés; no hay datos de rendimiento en otros idiomas.
- Riesgo de alucinación inherente a un modelo de 15M entrenado con solo 2,57 MB de texto; no es apto para producción de contenido factual.
- Corpus de entrenamiento muy pequeño (2,57 MB), lo que limita la cobertura léxica y de dominio.
- Los kernels CUDA están verificados para Ampere `sm_86`; no se documenta compatibilidad con otras arquitecturas de GPU.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo lo desaconseja para aplicaciones de usuario final.
- No se documentan sesgos específicos medidos; el corpus de entrenamiento no está descrito en composición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/holosphere-v2-cayleysu2-15m
- Colección Aletheia (arquitecturas geométricas): https://huggingface.co/collections/ahrazzle/aletheia-frontier-architectures-geometric-models-6b0780934b8ce0469f85e9b2
- Repositorio GitHub (arquitectura y pruebas formales): https://github.com/Moissanite-Labs/holosphere
- Repositorio de kernels: https://github.com/Moissanite-Labs/kernels
- Perfil del autor: https://huggingface.co/ahrazzle
