# HermiHg/Qwen3.8-27B-Optimized-MTP-Heads-exl3

## Resumen

Qwen3.8-27B Optimized MTP Heads (EXL3) es un conjunto de cabezas MTP (multi-token prediction) cuantizadas en formato EXL3 con precisión mixta por tensor, publicadas por el usuario HermiHg. No es un modelo independiente: es un sidecar que sustituye la cabeza MTP integrada del modelo base Qwen3.8-27B cuando se ejecuta en exllamav3. La cabeza MTP actúa como modelo borrador en un esquema de decodificación especulativa: propone tokens que el modelo objetivo verifica, de modo que la salida aceptada es idéntica a la del objetivo (decodificación sin pérdida).

El interés técnico reside en la asignación no uniforme de bits: la proyección de características `fc` recibe más precisión por ser la zona sensible de la cabeza, mientras que `q`, `k`, `v` y `gate` se cuantizan de forma más agresiva. El resultado son checkpoints más pequeños que una cuantización uniforme del mismo tamaño con una tasa de aceptación igual o superior, lo que se traduce en más tokens aceptados por ronda de verificación y menos VRAM para el borrador.

El repositorio ocupa 0,6 GB e incluye seis checkpoints entre 3,13 y 6,01 bits por peso efectivos. La licencia es Apache 2.0 y la librería de referencia es exllamav3. No se dispone de información sobre idiomas soportados ni de benchmarks del modelo base en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza MTP de Qwen3.8-27B: proyección de características `fc`, un bloque de atención (`q`/`k`/`v`/`o`), un MLP SwiGLU (`gate`/`up`/`down`) y 7 tensores de normalización |
| Parámetros totales | No disponible (solo se publica el tamaño en disco de cada checkpoint) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.8-27B) |
| Tipos de cuantización | EXL3 con precisión mixta por tensor; checkpoints a 3,13, 3,73, 4,43 bpw efectivos y referencias uniformes a 4,01, 5,01 y 6,01 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería exllamav3) |

## Arquitectura y entrenamiento

La cabeza MTP replica un bloque transformer compacto sobre las características del modelo objetivo: una proyección `fc`, un bloque de atención completo, un MLP SwiGLU y siete tensores de normalización. En el esquema de decodificación especulativa, la cabeza propone varios tokens y el modelo objetivo los verifica en paralelo; los tokens aceptados se conservan y el resto se descarta, manteniendo la distribución de salida del objetivo.

La innovación del repositorio no está en el entrenamiento sino en la cuantización: se aplica precisión mixta por tensor concentrando bits en `fc` y reduciéndolos en `q`, `k`, `v` y `gate`. Los checkpoints resultantes se sitúan en la frontera de Pareto entre tamaño y aceptación. No se detalla en la información disponible el proceso de entrenamiento de la cabeza original (número de tokens, composición del dataset, RLHF/DPO), que corresponde al modelo base Qwen3.8-27B.

El sidecar se carga aprovechando el orden alfabético de exllamav3: los tensores de un fichero posterior sombrean a los anteriores, y `mtp-*.safetensors` ordena después de `model-*.safetensors`. Por ello los tensores `mtp.*` del modelo base quedan inutilizados y pueden eliminarse para recuperar su espacio.

## Capacidades

- Decodificación especulativa sin pérdida: la salida aceptada es idéntica a la del modelo objetivo.
- Propuesta de tokens borrador para cuatro tipos de carga: repetitivo, prosa, prosa con razonamiento y código con razonamiento.
- Compatibilidad con cualquier derivado de Qwen3.8-27B: Qwen3.8-27B, Swift, ThinkingCap, AREX-2 y variantes abliterated.
- Sustitución de la cabeza MTP integrada mediante shadowing de tensores en exllamav3.
- Reducción de VRAM del borrador frente a cuantizaciones uniformes de mayor tamaño.
- No es un modelo autónomo: no genera texto por sí mismo ni soporta tool calling, agentes o capacidades multimodales de forma independiente.

## Casos de uso

- Servidor de inferencia con decodificación especulativa: se despliega junto al objetivo Qwen3.8-27B en exllamav3 para acelerar la generación; el checkpoint `mtp-3.7bpw` ofrece la mejor aceptación en código con razonamiento (0,839) con solo 188,7 MiB.
- Generación de código asistida: con una longitud media de aceptación de 5,89 tokens por ronda en `code_thinking`, reduce el número de pasos de verificación en tareas de autocompletado y razonamiento sobre código.
- Razonamiento de varios pasos: en `prose_thinking` el checkpoint `mtp-4.4bpw` alcanza 0,233 de aceptación y 1,64 tokens aceptados por ronda, adecuado para cadenas de razonamiento largas con etiquetas think.
- Despliegue con VRAM ajustada: el checkpoint `mtp-3.1bpw` (158,4 MiB) minimiza la huella del borrador manteniendo una geomean de 0,403, útil en GPUs con poco margen tras cargar el objetivo.
- Sustitución de la cabeza MTP nativa: cualquier instalación existente de Qwen3.8-27B en exllamav3 puede adoptar el sidecar sin cambios de comportamiento en la salida, solo con mejoras de velocidad y memoria.
- Recuperación de espacio en disco: al sombrear los tensores `mtp.*` del base, estos pueden eliminarse del modelo objetivo, liberando su tamaño completo sin alterar el comportamiento.

## Benchmarks y rendimiento

Tasa de aceptación del borrador (tokens aceptados / tokens propuestos), 50 ejecuciones por carga, contra el objetivo Qwen3.8-27B:

| Checkpoint | Tamaño | repetitive | prose | prose_thinking | code_thinking | geomean |
|---|---:|---:|---:|---:|---:|---:|
| mtp-3.1bpw | 158,4 MiB | 0,705 | 0,203 | 0,226 | 0,818 | 0,403 |
| mtp-3.7bpw | 188,7 MiB | 0,736 | 0,208 | 0,227 | 0,839 | 0,413 |
| mtp-4bit | 202,8 MiB | 0,711 | 0,206 | 0,220 | 0,821 | 0,403 |
| mtp-4.4bpw | 224,4 MiB | 0,745 | 0,212 | 0,233 | 0,829 | 0,418 |
| mtp-5bit | 253,4 MiB | 0,732 | 0,205 | 0,230 | 0,832 | 0,411 |
| mtp-6bit | 304,0 MiB | 0,747 | 0,206 | 0,231 | 0,838 | 0,415 |

Longitud media de aceptación (tokens aceptados por ronda de verificación):

| Checkpoint | Tamaño | repetitive | prose | prose_thinking | code_thinking | geomean |
|---|---:|---:|---:|---:|---:|---:|
| mtp-3.1bpw | 158,4 MiB | 4,98 | 1,43 | 1,58 | 5,73 | 2,83 |
| mtp-3.7bpw | 188,7 MiB | 5,20 | 1,46 | 1,59 | 5,89 | 2,90 |
| mtp-4bit | 202,8 MiB | 5,03 | 1,45 | 1,54 | 5,76 | 2,84 |
| mtp-4.4bpw | 224,4 MiB | 5,27 | 1,49 | 1,64 | 5,82 | 2,94 |
| mtp-5bit | 253,4 MiB | 5,18 | 1,44 | 1,61 | 5,84 | 2,89 |
| mtp-6bit | 304,0 MiB | 5,29 | 1,45 | 1,62 | 5,88 | 2,92 |

Comparaciones destacadas por el autor: `mtp-3.7bpw` supera a `mtp-4bit` en las cuatro cargas siendo 14 MiB menor; `mtp-4.4bpw` supera a `mtp-5bit` en tres cargas siendo 29 MiB menor; y `mtp-4.4bpw` supera en geomean a `mtp-6bit` (41,81 frente a 41,54) siendo un 26 % menor.

## Requisitos de hardware

- VRAM del borrador: entre 158,4 MiB (`mtp-3.1bpw`) y 304,0 MiB (`mtp-6bit`); debe sumarse a la VRAM del modelo objetivo Qwen3.8-27B, cuyo requisito no se detalla en la información disponible.
- GPU recomendadas: no disponibles para el modelo base; el sidecar en sí no impone requisitos adicionales relevantes por su tamaño.
- GPU de consumo: el sidecar cabe en cualquier GPU que pueda alojar el objetivo; no se especifican modelos concretos.
- Despliegue: exclusivamente mediante exllamav3, colocando el fichero `mtp-*.safetensors` junto al modelo base para que sombree sus tensores MTP.
- Latencia y throughput: no se publican cifras absolutas; la mejora depende de la longitud media de aceptación por carga (entre 1,43 y 5,89 tokens por ronda según checkpoint y tarea).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Aceptación | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| mtp-3.7bpw (este repo) | Cabeza MTP EXL3 mixta | 188,7 MiB | geomean 0,413 | Apache 2.0 | Hugging Face |
| mtp-4bit (este repo) | Cabeza MTP EXL3 uniforme | 202,8 MiB | geomean 0,403 | Apache 2.0 | Hugging Face |
| mtp-4.4bpw (este repo) | Cabeza MTP EXL3 mixta | 224,4 MiB | geomean 0,418 | Apache 2.0 | Hugging Face |
| Cabeza MTP integrada en Qwen3.8-27B | Cabeza MTP original | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de información sobre cabezas MTP de otros autores o modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo base Qwen3.8-27B o derivado y el runtime exllamav3; no funciona en vLLM, llama.cpp u otros motores.
- La decodificación es sin pérdida solo respecto a la salida del objetivo; la calidad final depende del modelo objetivo, no de la cabeza.
- La aceptación es baja en prosa (0,203-0,212) y prosa con razonamiento (0,220-0,233), por lo que la aceleración es modesta en esas cargas frente a código (hasta 0,839) o texto repetitivo (hasta 0,747).
- El mecanismo de shadowing depende del orden alfabético de carga de exllamav3; cambios en el runtime podrían romper la sustitución.
- Los tensores `mtp.*` originales del modelo base quedan inutilizados y deben eliminarse manualmente para recuperar espacio.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones idiomáticas específicas de esta cabeza; corresponden al modelo base.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base con el que se combine.

## Enlaces

- Hugging Face: https://huggingface.co/HermiHg/Qwen3.8-27B-Optimized-MTP-Heads-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Librería exllamav3: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
