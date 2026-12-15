# huanghaozi/Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid es un paquete de inferencia comunitario para CPU ARM64 derivado de Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales con 3.000 millones activos. Lo publica el usuario huanghaozi y parte del checkpoint cuantizado ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, sobre el que aplica una cuantizacion W4 adicional en las proyecciones densas de decodificacion, un esquema de enrutamiento reducido (2 a 4 expertos por capa en decodificacion frente a 8 en prefill) y un vocabulario de 248.320 entradas con粗排 de 512 dimensiones.

El objetivo es ejecutar el modelo en dispositivos ARM64 con 16 GB de RAM (tabletas Snapdragon 8 Elite, por ejemplo) mediante un motor propio, Edge0, que no es compatible con llama.cpp. El autor reporta una mediana de 20,0199 tok/s en decodificacion de un solo turno con 627 tokens de entrada en una tableta OPD2511, a costa de una perdida medida de 1,39 puntos porcentuales de acierto en una prueba de 72 preguntas de opcion multiple respecto al checkpoint GSQ-RCO original.

Es relevante porque documenta de forma inusualmente transparente el compromiso entre velocidad en hardware de borde y degradacion de calidad, con artefactos de evaluacion reproducibles. El repositorio pesa 1,3 GB, pero el ensamblaje completo requiere unos 36,44 GB en disco y 60 GB libres durante la primera instalacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con cuantizacion W4 en proyecciones densas de decodificacion |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 8.192 tokens de capacidad total (segun pruebas del autor) |
| Tipos de cuantizacion | W4 en proyecciones densas de decodificacion; Q8_0 en enrutamiento y tablas n-gram; IQ2_S en el checkpoint base GSQ-RCO |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete propio Edge0 (no es un GGUF autonomo); pesos W4 densos de 1.291.927.552 bytes mas cabecera PLE y ficheros Q8_0 de dependencia |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos, desarrollado por Qwen (Alibaba). El checkpoint intermedio GSQ-RCO de ISTA-DASLab aplica cuantizacion IQ2_S junto con tablas n-gram Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion de este paquete es la capa de aproximacion introducida por Edge0: en prefill se conservan los 8 expertos enrutados por capa, mientras que en decodificacion se ejecutan solo 2 a 4 de los 8 seleccionados; las matrices densas de decodificacion se cuantizan a W4; el enrutamiento y el vocabulario usan Q8; y el vocabulario de 248.320 entradas se filtra primero con un ranking grueso de 512 dimensiones antes de la puntuacion fina. No se usa MTP (multi-token prediction). El motor Edge0 v0.3.13 se distribuye como binario ARM64 con verificacion SHA256 y commit de version.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento de opcion multiple en dominios academicos (ARC-Challenge, MMLU, C-Eval) segun la evaluacion del autor.
- Modo de pensamiento desactivable (las pruebas se ejecutaron con pensamiento desactivado).
- Decodificacion aproximada con calidad controlada y documentada frente al checkpoint original.
- Ejecucion en CPU ARM64 con soporte de dot product ARM, sin GPU.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en este paquete.

## Casos de uso

- Inferencia local en tabletas y dispositivos ARM64 con 16 GB de RAM: el paquete esta disenado para ejecutarse en Android/Debian ARM64 con 8 nucleos logicos, alcanzando unos 20 tok/s en decodificacion de turno corto, lo que permite asistentes de texto sin conexion.
- Preguntas y respuestas de opcion multiple en el dispositivo: el autor valida el modelo con 72 preguntas de ARC-C, MMLU y C-Eval, con un 88,89% de acierto en la primera linea de respuesta, adecuado para tareas de clasificacion o seleccion de respuesta corta.
- Procesamiento de documentos de hasta 3.000 a 5.000 tokens en el borde: con 8.192 tokens de capacidad, el modelo mantiene entre 9 y 12,6 tok/s en decodificacion sobre entradas de 3.197 a 5.122 tokens, util para resumen o extraccion en local.
- Evaluacion y auditoria de cuantizacion: el repositorio incluye scripts de evaluacion, predicciones por pregunta y verificacion de puntuacion, lo que permite reproducir el analisis de perdida de calidad de una cuantizacion agresiva.
- Despliegue aislado sin red: el ensamblaje puede realizarse en una maquina conectada y copiarse completo a un dispositivo sin conexion, con verificacion de integridad SHA256.
- Prototipado de motores de inferencia alternativos a llama.cpp: el paquete sirve como referencia para comparar el rendimiento de un motor propio frente a llama.cpp (Vulkan) y cuantizaciones IQ2_S en el mismo conjunto de preguntas.
- Investigacion sobre compromisos precision-velocidad en MoE: los datos de velocidad por version (v0.3.13 frente a v0.3.14) y de expertos activos permiten estudiar el efecto de reducir expertos en decodificacion.

## Benchmarks y rendimiento

Prueba de 72 preguntas de opcion multiple (24 de ARC-C, 24 de MMLU test, 24 de C-Eval val), pensamiento desactivado, generacion codiciosa, maximo 8 tokens:

| Modelo | ARC-C /24 | MMLU /24 | C-Eval /24 | Primera linea correcta /72 | Acierto primera linea | Estricto completo /72 |
|---|---:|---:|---:|---:|---:|---:|
| Rapid ARM64 v0.3.13 | 24 | 17 | 23 | 64 | 88,89% | 61 |
| GSQ-RCO IQ2_S Vulkan | 24 | 18 | 23 | 65 | 90,28% | 63 |
| Qwen4-35B-A3B Q8 Vulkan + CPU | 23 | 19 | 22 | 64 | 88,89% | 64 |
| Edge0-35B int4 Vulkan | 23 | 17 | 23 | 63 | 87,50% | 63 |

Velocidad de decodificacion en tableta OPD2511, 8 hilos, 627 tokens de entrada, 100 pasos cronometrados, tres rondas:

| Version | Ronda 1 | Ronda 2 | Ronda 3 | Mediana tok/s | Prefill mediano (s) |
|---|---:|---:|---:|---:|---:|
| v0.3.13 | 19,6495 | 20,0199 | 20,6700 | 20,0199 | 44,06 |
| v0.3.14 | 19,8913 | 19,8828 | 20,4475 | 19,8913 | 26,08 |

Rendimiento con entradas largas (v0.3.14):

| Modo | Tokens de entrada | Prefill tok/s | Decodificacion tok/s | Salida |
|---|---:|---:|---:|---|
| Rapido | 3.197 | 31,58 | 12,60 | 1.536, truncada |
| 8 expertos W4 | 3.197 | 31,58 | 9,02 | 1.326, fin natural |
| Rapido | 5.122 | 28,06 | 11,55 | 1.024, truncada |

Resultados publicados por ISTA-DASLab para el checkpoint GSQ-RCO (xhigh, promedios de 10 o 3 rondas):

| Version | AIME 2025 | GPQA-Diamond | LiveCodeBench v6 | Terminal-Bench 2.1 | DeepSWE 1.1 | Media |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B BF16 | 95,33 | 88,72 | 70,86 | 61,8 | 62,8 | 75,91 |
| GSQ-RCO IQ2_S | 92,33 | 86,03 | 68,38 | 57,3 | 57,5 | 72,31 |

Resultados publicados por Edge0 para su preview basado en Qwen3.6-35B-A3B (OpenCompass):

| Version | AIME 2026 | HumanEval | GPQA-Diamond | MMLU-Pro | IFBench | Media |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.6-35B-A3B FP16 | 92,7 | 95,1 | 81,8 | 84,6 | 61,7 | 83,2 |
| Edge0-35B-A3B-preview | 86,6 | 90,9 | 79,8 | 81,0 | 57,9 | 79,2 |

## Requisitos de hardware

- RAM: el autor indica 16 GB en el dispositivo objetivo; el ensamblaje ocupa unos 36,44 GB en disco y requiere 60 GB libres durante la primera instalacion.
- CPU: ARM64 con soporte de dot product ARM, 8 nucleos logicos (probado en Snapdragon 8 Elite); Ubuntu 22.04 ARM64 o Debian en Android.
- GPU: no se usa GPU; no hay datos de ejecucion en GPU para este paquete.
- Despliegue: motor Edge0 v0.3.13 ARM64 empaquetado en el repositorio, con scripts `rapid.sh` y `assemble.py`; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: mediana de 20,0199 tok/s en decodificacion de turno corto (627 tokens de entrada); prefill mediano de 44,06 s en v0.3.13 y 26,08 s en v0.3.14; en entradas de 3.197 a 5.122 tokens la decodificacion baja a 9,02-12,60 tok/s.
- Sistemas NUMA dobles: sin resultados en hardware real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Rendimiento en la prueba de 72 preguntas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid | 35B totales / 3B activos | 8.192 | Apache-2.0 | Paquete Edge0 propio | 88,89% primera linea; 20 tok/s en ARM64 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (IQ2_S) | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF, llama.cpp | 90,28% primera linea |
| Qwen4-35B-A3B Q8_0 | 35B totales / 3B activos | No disponible | Apache-2.0 | GGUF, llama.cpp | 88,89% primera linea |
| Edge0-35B-A3B-preview (base Qwen3.6-35B-A3B) | 35B totales / 3B activos | No disponible | No disponible | Edge0 con LoRA y cabeza de prediccion | 87,50% primera linea |

## Limitaciones y advertencias

- La prueba de calidad es una muestra corta de 72 preguntas de opcion multiple; el propio autor advierte de que no permite rankings estables ni extrapolar a la capacidad del modelo original.
- No se han reproducido en este paquete los resultados xhigh, de ejecucion de codigo ni de agentes; las cifras de AIME, GPQA, LiveCodeBench, Terminal-Bench y DeepSWE corresponden a otros checkpoints y configuraciones.
- El paquete no es un GGUF autonomo: requiere el motor Edge0 y los ficheros Q8_0 e IQ2_S de ISTA-DASLab, y no puede abrirse directamente en llama.cpp.
- En tareas de contexto largo el autor observa errores de atribucion de cifras y reescrituras sin informacion nueva (3/34, 0/25 y 1/27 frases repetidas en revision manual), ademas de una caida de velocidad hasta 9,02 tok/s.
- La cuantizacion W4 y la reduccion de expertos en decodificacion degradan la precision: 1,39 puntos porcentuales menos que el GSQ-RCO original, con 7 respuestas erroneas compartidas y una divergencia en una pregunta de MMLU.
- El vocabulario esta filtrado con un ranking grueso de 512 dimensiones, lo que puede afectar a la seleccion de tokens poco frecuentes.
- El soporte de idiomas se limita a chino e ingles; no se documenta comportamiento en castellano.
- Aunque la licencia es Apache-2.0, el binario del motor Edge0 se distribuye por separado y su licencia no se detalla en la informacion disponible.
- Sin datos de rendimiento en configuraciones NUMA dobles ni en otras plataformas ARM64 distintas de la tableta probada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es un paquete experimental sin validacion externa amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huanghaozi/Qwen4-35B-A3B-GSQ-RCO-Edge0-Rapid
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Ficheros IQ2_S y Q8_0 n-gram (commit fijado): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/5ad37d0645bfce69cab202c1077fad1243e25bed
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Edge0 v0.3.13 ARM64: https://github.com/huanghaozi/edge0-qwen4-gsq/releases/tag/v0.3.13
- Repositorio del motor: https://github.com/huanghaozi/edge0-qwen4-gsq
- Modelo Edge0-35B-A3B-preview: https://huggingface.co/Edge0/Edge0-35B-A3B-preview
- Modelo Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Grafico de resultados oficial de Qwen4: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset MMLU: https://huggingface.co/datasets/cais/mmlu
- Dataset C-Eval: https://huggingface.co/datasets/ceval/ceval-exam
