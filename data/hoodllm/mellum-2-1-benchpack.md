# hoodllm/Mellum-2.1-BenchPack

## Resumen

Mellum 2.1 BenchPack es un paquete de benchmarks publicado por HoodLLM que cuantiza el modelo JetBrains Mellum 2.1 Instruct (12B de parametros totales, 2,5B activos, arquitectura MoE) a formato GGUF y mide su perplejidad, velocidad y comportamiento en tool calling en tres plataformas de hardware distintas: Apple M1 Max con Metal, Strix Halo con Vulkan y NVIDIA RTX 5060 Ti con CUDA. No es un modelo nuevo, sino una coleccion de ficheros GGUF identicos (verificados por sha256 entre maquinas) acompanados de una metodologia de evaluacion reproducible y un corpus fijado.

El valor principal del repositorio es metodologico: demuestra que la perplejidad de las K-quants es estable entre Metal y Vulkan (diferencias de ~0,05 PPL), pero diverge en CUDA (+1,8 PPL en todas las K-quants con los mismos ficheros y el mismo commit de llama.cpp). Tambien documenta que MXFP4 en Blackwell degrada la calidad de forma severa (+4,8 PPL) y que Q6_K es prescindible en este modelo. Incluye una divulgacion completa de un error de corpus que casi produjo un hallazgo falso.

El pack esta pensado para desarrolladores que despliegan Mellum 2.1 en produccion y necesitan elegir cuantizacion con datos reales por backend, no solo por tamano de fichero. La licencia es Apache 2.0 y los pesos derivan del modelo base de JetBrains.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 12.149.923.072 (12,15B) |
| Parametros activos | 2,5B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_S, Q6_K, MXFP4_MOE (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 42,7 GB; pesos originales en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es JetBrains Mellum 2.1 Instruct, un transformer con arquitectura de mezcla de expertos (MoE) de 12,15B parametros totales y aproximadamente 2,5B activos por token. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base de JetBrains, no incluida en la informacion proporcionada.

El aporte tecnico del repositorio BenchPack es la cuantizacion y su validacion. Los GGUFs se generan con `llama-quantize` de llama.cpp (commit `8e23278c7`, 2026-11-27) y se comparan contra los GGUFs oficiales de JetBrains: Q4 da 15,2010 PPL (propio) frente a 15,2060 (oficial) y Q6 da 15,6864 frente a 15,6627, con diferencias inferiores a 0,03 PPL y volcados estructurales identicos (28 bloques, 339 tensores). El pack documenta tambien que la perplejidad es estable entre builds de llama.cpp mientras que el throughput no lo es: una regresion de decodificacion K-quant/MoE en la build 12826 se corrigio en la 12948, doblando la velocidad en Strix Halo (47 a 95 tok/s) y mejorando Metal un 70-100%, sin cambios en CUDA.

## Capacidades

- Generacion de texto conversacional en el modelo base, evaluada aqui mediante perplejidad sobre un corpus de prosa fijado de 400 KB.
- Tool calling / function calling: evaluado con dos suites, una basica de 20 prompts (100% de acierto en todas las cuantizaciones y maquinas) y una adversarial de 18 prompts con distractores, llamadas paralelas, argumentos enterrados en contexto ruidoso, cumplimiento estricto de tipos y enums, prompts negativos y cadenas de dos herramientas.
- Integracion con la API compatible con OpenAI de `llama-server` para tool calling.
- Capacidad de seguir instrucciones con temperatura 0 en las evaluaciones (determinismo reproducible).
- Capacidades de razonamiento multi-herramienta limitadas: las cadenas de dos herramientas (`chain_1`) y los prompts ambiguos (`ambig_1`) fallan en todas las cuantizaciones y maquinas, lo que indica una debilidad del modelo base, no de la cuantizacion.
- Capacidades multilingues, de vision o de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Seleccion de cuantizacion para despliegue en produccion: un equipo que vaya a servir Mellum 2.1 en Apple Silicon puede usar la tabla de perplejidad para elegir Q4_K_M o Q5_K_S (15,25 y 14,51 PPL en Metal) con la certeza de que el comportamiento en tool calling se mantiene estable entre K-quants.
- Despliegue en hardware NVIDIA Blackwell: el pack advierte de que CUDA puntua +1,8 PPL peor en todas las K-quants con los mismos ficheros, por lo que un equipo con RTX 5060 Ti deberia validar la calidad en su propio backend antes de fijar una cuantizacion, y evitar MXFP4 (20,43 PPL, +4,8 sobre Q4).
- Planificacion de capacidad en servidores de inferencia: las tablas de prefill y decodificacion (por ejemplo, 6796 tok/s de prefill y 186,2 tok/s de decode en Q4_K_M sobre RTX 5060 Ti) permiten dimensionar nodos y estimar latencia por usuario.
- Evaluacion de agentes con tool calling: la suite adversarial de 18 prompts sirve como test de regresion para pipelines de agentes que integren Mellum 2.1, detectando regresiones en planificacion multi-herramienta.
- Auditoria de pipelines de cuantizacion: los scripts y la metodologia (hash de corpus, conteo de chunks, comparacion contra GGUFs oficiales) permiten a un equipo verificar que sus propias cuantizaciones no degradan el modelo mas alla de lo esperado.
- Investigacion en reproducibilidad de benchmarks: el pack documenta como un fallback silencioso a un corpus distinto genero un falso hallazgo de divergencia entre backends, y ahora el pipeline falla ante cualquier discrepancia de hash, lo que sirve de plantilla para otros equipos.
- Despliegue en hardware de consumo: Q3_K_M cabe y decodifica a 102,7 tok/s en Strix Halo y 207,5 tok/s en RTX 5060 Ti, con la advertencia de que la prosa se degrada (22-25 PPL) aunque el tool calling basico sigue al 100%.

## Benchmarks y rendimiento

Perplejidad por cuantizacion y backend (llama.cpp `8e23278c7`, corpus fijado de 400 KB, ficheros identicos por sha256):

| Cuantizacion | M1 Max / Metal | Strix Halo / Vulkan | RTX 5060 Ti / CUDA |
|---|---|---|---|
| Q3_K_M | 22,10 | 22,07 | 24,74 |
| Q4_K_M | 15,25 | 15,20 | 17,05 |
| Q5_K_S | 14,51 | 14,48 | 16,27 |
| Q6_K | 15,67 | 15,69 | 17,51 |
| MXFP4_MOE | 15,67 | 15,65 | 20,43 |
| BF16 (referencia) | 14,94 | no disponible | no disponible |

Velocidad (llama.cpp 12948/12949, 2026-12-02), prefill / decode en tok/s:

| Cuantizacion | Halo pp/tg | Mac pp/tg | 5060 Ti pp/tg |
|---|---|---|---|
| Q3_K_M | 2611 / 102,7 | 1269 / 83,1 | 5957 / 207,5 |
| Q4_K_M | 2705 / 94,7 | 1349 / 89,3 | 6796 / 186,2 |
| Q5_K_S | 2631 / 88,7 | 1199 / 76,9 | 6572 / 180,7 |
| Q6_K | no disponible | no disponible | 5993 / 159,4 |
| MXFP4_MOE | 2961 / 88,4 | 1202 / 84,1 | 7478 / 177,4 |

Tool calling adversarial (18 prompts, aciertos en %):

| Cuantizacion | Metal | Vulkan | CUDA |
|---|---|---|---|
| Q3_K_M | 77,8 | 77,8 | 77,8 |
| Q4_K_M | 83,3 | 83,3 | 77,8 |
| Q5_K_S | 77,8 | 77,8 | 77,8 |
| Q6_K | 77,8 | 77,8 | 77,8 |
| MXFP4_MOE | 72,2 | 66,7 | 72,2 |

Tool calling basico (20 prompts): 100% en todas las cuantizaciones y maquinas. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo completo ocupa 42,7 GB con las cinco cuantizaciones. El modelo base tiene 12,15B parametros, por lo que Q4_K_M ronda los 7-8 GB y Q3_K_M los 5-6 GB como orden de magnitud, aunque la cifra exacta no figura en la informacion proporcionada.
- GPU validadas en el pack: Apple M1 Max (Metal), AMD Strix Halo (Vulkan) y NVIDIA RTX 5060 Ti (CUDA, Blackwell con soporte nativo FP4).
- Cabe en GPU de consumo: si, segun las pruebas con RTX 5060 Ti y con el iGPU Strix Halo; no se han probado otras consumer GPU en este pack.
- Opciones de despliegue: llama.cpp (commit `8e23278c7` para perplejidad y builds 12826/12948 para velocidad) y `llama-server` con API compatible con OpenAI para tool calling. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: ver tablas de la seccion anterior. El pack advierte de que los numeros de velocidad dependen de la build de llama.cpp (hasta +100% entre builds en Strix Halo) mientras que la perplejidad se mantiene estable.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Mellum 2.1 Instruct (base) | 12,15B | 2,5B | no disponible | Apache 2.0 | Modelo original de JetBrains; GGUFs oficiales Q4/Q6 reproducen la inversion de Q6 documentada en este pack |
| Mellum 2.1 BenchPack (este repo) | 12,15B | 2,5B | no disponible | Apache 2.0 | Mismos pesos cuantizados con `llama-quantize`; diferencias <0,03 PPL frente a los GGUFs oficiales |
| Alternativas de 12B densas o MoE | no disponible | no disponible | no disponible | no disponible | No se proporcionan comparaciones con otros modelos en la informacion disponible |

La unica comparacion directa disponible es contra los GGUFs oficiales de JetBrains del mismo modelo base, que el pack valida como equivalentes en calidad. No hay datos para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias

- El pack es un conjunto de benchmarks y cuantizaciones, no un modelo nuevo; hereda todas las limitaciones del modelo base JetBrains Mellum 2.1 Instruct, cuyas caracteristicas completas no estan en la informacion proporcionada.
- Debilidad de planificacion multi-herramienta: las cadenas de dos herramientas y los prompts ambiguos fallan en todas las cuantizaciones y backends, lo que apunta a una limitacion del modelo base y no de la cuantizacion.
- Divergencia CUDA: la perplejidad es +1,8 PPL peor en RTX 5060 Ti que en Metal/Vulkan con ficheros y commit identicos; el mecanismo candidato son los kernels de flash-attention cuantizados de Blackwell y el redondeo distinto en matmul. No se debe asumir la misma calidad en todos los backends.
- MXFP4 en Blackwell: +4,8 PPL y los peores resultados de tool calling en todas las maquinas; no recomendado para produccion en CUDA pese a ser el mas rapido en prefill.
- Q6_K es prescindible en este modelo: peor calidad que Q4/Q5 en todas las maquinas y sin ventaja de velocidad.
- Q3_K_M degrada gravemente la prosa (22-25 PPL) aunque mantiene el 100% en tool calling basico; no apto para generacion de texto de calidad.
- Los numeros de velocidad dependen de la build de llama.cpp y pueden variar hasta un 100% entre builds; la perplejidad, en cambio, es estable. Citar siempre la build junto a la cifra.
- Riesgo de sesgos y alucinaciones: no hay datos especificos en la informacion proporcionada; aplican los riesgos generales del modelo base.
- Idiomas soportados: no disponibles; no se debe asumir cobertura multilingue sin verificar en el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base JetBrains por si anaden condiciones adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hoodllm/Mellum-2.1-BenchPack
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- llama.cpp (repositorio del runtime usado): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
