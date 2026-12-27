# n3f0r228/SVMini-4B-v2

## Resumen
SVMini-4B v2 es un modelo de lenguaje de 4B de parametros derivado de Qwen/Qwen3.5-4B mediante ajuste fino con LoRA, orientado especificamente a la generacion de pruebas formales para Rattle, el lenguaje de pruebas AnTT y Lean 4. Lo publica el usuario independiente n3f0r228 bajo licencia Apache 2.0, y es un modelo base orientado a generacion de texto en ingles, con soporte declarado para tool calling y razonamiento conversacional.

El problema que aborda es el cierre automatico de huecos de prueba ("holes") en proyectos formales: segun la model card, la version v1 cerraba 3 de 100 huecos en ProofBench bajo un protocolo estricto, mientras que v2 cierra 20 de 100. En RattleBench-1000 pasa de 38/1000 a 158/1000, y en Lean 50 de 24/50 a 28/50. El modelo se distribuye como un unico archivo GGUF de 3,1 GB (Q5_K_M con matriz de importancia) que requiere 3,7 GB de RAM y puede ejecutarse en CPU, lo que lo hace adecuado para entornos de bajo presupuesto de memoria y de razonamiento formal.

La arquitectura subyacente combina capas de atencion completa con capas Gated DeltaNet: de las 32 capas totales del modelo base, 24 usan DeltaNet y 8 usan atencion completa. El ajuste fino se aplica sobre 12 proyecciones con LoRA (r=32, alpha=64, dropout 0,05) y no se entrena el modulo de vision ni el MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas, 24 con Gated DeltaNet y 8 con atencion completa (transformer + DeltaNet) |
| Parametros totales | 4B aproximadamente (segun la nomenclatura del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q5_K_M con imatrix; se mencionan tambien Q4_K_M con imatrix y FP16 en los resultados de evaluacion |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B en el commit `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`, una arquitectura hibrida de 32 capas en la que 24 emplean Gated DeltaNet y 8 emplean atencion completa. El ajuste fino se realiza con LoRA de rango 32 y alpha 64, con dropout 0,05, aplicado a 12 proyecciones (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, `out_proj`), lo que da 248 pares de adaptadores distribuidas por todas las capas. Los modulos de vision y MTP no se entrenan. El adaptador se fusiona en FP32 y los pesos fusionados se guardan en FP16, evitando BF16 para no redondear cambios pequenos.

Los datos de entrenamiento son huecos enmascarados extraidos de las librerias de codigo abierto de Rattle en el commit `3237c1496bb7566637d2bacf51c67d8c984d4e56`, con comprobacion mediante `antt` para los huecos independientes y pruebas tomadas del commit fijado para las construcciones de Rattle. Incluye una proporcion pequena de datos de v1 para Lean y herramientas. Se realizo una ronda adicional de entrenamiento sobre las propias respuestas del modelo, filtradas por el comprobador para conservar solo las correctas. No se uso ningun modelo maestro para generar datos. Las tareas de los benchmarks se excluyen mediante `scripts/check_leakage.py`.

La version v2 corrige un error de la v1 relacionado con la mascara de etiquetas: la plantilla de chat del modelo base inserta un bloque vacio de etiquetas think solo delante de la ultima respuesta, y el codigo de v1 lo contaba en todas las respuestas, desplazando las etiquetas de las respuestas anteriores. Ademas, no se entrenaba el inicio de las llamadas a herramientas. En v2 la plantilla se renderiza una vez y las etiquetas se extraen de posiciones en esa cadena, descartando cualquier ejemplo cuyas etiquetas no decodifiquen exactamente a la respuesta. La cuantizacion GGUF se genera con llama.cpp usando una matriz de importancia derivada de prompts de prueba.

## Capacidades
- Generacion de texto en ingles y conversacion multi-turno.
- Generacion y reparacion de pruebas formales para Rattle y su lenguaje AnTT.
- Cierre de huecos de prueba ("holes") con protocolos de intento unico mas una reparacion.
- Generacion de pruebas en Lean 4 (evaluado en el benchmark Lean 50).
- Pruebas para programas Solana en el modulo `fwmu/rat-sdk`.
- Soporte de tool calling y function calling, con un arnes de evaluacion con llamadas validas a herramientas.
- Razonamiento paso a paso mediante etiquetas think (soportado en la plantilla del modelo base).
- Capacidad de dividir objetivos de prueba en subobjetivos: en la pista 2 de ProofBench, 11 de los 50 cierres se lograron dividiendo el objetivo.
- No incluye capacidades de vision ni de audio (el modulo de vision del modelo base no se entrena).

## Casos de uso
- Cierre automatico de huecos de prueba en Rattle: el modelo genera una prueba candidata para un hueco enmascarado y, si el comprobador la rechaza, produce una reparacion usando los primeros 1.600 caracteres de la salida del comprobador. Es adecuado porque esta entrenado especificamente sobre huecos de las librerias de Rattle y cierra 20/100 huecos bajo el protocolo 1+1.
- Busqueda de pruebas con comprobador en el bucle: combinado con la herramienta `svmini prove`, explora hasta 64 comprobaciones y cierra 50/100 huecos en ProofBench (pista 2), dividiendo objetivos en subobjetivos cuando es necesario.
- Asistente de pruebas Lean 4: con 28/50 aciertos en Lean 50 con cuatro muestras por tarea, puede integrarse en flujos de desarrollo de teorias Lean como generador de borradores de prueba revisables por un humano.
- Verificacion de programas Solana en Rattle: el modelo esta orientado a pruebas de modulos como `curve`, `checks`, `walk` y `extensions` de `fwmu/rat-sdk`, aunque los resultados actuales son bajos (0/15) y conviene usarlo como asistente, no como verificador autonomo.
- Despliegue en CPU de bajo coste: al ser un unico GGUF Q5_K_M de 3,1 GB con 3,7 GB de RAM necesarios, sirve para entornos sin GPU, como estaciones de trabajo de desarrollo o contenedores de CI con memoria limitada.
- Evaluacion comparativa de tecnicas de ajuste fino: el modelo documenta el efecto de correcciones de mascara de etiquetas (de 8/40 a 40/40 tareas con llamadas validas) y la diferencia entre FP16, Q4_K_M y Q5_K_M, lo que lo convierte en una referencia reproducida con hashes SHA-256 para estudios de cuantizacion.
- Investigacion en demostracion automatica de teoremas: util como linea base ligera (4B, ejecutable en CPU) frente a sistemas de mayor escala en estudios de cierre de huecos y estrategias de reparacion.

## Benchmarks y rendimiento

ProofBench, pista 1 (protocolo estricto 1+1):

| Modelo | Intento 1 | Tras una reparacion | Ejecucion |
|---|---|---|---|
| Qwen3.5-4B Base | 1/100 | 1/100 | `base_qwen35_4b`, vLLM |
| SVMini-4B v1 | 1/100 | 3/100 | `v1_v2prompt`, vLLM |
| GPT-5.6 Luna | 26/100 | 35/100 | estudio publicado de ProofBench |
| SVMini-4B v2 | 18/100 | 20/100 | `v2`, llama-server |

ProofBench, pista 2 (busqueda con comprobador, hasta 64 comprobaciones):

| Sistema | Cerrados | Cerrados dividiendo el objetivo | Ejecucion |
|---|---|---|---|
| SVMini-4B v2 + `svmini prove` | 50/100 | 11 | `v2_gguf_track2`, llama-server |

Otros benchmarks congelados:

| Benchmark | Qwen3.5-4B Base | SVMini-4B v1 | SVMini-4B v2 |
|---|---|---|---|
| RattleBench-1000, tras 1+1 | 28/1000 | 38/1000 | 158/1000 |
| fwmu/rat-sdk, tras 1+1 | 0/15 | 1/15 | 0/15 |
| Lean 50, 4 muestras por tarea | 6/50 | 24/50 | 28/50 |

RattleBench-1000 por dominio (Base / v1 / v2):

| Dominio | Base | v1 | v2 |
|---|---|---|---|
| lib/native | 7/150 | 9/150 | 25/150 |
| lib/reals | 3/140 | 2/140 | 19/140 |
| lib/solver | 2/100 | 2/100 | 6/100 |
| lib/std | 1/44 | 3/44 | 7/44 |
| mathlib | 0/18 | 0/18 | 1/18 |
| port/collections | 1/60 | 1/60 | 6/60 |
| port/cubical | 6/180 | 10/180 | 34/180 |
| port/seplogic | 3/114 | 6/114 | 14/114 |
| rattle/examples | 0/5 | 0/5 | 2/5 |
| rattle/library | 0/16 | 0/16 | 1/16 |
| third_party/cubical | 2/66 | 2/66 | 9/66 |
| third_party/iris-lean | 0/3 | 0/3 | 0/3 |
| third_party/lean4 | 3/68 | 1/68 | 26/68 |
| third_party/other | 0/10 | 0/10 | 3/10 |
| third_party/redtt | 0/26 | 2/26 | 5/26 |

Solana, pruebas por modulo (`fwmu/rat-sdk`, tras 1+1):

| Modulo | Base | v1 | v2 | Sin puntuar |
|---|---|---|---|---|
| curve | 0/2 | 1/2 | 0/2 | 1 |
| checks | 0/4 | 0/4 | 0/4 | 4 |
| extensions | 0/1 | 0/1 | 0/1 | 2 |
| walk | 0/8 | 0/8 | 0/8 | 4 |
| escrow | - | - | - | 1 |

`dev_150` por etapa de entrenamiento y formato de pesos (tras 1+1):

| Pesos | Aciertos |
|---|---|
| Base | 3/90 |
| S2 SFT | 25/90 |
| S2 SFT, etiquetas think | 21/90 |
| S3 Round 1 | 25/90 |
| S3 Round 1, etiquetas think | 23/90 |
| FP16 | 25/90 |
| Q4_K_M + imatrix | 26/90 |
| DeltaNet hybrid | 24/90 |
| Q5_K_M + imatrix | 27/90 |

Efecto de la correccion de la mascara de etiquetas en el arnes de herramientas (datos de v1):

| Entrenamiento sobre datos de v1 | Tareas con llamadas validas | Llamadas validas | Plan estricto superado |
|---|---|---|---|
| v1, mascara incorrecta | 8/40 | 8 | 0/40 |
| Repeticion, mascara corregida | 40/40 | 80 | 0/40 |

## Requisitos de hardware
- VRAM estimada para inferencia: con el GGUF Q5_K_M (3,09 GB), 3,7 GB de RAM en CPU; en GPU cabe en tarjetas con 6 GB o mas, aunque los requisitos exactos de VRAM no estan publicados.
- GPU recomendadas: no disponible; el modelo se evaluo con llama-server sobre el GGUF y con vLLM sobre FP16 para versiones previas.
- Cabe en GPU de consumo: si, ya que el archivo Q5_K_M ocupa poco mas de 3 GB, aunque la model card no publica pruebas en GPU concretas.
- Opciones de despliegue: llama.cpp / llama-server (usado en la evaluacion de v2) y vLLM (usado para base y v1); no se mencionan Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se indica que ejecuta en CPU con 3,7 GB de RAM.

## Comparativa con modelos similares
No hay modelos comparables directamente por tarea, pero la model card proporciona comparaciones con el modelo base y la version anterior, ademas de un sistema de gran escala en ProofBench.

| Modelo | Parametros | Contexto | ProofBench (1+1) | Lean 50 | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-4B Base | 4B | No disponible | 1/100 | 6/50 | No disponible en los datos |
| SVMini-4B v1 | 4B | No disponible | 3/100 | 24/50 | Apache 2.0 |
| SVMini-4B v2 | 4B | No disponible | 20/100 | 28/50 | Apache 2.0 |
| GPT-5.6 Luna | No disponible | No disponible | 35/100 | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo esta ajustado para generacion de pruebas formales en Rattle/AnTT y Lean; su rendimiento en tareas generales de lenguaje no se evalua y puede degradarse respecto al modelo base.
- En Solana (`fwmu/rat-sdk`) no mejora el resultado base: 0/15 tras 1+1; los huecos que requieren una construccion completa de Rattle no se puntuan.
- En el benchmark de herramientas, el plan estricto se supera 0/40 incluso tras corregir la mascara: el modelo genera llamadas validas pero no secuencias completas correctas.
- Riesgo de alucinacion inherente a la generacion de codigo de prueba; todas las salidas deben verificarse con el comprobador correspondiente, nunca asumirse correctas.
- El unico idioma declarado es el ingles; no hay datos de soporte multilingue.
- La longitud de contexto no esta documentada; no se recomienda para tareas que dependan de ventanas largas sin verificacion previa.
- En ProofBench pista 1, v2 no cierra ninguno de los casos List-273, List-278, List-285 y List-288 en el primer intento ni tras la reparacion.
- La pista 2 de ProofBench (busqueda con 64 comprobaciones) no es comparable con la pista 1 por el protocolo distinto.
- Repositorio recien creado, sin descargas ni likes, con recuento de parametros sin verificar; la licencia Apache 2.0 permite uso comercial, pero no hay garantias ni soporte documentado.
- El peso GGUF tiene un SHA-256 publicado para su verificacion; conviene comprobarlo antes de usar el archivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/n3f0r228/SVMini-4B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Rattle: https://github.com/anthropics/rattle
- Archivos y hashes congelados (en la model card): `SVMini-4B-v2-Q5_K_M-imatrix.gguf`, `adapter/README.md`, `adapter/adapter_config.json`
- Imagenes citadas en la model card: `hero_proofbench.png`, `s3_trajectory.png`, `solana_and_lean.png`
