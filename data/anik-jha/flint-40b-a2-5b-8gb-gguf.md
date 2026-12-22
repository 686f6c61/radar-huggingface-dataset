# anik-jha/Flint-40B-A2.5B-8GB-GGUF

## Resumen

Flint-40B-A2.5B-8GB-GGUF es una cuantización GGUF del modelo MoE RecursiveSI/flint, publicada por el usuario anik-jha, en la que se han podado (pruning) el 50 % de los expertos enrutados de cada capa mediante la técnica REAP. El objetivo es permitir la ejecución completa del modelo, junto con una ventana de contexto de 32K tokens, en una GPU de 8 GB (o de 12 GB en la variante de 3 bits), algo imposible con el GGUF más pequeño del modelo original, que ocupa 10,6 GB antes de añadir contexto.

El modelo base es un transformer de mezcla de expertos (MoE) de aproximadamente 20.848 millones de parámetros en pesos, con 47 capas MoE que enrutan cada token a 6 de 256 expertos más un experto compartido. La poda reduce ese abanico a 128 expertos por capa, manteniendo intactos el experto compartido, la atención y las dos capas densas. El resultado es una build orientada a código y razonamiento que conserva cerca del 85 % de las puntuaciones de código del modelo de referencia Q8_0 con una sexta parte de su tamaño.

Es relevante porque demuestra que es posible llevar un modelo MoE de gran tamaño a hardware de consumo mediante poda estructurada de expertos combinada con cuantización de bajo bit, sin re-cuantizar tensores, y con una metodología de evaluación reproducible (EvalPlus con intervalos de confianza). La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (47 capas MoE, 6 de 256 expertos enrutados por token + 1 experto compartido en el modelo base; 128 expertos tras la poda REAP50) |
| Parámetros totales | 20.848.267.040 (metadatos del Hub); el nombre comercial indica 40B-A2.5B para el modelo padre |
| Parámetros activos | Aproximadamente 2.5B según el nombre del modelo (no disponible el desglose exacto tras la poda) |
| Longitud de contexto | 32.768 tokens (evaluado y medido a 32K) |
| Tipos de cuantización | GGUF UD-IQ2_XXS (build de 8 GB) y UD-Q3_K_XL (build de 12 GB), heredados de los GGUF de unsloth sin re-cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Flint es un transformer de mezcla de expertos con 47 capas MoE. Cada token se enruta a 6 de 256 expertos en cada capa, además de un experto compartido; los expertos enrutados representan el 95 % de los parámetros totales. Esta build aplica una poda REAP del 50 %: se puntuó la contribución de cada experto (peso del router multiplicado por el tamaño de salida del experto, promediado sobre los tokens enrutados a ese experto) y se conservaron los 128 mejores de 256 en cada capa. La selección se hizo sobre 5,8 millones de tokens de calibración: una mezcla de 2.047 conversaciones (instrucciones de código 35 %, chat general 30 %, trayectorias de agentes de ingeniería de software 17,5 %, function calling 17,5 %; 2,95M tokens) y 768 respuestas de razonamiento propias de Flint (512 de código, 256 de chat general; 2,82M tokens).

La poda es una copia byte a byte: los expertos conservados, sus filas de router y el resto de tensores son idénticos a los del archivo de unsloth, verificado tensor a tensor (779 tensores) en ambas builds. La estabilidad de las puntuaciones de expertos se comprobó dividiendo el conjunto de calibración en dos mitades: la correlación mediana entre rankings por capa es de 0,986 (0,967 en la capa menos estable). El modelo base fue entrenado por RecursiveSI; no se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: Flint razona siempre; su plantilla de chat no incluye interruptor de modo pensamiento (etiquetas think obligatorias en la salida).
- Generación de código: enfoque principal de esta build, evaluado con HumanEval+ y MBPP+.
- Razonamiento multi-paso orientado a tareas de programación.
- Soporte de function calling y trayectorias de agentes de ingeniería de software (presentes en los datos de calibración).
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Capacidades multilingües: no disponible.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de código en local sobre GPU de consumo: con 6,8 GB de VRAM a 32K de contexto y caché KV de 8 bits, el modelo puede ejecutarse íntegramente en una RTX 3060 de 8 GB o superior, sirviendo autocompletado, generación de funciones y explicación de código sin depender de la nube.
- Integración en pipelines de CI/CD para revisión de parches: el soporte de function calling y su entrenamiento con trayectorias de agentes permiten usarlo como agente que inspecciona diffs, ejecuta herramientas y propone correcciones dentro de un flujo automatizado.
- Generación de tests unitarios y casos de prueba: el modelo puede recibir una firma de función o un módulo y producir tests; su rendimiento en HumanEval+ (0,799 pass@1) lo hace adecuado para borradores que luego se validan en CI.
- Chat técnico multi-turno con contexto largo: la ventana de 32K permite mantener conversaciones extensas con ficheros de código completos adjuntos, útil en herramientas de soporte interno para desarrolladores.
- Prototipado de agentes de codificación en estaciones de trabajo sin GPU de datacenter: permite evaluar flujos de agentes (lectura de repositorio, edición, ejecución de comandos) con hardware asequible antes de escalar a modelos mayores.
- Servidor de inferencia local con llama-server: el repositorio incluye el comando exacto de despliegue con `-ngl 99`, flash attention y caché KV cuantizada, lo que facilita montar un endpoint compatible con la API de OpenAI en una máquina de 8 o 12 GB.
- Educación y experimentación con poda de MoE: los archivos `selections/flint-reap50.json` y `eval/` permiten reproducir la selección de expertos y auditar los resultados, útil para investigación en eficiencia de modelos.

## Benchmarks y rendimiento

| Benchmark | Flint Q8_0 (referencia) | Build 8 GB (REAP50, UD-IQ2_XXS) | Build 12 GB (REAP50, UD-Q3_K_XL) |
|---|---|---|---|
| HumanEval+ (pass@1, razonamiento activado) | 0,927 | 0,799 (86,2 % conservado) | 0,811 (87,5 % conservado) |
| MBPP+ (pass@1, razonamiento activado) | 0,804 | 0,680 (84,5 % conservado) | 0,704 (87,5 % conservado) |
| Respuestas que alcanzan el límite de 32K tokens (HumanEval+ / MBPP+) | 0 / 0 | 4 / 16 | 3 / 2 |
| Tamaño del archivo | 39,4 GB | 6,1 GB | 9,5 GB |
| VRAM a 32K con caché KV de 8 bits | 39,9 GB | 6,8 GB | 10,0 GB |
| VRAM a 32K con caché KV de 16 bits | 40,3 GB | 7,2 GB | 10,5 GB |

La caída frente a la referencia Q8_0 es de -12,8 puntos en HumanEval+ (IC 95 %: -18,9 a -6,7) y -12,4 en MBPP+ (-16,4 a -8,5) para la build de 8 GB; de -11,6 (-17,7 a -6,1) y -10,1 (-13,8 a -6,6) para la de 12 GB. Las cuatro diferencias son significativas. La referencia es el Q8_0 de unsloth, por lo que las cifras combinan el coste de la poda con el de la cuantización de 2 o 3 bits; el modelo de 2 bits sin podar no fue evaluado. La mediana de longitud de respuesta en HumanEval+ de la build de 8 GB fue de 3.596 tokens frente a 1.098 de la referencia.

## Requisitos de hardware

- VRAM estimada: 6,8 GB para la build de 8 GB a 32K de contexto con caché KV de 8 bits (7,2 GB con 16 bits); 10,0 GB para la build de 12 GB (10,5 GB con 16 bits). Mediciones realizadas al arrancar el servidor con un slot, todas las capas en GPU y flash attention activado.
- GPU recomendadas: RTX 3060 8 GB, RTX 4060 8 GB, RTX 3070 8 GB para la build de 8 GB; RTX 3060 12 GB, RTX 4070 12 GB, RTX 4070 Ti para la build de 12 GB. En GPUs de datacenter (A100, H100) el modelo es sobredimensionado para su tamaño y no aporta ventaja frente a alternativas mayores.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o 12 GB según la build.
- Opciones de despliegue: llama.cpp con soporte para Flint (PR #30928 de ggml-org/llama.cpp) y su corrección de plantilla de chat (#30929). Evaluado con el commit `36cbf415`. LM Studio y Ollama no han sido probados.
- Latencia y throughput: no disponibles.
- Comando de referencia: `llama-server -m Flint-40B-A2.5B-8GB-REAP50-UD-IQ2_XXS.gguf -ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --temp 1.0 --top-p 0.95 --top-k 20`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-40B-A2.5B-8GB-GGUF (esta build) | 20.848M en pesos; 128 expertos por capa | 32K | 0,799 | Apache 2.0 | Hugging Face, GGUF |
| Flint Q8_0 de unsloth (referencia) | 40B-A2.5B, 256 expertos por capa | 32K | 0,927 | Apache 2.0 (según modelo base) | Hugging Face, GGUF, 39,4 GB |
| Flint UD-IQ1_M de unsloth | 40B-A2.5B | 32K | No disponible | Apache 2.0 (según modelo base) | Hugging Face, GGUF, 10,6 GB |

No se dispone en la información proporcionada de comparaciones con modelos de otros fabricantes de la misma categoría (MoE de ~40B con ~2,5B activos orientados a código).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo razona siempre y genera respuestas largas, lo que aumenta la probabilidad de errores en cadenas de razonamiento extensas.
- Límite de contexto: aunque la ventana es de 32K, en la build de 8 GB 4 respuestas de HumanEval+ y 16 de MBPP+ alcanzaron el límite de tokens sin terminar; conviene fijar un límite de tokens por respuesta.
- Longitud de razonamiento: la build de 8 GB genera respuestas mucho más largas que la referencia (mediana de 3.596 frente a 1.098 tokens en HumanEval+), lo que incrementa la latencia y el consumo de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base RecursiveSI/flint y de los GGUF de origen de unsloth.
- Dependencia de versión: requiere una build de llama.cpp que incluya el soporte de Flint; versiones sin esos parches no cargarán el modelo correctamente.
- Cobertura de evaluación limitada: solo se han publicado resultados de código (HumanEval+ y MBPP+); no hay evaluación de chat general, matemáticas, multilingüismo ni seguridad.
- La poda se realizó con una mezcla de calibración mayoritariamente de código (70 %), por lo que el rendimiento en tareas no relacionadas con programación puede degradarse más que el reportado.
- La build de 12 GB obtiene puntuaciones ligeramente superiores y menos respuestas que agotan el límite de tokens, por lo que es preferible si la GPU lo permite.
- LM Studio y Ollama no han sido probados por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anik-jha/Flint-40B-A2.5B-8GB-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Artículo del método REAP: https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/efficient-reasoning-2026/
- PR de soporte de Flint en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30928
- Corrección de plantilla de chat en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/30929
