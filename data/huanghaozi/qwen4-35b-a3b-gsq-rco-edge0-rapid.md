# huanghaozi/Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid es un paquete de inferencia experimental publicado por el usuario huanghaozi, pensado para ejecutar en CPU ARM64 un modelo MoE de la familia Qwen4-35B-A3B (35.000 millones de parametros totales, 3.000 millones activos). No es un modelo entrenado desde cero: es una cuantizacion derivada del GGUF de ISTA-DASLab (Qwen4-35B-A3B-GSQ-RCO-GGUF) que combina un fichero W4 de proyecciones densas de 1,29 GB con tablas IQ2_S y Q8_0 n-gram del modelo upstream, mas un motor propio denominado Edge0, compilado para Linux ARM64.

Su relevancia reside en el objetivo de despliegue: inferencia de un MoE de 35B en dispositivos de borde con 16 GB de RAM y 8 nucleos logicos (el autor cita una tablet OPD2511 con Snapdragon), mediante un esquema agresivo de decodificacion aproximada que limita la ejecucion por capa a 2-4 expertos en lugar de los 8 completos y aplica W4 solo a las matrices densas de decodificacion. El repositorio pesa 1,3 GB, la licencia es Apache 2.0 y los idiomas declarados son chino e ingles.

Es un artefacto muy experimental y de comunidad (0 descargas, 0 likes en el momento de la ficha), con评测 propios limitados a 72 preguntas de opcion multiple y mediciones de velocidad en un unico dispositivo; no debe confundirse con el modelo base ni con la cuantizacion upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B); motor propietario Edge0 |
| Parametros totales | 35B (heredados del modelo base, segun la nomenclatura 35B-A3B) |
| Parametros activos | 3B nominales; en decodificacion de este paquete se ejecutan 2-4 expertos por capa tras seleccionar 8 en el router |
| Longitud de contexto | 8.192 tokens totales de capacidad (dato del benchmark de longitud); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | W4 para matrices densas de decodificacion; Q8 para router; tabla n-gram Q8_0 de 512 dimensiones para粗排 de vocabulario; referencia upstream IQ2_S |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | W4 propio + archivos PLE y manifiesto de assets; NO es un GGUF autonomo cargable en llama.cpp; depende de assets IQ2_S y tabla n-gram Q8_0 del repo ISTA-DASLab |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos. Este paquete no modifica el entrenamiento: es un proceso de cuantizacion y empaquetado llevado a cabo por huanghaozi sobre el cuantizado GSQ-RCO de ISTA-DASLab. Las innovaciones tecnicas del paquete estan en el motor de inferencia Edge0, no en los pesos: prefill con 8 expertos por capa; decodificacion con 2-4 expertos seleccionados por el router; matrices densas en W4 en la fase de decodificacion; router en Q8; y una tabla n-gram de codificacion de vocabulario (248.320 entradas) que hace un粗排 con vectores de 512 dimensiones antes del精排 de candidatos, reduciendo el coste del softmax sobre el vocabulario. En modo "precision primera" existe `full-run --w4`, que restaura los 8 expertos, el router en F32 y el vocabulario de dimension completa. No se activa MTP (multi-token prediction).

No hay datos de entrenamiento propios: no se especifica numero de tokens, composicion del dataset ni si el modelo base recibio RLHF o DPO. La cuantizacion upstream GSQ-RCO de ISTA-DASLab no aporta en esta ficha informacion sobre su metodo de calibracion, y el author no detalla la seleccion de los bits ni los datos de calibracion del fichero W4. La unica informacion de evaluacion disponible es la comparativa interna con el modelo upstream y con Qwen4-35B-A3B en BF16, basada en modelos ya entrenados.

## Capacidades

- Generacion de texto en chino e ingles; el resto de idiomas no se declara.
- Razonamiento de un solo turno con respuestas cortas; el evaluador del autor desactiva el modo de pensamiento (thinking mode) mediante las correspondientes etiquetas think.
- Respuestas a preguntas de opcion multiple de tipo ARC-C, MMLU y C-Eval (el benchmark publicado cubre este uso).
- Generacion de texto en modo "ask" con prompts largos (hasta 5.122 tokens medidos en el test de longitud).
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o multimodalidad: no disponibles.
- Pensamiento extendido (xhigh) y agentes: el autor indica explicitamente que no ha reproducido las evaluaciones de xhigh, ejecucion de codigo ni agentes.
- Generacion de codigo: verificada solo por el modelo base Qwen4, no en este empaquetado.

## Casos de uso

- Asistente local en dispositivos ARM64: ejecutar Qwen4-35B-A3B en una tablet Android/Debian con 16 GB de RAM y 8 nucleos, como en la OPD2511 del autor, para responder preguntas cortas en chino o ingles sin conexion cuando se haya realizado la carga off-line.
- Evaluacion de calidad de cuantizaciones: reproducir el benchmark de 72 preguntas (ARC-C, MMLU, C-Eval) con `bash rapid.sh bench` para medir la degradacion de un esquema W4 + router Q8 frente a IQ2_S o Q8_0.
- Investigacion de esquemas de decodificacion aproximada: usar la comparativa de 2-4 expertos por capa frente a 8 expertos como banco de pruebas para medir el impacto de la reduccion de expertos activos en calidad (el autor reporta 71/72 opciones coincidentes con el upstream y 64/72 aciertos frente a 65/72).
- Medida de throughput en CPU de borde: `rapid.sh` incluye tres rondas de 100 pasos que reproducen el resultado de 20,0199 tok/s en el dispositivo del autor, util para comparar plataformas ARM64 (8 nucleos, dot product ARM).
- Comparativa con GPU: el modo `full-run --w4` sobre Vulkan de la misma cuantizacion sirve para aislar el efecto del hardware frente a la aproximacion de decodificacion, tal como se hizo en el pack de v0.3.15 para RX 9070 XT.
- No es adecuado para despliegues en produccion que requieran tool calling, agentes, codigo ejecutable o calidad medible a largo plazo; para esos casos hay que usar el modelo base o una cuantizacion GGUF estandar.

## Benchmarks y rendimiento

Evaluacion de 72 preguntas de opcion multiple, seleccionadas de ARC-Challenge, MMLU test y C-Eval val, con la misma formulacion, sin thinking, greedy y un maximo de 8 tokens. Se puntua la primera linea de respuesta (Answer: X) y la respuesta estricta completa.

| Modelo | ARC-C /24 | MMLU /24 | C-Eval /24 | Primera linea /72 | Correcta primera linea | Estricta /72 |
|---|---:|---:|---:|---:|---:|---:|
| Rapid (ARM64 v0.3.13) | 24 | 17 | 23 | 64 | 88,89 % | 61 |
| GSQ-RCO IQ2_S (Vulkan) | 24 | 18 | 23 | 65 | 90,28 % | 63 |
| Qwen4-35B-A3B Q8 (Vulkan + CPU) | 23 | 19 | 22 | 64 | 88,89 % | 64 |
| Edge0-35B int4 (Vulkan) | 23 | 17 | 23 | 63 | 87,50 % | 63 |

El autor indica que Rapid y GSQ coinciden en la opcion elegida en 71 de 72 preguntas, y que la unica divergencia es MMLU professional_law (cacheadas lineas all/test/12135); ademas, ambos fallan las mismas 7 preguntas.

Rendimiento de decodificacion en la OPD2511 (8 hilos, modo de alto rendimiento, 627 tokens de entrada, 100 pasos consecutivos, temperatura 0):

| Paquete ARM64 | Ronda 1 | Ronda 2 | Ronda 3 | Mediana tok/s | Prefill mediana (s) |
|---|---:|---:|---:|---:|---:|
| v0.3.13 | 19,6495 | 20,0199 | 20,6700 | 20,0199 | 44,06 |
| v0.3.14 | 19,8913 | 19,8828 | 20,4475 | 19,8913 | 26,08 |

Pruebas en modo de operador de v0.3.14:

| Test | Tokens entrada | Prefill tok/s | Decodificacion tok/s | Salida |
|---|---:|---:|---:|---|
| Alta velocidad | 3.197 | 31,58 | 12,60 | 1.536, truncado |
| 8 expertos W4 | 3.197 | 31,58 | 9,02 | 1.326, fin natural |
| Alta velocidad | 5.122 | 28,06 | 11,55 | 1.024, truncado |

En Windows, en una RX 9070 XT con Vulkan, la variante Rapid y la de tablet coinciden en 72/72 opciones de las 72 preguntas, con 64 correctas en ambos casos. Estan pendientes los resultados de una evaluacion xhigh en GPU: GPQA-Diamond a 3 ejecuciones, AIME25 a 10 ejecuciones y LiveCodeBench v6 (nuevo) a 3 ejecuciones, 1.419 respuestas en total. No hay resultados definitivos reproducidos para Rapid en esa evaluacion. Como referencia del modelo base, no del paquete, se citan en la model card los resultados oficiales de GSQ-RCO IQ2_S: AIME 2025 92,33, GPQA-Diamond 86,03, LiveCodeBench v6 68,38, Terminal-Bench 2.1 57,3, DeepSWE 1.1 57,5 (media 72,31) frente a Qwen4-35B-A3B BF16 (95,33 / 88,72 / 70,86 / 61,8 / 62,8, media 75,91). Esos numeros corresponden al upstream, no a Rapid.

## Requisitos de hardware

- VRAM: no aplica en el camino ARM64. En GPU solo se aporta la referencia de RX 9070 XT con Vulkan, sin datos de VRAM; el fichero W4 pesa 1.291.927.552 bytes y la装配 completa ocupa unos 36,44 GB de disco, que incluyen los archivos de los que se hace mmap.
- Memoria del dispositivo: el autor indica 16 GB de RAM como limite relevante, donde la cache de ficheros y la velocidad de almacenamiento afectan al rendimiento; respecto del pico de memoria no hay mas datos.
- Plataforma ARM64: Ubuntu 22.04 ARM64 o derivada (Debian sobre Android), 8 nucleos logicos, soporte de dot product ARM, Bash, Python 3.9+, curl, tar y sha256sum. Se cita como plataforma de prueba real la OPD2511 (tablet con Snapdragon 8 Elite).
- GPU recomendadas: no hay requisitos que lo justifiquen; el objetivo es CPU y el pack GPU asociado usa Vulkan en una AMD RX 9070 XT. Sobre NVIDIA no hay datos.
- GPUs consumer: no se aportan resultados de inferencia en GPU cuantizada en formato estandar, por lo que no hay VRAM estimada.
- Despliegue: el motor Edge0 tiene paquetes oficiales para ARM64 v0.3.13 y v0.3.14; existe un pack GPU de v0.3.15 para Windows/Vulkan. No hay soporte documentado de llama.cpp, vLLM, Ollama ni TGI, y el autor indica expresamente que los ficheros W4 no se cargan directamente en llama.cpp.
- Latencia y throughput: en la OPD2511, 20,0199 tok/s de mediana en decodificacion con prefill de 627 tokens (prefill mediano de 44,06 s con v0.3.13 y 26,08 s con v0.3.14); con entrada de 3.197 tokens, 12,60 tok/s de decodificacion y 31,58 tok/s de prefill; con 5.122 tokens, 11,55 y 28,06 tok/s. El disco inicial requiere unos 60 GB de espacio libre para la装配 y 36,44 GB instalados, lo que implica que la refrigeracion, el almacenamiento y la memoria del dispositivo son factores limitantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en la misma prueba (72 preguntas) | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Rapid (este paquete) | 35B/3B activos; en decodificacion 2-4 expertos por capa | 8.192 de capacidad | 64/72 primera linea; 61/72 estricta | Apache 2.0 | W4 propio + assets externos; requiere Edge0 |
| GSQ-RCO IQ2_S (ISTA-DASLab) | 35B/3B activos, 8 expertos | No disponible | 65/72 primera linea; 63/72 estricta | La del upstream, no indicada en esta ficha | GGUF + tabla n-gram Q8_0; motor llama.cpp/Edge0 |
| Qwen4-35B-A3B Q8 (Vulkan + CPU) | 35B/3B activos, 8 expertos | No disponible | 64/72 primera linea; 64/72 estricta | Apache 2.0 (familia Qwen4) | GGUF Q8_0; llama.cpp 1579b0254 |
| Edge0-35B int4 (Vulkan) | 35B/3B activos, int4 con LoRA y head de prediccion, base Qwen3.6 | No disponible | 63/72 primera linea; 63/72 estricta | No disponible | Formato propio Edge0, preview |

La comparativa directa en el numero de preguntas es de bajo valor estadistico: cada pregunta vale 4,17 puntos porcentuales y la muestra es de 72. En cuanto a referencias de calidad amplia, el autor copia los datos oficiales de Qwen4-35B-A3B BF16 y de GSQ-RCO IQ2_S (AIME, GPQA, LiveCodeBench, Terminal-Bench y DeepSWE), pero sin mediciones equivalentes para Rapid. No hay plazos ni disponibles datos de Qwen3.6-35B-A3B FP16 de propia generacion: aparecen en la model card como fuente de Edge0, con AIME 2026 92,7, HumanEval 95,1, GPQA-Diamond 81,8 y MMLU-Pro 84,6.

## Limitaciones y advertencias

- Paquete experimental y de comunidad: 0 descargas y 0 likes; creado el 15 de diciembre de 2026 y actualizado el mismo dia. No hay garantia de mantenimiento ni de depreciaciones de motor.
- Dependencia critica de assets externos: el fichero W4 no funciona solo; el script `assemble.py` descarga IQ2_S y la tabla n-gram Q8_0 del repositorio ISTA-DASLab en versiones fijadas por SHA-256, con un conjunto de 60 GB libres para la primera装配. Un cambio de upstream rompe la reproduccion.
- La cuantizacion no es un GGUF: no es compatible con el ecosistema llama.cpp estandar y obliga a usar Edge0 (binarios ARM64 de GitHub, SHA-256 comprobado por el script).
- Decodificacion aproximada: el paquete reduce de 8 a 2-4 expertos y usa W4 en decodificacion, por lo que la calidad no puede predecirse desde el porcentaje de retencion del upstream. El autor advierte de que el 95,3 % de GSQ-RCO IQ2_S no es aplicable a Rapid.
- Evaluacion muy pequena: 72 opciones de opcion multiple, sin reproducir xhigh, ejecucion de codigo ni benchmarks de agentes; no hay evaluaciones de contexto largo ni de calidad multilingue amplia.
- En tareas largas se observan fallos de atribucion de numeros y reformulaciones sin informacion nueva: se reportan 3/34, 0/25 y 1/27 repeticiones en tres pruebas, sin que esto permita estimar una tasa global.
- La velocidad declarada de 20 tok/s es la mediana alcanzada con 627 tokens de entrada; con 3.197 y 5.122 tokens la decodificacion baja a 12,60 y 11,55 tok/s. En contextos largos hay degradacion por prefill y por cache, lo que limita su uso como asistente conversacional multipaso.
- Idiomas limitados a zh y en; no hay datos de calidad en castellano ni en otros idiomas.
- Sesgos y riesgo de alucinacion: no hay informacion disponible; pero al ser un MoE base cuantizado a bits muy bajos, el riesgo de errores facticos y de opciones incorrectas se ha observado en la propia prueba (8 de 72 respuestas incorrectas, y algunas respuestas fuera de formato: 68/72 empiezan por Answer:, 1 de 72 genera un unico token visible).
- Otras advertencias de licencia: el paquete esta bajo Apache 2.0, pero los pesos derivados y los assets de ISTA-DASLab tienen licencias propias; debe revisarse antes de distribuir el model o empaquetado.
- No hay soporte para tool calling, agentes, multimodalidad ni ejecucion de codigo: para usos en produccion hay que usar alternativas con formatos y motores estandar.

## Enlaces

- Repositorio del modelo: https://huggingface.co/huanghaozi/Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid
- Modelo base (GGUF cuantizado): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ficheros fijados IQ2_S y tabla Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/5ad37d0645bfce69cab202c1077fad1243e25bed
- Model card del upstream ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/blob/5ad37d0645bfce69cab202c1077fad1243e25bed/README.md#results
- Motor Edge0 v0.3.13 ARM64: https://github.com/huanghaozi/edge0-qwen4-gsq/releases/tag/v0.3.13
- Pack GPU v0.3.15 (Windows/Vulkan): https://github.com/huanghaozi/edge0-qwen4-gsq/releases/tag/v0.3.15-gpu-eval
- Codigo y metodo de evaluacion GPU: https://github.com/huanghaozi/edge0-qwen4-gsq/tree/96afb0c8b084e31d4191ba91d9e8ac48d76cdbaf/gpu-eval
- Model card de Edge0-35B-A3B-preview: https://huggingface.co/Edge0/Edge0-35B-A3B-preview/blob/3fe15cbf2bd5bbcdfd611035e1ac88971ff1cdab/README.md
- Grafico oficial de Qwen4-35B-A3B: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Datasets usados en la evaluacion: https://huggingface.co/datasets/allenai/ai2_arc, https://huggingface.co/datasets/cais/mmlu, https://huggingface.co/datasets/ceval/ceval-exam
- Resultados y scripts de evaluacion: results/predictions.csv, results/scores.csv, results/speed.csv, eval/README.md, eval/verify.py (incluidos en el repositorio)
