# MrSparkyllm/Qwen4-35B-A3B-band

## Resumen

Qwen4-35B-A3B-band es una cuantización extrema en formato "band" de Qwen4-35B-A3B, un modelo MoE (mixture of experts) de 35.000 millones de parámetros totales con 3.000 millones activos por token. La publicación la mantiene MrSparkyllm y parte del archivo EXL3 de turboderp (Qwen4-35B-A3B-exl3, variante `2.17bpw_h3_ng8`), manteniendo intactas todas las capas excepto los expertos enrutados, que se comprimen a 1,5 o 2 bits por peso. El objetivo declarado es ejecutar el modelo en tarjetas NVIDIA de 12 a 24 GB de VRAM a cambio de una pérdida controlada de calidad frente a una cuantización de 4 bits.

La relevancia de esta publicación es de nicho: demuestra que es posible reducir un MoE de 35B/3B a 9,4-11,3 GiB de memoria de GPU sin degradar de forma catastrófica las tareas de código, aunque exige un cargador propio (band-moe) y solo funciona en Linux con GPU NVIDIA. No es un modelo nuevo, sino un artefacto de cuantización derivado de Qwen4-35B-A3B.

La model card documenta resultados propios de HumanEval, MBPP, deriva KL frente al modelo de 4 bits y 17 tareas privadas de programación, además de avisos explícitos sobre los límites estadísticos de esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Qwen4 MoE) cuantizado en formato band (EXL3) |
| Parametros totales | 35B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 1,5 bits y 2 bits por peso en los expertos enrutados (resto heredado del archivo EXL3 `2.17bpw_h3_ng8` de turboderp); biblioteca exllamav3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato band de EXL3; requiere el cargador band-moe) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35.000 millones de parámetros con 3.000 millones activados por token, aunque el recuento de parámetros no está verificado para esta publicación. La cuantización band modifica únicamente los expertos enrutados, que representan la mayor parte del peso y se almacenan a 1,5 o 2 bits efectivos por peso; el resto de componentes (atención, embeddings, capas compartidas) se reutiliza sin cambios del archivo `2.17bpw_h3_ng8` de turboderp, compartido entre las dos builds. Los expertos ocupan 6,0 GB en la build de 1,5 bits y 8,1 GB en la de 2 bits, frente a 21,4 GB en el modelo de 4 bits. La tabla de vocabulario del modelo suma 20,8 GB del contenido descargado (32 GB para la build de 2 bits, 30 GB para la de 1,5 bits) y no se carga en VRAM.

El proyecto es un trabajo de tipo hobby, con experimentos asistidos por Claude y publicados por MrSparkyllm; no se aportan datos de entrenamiento, composición del dataset, RLHF o DPO, ni innovaciones de arquitectura más allá de la propia técnica de cuantización band y de la reutilización de EXL3. El cargador necesario es `band-moe` (repositorio de MrSparky-lab) y las pruebas se midieron con la versión pequeña de las capas no expertas frente a la versión en llama.cpp con pesos de 8 bits.

## Capacidades

- Generación de texto conversacional y de código: las evaluaciones documentadas se centran en HumanEval y MBPP.
- Razonamiento con "thinking": las tareas de aplicación se ejecutaron con thinking en nivel bajo y "guess-ahead" activado.
- Reparación iterativa de código: el autor reporta tareas resueltas tras rondas de reparación guiadas.
- Capacidad de agente multipalo en contextos de código (deducida de las tareas privadas de aplicación).
- Multilingüismo: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Multimodalidad: no disponible; la etiqueta `text-generation` indica únicamente texto.

## Casos de uso

- Ejecución local de un MoE en tarjetas de 12 GiB: la build de 1,5 bits ocupa 9,4 GiB más contexto, adecuada para estaciones de trabajo con RTX 3060/4070 o portátiles con 12 GB de VRAM que no pueden cargar el modelo base sin cuantizar. La contrapartida es una pérdida medible de calidad en código frente a 4 bits.
- Estaciones de trabajo con 16-24 GB de VRAM: la build de 2 bits ocupa 11,3 GiB más contexto y, según la model card, permite resultados en HumanEval de 150-154/164 (thinking off), comparables a las 151 del modelo de 4 bits alojado por un servicio externo.
- Evaluación e investigación de cuantización extrema en MoE: el repositorio incluye métricas de deriva KL (0,250-0,385 en Wikipedia y 0,101-0,149 en código) útiles para estudios sobre umbral de degradación de expertos a 1,5-2 bits.
- Generación de código en entornos sin acceso a servicios en la nube: el modelo resuelve MBPP con 376 aciertos sobre 500 en 2 bits (thinking off) y 439 con thinking bajo, lo que permite uso offline en proyectos que no pueden llamar a APIs externas.
- Reparación de código en pipelines semi-automatizados: la model card reporta que, tras dos rondas de reparación, la build de 2 bits resuelve 15,2 de 17 tareas privadas (13,5 pasando además tests ocultos), un escenario típico de generación-diagnóstico-corrección.
- Pruebas de concepto en hardware NVIDIA con menos recursos que el modelo original: la build de 2 bits se sitúa prácticamente al nivel de la cuantización EXL3 de 2,17 bpw en tamaño casi idéntico, aunque la card advierte que solo en las 17 tareas privadas la ventaja es clara.
- Banco de pruebas de decodificación especulativa o "guess-ahead": el documento reporta diferencias de 150 frente a 147 aciertos en HumanEval según se active guess-ahead en la Spark, por si el lector quiere evaluar técnicas de aceleración.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor (medidos entre el 30 de diciembre de 2026 y el 1 de enero de 2027). "EXL3" es el archivo `2.17bpw_h3_ng8` de turboderp; "4-bit" corresponde a un servicio alojado.

| Metrica | band 1,5 bits | band 2 bits | EXL3 (2,04 bits expertos) | 4-bit |
|---|---|---|---|---|
| Bits por peso en expertos (todo contado) | 1,50 | 2,00 | 2,04 | 5,31 |
| Tamano de expertos | 6,0 GB | 8,1 GB | 8,2 GB | 21,4 GB |
| HumanEval (164 problemas, thinking off) | 152 | 154 | 150 | 151 |
| MBPP (500 problemas, thinking off) | 359 | 376 | 366 | 371 (alojado) |
| MBPP (500 problemas, thinking bajo) | 427 | 439 | 433 | no ejecutado |
| 17 tareas privadas de aplicación, primer intento | 5,6 | 7,8 | 4,8 | 9,0 (alojado) |
| 17 tareas, también pasando tests ocultos | 5,0 | 7,2 | 4,0 | 8,6 (alojado) |
| 17 tareas tras dos rondas de reparación y reinicio | 13,3 | 15,2 | 13,2 | 15,8 (alojado) |
| 17 tareas tras reparación, pasando tests ocultos | 11,8 | 13,5 | 10,0 | 13,8 (alojado) |
| Deriva KL en código (menor es mejor) | 0,149 | 0,101 | 0,157 | 0 |
| Deriva KL en Wikipedia (menor es mejor) | 0,385 | 0,250 | 0,268 | 0 |

El autor recoge tres cautelas relevantes: (1) las filas con tests ocultos son las más representativas, ya que las pruebas visibles durante la reparación no detectan todos los fallos (sobre 705 respuestas resueltas, el 84% pasan también los tests ocultos); (2) si cabe la build de 2 bits, debe preferirse, porque apenas se diferencia del modelo de 4 bits tras reparaciones (0,3 por detrás, con rango del 95% de 1,8 por detrás a 1,3 por delante); (3) las tareas privadas son solo 17 y no son reproducibles, y HumanEval es demasiado fácil para separar variantes. Además, MBPP se empleó para el ajuste de hiperparámetros y tres de sus 500 problemas de test también se usaron, lo que introduce contaminación parcial.

## Requisitos de hardware

- Build de 2 bits: recomendada para 16 GB de VRAM o más; ocupa 11,3 GiB más contexto y la descarga son 32 GB (de los que 20,8 GB son la tabla de vocabulario, que permanece en SSD).
- Build de 1,5 bits: recomendada para 12 GB de VRAM; ocupa 9,4 GiB más contexto y la descarga son 30 GB.
- Con 32 GB o más de VRAM, la model card desaconseja ambas builds y sugiere usar un archivo de 4 bits, que "lo hizo mejor en los primeros intentos".
- GPU compatibles: NVIDIA (limitación explícita de plataforma Linux + NVIDIA); la card menciona mediciones de velocidad en una "Spark" (hardware NVIDIA de consumo) aunque no se detalla el modelo exacto en el texto disponible.
- Opciones de despliegue: solo el lector `band-moe` de github.com/Mrsparky-lab/band-moe. La card indica explícitamente que el modelo no carga en Transformers, vLLM, llama.cpp ni ExLlamaV3 estándar.
- La instalación se hace con `git clone`, `./install.sh`, `hf download` y `python examples/chat.py`.
- Latencia y throughput: no se publican cifras detalladas más allá de la comparación de 150 frente a 147 aciertos en HumanEval según guess-ahead en la Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-band 2 bits (este) | 35B totales / 3B activos (sin verificar) | no disponible | HumanEval 154, MBPP 376, 7,8/17 tareas primer intento | Apache 2.0 | Hugging Face (exige band-moe) |
| Qwen4-35B-A3B-band 1,5 bits | 35B totales / 3B activos (sin verificar) | no disponible | HumanEval 152, MBPP 359, 5,6/17 tareas primer intento | Apache 2.0 | Hugging Face (exige band-moe) |
| turboderp/Qwen4-35B-A3B-exl3 (`2.17bpw_h3_ng8`) | 35B totales / 3B activos | no disponible | HumanEval 150, MBPP 366, 4,8/17 tareas | Apache 2.0 (derivada) | Hugging Face; compatible con EXL3 estándar |
| Cuantización de 4 bits (servicio alojado) | sin datos | sin datos | HumanEval 151, MBPP 371, 9,0/17 tareas | no disponible | servicio externo |

En términos de tamaño efectivo, la build de 2 bits (8,1 GB de expertos) está al mismo nivel que la EXL3 de turboderp (8,2 GB), pero la model card solo documenta ventajas claras sobre EXL3 en las 17 tareas privadas (3,2 de ventaja en el primer intento, 3,5 con reparación) y ninguna diferencia estadísticamente significativa en HumanEval o MBPP.

## Limitaciones y advertencias

- Requiere el cargador band-moe; no es compatible con Transformers, vLLM, llama.cpp ni EXL3 estándar, y solo funciona en Linux con GPU NVIDIA.
- La build de 1,5 bits tiene pérdida de calidad demostrable frente a la de 4 bits: 3,6 tareas de aplicación menos en el primer intento (rango 1,6 a 5,5) y 2,0 con reparación.
- Los benchmarks proceden de una muestra pequeña (17 tareas privadas, 9 ejecuciones para la build de 2 bits y 5 para la de 4 bits) y los rangos declarados no están corregidos por comparaciones múltiples; HumanEval no discrimina entre variantes.
- Las métricas de código y deriva KL se midieron en llama.cpp con pesos a 8 bits fuera de los expertos, mientras que la descarga publicada usa las versiones reducidas de esas capas; las tareas de aplicación y las cifras de velocidad de Spark sí se midieron con los archivos publicados.
- Riesgo de contaminación: MBPP se usó para el ajuste de hiperparámetros y tres de sus problemas de test, por lo que sus cifras están parcialmente infladas.
- La tabla de vocabulario pesa 20,8 GB y va en SSD, lo que condiciona el almacenamiento necesario aunque no el consumo de VRAM.
- Sesgos, multilingüismo e idiomas: no disponibles en la información proporcionada.
- Riesgo de alucinación concreto más allá de la deriva KL publicada (0,250 en Wikipedia con 2 bits y 0,385 con 1,5 bits): no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 heredada del modelo base según la metadata; el autor no añade términos adicionales.
- El proyecto es un trabajo personal asistido por Claude; no hay garantía de mantenimiento y el propio autor solicita contribuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrSparkyllm/Qwen4-35B-A3B-band
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización EXL3 de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Archivo de referencia `2.17bpw_h3_ng8`: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/2.17bpw_h3_ng8
- Cargador band-moe: https://github.com/Mrsparky-lab/band-moe
- Guía de contribución: https://github.com/Mrsparky-lab/band-moe/blob/main/CONTRIBUTING.md
- Resultados de búsqueda web: no se ha encontrado información relevante; los resultados devueltos corresponden a herramientas de medición de velocidad de banda ancha de Ookla (speedtest.net), sin relación con el modelo.
