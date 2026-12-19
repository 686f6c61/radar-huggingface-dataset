# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje de investigación desarrollado por el autor de Hugging Face `dimitarpg13`, perteneciente a la familia "Semantic Simulation" (SemSimula) y, en concreto, a su estudio escalonado de tercera generación (Gen 3) sobre OpenWebText. No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, sin mecanismo de atención y con inferencia de memoria constante. El modelo tiene una dimensión de representación de 384 y se entrenó con un presupuesto exacto de 532,48 millones de tokens (32.500 pasos × 32 × 512).

Su relevancia es metodológica más que de producto: forma parte de un experimento pre-registrado que compara, con todo lo demás idéntico, un núcleo conservativo de segundo orden (con velocidad e inercia) frente a uno de primer orden (flujo de gradiente puro). Esta variante concreta es la versión de primer orden ("FO-b") y obtiene una perplejidad de validación de 61,16 en bloques de 512 tokens, un 4,9 % peor que su gemelo de segundo orden (58,32). El resultado respalda la hipótesis de que la dinámica de segundo orden aporta una ventaja medible en este corpus.

El modelo está pensado para investigadores que estudian alternativas a la arquitectura transformer, no para despliegues comerciales de generación de texto. Su licencia CC-BY-4.0 permite uso comercial con atribución, pero su escala (repo de 0,3 GB) y su naturaleza experimental lo sitúan fuera de competiciones de calidad frente a modelos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin atención ("attention-free"), modelo de lenguaje conservativo con potencial escalar y dinámica lagrangiana; inferencia de memoria constante |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería `pytorch`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura pertenece a la línea "Semantic Simulation" del autor: un modelo de lenguaje conservativo (energy-based) definido mediante un potencial escalar, con formulación lagrangiana y geometría riemanniana (geodésicas de Riemann, métrica de Jacobi). El modelo es explícitamente no transformer y sin atención, y declara inferencia de memoria constante. Los tags de la model card mencionan además "anisotropic-gaussian-potential", "fock-space", "parflm", "cfc" y "baoab" (integrador BAOAB, típico de dinámica molecular), lo que sugiere una integración numérica de la dinámica en lugar de una pasada de atención estándar. La variante `fob` corresponde a un flujo de gradiente de primer orden ("true first-order gradient flow"), es decir, sin término de velocidad/inercia.

El entrenamiento se realizó sobre `Skylion007/openwebtext` con un presupuesto exacto de 532.480.000 tokens (32.500 pasos × 32 × 512), el mismo presupuesto y calendario que el resto de la escalera Gen 3. La evaluación se hizo sobre los tokens de validación propios de OpenWebText con bloques de 512 tokens, promediando las tres últimas evaluaciones cada 500 pasos. El experimento está pre-registrado en el repositorio `semsimula-paper` (nota `First_vs_Second_Order_Series.md`, sección 5): la hipótesis FB2 predecía que el segundo orden ganaría al menos un 3 % en OpenWebText (FO-b-OWT en 60,07 o por encima), con una probabilidad declarada del 60 %; el resultado observado fue +4,9 %, marcado como acierto (HIT). La hipótesis FB4 (que un flujo de gradiente entrenado refina, con puerta Gate 3 a N = 3 de como máximo +10 %) se marcó como fallo (MISS) con +19,5 %. No se mencionan RLHF, DPO ni datos sintéticos en la información disponible.

## Capacidades

- Generación de texto en inglés (`pipeline_tag: text-generation`), con evaluación de perplejidad en OpenWebText.
- Modelo de lenguaje conservativo con potencial escalar: la generación se enmarca en una dinámica física, no en una decodificación autorregresiva con atención.
- Inferencia de memoria constante, según los tags del modelo, lo que en principio evita el crecimiento de caché KV con la longitud de contexto.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo "thinking".
- No se declara capacidad multimodal (visión, audio) ni multilingüe: solo inglés.
- No se declara capacidad de código, matemáticas ni instrucciones; el entrenamiento se hizo sobre OpenWebText, un corpus web generalista.

## Casos de uso

- Investigación en arquitecturas alternativas al transformer: el modelo sirve para reproducir y auditar el experimento pre-registrado de primer frente a segundo orden, comparando directamente con su gemelo `semsimula-ladder-live-owt-d384-l2-none-norc-sr2` bajo el mismo presupuesto de 532,48 M de tokens.
- Estudio de modelos de lenguaje conservativos y energy-based: permite analizar cómo un potencial escalar y una dinámica lagrangiana modelan la distribución del lenguaje sin atención, midiendo perplejidad en bloques de 512 tokens.
- Ablación de mecanismos: los tags "mechanism-ablation" y "ladder-study" indican que el modelo está diseñado para aislar el efecto de una decisión arquitectónica concreta (primer frente a segundo orden) manteniendo constante el resto.
- Evaluación de inferencia de memoria constante: útil para medir empíricamente si la ausencia de caché KV reduce el consumo de memoria en secuencias largas, aunque la longitud de contexto soportada no está publicada.
- Docencia y divulgación sobre física aplicada al aprendizaje automático: el modelo ilustra de forma concreta cómo se traduce una formulación lagrangiana (integrador BAOAB, geodésicas de Riemann) en un modelo de lenguaje entrenable.
- Reproducción de resultados pre-registrados: el repositorio `semsimula-paper` y las notas de la escalera Gen 3 permiten verificar las predicciones FB2 y FB4 con los pesos publicados.
- No se recomienda para atención al cliente, generación de código en producción, RAG ni agentes: no hay evidencia publicada de esas capacidades y el modelo solo cubre inglés.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Corpus, tokens | Perplejidad de validación (bloque 512) | Diferencia frente a segundo orden |
|---|---|---:|---:|
| SR2 (segundo orden) | OpenWebText, 532,5 M | 58,32 | referencia |
| **Este modelo (FO-b-OWT, primer orden)** | OpenWebText, 532,5 M | **61,16** | **+4,9 %** |
| SO-TS (segundo orden) | TinyStories, 315 M | 5,16 | referencia |
| FO-TS (primer orden entre capas, FO-a) | TinyStories, 315 M | 5,13 | −0,6 % |
| FO-b-TS (primer orden verdadero) | TinyStories, 315 M | 5,28 | +2,3 % |
| PMX (segundo orden, 64 pozos) | OpenWebText, 532,5 M | 54,63 | referencia |
| FO-b-PMX (primer orden, 64 pozos) | OpenWebText, 532,5 M | 54,02 | −1,1 % |
| PMX-K16 (segundo orden, 16 pozos) | OpenWebText, 532,5 M | 54,24 | referencia |
| FO-b-PMX-K16 (primer orden, 16 pozos) | OpenWebText, 532,5 M | 53,73 | −0,9 % |
| PM2-PMX16 (segundo orden, 2 pozos) | OpenWebText, 532,5 M | 54,71 | referencia |
| FO-b-PM2-PMX16 (primer orden, 2 pozos) | OpenWebText, 532,5 M | 53,81 | −1,6 % |
| SO-CODE (segundo orden) | Python, 315 M | 6,00 | referencia |
| FO-b-CODE (primer orden) | Python, 315 M | 6,55 | +9,2 % |
| PM2-CODE (segundo orden, 2 pozos) | Python, 315 M | 5,71 | referencia |
| FO-b-PM2-CODE (primer orden, 2 pozos) | Python, 315 M | 5,62 | −1,6 % |

Detalle de este modelo: perplejidad asentada de 61,16 (media de las tres últimas evaluaciones: 61,06, 61,15 y 61,28); mejor valor de 59,51 en el paso 31.000. El autor señala que el modelo de primer orden lideró durante el primer tercio del entrenamiento y después quedó por detrás de forma estable. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,3 GB, lo que sugiere que los pesos en precisión de entrenamiento ocupan del orden de unos cientos de megabytes, pero no se publica el número de parámetros ni el formato de pesos.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería poder cargar los pesos, pero no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,3 GB), aunque no se especifica qué modelos concretos.
- Opciones de despliegue: la librería declarada es `pytorch`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni formatos GGUF; al ser un modelo no transformer y sin atención, es improbable que funcione sin adaptación en los motores de inferencia estándar.
- Latencia y throughput: no disponibles. La model card solo declara inferencia de memoria constante.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia |
|---|---|---|---|---|---|
| Este modelo (FO-b-OWT) | Conservativa, primer orden, sin atención | no disponible | no disponible | 61,16 | CC-BY-4.0 |
| SR2 (gemelo de segundo orden) | Conservativa, segundo orden, sin atención | no disponible | no disponible | 58,32 | CC-BY-4.0 |
| PM2-PMX16 (con 2 pozos de Poisson) | Conservativa, segundo orden, sin atención | no disponible | no disponible | 54,71 | CC-BY-4.0 |
| FO-b-PM2-PMX16 (con 2 pozos, primer orden) | Conservativa, primer orden, sin atención | no disponible | no disponible | 53,81 | CC-BY-4.0 |

La comparativa más informativa es interna a la familia SemSimula: el mismo presupuesto de tokens con y sin pozos de Poisson (los pozos mejoran la perplejidad de 61,16 a 53,81 en primer orden) y en primer frente a segundo orden (el segundo orden gana un 4,9 % sin pozos, pero pierde entre un 0,9 % y un 1,6 % cuando se añaden pozos). No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: los tags incluyen `research` y el autor lo publica como parte de un estudio de ablación, no como un modelo listo para producción.
- Solo inglés: el campo `language` declara únicamente `en`; no hay soporte multilingüe.
- Perplejidad alta en términos absolutos (61,16 en OpenWebText), muy lejos de modelos de producción del mismo orden de magnitud en parámetros.
- No se declara soporte de instrucciones, tool calling, agentes ni razonamiento multi-paso; no debe asumirse ninguno.
- Longitud de contexto no publicada: las evaluaciones usan bloques de 512 tokens y no hay garantía de comportamiento fuera de ese rango.
- Riesgo de alucinación: no se ha medido ni documentado; al ser un modelo entrenado solo con modelado de lenguaje sobre OpenWebText, el riesgo es el habitual en modelos base sin alineación.
- Sesgos: no se documentan análisis de sesgo; el corpus OpenWebText hereda los sesgos del contenido web enlazado desde Reddit.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantías ni soporte del autor.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El resultado pre-registrado FB2 se declara como acierto, pero FB4 se declara como fallo (MISS, +19,5 % frente al máximo esperado de +10 %), lo que indica que parte de las hipótesis del estudio no se cumplieron.
- Al ser un modelo sin atención y no transformer, es incompatible con los motores de inferencia y herramientas de cuantización habituales sin trabajo de adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Gemelo de segundo orden (SR2): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Colección primer frente a segundo orden (Gen 3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Colección Gen 3 (CFC, BAOAB, gradientes en vivo): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Nota de la serie primer frente a segundo orden: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Nota de experimentos de refinamiento y entrenamiento con paso variable: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Nota del test de flujo por capas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
