# Christeck/kvbits-pascal-qwen4-codec

## Resumen

KVBits-Pascal Qwen4 codec es un códec de compresión de KV cache desarrollado por Christeck Labs para el modelo Qwen/Qwen4-35B-A3B, orientado específicamente a GPUs NVIDIA Pascal (`sm_60`). No se trata de un modelo de lenguaje en sí, sino de un artefacto de compresión (dos ficheros: `codec_qwen4_r4096.bin` y `codec_qwen4_r4096.pt`, ~167,8 MB cada uno) que reduce el coste de memoria de la KV cache durante la inferencia, con medidas realizadas sobre hardware Tesla P100 de 16 GB.

La relevancia del proyecto está en el objetivo de hacer viable la inferencia de un modelo MoE de 35B en GPUs antiguas de gama profesional (P100) mediante compresión de la KV cache con una ratio amortizada de aproximadamente 9,5-10× respecto a KV exacta, pasando de 20.480 B/token a ~2.098-2.150 B/token en contextos de 64k/32k. Se publica como release de investigación y, según el propio autor, todavía no cumple la puerta de calidad completa definida para el proyecto (retención de aguja ≥0.98; medido 0.967).

El codec **no es un modelo independiente**: es el complemento de compresión diseñado para operar sobre un Qwen4-35B-A3B servido en fp16 con kernels CUDA específicos para Pascal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de compresión de KV cache para Qwen4-35B-A3B (sobre transformers MoE) |
| Parametros totales | ~35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | El modelo base es MoE; el número exacto no está disponible en la información proporcionada |
| Longitud de contexto | 16k-64k (mediciones a 16k, 32k y 64k); ventana exacta de 128 tokens y 32 tokens sink exactos |
| Tipos de cuantizacion | Compresión propia (codec): r=4096, 2.048 B/token, pesos por capa, RoPE-mu offset, calibración extra ES+EN |
| Idiomas soportados | Español (ES) e inglés (EN) en la calibración; idiomas completos del modelo base no disponibles |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE), derivada de KVBits |
| Formato de pesos | `.bin` y `.pt` (PyTorch); tamaño ~167,8 MB por fichero, repo ~0,3 GB |

## Arquitectura y entrenamiento

El artefacto no es una red neuronal entrenada de forma convencional: es un codec construido por reconstrucción a partir de activaciones Q/K/V volcadas del modelo base Qwen4-35B-A3B. Configuración declarada: r=4096, 2.048 B/token, 32 tokens sink exactos, ventana exacta de 128 tokens, offset RoPE-mu, pesos por capa y calibración adicional en español e inglés. La ratio amortizada reportada es de ≈2.098-2.150 B/token en contexto 64k/32k, frente a 20.480 B/token del KV cache exacto (≈9,5-10×).

El autor señala explícitamente que el codec se construyó sin "heal training" de extremo a extremo, lo que se identifica como la pieza faltante conocida. El código, los kernels CUDA para `sm_60`, los scripts de reproducción y las mediciones completas se publican en el repositorio `Christeck-AI/kvbits-pascal`. La implementación es un port a Pascal con kernels propios; la arquitectura subyacente de referencia es KVBits de Hashgrid. Las mediciones se realizaron en 2× Tesla P100 16 GB (GP100, `sm_60`), CUDA 12.9, PyTorch 2.5.1+cu121 y fp16.

## Capacidades

- Compresión de KV cache para Qwen4-35B-A3B en GPUs Pascal (`sm_60`), con kernels CUDA dedicados.
- Ratio de compresión amortizada de ≈9,5-10× respecto a KV exacto en contextos de 32k-64k.
- Retención de aguja ("needle retention") medida: 0.967 global, 1.006 en español y 0.929 en inglés en 64k.
- Evaluación `bench-mini` (30 tareas de código): 27/30 con retention 1.000.
- Teacher-forced top-1 a 16k: 0.750.
- Soporte de calibración bilingüe ES+EN.
- Configuración exacta de tokens sink (32) y ventana exacta (128 tokens) para preservar los extremos del contexto.
- No es un generador de texto por sí mismo: hereda las capacidades de Qwen4-35B-A3B, no documentadas en la información proporcionada.
- No hay evidencia en la información disponible de tool calling, agentes, visión o audio propios del codec.

## Casos de uso

- **Inferencia de Qwen4-35B-A3B en Tesla P100 con contexto largo**: el codec permite reducir el KV cache a ~2,1 KB/token frente a 20,5 KB/token, haciendo viable operar a 32k-64k tokens en 2× P100 16 GB, un escenario que sin compresión resultaría inviable en memoria.
- **Investigación en compresión de KV cache**: el paquete incluye scripts de reproducción y mediciones completas, útil como línea base reproducible para comparar futuros esquemas de cuantización de KV en hardware antiguo.
- **Evaluación de retención de aguja bilingüe ES+EN**: el conjunto de evaluación (n=40 por celda, prompts emparejados) puede reutilizarse para medir degradación de recall con longitud creciente de contexto, particularmente en español frente a inglés.
- **Despliegue coste-eficiente en infraestructura legacy**: la combinación de MoE 35B con KV comprimido de ~10× permite pruebas de concepto en clústeres con GPUs P100 (150 W/card) sin necesidad de migrar a Ampere/Hopper.
- **Estudio de la brecha español/inglés en modelos multilingües**: los resultados medidos (ES 1.006 vs EN 0.929 a 64k) sirven para caracterizar el comportamiento del codec y del modelo base por idioma.
- **Reproducción de kernels CUDA para `sm_60`**: los kernels del repositorio son una referencia para desarrolladores que mantengan inferencia de modelos MoE en GPUs Pascal, incluyendo la línea de engines citada (404 Engine, Scream-P100, Strata).

## Benchmarks y rendimiento

| Benchmark | Medida | Resultado reportado | Puerta / referencia |
|---|---|---|---|
| Needle retention global (n=40/celda) | Retención vs KV exacto | 0.967 | 0.98 (no cumplida) |
| Needle retention ES | Retención vs KV exacto | 1.006 | ≥0.98 |
| Needle retention EN a 64k | Retención vs KV exacto | 0.929 | ≥0.98 (no cumplida) |
| Bench-mini (30 tareas de código) | Aciertos | 27/30, retention 1.000 | — |
| Teacher-forced top-1 a 16k | Accuracy | 0.750 | — |

Nota sobre rendimiento: los datos anteriores son los únicos publicados en la información disponible; no hay comparación directa contra otros códecs (KVBits original, H2O, SnapKV, etc.). Tampoco se reportan números de latencia ni throughput de extremo a extremo.

## Requisitos de hardware

- **Hardware objetivo**: NVIDIA Pascal `sm_60`, validado en 2× Tesla P100 16 GB (GP100, 150 W/card).
- **Memoria del codec**: ~167,8 MB por fichero, repo ~0,3 GB; el grueso del consumo vendrá del modelo base Qwen4-35B-A3B en fp16.
- **VRAM estimada para el modelo base en fp16**: no disponible en la información proporcionada (35B en fp16 implica del orden de 70 GB de pesos; con la compresión de KV a ~2,1 KB/token, la propia KV deja de ser el cuello de botella en 32k-64k).
- **GPU recomendadas**: Pascal Tesla P100 (sm_60) por diseño; para otras arquitecturas no hay evidencia de kernels publicados en esta ficha.
- **Compatibilidad con GPUs de consumo**: no disponible; no se ha probado en RTX 4090 ni en otras series no-Pascal.
- **Software**: CUDA 12.9, PyTorch 2.5.1+cu121, fp16.
- **Opciones de despliegue**: el codec está pensado para integrarse con un engine de Pascal; el repositorio menciona línea heredada (404 Engine, Scream-P100, Strata). No hay soporte documentado en esta ficha para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo / codec | Tipo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KVBits-Pascal Qwen4 codec | Códec KV cache | ~35B (modelo base) | 16k-64k | Needle 0.967; 27/30 code | MITNC-1.0 | Hugging Face + GitHub |
| KVBits (Hashgrid) | Códec KV cache original | — | no disponible | no disponible | MITNC-1.0 | GitHub |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B (activos no disponibles) | no disponible | no disponible | Apache-2.0 | Hugging Face |

Nota: no hay en la información proporcionada comparaciones contra H2O, SnapKV, GEAR u otros codecs de KV cache; los datos no permiten una comparación cuantitativa entre métodos.

## Limitaciones y advertencias

- **Puerta de calidad no superada**: la retención de aguja global (0.967) queda por debajo del umbral declarado de 0.98. Es un release de investigación, no listo para producción.
- **Degradación en inglés a 64k**: retención 0.929; el autor reporta "bucles de razonamiento" en inglés en contextos de 64k.
- **Top-1 teacher-forced a 16k de 0.750**: la degradación en predicción de siguiente token puede afectar a tareas generativas sensibles a precisión.
- **Sin "heal training" de extremo a extremo**: la brecha de calidad es una pieza faltante reconocida, no un fallo puntual; futuras iteraciones podrían cambiar el comportamiento.
- **Dependencia de hardware específico**: validado únicamente en `sm_60` (P100); sin resultados publicados en Ampere, Ada, Hopper ni GPUs de consumo.
- **Sin mediciones de latencia/throughput**: no se puede estimar el coste real de los kernels de códec y descompresión en producción.
- **Licencia restrictiva**: MITNC-1.0 (MIT + NO CLAUDE) hereda cláusulas de exclusión y flow-down de KVBits; debe revisarse su compatibilidad con un uso comercial o con herramientas de agentes antes de adoptarlo.
- **No es un release oficial de Qwen**: el codec deriva de activaciones de Qwen4-35B-A3B (Apache-2.0) y no está respaldado por el equipo Qwen.
- **Calibración limitada a ES+EN**: no hay cobertura documentada de otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Christeck/kvbits-pascal-qwen4-codec
- Repositorio del proyecto: https://github.com/Christeck-AI/kvbits-pascal
- Licencia: https://github.com/Christeck-AI/kvbits-pascal/blob/main/LICENSE
- KVBits original (Hashgrid, Lucian Bicsi): https://github.com/hashgrid-labs/kvbits
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
