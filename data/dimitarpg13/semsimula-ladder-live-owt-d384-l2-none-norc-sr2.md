# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face dimitarpg13 dentro del proyecto semsimula. No es un transformer: no tiene bloques de atencion y sustituye el mecanismo de atencion por una dinamica lagrangiana de potencial escalar, integrada con un esquema numerico BAOAB completamente conservativo y fuerzas derivadas por autograd. Tiene 2 capas (L=2) y una dimension de modelo de 384, con un presupuesto de entrenamiento de 532.480.000 tokens sobre OpenWebText.

El modelo pertenece a la generacion 3 de una escalera de ablaciones ("ladder study") preinscrita, en la que cada variante cambia un solo mecanismo respecto al modelo base F3.1. La variante SR2 introduce un flujo amortiguado exacto para los modos rigidos de Vθ: en lugar del paso dividido deriva-friccion-deriva, los modos rigidos se integran como osciladores forzados y amortiguados. El resultado declarado es una perplejidad de validacion de 58,32 en el bloque de 512, practicamente identica a la de F3.1 (57,76) pero con un coste de 34% mas de tiempo por paso.

Su relevancia es fundamentalmente de investigacion: sirve como evidencia empirica de que un modelo de lenguaje sin atencion, basado en mecanica lagrangiana, puede entrenarse de forma estable con gradientes vivos y converger hacia un flujo por capa bien definido al aumentar el numero de subpasos en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo con potencial escalar y dinamica lagrangiana (PARFLM, espacio de Fock, potencial gaussiano anisotropo, integrador BAOAB) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (pesos nativos de la libreria pytorch; tamano del repo 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es una alternativa a la arquitectura transformer: no contiene bloques de atencion y modela la secuencia mediante un sistema dinamico con potencial escalar Vθ y fuerzas calculadas por autograd. La propagacion entre capas se realiza integrando las ecuaciones de movimiento con el integrador BAOAB, en un esquema completamente conservativo. La configuracion concreta tiene 2 capas, dimension d=384 y un tiempo de integracion Δt=4 por capa. En inferencia se puede aumentar la profundidad efectiva dividiendo cada capa en k subpasos de Δt/k, lo que constituye una muestra mas fina del flujo por capa definido por el modelo; k=1 reproduce bit a bit el modelo entrenado.

El entrenamiento utilizo OpenWebText (split de validacion para evaluacion) con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), identico al del resto de modelos de la tabla comparativa, con el mismo corpus, tokenizador y lotes de validacion. Respecto a F3.1, la unica modificacion es el tratamiento de los modos rigidos de Vθ, que se integran como osciladores forzados y amortiguados en lugar de con el paso dividido. La variante se preinscribio en `Refinement_Invariance_Tests.md` (Test 2) con dos criterios: E1 (penalizacion de Gate 3 reducida al menos a la mitad en N=3) y E2 (perplejidad estabilizada en +3% o menos respecto a F3.1); ambos se cumplieron (0,405 nats y 58,32 respectivamente). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con un modelo de lenguaje de arquitectura no-transformer basada en fisica.
- Razonamiento implicito mediante la dinamica integrada capa a capa; no dispone de modo "thinking" explicito.
- Inferencia con profundidad ajustable mediante `substeps_per_layer`, que permite explorar el compromiso entre precision y coste computacional en tiempo de inferencia.
- Computo de fuerzas mediante autograd, necesario tambien en inferencia (`torch.enable_grad()`).
- No consta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues; el modelo esta etiquetado unicamente con ingles.
- Capacidad especial: integrador exacto de flujo amortiguado para modos rigidos, con convergencia empirica del flujo por capa al aumentar k.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: sirve como punto de referencia para estudiar si la mecanica lagrangiana con potencial escalar puede sostener el modelado de lenguaje sin atencion.
- Estudios de ablacion de mecanismos: al diferir de F3.1 solo en el integrador de modos rigidos, permite aislar el efecto de ese cambio con el mismo presupuesto de tokens, datos y tokenizador.
- Analisis de flujos por capa en inferencia: la opcion `substeps_per_layer` permite medir como converge la perplejidad al refinar la integracion (k=1, 2, 3, 4, 6, 8), util para validar tecnicas de profundidad adaptativa.
- Reproducibilidad de estudios preinscritos: el modelo y sus criterios (E1, E2) documentados permiten replicar experimentos de invarianza al refinamiento con datos frescos.
- Linea base para modelos con fuerzas de pares: se compara directamente con SR2-mix (fuerza de pares con mezcla sin router) y SR2-NP (sin fuerza de pares), lo que facilita evaluar el impacto de cada componente.
- Docencia y divulgacion tecnica: ejemplo concreto y ejecutable en PyTorch de un modelo de lenguaje energy-based con integrador BAOAB.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Valor |
|---|---|
| Perplejidad de validacion, bloque 512, estabilizada (media de las tres ultimas evaluaciones de 500 pasos) | 58,32 |
| Detalle de las tres evaluaciones | 58,28 / 58,36 / 58,32 |
| Mejor perplejidad | 56,49 en el paso 31.000 |

Comparativa declarada por el autor en la model card:

| Modelo | PPL estabilizada | Diferencia vs este modelo | Vs GPT-2 |
|---|---:|---:|---:|
| Este modelo (SR2) | 58,32 | — | 1,171× |
| F3.1 (mismo modelo con paso dividido) | 57,76 | +1,0% | 1,160× |
| Fock-PARFLM, L=2, gradientes vivos (no conservativo) | 53,12 | +9,8% | 1,066× |
| Brazo gpt2-matched | 49,81 | +17,1% | 1,000× |

Perplejidad de validacion frente a `substeps_per_layer` (k), en el flujo por capa con lotes frescos (FLOW-R):

| k | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| Perplejidad | 55,04 | 67,64 | 59,83 | 61,00 | 61,08 | 61,09 |

Coste por paso: 1,72 s frente a 1,28 s de F3.1 (34% mas de tiempo). Salud del entrenamiento: 0 watchdog, 0 picos; la norma global del gradiente supero 1,0 en 1 de 650 pasos registrados (maximo 1,16), frente a 4 de 650 en F3.1.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,6 GB, lo que sugiere que los pesos en fp32 caben en GPUs de consumo, aunque no se especifica el tipo de punto flotante ni el pico de memoria en inferencia.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: probablemente si por tamano del repo, pero no confirmado por el autor.
- Opciones de despliegue: PyTorch nativo (libreria declarada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI, lo que es coherente con una arquitectura no-transformer.
- Latencia y throughput: no disponibles; solo se reporta el tiempo por paso de entrenamiento (1,72 s frente a 1,28 s).
- Requisito importante: la inferencia necesita gradientes activados (`torch.enable_grad()`) porque las fuerzas se calculan por autograd, lo que incrementa el coste de memoria y computo respecto a una pasada estandar.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | PPL (OpenWebText, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (SR2) | Conservativa no-transformer, L=2, d=384, integrador exacto | no disponible | no disponible (bloque 512) | 58,32 | CC-BY-4.0 | Hugging Face |
| F3.1 (semsimula-ladder-live-owt-d384-l2-none-norc) | Conservativa no-transformer, L=2, d=384, paso dividido | no disponible | no disponible | 57,76 | CC-BY-4.0 (segun la coleccion) | Hugging Face |
| Fock-PARFLM, L=2, gradientes vivos | No conservativa, no-transformer | no disponible | no disponible | 53,12 | no disponible | Hugging Face |
| gpt2-matched (brazo de control) | Transformer tipo GPT-2 | no disponible | no disponible | 49,81 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo exclusivamente de investigacion: no hay evidencia de uso en produccion ni de evaluaciones fuera de OpenWebText.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- La perplejidad (58,32) es un 17,1% peor que la del brazo de control gpt2-matched (49,81) con el mismo presupuesto de tokens, por lo que no es competitivo como modelo generativo generalista.
- La inferencia requiere gradientes activados por el uso de autograd en el calculo de fuerzas, lo que complica el despliegue en frameworks optimizados para inferencia sin gradientes.
- El coste por paso es un 34% mayor que el de F3.1 sin ganancia en perplejidad (diferencia de +1,0%, dentro del ruido de evaluacion de ±2%).
- Los datos de `substeps_per_layer` en lotes frescos (FLOW-R) muestran que la perplejidad empeora con k>1 (de 55,04 a 67,64 en k=2 y 59,83 en k=3), por lo que la afirmacion de convergencia del flujo por capa debe interpretarse con cautela en esta configuracion.
- Los resultados de benchmarks estan autodeclarados y marcados como no verificados (`verified: false`).
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrece ninguna garantia sobre el comportamiento del modelo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, sesgos ni seguridad; al ser un modelo pequeno entrenado sobre OpenWebText, es esperable un comportamiento debil en tareas factuales.
- No se especifica el numero de parametros totales ni el contexto maximo, lo que dificulta estimar requisitos de memoria en despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo base F3.1: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Variante SR2-mix: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-vfmix
- Variante SR2-NP: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-nophi-sr2
- Fock-PARFLM L=2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Coleccion Gen 3 live-gradient: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Coleccion Gen 3 mean-field pair force: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Test de flujo por capa con lotes frescos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test_on_Fresh_Batches.md
- Tests de invarianza al refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Refinement_Invariance_Tests.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnostico del notebook de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
