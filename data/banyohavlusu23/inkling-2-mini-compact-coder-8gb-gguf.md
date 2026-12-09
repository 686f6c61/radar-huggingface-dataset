# banyohavlusu23/Inkling-2-Mini-Compact-Coder-8GB-GGUF

## Resumen

Inkling-2-Mini-Compact-Coder-8GB es una cuantizacion GGUF del modelo base thinkingmachines/Inkling-2-Mini, un transformer de tipo mixture-of-experts (MoE) con 20.717.956.864 parametros totales. El autor, banyohavlusu23, ha partido de la cuantizacion UD-IQ1_S de Unsloth, ha podado los expertos de 128 a 100 por capa (seleccionados por energia de imatrix sobre codigo) y ha anadido un LoRA de rango 16 entrenado especificamente sobre las propias soluciones del modelo a problemas de Codeforces. El resultado es un archivo de 6,33 GB que cabe completo en una GPU de 8 GB manteniendo una ventana de contexto de 128K tokens.

El objetivo declarado es ofrecer un modelo de codificacion agentica que funcione integramente en hardware de consumo, sin desbordar a memoria del sistema. La model card reporta 7.869 MiB de pico en una RTX 4060 Laptop con cache KV q4_0 y contexto de 128K, con 145 tok/s en lectura de prompt de 127K y 49 tok/s de generacion en contextos cortos (25 tok/s a 127K). Frente a otras cuantizaciones de la misma clase (6-9 GB), el autor situa esta variante como la de mejor tasa de exito en edicion de repositorios reales y la mas rapida en tareas de agente con tool calling.

La relevancia actual esta en la combinacion de tres factores poco frecuentes en un solo artefacto: contexto largo real en 8 GB, un LoRA especializado en edicion multiarchivo y un formato de tool calling nativo compatible con llama.cpp. La licencia es Apache 2.0 y los pesos se distribuyen en GGUF, con el adaptador LoRA como archivo separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun modelo base thinkingmachines/Inkling-2-Mini |
| Parametros totales | 20.717.956.864 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (131.072 en la invocacion de ejemplo) |
| Tipos de cuantizacion | GGUF UD-IQ1_S modificada (expertos podados 128 a 100 por capa); cache KV q4_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (6,33 GB) + LoRA GGUF separado (17,5 MB) |
| Tamano del repo | 6,3 GB |
| Dataset de entrenamiento del LoRA | deepmind/code_contests (209 soluciones filtradas por tests, 323K tokens) |
| Rango del LoRA | 16, alpha 32, solo atencion (q/k/v/output/gate) |
| Descargas / likes | 694 / 1 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 20.717.956.864 parametros, del que esta ficha no dispone de detalles adicionales sobre numero de capas, dimension oculta ni numero de expertos activos por token. La cuantizacion parte de Unsloth UD-IQ1_S y aplica una poda de expertos de 128 a 100 por capa, guiada por la energia de la imatrix calculada sobre codigo; el resto de tensores queda sin modificar. El LoRA se entrena sobre los pesos ya cuantizados, con rango 16 y alpha 32, aplicado unicamente a las proyecciones de atencion (q, k, v, output y gate), durante 1 epoca (105 pasos), learning rate 5e-5 con warmup y decaimiento lineal, y longitud maxima de 5.120 tokens.

Los datos del LoRA son 209 soluciones generadas por el propio Inkling-2-Mini (en cuantizacion UD-Q8_K_XL) a problemas de Codeforces del dataset deepmind/code_contests, conservadas solo si superaban los tests del problema. El conjunto suma 323K tokens con los tokens especiales preservados exactamente. El adaptador se distribuye como archivo separado porque sus cambios de peso son menores que un paso de cuantizacion de los tensores de atencion: fusionarlo y recuantizar eliminaria la mayor parte de la senal. Cargarlo con `--lora` en llama.cpp cuesta entre un 5% y un 10% de velocidad. La innovacion tecnica destacable es, por tanto, la combinacion de poda de expertos por imatrix de codigo con un LoRA entrenado sobre los pesos cuantizados finales, no sobre el modelo en alta precision.

## Capacidades

- Generacion de texto y codigo en ingles, con foco declarado en tareas de programacion.
- Edicion de repositorios multiarchivo: el modelo recibe la tarea y los archivos del repo y devuelve cada archivo modificado.
- Tool calling nativo en el formato propio de Inkling, con herramientas `list_files`, `read_file`, `write_file`, `search` y `run_tests`.
- Razonamiento agentico multi-paso de hasta 14 turnos en el banco de pruebas del autor.
- Contexto largo efectivo: edicion sobre un archivo de 114K tokens resuelta en 3 de 3 intentos.
- Ejecucion de tests dentro del bucle del agente para verificar sus propias correcciones.
- No se declaran capacidades de vision, audio ni modo thinking explicito en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.

## Casos de uso

- Correccion de bugs en repositorios pequenos y medianos: el modelo puede leer varios archivos, localizar el fallo y devolver las modificaciones completas; en el banco del autor resuelve 11 de 14 tareas tipo QuixBugs con tool calling nativo.
- Refactorizaciones multiarchivo: tareas de renombrado o extraccion de funcionalidad que tocan entre 2 y 4 archivos, donde el modelo logra 6 de 6 en el conjunto del autor.
- Agente de CI local en GPU de consumo: integrado via llama.cpp u Ollama con las herramientas `list_files`, `read_file`, `write_file`, `search` y `run_tests`, puede ejecutar el ciclo editar-probar-corregir sin salir de una RTX 4060 de 8 GB.
- Edicion sobre archivos muy largos: con 128K de contexto y cache KV q4_0, admite prompts de hasta 127K tokens (leidos a 145 tok/s) para modificar un unico archivo grande sin trocearlo.
- Asistente de programacion competitiva offline: genera soluciones a problemas de estilo Codeforces/AtCoder en ingles; el autor reporta 10 aciertos en los 52 problemas mas recientes y 22 en los 38 antiguos, con un presupuesto de 16.384 tokens.
- Despliegue en portatiles con GPU de 8 GB: al no desbordar a memoria del sistema, mantiene latencias estables (46 tok/s corto, 26 tok/s largo) en hardware de gama media movil.
- Prototipado de pipelines agenticos sin coste de API: util para validar disenos de agentes con tool calling antes de migrar a modelos mayores en servidor.

## Benchmarks y rendimiento

Edicion de repositorios reales (5 tareas x 3 intentos, seeds 1001-1003, effort low, temperatura 0,7, contexto 128K, RTX 4060 Laptop 8 GB):

| Modelo | Tamano | Completadas | Tests ocultos | Edicion 114K | tok/s (corto / largo) |
|---|---:|---:|---:|---:|---:|
| Compact-Coder-8GB (este) | 6,33 GB | 12/15 | 99/111 | 3/3 | 46 / 26 |
| Unsloth UD-IQ1_S | 7,76 GB | 10/15 | 88/111 | 3/3 | 31 / 21 |
| ISTA-DASLab GSQ-RCO IQ2_S | 8,98 GB | 10/15 | 91/111 | 3/3 | 30 / 22 |
| drofn 8GB-64K | 6,62 GB | 8/15 | 70/111 | 3/3 | 47 / 26 |
| Este modelo sin el LoRA | 6,33 GB | 6/15 | 80/111 | 3/3 | 50 / 27 |

Agente con tool calling nativo (20 repos, 1 intento cada uno, seed 1001, effort medium, maximo 14 turnos):

| Modelo | Tamano | Resueltos | Multiarchivo | Bugs | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Compact-Coder-8GB (este) | 6,33 GB | 17/20 | 6/6 | 11/14 | 21 min |
| ISTA-DASLab GSQ-RCO IQ2_S | 8,98 GB | 19/20 | 6/6 | 13/14 | 26 min |
| Unsloth UD-IQ1_S | 7,76 GB | 17/20 | 5/6 | 12/14 | 31 min |
| drofn 8GB-64K | 6,62 GB | 16/20 | 6/6 | 10/14 | 24 min |
| Este modelo sin el LoRA | 6,33 GB | 15/20 | 5/6 | 10/14 | 37 min |

Programacion competitiva (estilo LiveCodeBench, AtCoder, 1 respuesta por problema, presupuesto 16.384 tokens, temperatura 0,6, effort medium):

| | 52 problemas recientes | 38 problemas antiguos |
|---|---:|---:|
| Con LoRA | 10 | 22 |
| Sin LoRA | 10 | 23 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 6,33 GB de pesos; 7.869 MiB de pico medidos con contexto de 128K y cache KV q4_0 en una RTX 4060 Laptop de 8 GB, sin desbordamiento a memoria del sistema.
- GPU recomendadas: RTX 4060 Laptop (8 GB) como referencia medida; cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070) deberia poder alojar el modelo completo. Para mayor throughput, A100 o H100 con llama.cpp o vLLM, aunque el autor solo documenta llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores. Con menos de 8 GB no hay datos del autor.
- Despliegue: llama.cpp b12843 o superior con `-ngl 99 -fa on -c 131072 -ctk q4_0 -ctv q4_0 -ub 16 --jinja` y `--lora` apuntando al adaptador; Ollama mediante Modelfile con `FROM` y `ADAPTER`. No se documenta soporte de vLLM ni TGI para este artefacto.
- Latencia y throughput medidos (RTX 4060 Laptop, 8 GB): lectura de prompt de 127K a 145 tok/s; generacion a 49 tok/s en contextos cortos y 25 tok/s a 127K. El LoRA anade un 5-10% de coste de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion (completadas) | Agente (resueltos) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Compact-Coder-8GB (este) | 20,7B totales (MoE) | 128K | 12/15 | 17/20 | Apache 2.0 | GGUF, 6,33 GB |
| Unsloth UD-IQ1_S | 20,7B totales (MoE) | 128K | 10/15 | 17/20 | Apache 2.0 | GGUF, 7,76 GB |
| ISTA-DASLab GSQ-RCO IQ2_S | 20,7B totales (MoE) | 128K | 10/15 | 19/20 | Apache 2.0 | GGUF, 8,98 GB (requiere llama.cpp estandar) |
| drofn 8GB-64K | 20,7B totales (MoE) | 64K | 8/15 | 16/20 | Apache 2.0 | GGUF, 6,62 GB |

Las cuatro variantes derivan del mismo modelo base thinkingmachines/Inkling-2-Mini. La comparativa se limita a las cuantizaciones medidas por el autor; no se dispone de datos frente a modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La poda de expertos de 128 a 100 por capa puede degradar capacidades fuera del dominio de codigo; no se han publicado evaluaciones generales tras la poda.
- El LoRA se entrena solo en ingles y solo sobre soluciones de Codeforces; su efecto sobre otros idiomas o dominios no esta medido.
- En programacion competitiva el LoRA no aporta mejora (10 vs 10 en problemas recientes, 22 vs 23 en antiguos) y el modelo agota el presupuesto de 16K en 39 de 52 problemas recientes.
- Los benchmarks son internos del autor, con un unico intento por tarea en el caso del agente y tres semillas en el de edicion; no son comparables con evaluaciones estandarizadas.
- Riesgo de alucinacion en APIs, nombres de funciones y firmas de librerias no vistas durante el entrenamiento; el bucle de tests del agente mitiga parte del riesgo, pero no lo elimina.
- Contexto de 128K con cache KV q4_0 implica perdida de precision en la cache; no se documenta el rendimiento con cache f16.
- El adaptador LoRA debe cargarse por separado: fusionarlo y recuantizar destruye la mayor parte de su efecto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus derivados deben verificarse por separado; esta ficha solo cubre la licencia declarada en este repositorio.
- Solo se declara soporte de ingles; no hay datos de calidad en castellano.
- Requiere llama.cpp b12843 o superior; versiones anteriores pueden no cargar correctamente el LoRA o el formato de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Inkling-2-Mini-Compact-Coder-8GB-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento del LoRA: https://huggingface.co/datasets/deepmind/code_contests
- Cuantizacion de origen (Unsloth UD-IQ1_S): no disponible como enlace directo en la informacion proporcionada
- Repositorio de llama.cpp: no disponible como enlace directo en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
