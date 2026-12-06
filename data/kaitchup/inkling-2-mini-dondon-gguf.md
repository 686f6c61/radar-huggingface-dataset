# kaitchup/Inkling-2-Mini-dondon-GGUF

## Resumen

Inkling-2-Mini-dondon-GGUF es una colección de cuantizaciones de baja precision en formato GGUF del modelo Thinking Machines Inkling 2 Mini, publicada por el usuario kaitchup. El modelo base es un transformer de aproximadamente 26.070 millones de parametros (unos 26 B) con un mecanismo de "looping" que incrementa el coste de memoria de la cache KV. Esta coleccion reescribe la precision de GGUF existentes (propios y de Unsloth) y reentrena las escalas de cuantizacion mediante el framework de requantizacion del autor, con el objetivo de retener la mayor fidelidad posible respecto a BF16 en tamanos muy reducidos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 26 B en configuraciones de hardware modestas: los ficheros van desde 6,48 GB (Q2_K_XXS) hasta 11,66 GB (Q3_K_M), lo que abre la puerta a inferencia en GPU de consumo. Incluye ademas el encoder de vision (mmproj, 0,64 GB) y un drafter DSpark derivado de los pesos MTP (0,40 GB) como ficheros GGUF separados, lo que habilita decodificacion especulativa.

La licencia del artefacto es Apache 2.0 y la libreria es GGUF, pensada para llama.cpp y ecosistemas compatibles. La model card proporciona evaluaciones held-out con metricas KL@10, EAR@10 y GPQA Diamond, comparando con BF16 y con cuantizaciones de otros proveedores como Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mecanismo de looping (modelo base Inkling 2 Mini) |
| Parametros totales | 26.070.385.664 (26 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en evaluacion) |
| Tipos de cuantizacion | Q2_K_XXS, Q2_K_XS, Q2_K_S, Q3_K_S, Q3_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 de referencia en safetensors/GGUF |
| Tamano del repo | 45,2 GB |
| Ficheros adicionales | mmproj-BF16.gguf (0,64 GB, vision), dspark-Inkling-2-Mini-Q8_0.gguf (0,40 GB, drafter MTP) |
| Libreria | gguf |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de unos 26 B parametros con un esquema de "looping" que reutiliza bloques del decodificador y, segun la model card, encarece la cache KV. El autor indica que la arquitectura consta de 24 bloques decodificadores, sobre los que esta coleccion aplica una asignacion de precision por capa (mixed-precision) y reentrena las escalas de cuantizacion. El proceso parte de GGUF ya existentes (propios y los UD GGUF de Unsloth) y los reworkea con el framework de requantizacion del autor, apoyandose en imatrix para la calibracion.

No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset del modelo base. La evaluacion held-out de esta coleccion cubre dominios de matematicas y razonamiento de opcion multiple, razonamiento de codigo, seguimiento de instrucciones, texto web multilingue, codigo fuente, texto matematico, libros, chat humano, trazas de razonamiento mixtas, codificacion agentica y texto web en ingles. El drafter DSpark derivado de los pesos MTP permite decodificacion especulativa, y el encoder de vision se distribuye por separado.

## Capacidades

- Generacion de texto conversacional y de instrucciones.
- Razonamiento de multiples pasos con modo de pensamiento (thinking) activable; la evaluacion usa "high reasoning effort".
- Razonamiento matematico y de opcion multiple (evaluado con GPQA Diamond).
- Razonamiento de codigo y codificacion agentica.
- Capacidades de vision mediante el encoder mmproj-BF16.gguf.
- Decodificacion especulativa mediante el drafter DSpark (Q8_0), derivado de los pesos MTP.
- Procesamiento de contexto largo: evaluado con ventana de 262.144 tokens.
- Soporte multilingue en la evaluacion (texto web multilingue), aunque el listado oficial de idiomas no esta disponible.

## Casos de uso

- Despliegue en GPU de consumo: los ficheros de 6,48 a 11,66 GB permiten ejecutar un modelo de 26 B en tarjetas con 8-12 GB de VRAM usando llama.cpp, algo inviable en BF16 (52,23 GB).
- Razonamiento con contexto largo: con 262.144 tokens de ventana, adecuado para analisis de documentos extensos, revision de codebases completas o resumen de conversaciones prolongadas.
- Codificacion agentica: el modelo esta evaluado en dominios de agentic coding y soporta trazas de razonamiento mixtas, lo que lo hace apto para pipelines de generacion y revision de codigo con pasos intermedios.
- Asistente conversacional con memoria extendida: la ventana de contexto larga y el modo thinking permiten mantener coherencia en dialogos multi-turno de gran duracion.
- Inferencia acelerada con decodificacion especulativa: el drafter DSpark en Q8_0 puede integrarse para reducir latencia en despliegues de llama.cpp donde el throughput importa.
- Aplicaciones multimodales ligeras: con el encoder mmproj se pueden procesar imagenes junto a texto en entornos con recursos limitados.
- Evaluacion e investigacion de cuantizacion: la tabla de fidelidad (KL@10, EAR@10, GPQA) permite elegir el checkpoint segun el compromiso tamano/calidad, util para estudiar el impacto de la cuantizacion de baja precision.

## Benchmarks y rendimiento

Resultados held-out de la model card (contra BF16 de ggml-org, ejecutado en llama.cpp con kaiLLM; GPQA Diamond con EvalScope 1.15.0, seed 42, thinking high, temperatura 1.0, contexto 262.144):

| Checkpoint | GB | KL@10 (menor mejor) | EAR@10 (%) (mayor mejor) | GPQA Diamond (%) |
|---|---:|---:|---:|---:|
| dondon Q2_K_XXS | 6,48 | 0,1002 | 89,61 | 81,1 |
| dondon Q2_K_XS | 8,00 | 0,0760 | 91,17 | 85,1 |
| dondon Q2_K_S | 7,99 | 0,0686 | 91,64 | 83,8 |
| dondon Q3_K_S | 10,00 | 0,0459 | 93,55 | 84,6 |
| dondon Q3_K_M | 11,66 | 0,0319 | 94,91 | 85,9 |
| unsloth UD-IQ1_S | 7,76 | 0,1012 | 89,70 | 83,8 |
| unsloth UD-IQ1_M | 8,02 | 0,0985 | 90,41 | 84,8 |
| unsloth UD-Q2_K_XL | 9,14 | 0,0681 | 91,76 | 84,3 |
| unsloth UD-IQ3_XXS | 11,66 | 0,0351 | 94,72 | 86,6 |
| Inkling 2 Mini BF16 | 52,23 | - | - | 86,4 |

Notas del autor: la mayoria de diferencias en GPQA estan dentro del ruido entre ejecuciones (error estandar pareado de unos 1,5 puntos); GPQA se ejecuto con cache KV en FP8; el unico resultado claramente por debajo de BF16 es dondon Q2_K_XXS (5,3 puntos menos, error estandar pareado de 2,0). La comparacion de fidelidad se hizo sobre 192 muestras de 65.536 tokens en texto natural y codigo, y no incluye los ficheros nuevos del 30 de noviembre.

## Requisitos de hardware

- VRAM estimada para pesos: 6,48 GB (Q2_K_XXS), 8,00 GB (Q2_K_XS), 7,99 GB (Q2_K_S), 10,00 GB (Q3_K_S), 11,66 GB (Q3_K_M); BF16 de referencia: 52,23 GB.
- VRAM adicional necesaria para cache KV: el modelo base usa un esquema de looping que incrementa el coste de la cache KV; con contexto de 262.144 tokens el consumo de KV es significativo y debe presupuestarse aparte de los pesos.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 3090 para los ficheros Q3; tarjetas de 12-16 GB para Q2_K_S/XS; A100/H100 para contexto completo o BF16.
- GPU de consumo: si, los ficheros Q2 y Q3 caben en GPU de consumo de 8-12 GB (Q2_K_XXS en 8 GB, Q3_K_M en 12 GB), aunque el contexto largo requiere mas memoria.
- Opciones de despliegue: llama.cpp (referencia de evaluacion), kaiLLM; el autor menciona tambien kaiPTQ/kaiLLM para la variante chimachima. Compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: no disponibles de forma numerica; la decodificacion especulativa con el drafter DSpark puede reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-dondon-GGUF (Q3_K_M) | 26 B | 262.144 | GGUF | Apache 2.0 | 11,66 GB, KL@10 0,0319, GPQA 85,9 |
| Inkling 2 Mini BF16 (ggml-org) | 26 B | 262.144 | GGUF/safetensors | Apache 2.0 | 52,23 GB, GPQA 86,4 |
| Unsloth UD-IQ3_XXS (Inkling 2 Mini) | 26 B | 262.144 | GGUF | Apache 2.0 | 11,66 GB, KL@10 0,0351, GPQA 86,6 |
| Unsloth UD-Q2_K_XL (Inkling 2 Mini) | 26 B | 262.144 | GGUF | Apache 2.0 | 9,14 GB, KL@10 0,0681, GPQA 84,3 |
| chimachima (kaiPTQ, mismo autor) | 26 B | 262.144 | kaiLLM/kaiPTQ | Apache 2.0 | 6,50-12,00 GB, KL@10 0,0223-0,0614, mas preciso a igual tamano segun el autor |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones de 2 bits degradan la fidelidad: Q2_K_XXS presenta el unico resultado de GPQA claramente por debajo de BF16 (81,1 frente a 86,4, unos 5,3 puntos).
- Las diferencias de GPQA entre checkpoints estan en gran parte dentro del ruido entre ejecuciones (error estandar pareado de ~1,5 puntos); no deben interpretarse como mejoras reales sin repeticion.
- El mecanismo de looping del modelo base encarece la cache KV, lo que limita el contexto util en GPU de poca VRAM.
- El listado de idiomas soportados no esta disponible; la evaluacion cubre texto multilingue pero no se garantiza cobertura por idioma.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan mitigaciones especificas.
- No se documentan sesgos conocidos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base (thinkingmachines/Inkling-2-Mini) y de los artefactos derivados (mmproj, drafter).
- Los ficheros nuevos del 30 de noviembre no estan incluidos en las graficas comparativas de fidelidad.
- El autor recomienda probar el modelo antes de confiar en sus numeros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kaitchup/Inkling-2-Mini-dondon-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF de referencia BF16: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante chimachima (kaiPTQ): https://huggingface.co/kaitchup/Inkling-2-Mini-chimachima-kaiPTQ
- Framework kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Articulo del autor: https://kaitchup.substack.com/p/inkling-2-mini-vs-qwen36-35b-a3b-vs-gemma-4-26b-a4b
- Newsletter: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
