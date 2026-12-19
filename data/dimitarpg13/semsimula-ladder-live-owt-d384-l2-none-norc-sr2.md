# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face dimitarpg13, perteneciente a la familia SemSimula ("conservative language model"). No es un transformer: es un modelo basado en energía con potencial escalar y dinámica lagrangiana, sin mecanismo de atención, con inferencia de memoria constante. Tiene 2 capas, dimensión oculta de 384 y fue entrenado sobre OpenWebText con un presupuesto exacto de 532.480.000 tokens.

Su relevancia es metodológica más que de rendimiento: forma parte de un estudio pre-registrado ("ladder study") de ablación de mecanismos que compara variantes con el mismo presupuesto de tokens, corpus, tokenizador y lotes de validación. Esta variante concreta (SR2) sustituye el paso dividido deriva-fricción-deriva de la versión F3.1 por una integración exacta de osciladores amortiguados forzados para los modos rígidos de Vθ, logrando una perplejidad de validación de 58,32 en bloques de 512 tokens, prácticamente idéntica a la de F3.1 (57,76) pero con un coste de tiempo por paso un 34 % mayor.

El modelo está pensado para investigación en arquitecturas alternativas a la atención, no para uso en producción. Su licencia CC-BY-4.0 permite uso comercial con atribución, pero su escala (d384, L=2) y su perplejidad (1,171× la de GPT-2 equivalente) lo sitúan como objeto de estudio, no como herramienta desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención; modelo de lenguaje conservativo basado en energía con potencial escalar y dinámica lagrangiana (integrador exacto de flujo por capa, BAOAB, potencial gaussiano anisotrópico) |
| Parametros totales | No disponible (el repo ocupa 0,6 GB; la dimensión es d384 con L=2 capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (librería: pytorch); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "conservative language model" con potencial escalar Vθ y dinámica lagrangiana, sin atención ("attention-free") y con memoria constante en inferencia. La arquitectura emplea un espacio de Fock (PARFLM), un potencial gaussiano anisotrópico y geometría riemanniana con geodésicas y métrica de Jacobi. Cada una de las dos capas integra la dinámica durante un tiempo Δt = 4; en inferencia, el parámetro `substeps_per_layer` permite dividir cada capa en k subpasos de Δt/k, lo que constituye una muestra del flujo por capa convergente.

La innovación concreta de esta variante SR2 respecto a F3.1 es que los modos rígidos de Vθ se integran como osciladores forzados amortiguados exactos en lugar de mediante el paso dividido deriva-fricción-deriva. El entrenamiento usa exactamente 532.480.000 tokens (32.500 pasos × 32 × 512) sobre OpenWebText, con el mismo presupuesto, corpus, tokenizador y lotes de validación que el resto de modelos de la escalera comparativa. No se menciona RLHF ni DPO. El estudio es pre-registrado: el Test 2 de `Refinement_Invariance_Tests.md` fijó dos criterios antes de ejecutar (reducción de al menos la mitad de la penalización de Gate 3 en N = 3, y perplejidad estabilizada dentro del +3 % de F3.1), y ambos se cumplieron (0,405 nats frente al umbral de 0,45; 58,32 frente al umbral de 59,5). El entrenamiento registró 0 watchdog y 0 picos; la norma global del gradiente superó 1,0 en 1 de 650 pasos registrados (máximo 1,16), frente a 4 de 650 en F3.1.

## Capacidades

- Generación de texto en inglés (pipeline `text-generation`).
- Modelado de lenguaje autorregresivo evaluado por perplejidad en bloques de 512 tokens.
- Inferencia de memoria constante gracias a la ausencia de atención.
- Control de profundidad en inferencia mediante `substeps_per_layer` (k subpasos por capa); el modo de entrenamiento rechaza k > 1 y la inferencia con k > 1 requiere `torch.enable_grad()` porque las fuerzas usan autograd.
- No se documentan capacidades de razonamiento, código, matemáticas, visión, audio, tool calling, function calling ni agentes multi-paso.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en arquitecturas sin atención: el modelo sirve como punto de comparación controlado (mismo presupuesto de tokens, corpus y tokenizador) para medir el efecto de sustituir atención por dinámica lagrangiana conservativa en modelos de lenguaje.
- Estudios de convergencia de integradores numéricos: la tabla de perplejidad frente a `substeps_per_layer` (k = 1 a 8) permite analizar el comportamiento de un flujo por capa frente a un refinamiento de pila completa, que diverge (154,30 en k = 2 hasta 815,03 en k = 8).
- Reproducción de experimentos pre-registrados: los criterios de `Refinement_Invariance_Tests.md` y los resultados replicados en datos frescos permiten verificar hipótesis sobre invariancia al refinamiento.
- Ablación de mecanismos en modelos basados en energía: la comparación con F3.1 (paso dividido) y con Fock-PARFLM no conservativo (53,12 de perplejidad) aísla el coste y beneficio de la integración exacta.
- Docencia y divulgación sobre modelos físicos: el código de inferencia con `substeps_per_layer` y autograd ilustra cómo se evalúa un modelo de lenguaje definido por un potencial escalar.
- Prototipado de inferencia de memoria constante: útil para estudiar escenarios donde el coste de memoria no debe crecer con la longitud de contexto, aunque el modelo no está validado para producción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset | Valor |
|---|---|---|
| Perplejidad de validación (bloque 512, estabilizada; media de las tres últimas evaluaciones de 500 pasos) | OpenWebText, split validation | 58,32 |

Comparativa declarada en la model card (mismo presupuesto de 532.480.000 tokens):

| Modelo | PPL estabilizada | Diferencia frente a este modelo | vs GPT-2 |
|---|---:|---:|---:|
| Este modelo (SR2) | 58,32 | — | 1,171× |
| F3.1, mismo modelo con paso dividido (Gen 3) | 57,76 | +1,0 % | 1,160× |
| Fock-PARFLM, L=2, gradientes vivos (Gen 3, no conservativo) | 53,12 | +9,8 % | 1,066× |
| Brazo gpt2-matched | 49,81 | +17,1 % | 1,000× |

Notas del autor: la PPL estabilizada es la media de las tres últimas evaluaciones (58,28; 58,36; 58,32); el mejor valor fue 56,49 en el paso 31.000. La diferencia con F3.1 (+1,0 %) está dentro del ruido de evaluación de ±2 %; entre los pasos 8.000 y 18.000 la diferencia media fue +0,0 % (desviación estándar 2,0 %). El flujo exacto cuesta un 34 % más de tiempo por paso (1,72 s frente a 1,28 s) sin ganancia en perplejidad.

Perplejidad de validación frente a `substeps_per_layer` (k), con 12 × 4 × 512 tokens por fila:

| k | 1 | 2 | 3 | 4 | 6 | 8 |
|---|---:|---:|---:|---:|---:|---:|
| Flujo por capa, lotes frescos (FLOW-R) | 55,04 | 67,64 | 59,83 | 61,00 | 61,08 | 61,09 |
| Flujo por capa, lotes de Cell 6b-7 (FLOW-C) | 57,59 | 72,99 | 63,71 | 65,41 | 65,55 | 65,54 |
| Refinamiento de pila completa, lotes de Cell 6b-7 | 57,59 | 154,30 | 323,33 | 474,90 | 683,63 | 815,03 |

El flujo por capa converge: sobrepasa en k = 2 y luego se estabiliza (entre k = 4 y k = 8 la perplejidad varía como máximo 0,13; de k = 6 a k = 8, menos de 0,001 nats). El límite queda 0,104 nats por encima del modelo entrenado (k = 1) en lotes frescos y 0,129 en los lotes de Cell 6b-7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,6 GB, lo que sugiere que el modelo cabe holgadamente en cualquier GPU de consumo actual, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponibles. Por tamaño del repo (0,6 GB), cualquier GPU consumer con al menos 2-4 GB de VRAM debería ser suficiente, aunque no está confirmado por el autor.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, sin datos oficiales.
- Opciones de despliegue: solo se documenta PyTorch (`library_name: pytorch`) con `model.eval()` y `torch.enable_grad()` para k > 1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer estos motores probablemente no lo soporten.
- Latencia y throughput: el autor reporta 1,72 s por paso de entrenamiento para SR2 frente a 1,28 s para F3.1 (34 % más). No hay datos de latencia de inferencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (OpenWebText, bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-ladder-live-owt-d384-l2-none-norc-sr2 | No disponible (d384, L=2) | No disponible | 58,32 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| semsimula-ladder-live-owt-d384-l2-none-norc (F3.1) | No disponible (d384, L=2) | No disponible | 57,76 | No disponible en la información | Hugging Face (dimitarpg13) |
| semsimula-ladder-live-owt-d384-l2-none (Fock-PARFLM, no conservativo) | No disponible (d384, L=2) | No disponible | 53,12 | No disponible en la información | Hugging Face (dimitarpg13) |
| semsimula-ladder-owt-d384-l2-gpt2-matched | No disponible | No disponible | 49,81 | No disponible en la información | Hugging Face (dimitarpg13) |

Todas las alternativas comparables pertenecen a la misma escalera experimental del mismo autor, con idéntico presupuesto de tokens y corpus. No se dispone de comparación con modelos externos de la misma categoría (modelos de lenguaje no transformer basados en energía) en la información proporcionada.

## Limitaciones y advertencias

- Escala muy reducida (d384, L=2): la perplejidad es un 17,1 % peor que el brazo gpt2-matched, por lo que no es adecuado para tareas de generación de calidad en producción.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Riesgo de alucinación no evaluado: no se publican benchmarks de fidelidad, razonamiento ni código.
- La inferencia con `substeps_per_layer` > 1 requiere `torch.enable_grad()`, lo que incrementa el coste computacional y de memoria; el modo de entrenamiento rechaza k > 1.
- El refinamiento de pila completa diverge fuertemente (hasta 815,03 de perplejidad en k = 8), por lo que no debe usarse como método de mejora en inferencia.
- El flujo exacto cuesta un 34 % más de tiempo por paso sin mejora medible de perplejidad frente a F3.1.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está validado para producción.
- No se documentan sesgos conocidos, aunque el entrenamiento sobre OpenWebText (texto web en inglés) implica los sesgos habituales de ese corpus.
- No hay soporte documentado para motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) al no ser un transformer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Modelo F3.1 (paso dividido): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Modelo Fock-PARFLM no conservativo: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Brazo gpt2-matched: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Colección Gen 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Notas sobre el test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Test de flujo por capa en lotes frescos: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test_on_Fresh_Batches.md
- Tests de invariancia al refinamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Invariance_Tests.md
- Experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Celdas de diagnóstico del cuaderno de la escalera: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Ladder_Notebook_Diagnostic_Cells.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
