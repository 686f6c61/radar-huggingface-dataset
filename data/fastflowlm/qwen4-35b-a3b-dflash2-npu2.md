# FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2

## Resumen

FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 es el paquete de borrador (*draft*) de decodificación especulativa DFlash 2 para el modelo Qwen4-35B-A3B, convertido al formato `q4nx` de FastFlowLM para ejecutarse sobre la NPU AMD XDNA 2. Lo publica FastFlowLM y deriva de RadixArk/Qwen4-35B-A3B-Dflash2, que a su vez se apoya en el modelo base Qwen/Qwen4-35B-A3B.

No es un modelo autónomo: por sí solo no genera nada. Se usa emparejado con `qwen4:35b-a3b` (o con la variante de baja memoria `qwen4-lowmem:35b-a3b`), y su única función es acelerar la decodificación proponiendo tokens que el modelo principal verifica en una sola pasada. Según las mediciones del autor, la aceleración media es de 2,70x en cinco prompts representativos y de 1,9x en un conjunto de 27 prompts, manteniendo la misma distribución de salida que la decodificación plana.

Es relevante porque demuestra decodificación especulativa práctica en hardware de consumo con NPU (AMD Ryzen AI MAX / Strix Halo) bajo Linux, sin GPU dedicada, y porque el mecanismo de verificación preserva el muestreo, las penalizaciones, los esquemas JSON y las gramáticas de herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash 2: 5 capas estilo Qwen3 con atención de ventana deslizante (ventana 2048), hidden 2048, FFN 6144, 16 cabezas de consulta y 2 de clave-valor de 128 dimensiones, convoluciones dinámicas de dos tomas y selector de candidatos (top 16, rango 256); bloque de 8 tokens |
| Parámetros totales | No disponible (el peso del borrador ocupa 425 MB en Q4_K/BF16; el modelo base es de 35B con 3B activos según su nombre) |
| Parámetros activos | No disponible para el borrador; el modelo base es MoE con 3B activos según su denominación |
| Longitud de contexto | Lee las características del modelo principal de las últimas 2048 posiciones (ventana de atención del borrador); el contexto completo lo determina el modelo base |
| Tipos de cuantización | Formato propietario `q4nx`: matrices `fc`, q/k/v/o y MLP en Q4_K; normas, tensores de convolución dinámica, proyección del selector y los dos codebooks del selector en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `dflash_weight.q4nx` (formato FLM, no cargable por otros runtimes); el upstream está en safetensors BF16 |

## Arquitectura y entrenamiento

El borrador consta de 5 capas con atención de ventana deslizante de 2048 posiciones, dimensión oculta 2048, FFN de 6144, 16 cabezas de consulta y 2 de clave-valor de 128 dimensiones. Incorpora convoluciones dinámicas de dos tomas y un selector de candidatos con top 16 y rango 256. Lee las características del modelo principal después de las capas 19, 23, 27, 31 y 35, y comparte con él el embedding de tokens y la proyección de salida (vocabulario completo). En cada paso propone 7 tokens en una sola pasada y elige un camino coherente entre sus 16 candidatos por posición; el modelo principal verifica los 7 en una pasada sobre la NPU y conserva el prefijo más largo con el que coincide, más un token propio.

No se dispone de información sobre el proceso de entrenamiento del borrador (número de tokens, composición del dataset, si hubo RLHF o DPO). El upstream es RadixArk/Qwen4-35B-A3B-Dflash2, fijado en la revisión `162f0a55`, y el modelo base es Qwen/Qwen4-35B-A3B. La innovación destacable es la verificación de 8 posiciones en una pasada mediante un conjunto de kernels de 8 filas dedicado en la NPU, mientras el borrador se ejecuta en la CPU; un guard adaptativo recurre a decodificación plana cuando el borrador predice mal, de modo que ninguna petición baja de la velocidad sin especulación.

## Capacidades

- Aceleración de la decodificación del modelo emparejado (`qwen4:35b-a3b` o `qwen4-lowmem:35b-a3b`) mediante decodificación especulativa.
- Mismas capacidades que el modelo base: plantilla de chat, razonamiento, herramientas, entrada de imagen y contexto idénticos a `qwen4:35b-a3b`.
- Especulación activa tanto durante el razonamiento como en la respuesta final.
- Compatible con muestreo, penalizaciones, esquemas JSON y gramáticas de herramientas: cada posición verificada se elige con el mismo muestreador y las mismas restricciones que la decodificación plana, y un token propuesto solo se conserva si coinciden.
- Interruptores de control: `FLM_DFLASH=0` no carga el borrador; `FLM_DISABLE_SPECULATION=1` lo carga pero decodifica token a token.
- Guard adaptativo configurable con `FLM_DFLASH_GUARD=0` (fuerza la especulación siempre).

## Casos de uso

- Servicio de chat en local sobre Ryzen AI MAX: `flm serve qwen4-dflash2:35b-a3b` expone el modelo con decodificación acelerada; en un prompt corto de correo se midieron 22,8 tokens/s frente a 14,6 sin borrador (1,56x).
- Generación de código en estación de trabajo: en un prompt de función Python se midieron 27,6 tokens/s frente a 14,8 (1,87x), con 2,34 borradores aceptados de 7 por paso.
- Resolución de problemas matemáticos: es el caso con mayor ganancia, hasta 55,2 tokens/s frente a 14,9 (3,71x) y 5,92 borradores aceptados de 7; adecuado para asistencia matemática interactiva en local.
- Agentes con llamadas a herramientas en inferencia local: la especulación funciona con gramáticas de herramientas y esquemas JSON, y la verificación preserva la distribución de la decodificación plana, por lo que se puede usar en flujos con restricciones de formato.
- Despliegue con memoria limitada: la variante `qwen4-lowmem-dflash2:35b-a3b` (FLM >= v1.0.18) fija 4,0 GB en la NPU y mantiene la aceleración sobre `qwen4-lowmem:35b-a3b`.
- Procesamiento de documentos largos con requisito de prefill estable: el prefill es idéntico con y sin borrador (unos 2,5 s para 2048 tokens con FLM v1.0.17 en los runners Strix Halo de CI), aunque la ganancia de decodificación es menor en documentos largos.
- Evaluación de decodificación especulativa en investigación: permite medir aceptación de borradores por tipo de tarea (matemáticas, código, chat, escritura, CJK, traducción, herramientas) sobre NPU XDNA 2.

## Benchmarks y rendimiento

Mediciones de FastFlowLM en un equipo AMD Ryzen AI MAX+ (XDNA 2), Linux, XRT, `flm serve`, razonamiento activado, greedy salvo indicación, 256 tokens nuevos, FLM 1.0.16:

| Prompt | `qwen4:35b-a3b` (tok/s) | `qwen4-dflash2:35b-a3b` (tok/s) | Aceleración | Borradores aceptados por paso (de 7) |
|---|---:|---:|---:|---:|
| Chat corto (un correo) | 14,6 | 22,8 | 1,56x | 1,74 |
| Código (función Python) | 14,8 | 27,6 | 1,87x | 2,34 |
| Problema matemático | 14,9 | 55,2 | 3,71x | 5,92 |
| Problema matemático 2 | 15,2 | 45,7 | 3,02x | 4,69 |
| Matemáticas de competición | 14,7 | 48,8 | 3,33x | 4,54 |
| Media de los cinco | 14,8 | 40,0 | 2,70x | No disponible |
| 27 prompts (matemáticas, código, chat, escritura, CJK, traducción, herramientas, sin razonamiento, documentos largos) | 14,75 | 28,5 | 1,9x (rango 1,14x a 3,7x) | No disponible |

Datos adicionales del autor: un paso (borrador más verificación) tarda unos 127 ms frente a unos 68 ms de un token en decodificación plana, por lo que compensa cuando se conservan al menos 2 tokens; el prefill es idéntico con y sin borrador (2048 tokens en unos 2,5 s con FLM v1.0.17, aproximadamente 1,5x más rápido que v1.0.16).

## Requisitos de hardware

- NPU AMD XDNA 2 (Ryzen AI MAX / Strix Halo) con el runtime XRT bajo Linux; el autor no reporta soporte para otras plataformas.
- El borrador ocupa 425 MB en disco y añade unos 0,5 GB de memoria (residente del servidor 47,1 GB frente a 46,6 GB tras la misma petición).
- La variante de baja memoria (`qwen4-lowmem-dflash2:35b-a3b`) fija 4,0 GB en la NPU; requiere FLM >= v1.0.18.
- El borrador se ejecuta en CPU; la comprobación de 8 posiciones del modelo principal se ejecuta en la NPU con un conjunto de kernels dedicado.
- Software: FastFlowLM `flm` >= v1.0.16 para `qwen4-dflash2:35b-a3b`; no es cargable por otros runtimes (no GGUF, no safetensors utilizable directamente aquí).
- Latencia medida: aproximadamente 127 ms por paso de borrador más comprobación, frente a 68 ms por token en decodificación plana.
- No se reportan GPUs compatibles ni estimaciones de VRAM para aceleradores NVIDIA o AMD; no disponible.

## Comparativa con modelos similares

| Modelo | Función | Licencia | Disponibilidad | Rendimiento medido |
|---|---|---|---|---|
| FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2 | Borrador especulativo para NPU XDNA 2 (formato `q4nx`) | Apache-2.0 | Hugging Face, vía `flm pull` | 40,0 tok/s de media en los cinco prompts de referencia (2,70x) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador upstream en safetensors BF16 | Apache-2.0 | Hugging Face | No disponible; es el origen de los pesos |
| Qwen/Qwen4-35B-A3B | Modelo base MoE (35B totales, 3B activos por denominación) | No disponible en la información | Hugging Face | 14,8 tok/s de media en la misma máquina sin borrador |
| FastFlowLM/Qwen4-35B-A3B-NPU2 | Modelo base empaquetado para NPU, usado como pareja de este borrador | No disponible en la información | Hugging Face | No disponible |

## Limitaciones y advertencias

- Dependencia estricta del ecosistema: los ficheros `q4nx` solo se cargan con FastFlowLM y requieren emparejar el borrador con `qwen4:35b-a3b` o `qwen4-lowmem:35b-a3b`.
- Casi empates: verificar 8 posiciones en una pasada sobre la NPU redondea de forma ligeramente distinta a la decodificación token a token (divergencia KL top-100 de 0,016 frente a decodificación de un token). La salida greedy es idéntica hasta que los dos tokens más probables quedan a pocos pasos de redondeo; a partir de ahí los textos toman caminos distintos igualmente probables. Para salida bit a bit idéntica hay que usar `FLM_DFLASH=0` o `FLM_DISABLE_SPECULATION=1`.
- El borrador solo lee las características de las últimas 2048 posiciones del prompt (su ventana de atención); en prompts más largos esa parte no interviene.
- La ganancia depende de la previsibilidad del texto: alta en matemáticas, código y razonamiento, baja en chat abierto y documentos largos (rango medido de 1,14x a 3,7x).
- Ajustado y medido únicamente en Strix Halo (Ryzen AI MAX) bajo Linux con XRT; no hay datos de rendimiento en otras configuraciones.
- Idiomas soportados no disponibles en la información; el conjunto de pruebas incluye prompts CJK y de traducción, pero no se detalla cobertura lingüística.
- Sesgos y riesgo de alucinación no documentados en la información proporcionada; corresponden al modelo base y no al borrador.
- Licencia Apache-2.0 en el borrador y en el upstream draft; los términos del modelo base Qwen/Qwen4-35B-A3B no se especifican en esta información y deben verificarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-DFlash2-NPU2
- Repositorio de FastFlowLM: https://github.com/FastFlowLM/FastFlowLM
- Borrador upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base empaquetado para NPU: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Variante de baja memoria: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-lowmem-NPU2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
