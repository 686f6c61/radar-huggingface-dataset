# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b

## Resumen

SR2-2B (identificador completo `dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b`) es un modelo de lenguaje de investigación de 76,57 millones de parámetros desarrollado por dimitarpg13 dentro del proyecto semsimula. No es un transformer: se define como un «conservative language model» basado en un potencial escalar y mecánica lagrangiana, sin bloques de atención, con integración exacta de los modos rígidos como osciladores amortiguados (protocolo cfc/BAOAB). Forma parte de un estudio pre-registrado de ablación de mecanismos («ladder study») en su generación 3.

El modelo se entrena con exactamente 2.129.920.000 tokens procedentes de OpenWebText (130.000 pasos × 32 × 512), unas 1,07 pasadas sobre un pool de 2,0B tokens, y es la versión de SR2 con cuatro veces más presupuesto de datos y la misma planificación de tasa de aprendizaje estirada. El resultado principal declarado por el autor es una perplejidad validada de 48,59 en bloques de 512 tokens, una mejora del 16,7% frente a SR2 con 0,53B tokens, aunque queda un 13,8% por encima del GPT-2 emparejado en presupuesto (42,69).

Su relevancia es experimental más que de producción: sirve para medir si una arquitectura totalmente conservativa y sin atención cierra la brecha con un GPT-2 de presupuesto idéntico a medida que crece el número de tokens, y documenta que el paso de capa entrenado deja de ser una muestra cercana de un flujo continuo al entrenar más tiempo (se aleja 0,92 nats frente a 0,10 a 0,53B tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer: modelo de lenguaje conservativo con potencial escalar, mecánica lagrangiana, espacio de Fock y potencial gaussiano anisotrópico; sin bloque de atención; integrador exacto cfc/BAOAB |
| Parametros totales | 76.572.110 (de ellos 35.427.080 en el banco Vθ de ocho pozos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos PyTorch (librería pytorch); repositorio de 3,1 GB; no se indica formato safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de «conservative language models»: en lugar de un stack de atención, modela la dinámica de la representación mediante un potencial escalar Vθ y formulación lagrangiana, con geometría riemanniana (métricas de Jacobi y geodésicas) y un potencial gaussiano anisotrópico. Los modos rígidos se integran como osciladores amortiguados mediante un integrador exacto (cfc/BAOAB), y el modelo se describe como totalmente conservativo. Tiene dos capas y un banco Vθ de ocho pozos con 35,4 millones de parámetros. El GPT-2 de referencia emparejado tiene 33,7 millones de parámetros y ocho capas.

El entrenamiento usa 130.000 pasos de 32 secuencias de 512 tokens, es decir, 2.129.920.000 tokens (unos 28 tokens por parámetro), con ventanas aleatorias muestreadas con reemplazo de un pool de OpenWebText de 2,0B tokens reconstruido antes de la ejecución; el fichero de validación es el original del ladder. La ejecución se llevó a cabo en dos sesiones de Colab sobre una A100 de 80 GB a ~1,1 s por paso, con reanudación desde un autoguardado en el paso 76.993 restaurando optimizador y sampler; hubo 0 activaciones de watchdog y 0 pasos omitidos. No se menciona RLHF ni DPO. El estudio incluye llamadas pre-registradas (RT3, DG1, DG2, OC1-OC3) y mediciones de flujo por capa y ganancia de decaimiento.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`), orientada a investigación y no a uso general.
- Modelado de lenguaje autoregresivo con evaluación en bloques de 512 tokens.
- Herramienta de estudio de ablación de mecanismos: permite comparar el efecto de datos, pozos por capa, ganancia de decaimiento y convergencia del flujo por capa frente a un GPT-2 emparejado.
- Sin soporte declarado de tool calling ni function calling.
- Sin soporte declarado de agentes ni razonamiento multi-paso.
- Solo inglés; sin capacidades multilingües declaradas.
- Sin visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en arquitecturas no transformer: comparar la curva de escalado en tokens de un modelo conservativo sin atención frente a un GPT-2 de presupuesto idéntico, usando las métricas de perplejidad y las llamadas pre-registradas del estudio.
- Reproducción de experimentos de ablación de mecanismos: el modelo fija el brazo SR2 a 2,13B tokens y permite repetir las pruebas de flujo por capa y de número de pozos (OC1-OC3, DG1-DG2) con los mismos datos y planificación.
- Validación de integradores físicos en modelos generativos: sirve como banco de pruebas para verificar la estabilidad y exactitud de esquemas como BAOAB/cfc en redes de lenguaje de pequeña escala.
- Estudio de geometría riemanniana aplicada al aprendizaje: permite medir cómo evolucionan las métricas de Jacobi y las geodésicas durante el entrenamiento con presupuesto de tokens conocido.
- Docencia y divulgación técnica: con 76,6M de parámetros y licencia CC-BY-4.0, es viable para ilustrar modelos basados en energía y formulaciones lagrangianas en cursos o talleres de investigación.
- Referencia para análisis de eficiencia de datos: el hallazgo de que el modelo gana −16,7% frente a −11,7% del GPT-2 con el mismo cuádruple de presupuesto se puede usar para discutir asignación de cómputo en arquitecturas alternativas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Modelo | Tokens | Perplejidad validada (bloque 512) | Frente a SR2-2B | Frente al GPT-2 emparejado en su presupuesto |
|---|---:|---:|---:|---:|
| SR2-2B (este modelo) | 2,13B | 48,59 | — | 1,138× |
| SR2 (0,53B tokens) | 0,53B | 58,32 | −16,7% | 1,206× |
| GPT-2 emparejado a 2B (G2B) | 2,13B | 42,69 | +13,8% | 1,000× |
| GPT-2 emparejado a 0,53B (W2) | 0,53B | 48,37 | +0,4% | 1,000× |

Notas del autor: 48,59 es la media de las tres últimas evaluaciones (48,36, 49,19, 48,21); mejor valor 47,56 en el paso 126.500; valor final 48,21. La perplejidad se mide en el fichero de validación propio del ladder, en bloques de 512 tokens. No hay resultados declarados para MMLU, HumanEval, GSM8K ni otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 76,6M de parámetros en pesos de precisión completa, el modelo ocupa unos 0,3 GB más estado del integrador y activaciones, muy por debajo del tamaño del repositorio (3,1 GB), que probablemente incluye checkpoints y otros artefactos.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA A100 de 80 GB (dos sesiones de Colab, ~1,1 s por paso). Para inferencia bastan GPU consumer, aunque no hay cifras publicadas.
- Cabe en GPU consumer: sí, dado el tamaño de 76,6M de parámetros, en tarjetas como RTX 3060 o superiores; no se especifica el consumo real.
- Opciones de despliegue: biblioteca `pytorch`; no se declara soporte de vLLM, llama.cpp, Ollama ni TGI (tampoco formato GGUF).
- Latencia y throughput estimados: no disponible; como referencia, el autor reporta ~1,1 s por paso de entrenamiento en A100 80 GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad (OWT val, bloque 512) | Licencia |
|---|---|---:|---|---:|---|
| SR2-2B (este) | Conservativa lagrangiana sin atención, 2 capas | 76,57M | no disponible | 48,59 | CC-BY-4.0 |
| SR2 (0,53B) | Conservativa lagrangiana sin atención | 76,57M | no disponible | 58,32 | no disponible |
| GPT-2 emparejado a 2B | Transformer GPT-2, 8 capas | 33,7M | no disponible | 42,69 | no disponible |

Comparativa de disponibilidad: este modelo está disponible en Hugging Face con libre descarga (833 descargas, 0 likes) y licencia CC-BY-4.0 permite uso comercial con atribución. No se dispone de comparativas con modelos estándar de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a producción ni a tareas generales; la model card lo enmarca explícitamente como estudio de ablación.
- Solo inglés; no hay cobertura multilingüe declarada.
- Riesgo de alucinación: si bien es un modelo de lenguaje generativo, su uso está orientado a métricas de perplejidad; no se documentan salvaguardas ni filtros de contenido.
- Sesgos: probable herencia de los sesgos de OpenWebText; no se documentan análisis de sesgo.
- Longitud de contexto: no se declara una ventana máxima; las evaluaciones son en bloques de 512 tokens, por lo que contextos más largos no están garantizados.
- Rendimiento: queda un 13,8% por encima del GPT-2 emparejado en perplejidad a igual presupuesto de datos; no es competitivo frente a transformers del mismo tamaño en tareas estándar.
- Integrador y compatibilidad: al no ser un transformer ni tener formato GGUF, las herramientas habituales (llama.cpp, Ollama, vLLM) no ofrecen soporte declarado.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero se recomienda revisar los términos completos del proyecto.
- Estado de validación: los resultados del model-index están marcados como no verificados; las llamadas pre-registradas incluyen varios fallos (RT3, OC1, OC2) que deben considerarse al interpretar los resultados.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-2b
- SR2 a 0,53B tokens: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- GPT-2 emparejado a 2B: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-gpt2-matched-2b
- Colección 2B-token: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Colección Gen 3 (ladder a 0,53B): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de las ejecuciones a 2B tokens: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Two_Billion_Token_Runs.md
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md#n-per-layer-flow
- Experimentos de refinamiento y paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md#n-gates
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
