# ji-farthing/ik_llama-experimental

## Resumen

`ji-farthing/ik_llama-experimental` no es un modelo de lenguaje entrenado, sino un repositorio de archivos GGUF de prueba creado por el desarrollador ji-farthing para verificar mediciones de rendimiento de distintas pull requests del motor de inferencia [ik_llama.cpp](https://github.com/ikawrakow/ik_llama.cpp). Los archivos sirven como entradas reproducibles para los benchmarks publicados en los PR #2918, #2919, #2967 (fusionado) y #3101 (abierto), y el propio autor los marca como archivados y no recomendados para uso en producción.

El contenido son cuantizaciones GGUF de modelos base ajenos (Qwen3-8B, Qwen3-30B-A3B, LFM2.5-8B-A1B, Inkling-2-Mini y Qwen4-35B-A3B) en formatos FP8 (`F8_E4M3_KS`, `F8_E4M3_B128`), NVFP4 y Q4_K_M. No hay pesos originales ni un modelo entrenado por el autor: cada archivo es una conversión de un checkpoint de terceros.

Por tanto, este repositorio no debe evaluarse como un modelo desplegable. Su relevancia es como material de referencia técnica para quienes trabajan con cuantización de precisión reducida (FP8, NVFP4) en ik_llama.cpp y quieren reproducir las cifras de los PR citados. El modelo base real que se usaría en producción sería el Qwen3-30B-A3B original, cuantizado por otros repositorios de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de cuantizaciones de modelos base heterogéneos: Qwen3, LFM2.5, Inkling-2, Qwen4) |
| Parametros totales | 8.467.856.832 (dato de safetensors; corresponde al mayor de los checkpoints base, no al conjunto del repo) |
| Parametros activos | No disponible (algunos base son MoE, p. ej. Qwen3-30B-A3B y Qwen4-35B-A3B, pero no se detalla el ratio de activación) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `F8_E4M3_KS`, `F8_E4M3_B128`, `NVFP4_KS` (expertos en capas 0-19) + `F8_E4M3_B128` (capas 20-23), `Q4_K_M` (con mezcla de `Q4_K`, `Q6_K`, `BF16`, `Q5_0`, `F16`, `F32`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (también se mencionan checkpoints FP8 de origen en safetensors) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo. Contiene conversiones GGUF de checkpoints publicados por terceros: `nvidia/Qwen3-8B-FP8`, `Qwen/Qwen3-8B-FP8`, `RedHatAI/Qwen3-30B-A3B-FP8-dynamic`, `Qwen/Qwen3-30B-A3B-FP8`, `liodon-ai/LFM2.5-8B-A1B-FP8`, `thinkingmachines/Inkling-2-Mini` y `Qwen/Qwen4-35B-A3B`. Cada archivo se generó con `convert_hf_to_gguf.py` y, en el caso de Qwen4, con `llama-quantize` de llama.cpp en el commit `72a780e` sin imatrix ni overrides de tipo, sobre un binario compilado con GCC 16.2.0 y `GGML_NATIVE=ON` en una NVIDIA GB10 (Arm).

La innovación técnica que documenta el repo no está en los pesos, sino en los formatos de cuantización que ik_llama.cpp soporta: FP8 con escala por bloque K (`F8_E4M3_KS`) o por bloque de 128 (`F8_E4M3_B128`), NVFP4 para expertos MoE y mezclas Q4_K_M con tipos mixtos (912 tensores en el caso de Qwen4-35B-A3B, con 468 `Q4_K`, 85 `Q6_K`, 335 `F32`, 22 `BF16` y trazas de `Q5_0` y `F16`). El archivo de Inkling-2-Mini es idéntico (mismo sha256) al publicado en el repositorio de release de Inkling.

## Capacidades

- No aplica como modelo: el repositorio es una colección de artefactos de prueba, no un modelo con capacidades propias.
- Las capacidades efectivas dependen del modelo base de cada archivo (Qwen3-8B, Qwen3-30B-A3B, LFM2.5-8B-A1B, Inkling-2-Mini o Qwen4-35B-A3B).
- Los archivos están pensados para cargarse en ik_llama.cpp y verificar diferencias de rendimiento entre configuraciones (`-ub 512` frente a `-ub 8`, por ejemplo).
- No hay garantía de compatibilidad con builds posteriores de ik_llama.cpp; el autor advierte que una versión futura puede no cargarlos.
- El repositorio declara `endpoints_compatible` y `conversational` en sus tags, pero no se documenta ningún endpoint ni interfaz conversacional propia.

## Casos de uso

- Reproducción de benchmarks de ik_llama.cpp: cargar los GGUF de `fp8/` para verificar las cifras de los PR #2918 y #2919 sobre kernels FP8 con escala por bloque K y por bloque de 128.
- Validación de cuantización NVFP4 en MoE: usar `inkling2/Inkling-2-Mini-NVFP4-FP8B128.gguf` para comprobar el comportamiento de expertos NVFP4 en capas 0-19 combinados con FP8 en 20-23, tal como reporta el PR #2967.
- Estudio de mezclas Q4_K_M: analizar la distribución de tipos del archivo `qwen4/Qwen4-35B-A3B-Q4_K_M-plain-mainline-quantize.gguf` (468 tensores `Q4_K`, 85 `Q6_K`, 335 `F32`) para entender qué tensores conserva en precisión alta el cuantizador de llama.cpp sin imatrix.
- Comparación de cuantizadores: contrastar la salida de `llama-quantize` (mainline) frente a la de ik_llama.cpp sobre el mismo checkpoint BF16, usando el archivo de Qwen4 como referencia.
- Depuración de kernels MMQ/MMVQ: reproducir la brecha entre `-ub 512` y `-ub 8` que reporta el PR #3101 con el archivo Q4_K_M de Qwen4-35B-A3B.
- Verificación de integridad de descargas: los sha256 publicados permiten comprobar que un archivo local coincide con el que se usó en las mediciones originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo referencia las mediciones de los PR de ik_llama.cpp (#2918, #2919, #2967, #3101), sin tablas de resultados en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del archivo. Los checkpoints base van de 8B a 35B-A3B y las cuantizaciones son FP8, NVFP4 o Q4_K_M, por lo que el rango de memoria va desde unos pocos GB hasta decenas de GB por archivo.
- GPU recomendadas: no disponible en la model card. El autor menciona una NVIDIA GB10 (Arm) como máquina de compilación del cuantizador, no como plataforma de inferencia validada.
- Cabe en GPU de consumo: no confirmado. Los archivos de 8B en FP8 o Q4_K_M podrían caber en GPUs de 16-24 GB, pero el repositorio no lo documenta.
- Opciones de despliegue: ik_llama.cpp (motor objetivo de las pruebas). No se garantiza compatibilidad con llama.cpp mainline, vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ji-farthing/ik_llama-experimental | 8.467.856.832 (mayor checkpoint base) | No disponible | Apache-2.0 | Archivado, no recomendado |
| ji-farthing/Qwen3.8-27B-ik-llama-GGUF | No disponible | No disponible | No disponible | Repositorio de release recomendado por el autor |
| ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF | No disponible | No disponible | No disponible | Repositorio de release recomendado por el autor |
| ji-farthing/Inkling-2-Mini-ik-llama-GGUF | No disponible | No disponible | No disponible | Repositorio de release recomendado por el autor |

La comparación relevante no es con otros modelos, sino con los repositorios de release del mismo autor, que sustituyen a este archivo de pruebas para uso real.

## Limitaciones y advertencias

- El autor declara el repositorio como archivado y no recomendado para uso; los archivos no se actualizarán.
- Una build posterior de ik_llama.cpp puede no cargar estos GGUF.
- No hay model card con sesgos, alucinación ni evaluación de calidad: son artefactos de prueba, no modelos evaluados.
- La licencia Apache-2.0 se aplica al repositorio, pero los pesos derivan de checkpoints de terceros cuyas licencias deben verificarse por separado antes de un uso comercial.
- El tamaño del repo (496.5 GB) y la mezcla de modelos base hacen inviable un despliegue unificado; cada archivo debe tratarse de forma independiente.
- No hay idiomas declarados ni contexto documentado; cualquier uso conversacional requeriría consultar la model card del modelo base correspondiente.
- El dato de parámetros totales (8.467.856.832) corresponde a safetensors y no refleja el conjunto del repositorio, que agrega varios modelos de distinto tamaño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ji-farthing/ik_llama-experimental
- Motor ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- PR #2918: https://github.com/ikawrakow/ik_llama.cpp/pull/2918
- PR #2919: https://github.com/ikawrakow/ik_llama.cpp/pull/2919
- PR #2967 (fusionado): https://github.com/ikawrakow/ik_llama.cpp/pull/2967
- PR #3101 (abierto): https://github.com/ikawrakow/ik_llama.cpp/pull/3101
- PR #3083 (soporte Qwen4, fusionado): https://github.com/ikawrakow/ik_llama.cpp/pull/3083
- Commit del conversor usado: https://github.com/joelfarthing/ik_llama.cpp/commit/3c7e4ae5f0b19f6d287ed608f3fbff6b444ceec4
- Commit de llama-quantize usado: https://github.com/ggml-org/llama.cpp/commit/72a780e6a
- Repositorio de release Qwen3.8-27B: https://huggingface.co/ji-farthing/Qwen3.8-27B-ik-llama-GGUF
- Repositorio de release Qwen3.8-Flash-Next: https://huggingface.co/ji-farthing/Qwen3.8-Flash-Next-ik-llama-GGUF
- Repositorio de release Inkling-2-Mini: https://huggingface.co/ji-farthing/Inkling-2-Mini-ik-llama-GGUF
- Repositorio de release Qwen4-35B-A3B: https://huggingface.co/ji-farthing/Qwen4-35B-A3B-ik-llama-GGUF
- Checkpoints base: https://huggingface.co/nvidia/Qwen3-8B-FP8, https://huggingface.co/Qwen/Qwen3-8B-FP8, https://huggingface.co/RedHatAI/Qwen3-30B-A3B-FP8-dynamic, https://huggingface.co/Qwen/Qwen3-30B-A3B-FP8, https://huggingface.co/liodon-ai/LFM2.5-8B-A1B-FP8, https://huggingface.co/thinkingmachines/Inkling-2-Mini, https://huggingface.co/Qwen/Qwen4-35B-A3B
