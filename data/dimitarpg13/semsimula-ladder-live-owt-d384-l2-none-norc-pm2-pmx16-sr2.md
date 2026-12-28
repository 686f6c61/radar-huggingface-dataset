# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2` es un modelo de lenguaje experimental de tipo *energy-based* y no transformer, desarrollado por el usuario de Hugging Face dimitarpg13 dentro de la línea de investigación SemSimula (Semantic Simulation). Pertenece a la tercera generación ("Gen 3") del estudio "ladder" con gradientes vivos y forma parte de una colección emparejada *first-vs-second-order*: cada pareja entrena un modelo con dinámica de segundo orden (velocidad e inercia, tipo Lagrangiano) y otro con dinámica de primer orden, con todo lo demás idéntico, para medir si el núcleo conservativo necesita realmente dinámica de segundo orden.

Este modelo concreto combina el diseño PMX con **2 pozos de modo Poisson** (en lugar de 64), sin atención (no-attention block), dimensión 384 y 2 capas, entrenado sobre OpenWebText. Su resultado principal es una perplejidad de validación liquidada de **54,71** en bloques de 512 tokens, que queda un 1,6% por detrás de su gemelo de primer orden (53,81) y muy cerca del modelo con 64 pozos (54,63) y del de 16 pozos (54,24), lo que sugiere que dos pozos ya capturan la mayor parte del beneficio.

Es relevante ahora por su carácter de ablación pre-registrada y reproducible (mismo presupuesto de tokens, misma semilla, mismos lotes de entrenamiento y evaluación), que convierte el resultado en una comparación pareada fiable entre mecanismos de arquitectura, más que en una alternativa práctica a los transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula, modelo de lenguaje conservativo no transformer, sin bloque de atencion (scalar potential, mecanica lagrangiana, modelo basado en energia, potencial gaussiano anisotropico, metricas de Jacobi / geometria riemanniana) |
| Parametros totales | no disponible (solo se conoce el tamano del repositorio: 0,3 GB) |
| Parametros activos | no disponible (no es una arquitectura MoE) |
| Longitud de contexto | no disponible (los benchmarks se evaluan en bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch sin cuantizar publicados) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria `pytorch`; no se indica safetensors ni GGUF en la informacion disponible) |

Otros datos disponibles: creado el 25 de octubre de 2026, actualizado el 28 de diciembre de 2026, 825 descargas, 0 likes, pipeline `text-generation`, dataset de entrenamiento `Skylion007/openwebtext`.

## Arquitectura y entrenamiento

El modelo pertenece a la familia SemSimula de "conservative language models": en lugar de pilas de autoatencion y capas feed-forward convencionales, la evolucion del estado se define mediante un potencial escalar conservativo interpretado como sistema fisico. En esta variante de segundo orden (SR2), los pozos y los modos rigidos de `V_theta` se integran exactamente como un muelle amortiguado, y la velocidad se transmite de capa en capa. La arquitectura incorpora 2 pozos de modo Poisson (etiqueta PM2-PMX16), sin bloque de atencion, con 2 capas y dimension 384. Los tags del modelo mencionan integradores QbaAB/BAOAB, formulacion de Fock space, registros de modo Poisson y metricas de Jacobi para geodesicas riemannianas, aunque no se publican hiperparametros detallados en la informacion disponible.

El entrenamiento se realizo sobre OpenWebText con un presupuesto exacto de **532.480.000 tokens** (32.500 pasos x 32 x 512), el mismo presupuesto y calendario que el resto de la escalera Gen 3, partiendo del paso 0 con semilla 0, al igual que su gemelo de primer orden y el par K=16. Al ver los mismos lotes de entrenamiento y evaluacion que su pareja, las diferencias se miden de forma pareada (las series de evaluacion paso a paso correlacionan a 0,999). El estudio esta pre-registrado en el repositorio del paper. Consta que los gradientes son "vivos" (live gradients), sin que se documenten en la informacion disponible fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles (pipeline `text-generation`).
- Modelado de lenguaje a nivel de bloques de 512 tokens, con perplejidad medible sobre tokenizacion de OpenWebText.
- Investigacion experimental de mecanismos: ablacion de mecanismos (wells, orden de dinamica) con presupuesto de tokens emparejado.
- Capacidad de comparacion directa con su gemelo de primer orden (`...-fob`) bajo condiciones identicas de entrenamiento y evaluacion.
- Capacidades multilingues: no disponibles (solo ingles).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no disponibles (sin modo thinking, vision ni audio documentados).

## Casos de uso

- Estudio de ablacion entre dinamicas de primer y segundo orden: el modelo sirve como punto de medida (PM2-PMX16) dentro de la serie pre-registrada para cuantificar el efecto de reducir los pozos de modo Poisson de 64 a 2 sin cambiar nada mas.
- Investigacion en modelos basados en energia: util como referencia reproducible para quien disena arquitecturas de lenguaje que no usan atencion ni transformadores y quiere comparar potencial escalar frente a atencion estandar con un presupuesto de 532,5 M de tokens.
- Reproduccion de resultados academicos: junto con su gemelo y los demas pares de la coleccion, permite reproducir las tablas de perplejidad del paper y comprobar la correlacion de 0,999 entre evaluaciones pareadas.
- Experimentos de formacion fisica (physics-informed ML): permite practicar la integracion de dinamica de segundo orden con integradores tipo BAOAB y comparar estabilidad y perplejidad, ya que el modelo documenta su formulacion como muelle amortiguado con velocidad entre capas.
- Benchmark de perplejidad sobre OpenWebText: se puede usar como baseline ligero (0,3 GB de repo) para validar pipelines de evaluacion por bloques de 512 tokens en entornos de investigacion.
- Docencia y divulgacion: ejemplo concreto y medible de una arquitectura no transformer en ingles, ideal para explicar el coste y beneficio de la inercia en la dinamica de un modelo generativo, con cifras publicadas (54,71 frente a 53,81 y 58,32).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por terceros), perplejidad de validacion en bloques de 512 tokens sobre OpenWebText, tras 32.500 pasos y 532,5 M de tokens:

| Modelo (par de comparacion) | Perplejidad | Diferencia primer orden vs segundo orden |
|---|---:|---:|
| SR2 sin pozos (segundo orden) | 58,32 | — |
| FO-b-OWT (primer orden) | 61,16 | +4,9% |
| PMX con 64 pozos (segundo orden) | 54,63 | — |
| FO-b-PMX (primer orden) | 54,02 | -1,1% |
| PMX-K16 con 16 pozos (segundo orden) | 54,24 | — |
| FO-b-PMX-K16 (primer orden) | 53,73 | -0,9% |
| **PM2-PMX16 con 2 pozos (este modelo)** | **54,71** | — |
| FO-b-PM2-PMX16 (primer orden, gemelo) | 53,81 | -1,6% |

Nota de la model card: 54,71 es la media de las ultimas tres evaluaciones (54,64; 54,87; 54,61); el mejor valor registrado fue 52,77 en el paso 31.000. Comparativa pareada por paso: -1,63% frente al gemelo de primer orden. El autor concluye que el gemelo de primer orden va por delante en este par.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 0,3 GB en pesos PyTorch, lo que da una cifra orientativa muy baja, pero no se publica un desglose de parametros ni memoria de activaciones.
- GPU recomendadas: no disponible; al tratarse de un modelo de investigacion de tamano reducido, cabe esperar que cualquier GPU moderna (Incluidas consumer) sea suficiente, pero el autor no lo documenta.
- Cabida en GPU consumer: no confirmada explicitamente; por el tamano del repositorio (0,3 GB) es probable que si, aunque la informacion disponible no lo garantiza.
- Opciones de despliegue: no disponibles. La libreria indicada es `pytorch`; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF o safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Modelos comparables de la misma serie SemSimula (todos con 532,5 M de tokens de entrenamiento sobre OpenWebText, salvo indicacion):

| Modelo | Orden | Pozos | Perplejidad (512) | Licencia |
|---|---|---:|---:|---|
| PM2-PMX16 (este) | Segundo | 2 | 54,71 | CC-BY-4.0 |
| FO-b-PM2-PMX16 | Primero | 2 | 53,81 | CC-BY-4.0 (coleccion) |
| PMX (pm64-pmx16-sr2) | Segundo | 64 | 54,63 | CC-BY-4.0 |
| PMX-K16 (pm16-pmx16-sr2) | Segundo | 16 | 54,24 | CC-BY-4.0 |
| SR2 (sin pozos) | Segundo | 0 | 58,32 | CC-BY-4.0 |
| SO-CODE (Python code, 315 M tokens) | Segundo | 0 | 6,00 | CC-BY-4.0 |
| PM2-CODE (Python code, 315 M tokens) | Segundo | 2 | 5,71 | CC-BY-4.0 |

Referencias externas (BERT, GPT-2, etc.): no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor lo etiqueta como `research`; no hay evidencia de uso en produccion ni validacion termica o de seguridad.
- Rendimiento inferior a su gemelo de primer orden en este par: 54,71 frente a 53,81 (-1,6%), por lo que no hay justificacion de rendimiento para preferir la variante de segundo orden con 2 pozos.
- Solo ingles: la model card declara `en` como unico idioma; no hay datos de comportamiento en castellano u otros idiomas.
- Perplejidad medida por el autor: el valor 54,71 figura con `verified: false` en el model-index; no hay verificacion independiente.
- Contexto limitado o no documentado: las evaluaciones son en bloques de 512 tokens y no se declara ventana de contexto maxima; no conviene asumir contextos largos.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 0,3 GB entrenado con 532,5 M de tokens sobre texto web; no se publican tasas de alucinacion ni evaluaciones de verdad factual.
- Sesgos: al entrenarse con OpenWebText (volcado de enlaces de Reddit), hereda los sesgos del contenido web en ingles; no se documentan analisis de sesgo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se detallan terminos adicionales sobre el dataset subyacente ni sobre los requisitos de cita.
- Sin soporte documentado de tool calling, agentes, cuantizacion o despliegue en motores de inferencia estandar, lo que limita su uso fuera de un flujo PyTorch de investigacion.
- Pesos en PyTorch sin formatos alternativos: la carga requiere recreate/build de la arquitectura SemSimula; no hay garantia de compatibilidad con pipelines estandar de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- Gemelo de primer orden (FO-b-PM2-PMX16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante con 64 pozos (PMX): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm64-pmx16-sr2
- Variante con 16 pozos (PMX-K16): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm16-pmx16-sr2
- SR2 sin pozos (OpenWebText): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- FO-b-OWT (primer orden sin pozos): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- SO-TS (TinyStories, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- FO-TS (TinyStories, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS (TinyStories, primer orden FO-b): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- PM2-TS (TinyStories, 2 pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-TS (TinyStories, 2 pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- SO-CODE (Python code, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- FO-b-CODE (Python code, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- PM2-CODE (Python code, 2 pozos, segundo orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- FO-b-PM2-CODE (Python code, 2 pozos, primer orden): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Coleccion first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Coleccion Gen 3 (CFC, BAOAB, gradientes vivos): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Notas de pre-registro del paper: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
