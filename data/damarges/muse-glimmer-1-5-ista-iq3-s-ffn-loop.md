# damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop

## Resumen

Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop es un repositorio experimental publicado por el usuario damarges que no contiene pesos de modelo, sino un parche de código (`add.patch`) para `llama.cpp` que hace que la capa de red feed-forward (FFN) de un único bloque transformer se ejecute dos veces durante la inferencia. El objetivo es medir si un pequeño incremento de cómputo, sin añadir parámetros ni entradas de caché KV, cambia las respuestas del modelo Muse Glimmer 1.5 30B en tareas de programación.

El parche se diseñó sobre la revisión `de66854` de llama.cpp y se probó con los GGUF del modelo base, cuantizados en ISTA IQ3_S y en Meta INT4 Q4_K, en una configuración Linux con ROCm sobre una AMD Radeon RX 7900 XTX de 24 GiB. En una muestra de 12 tareas de LiveCodeBench v6, el bucle añadió 1 acierto con ISTA IQ3_S (de 6 a 7) y restó 1 con Meta INT4 Q4_K (de 6 a 5), un resultado que el propio autor califica como insuficiente para generalizar.

La relevancia es metodológica: propone una vía de "cómputo extra en inferencia" (reutilización de pesos) que se puede activar o desactivar con dos variables de entorno (`GLIMMER_FFN_LAYER` y `GLIMMER_FFN_SCALE`), útil para experimentos reproducibles de scaling en tiempo de test sobre modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer base Muse Glimmer 1.5 30B; el parche repite la FFN de la capa 48 (índice desde cero) |
| Parametros totales | 30B (del modelo base sobre el que se aplica; no disponible en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens en la configuración de ejemplo (`-c 131072`) |
| Tipos de cuantizacion | IQ3_S (ISTA), Q4_K (Meta INT4 y draft DFlash-2); KV cache en `q8_0` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (los pesos los aporta el usuario; el repositorio solo contiene el parche) |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: aplica una modificación a la inferencia del modelo base Muse Glimmer 1.5 30B. Cada capa del transformer consta de un paso de atención y de una FFN; el parche duplica únicamente la FFN de la capa 48. Si `x` es la entrada tras la atención y `F` incluye las normalizaciones de la FFN, la primera pasada calcula `y = x + F(x)` y la segunda `output = y + 0,25 × F(y)`. La segunda pasada reutiliza los mismos pesos y toma como entrada el resultado de la primera, de modo que no añade parámetros ni nuevas entradas de caché KV.

La capa se eligió mediante calibración con 322 predicciones de tokens Python. El coste computacional medido añadió aproximadamente un 1,3 % al tiempo de cómputo de ISTA en una prueba de tokens fijos sin decodificación especulativa. No hay datos sobre el dataset de entrenamiento, tokens procesados ni etapas de alineación (RLHF/DPO) porque no se entrena modelo alguno.

## Capacidades

- Generación de código Python evaluada sobre tareas de LiveCodeBench v6, con requisito de pasar todos los casos de test públicos y privados.
- Razonamiento configurable: los experimentos usaron el modo de razonamiento XHigh del modelo base.
- Decodificación especulativa compatible mediante draft DFlash-2 (`--spec-type draft-dflash2`, con hasta 4 tokens de borrador).
- Soporte de plantilla de chat Jinja (`--jinja`) y servidor HTTP vía `llama-server`.
- Activación y desactivación del bucle en tiempo de arranque mediante variables de entorno `GLIMMER_FFN_LAYER` y `GLIMMER_FFN_SCALE`; el valor `-1` en la escala omite la FFN seleccionada con fines de análisis.
- No se documentan capacidades de visión, audio, tool calling ni agentes multietapa en la información disponible.

## Casos de uso

- Investigación de scaling en tiempo de test: activar y desactivar el bucle con `GLIMMER_FFN_SCALE=0.25` permite medir el efecto de un 1,3 % adicional de cómputo sin cambiar el modelo ni los pesos.
- Reproducción de benchmarks de código: el repositorio describe la configuración exacta (temperatura 1,0, top-p 0,95, top-k 64, min-p 0, límite de 65.536 tokens de salida, semilla 42) para repetir la evaluación sobre LiveCodeBench v6.
- Estudio de decodificación especulativa: la integración con DFlash-2 permite analizar cómo interactúa la aceptación del borrador con una FFN repetida y con la longitud de salida.
- Comparativa entre cuantizaciones: el mismo parche se aplica a ISTA IQ3_S y a Meta INT4 Q4_K, lo que facilita comparar cuantizaciones sobre una arquitectura idéntica.
- Prototipado de parches de inferencia en llama.cpp: `add.patch` sirve como base para experimentar con repetición de bloques (atención o FFN) en otras capas o modelos, comprobando compatibilidad con `git apply --check`.
- Análisis de calidad-coste en código: el caso de la tarea 21, resuelta solo con el bucle (42 casos de test superados con semillas 42 y 2026), ilustra cómo detectar tareas donde el cómputo extra corrige fallos de timeout o de dependencias.
- Diagnóstico de fallos por límite de salida: el registro de Meta, que pierde la tarea 24 al activar el bucle por alcanzar el límite de tokens, permite estudiar la relación entre cómputo adicional y verbosidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 12 tareas seleccionadas de LiveCodeBench v6 (seis fallidas previamente y seis superadas), una respuesta por tarea con semilla 42:

| Modelo | Bucle | Resueltas | Respuestas en límite de tokens | Tokens de salida | Tiempo de petición | Tokens de salida/s |
|---|---|---:|---:|---:|---:|---:|
| ISTA IQ3_S | Off | 6/12 | 1 | 288.152 | 4.427,8 s | 65,26 |
| ISTA IQ3_S | On | 7/12 | 1 | 286.198 | 4.417,6 s | 64,96 |
| Meta INT4 Q4_K | Off | 6/12 | 1 | 284.271 | 3.839,3 s | 74,26 |
| Meta INT4 Q4_K | On | 5/12 | 3 | 317.991 | 4.684,1 s | 68,05 |

Datos adicionales: el bucle añadió un 1,3 % al tiempo de cómputo de ISTA en una prueba de tokens fijos sin decodificación especulativa sobre RX 7900 XTX (24 GiB). No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni otros estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica una AMD Radeon RX 7900 XTX con 24 GiB de VRAM y `-ngl 99 -ngld 99` (todas las capas en GPU), lo que sugiere que el modelo 30B en IQ3_S o Q4_K más el draft DFlash-2 caben en 24 GiB.
- GPU probadas: AMD Radeon RX 7900 XTX con ROCm, objetivo `gfx1100`.
- GPU recomendadas: no disponible; la configuración de compilación es específica de ROCm/HIP (`-DGGML_HIP=ON -DGPU_TARGETS=gfx1100`).
- Consumer GPU: sí, la RX 7900 XTX de 24 GiB es el único hardware documentado.
- Opciones de despliegue: `llama.cpp` compilado con el parche, en concreto el binario `llama-server`; requiere compilación manual y la revisión `de66854` de llama.cpp.
- Ajustes de despliegue empleados: `-ngl 99 -ngld 99 -t 6 --fit off -np 1 -fa on -ctk q8_0 -ctv q8_0 -c 131072 -b 2048 -ub 896 --cache-ram 0 --timeout 5400`.
- Renderimiento aparte: el servidor se arranca con `-t 6` hilos y sin caché de prompt (`--cache-ram 0`).
- Throughput medido: 64,96 a 65,26 tokens/s con ISTA IQ3_S y 68,05 a 74,26 tokens/s con Meta INT4 Q4_K.

## Comparativa con modelos similares

| Aspecto | ISTA IQ3_S + bucle | Meta INT4 Q4_K + bucle | ISTA IQ3_S sin bucle | Meta INT4 Q4_K sin bucle |
|---|---:|---:|---:|---:|
| Resueltas (12 tareas) | 7 | 5 | 6 | 6 |
| Respuestas en límite | 1 | 3 | 1 | 1 |
| Tokens de salida | 286.198 | 317.991 | 288.152 | 284.271 |
| Tiempo de petición | 4.417,6 s | 4.684,1 s | 4.427,8 s | 3.839,3 s |
| Tokens/s | 64,96 | 68,05 | 65,26 | 74,26 |

No disponible la comparación con otros modelos o parches de repetición de capas fuera de los dos incluidos en la evaluación del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay evaluación demográfica ni de sesgo en la información proporcionada.
- Riesgo de alucinación: no evaluado; el autor solo mide corrección en tareas de código con casos de test.
- Muestra insuficiente: 12 tareas de una selección local de 60 en LiveCodeBench v6, una respuesta por tarea; el propio autor indica que los resultados no se pueden extrapolar ni al conjunto de 60 ni al benchmark completo.
- Resultados inconsistentes: el bucle mejora ISTA (6 a 7) pero empeora Meta (6 a 5), y el seguimiento de la tarea 21 repite una tarea ya seleccionada, por lo que no amplía la muestra.
- Comportamiento adverso: con Meta activado, tres respuestas alcanzaron el límite de tokens frente a una sin bucle, y se perdió la tarea 24 por esa causa.
- Requisito de compilación: el parche exige clonar y compilar llama.cpp en la revisión exacta `de66854`; si la comprobación de compatibilidad falla, hay que detener el proceso. No funciona con binarios precompilados ni con Ollama o vLLM sin adaptación.
- Alcance del hardware: los procedimientos documentados son para Linux con ROCm y `gfx1100`; no se detallan pasos para CUDA o macOS.
- `GLIMMER_FFN_SCALE=-1` omite la FFN seleccionada con fines de análisis y no debe usarse para desactivar el bucle; para desactivarlo hay que hacer `unset` de las dos variables y reiniciar el servidor.
- Variabilidad: la velocidad de salida y la aceptación del borrador DFlash-2 pueden variar entre ejecuciones, y las mediciones cubren solo las tareas seleccionadas.
- Licencia MIT: permite uso comercial, pero el repositorio no incluye pesos; la licencia de los GGUF subyacentes depende de los repositorios de ISTA y Meta.
- Idiomas: no disponibles; no hay evaluación multilingüe documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/damarges/Muse-Glimmer-1.5-ISTA-IQ3-S-FFN-Loop
- Parche de código: `./add.patch` (incluido en el repositorio)
- Datos de tiempo de cómputo: `./rechenzeit.json` (incluido en el repositorio)
- Modelo ISTA IQ3_S y draft Q4_K: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo Meta INT4 Q4_K: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- llama.cpp, revisión utilizada: https://github.com/ggml-org/llama.cpp/tree/de66854b32405bd7a174e32a4b7f6782cc960ed9
- LiveCodeBench, revisión utilizada: https://github.com/LiveCodeBench/LiveCodeBench/tree/28fef95ea8c9f7a547c8329f2cd3d32b92c1fa24
