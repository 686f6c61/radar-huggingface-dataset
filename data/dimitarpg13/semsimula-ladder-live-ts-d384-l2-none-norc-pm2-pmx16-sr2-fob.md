# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob

## Resumen
semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por dimitarpg13 dentro del proyecto Semantic Simulation (SEMSIMULA). Se trata de un modelo no transformer, sin bloques de atención, que modela la generación de texto como un flujo de gradiente de primer orden sobre un potencial escalar, con dos pozos de modo de Poisson (PM2) y dimensión de representación 384 con 2 capas. Forma parte de un estudio de escala (ladder study) pre-registrado que compara pares de modelos entrenados con dinámicas de primer segundo orden.

El modelo se entrenó sobre TinyStories con un presupuesto de 315.392.000 tokens y una curva de aprendizaje WSD idéntica a la de su gemelo de segundo orden (PM2-TS). La relevancia radica en que demuestra que el núcleo conservativo de Semantic Simulation no necesita dinámicas de segundo orden (velocidad e inercia): el modelo de primer orden iguala a su gemelo de segundo orden, con una perplejidad de validación de 4,963 frente a 4,99 (−0,5 %). Es un artefacto de investigación para estudiar mecanismos de ablación, no un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conservative language model (SEMSIMULA PM2), no transformer, sin bloque de atención; flujo de gradiente de primer orden con potencial gaussiano anisotrópico y dos pozos de modo de Poisson |
| Parametros totales | no disponible (el nombre indica d=384, L=2) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (librería pytorch; tamaño de repo 0,3 GB) |

## Arquitectura y entrenamiento
El modelo pertenece a la familia SEMSIMULA de "conservative language models": en lugar de un transformer con atención, emplea un potencial escalar con dinámica lagrangiana. Esta variante concreta (FO-b-PM2-TS) se entrena como un flujo de gradiente de primer orden real: el muelle congelado de los pozos y los modos rígidos se relajan de forma exacta, sin velocidad en ningún punto. Incorpora dos pozos de modo de Poisson (PM2) y un potencial gaussiano anisotrópico, con etiquetas asociadas a geometría riemanniana, geodésicas riemannianas y métrica de Jacobi, así como integradores tipo BAOAB y cFc.

El entrenamiento cubre exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión sobre TinyStories: 16.250 pasos con el horario WSD de la escala y 3.000 pasos adicionales a la tasa de aprendizaje mínima. El modelo gemelo de segundo orden (PM2-TS) se entrenó con la misma curva y semilla 0, de modo que las evaluaciones están emparejadas paso a paso. No se menciona RLHF ni DPO. El registro de salud de la ejecución indica 0 activaciones de watchdog, 0 capturas de picos y monitor de fuga SCAF limpio en las 4 auditorías.

## Capacidades
- Generación de texto en inglés sobre dominios simples (cuentos infantiles de TinyStories).
- Modelado de lenguaje autorregresivo evaluado por perplejidad a bloques de 512 tokens.
- Capacidad de investigación para ablación de mecanismos: comparación controlada de dinámicas de primer y segundo orden con presupuesto de tokens emparejado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de pozos de Poisson (PM2), potencial gaussiano anisotrópico, formulación de espacio de Fock (según etiquetas de la model card); no se documenta modo "thinking", visión ni audio.

## Casos de uso
- Investigación en arquitecturas alternativas al transformer: el modelo sirve como punto de datos en estudios de ablación que comparan dinámicas de primer y segundo orden con idéntico presupuesto de tokens y semilla.
- Reproducción de experimentos pre-registrados: permite verificar la predicción TS2 (igualdad dentro de ±2 % con el gemelo de segundo orden) en TinyStories.
- Estudio de modelos basados en energía: su formulación con potencial escalar y dinámica conservativa es adecuada para analizar cómo la energía guía la generación de tokens.
- Benchmarking de perplejidad en corpus controlados: con 4,963 de perplejidad en validación de TinyStories, sirve como referencia para comparar variantes de la familia SEMSIMULA.
- Enseñanza y divulgación: ilustra conceptos de mecánica lagrangiana, geodésicas riemannianas y flujos de gradiente aplicados a modelado de lenguaje.
- Validación de infraestructura de entrenamiento: el registro de salud (SCAF, watchdogs, auditorías) lo convierte en un caso de prueba para pipelines de entrenamiento con monitores de fuga.

## Benchmarks y rendimiento

| Modelo | Corpus, tokens | Perplejidad (validación, bloque 512) | Diferencia frente a segundo orden |
|---|---:|---:|---:|
| PM2-TS (segundo orden) | TinyStories, 315 M | 4,99 | referencia |
| FO-b-PM2-TS (este modelo, primer orden) | TinyStories, 315 M | 4,96 | −0,5 % |
| SO-TS (sin pozos, segundo orden) | TinyStories, 315 M | 5,16 | — |
| FO-b-TS (sin pozos, primer orden) | TinyStories, 315 M | 5,28 | +2,3 % |
| GPT-2 emparejado (transformer) | TinyStories, mismos tokens | 4,47 | — (este modelo +11,0 % por detrás) |
| PM2-PMX16 (OpenWebText, segundo orden) | OpenWebText, 532,5 M | 54,71 | referencia |
| FO-b-PM2-PMX16 (OpenWebText, primer orden) | OpenWebText, 532,5 M | 53,81 | −1,6 % |
| SO-CODE (Python, segundo orden) | Python, 315 M | 6,00 | referencia |
| FO-b-CODE (Python, primer orden) | Python, 315 M | 6,55 | +9,2 % |
| PM2-CODE (Python, segundo orden) | Python, 315 M | 5,71 | referencia |
| FO-b-PM2-CODE (Python, primer orden) | Python, 315 M | 5,62 | −1,6 % |

Datos adicionales del modelo: perplejidad estabilizada de 4,963 como media de las evaluaciones en los pasos 18.000, 18.500 y 19.000 (5,04, 4,92 y 4,93); mejor valor de 4,80 en el paso 16.500. La evaluación se realizó sobre los primeros 2 M de tokens del split de validación de TinyStories, con una variabilidad de ±0,06 entre evaluaciones consecutivas. Las métricas están declaradas por el autor y no verificadas (verified: false).

Evolución emparejada por paso: 18,99 frente a 18,86 en el paso 500 (−0,7 %); 6,33 frente a 6,26 en el paso 5.000 (−1,1 %); 5,71 frente a 5,64 en el paso 10.000 (−1,2 %); 5,42 frente a 5,40 en el paso 13.000 (−0,4 %); 5,02 frente a 5,00 en el paso 16.000 (−0,4 %).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB en PyTorch, lo que sugiere que la inferencia en precisión nativa cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada.
- GPU de consumo: por el tamaño del repositorio (0,3 GB) es probable que quepa en cualquier GPU de consumo con 4 GB o más, aunque no se documenta de forma oficial.
- Opciones de despliegue: la model card solo indica librería PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento en TinyStories | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FO-b-PM2-TS (este modelo) | Conservativo no transformer, primer orden, 2 pozos Poisson | no disponible (evaluado a 512) | 4,96 perplejidad | CC-BY-4.0 | Hugging Face |
| PM2-TS (gemelo de segundo orden) | Conservativo no transformer, segundo orden, 2 pozos Poisson | no disponible | 4,99 perplejidad | CC-BY-4.0 | Hugging Face |
| SO-TS (sin pozos) | Conservativo no transformer, segundo orden | no disponible | 5,16 perplejidad | CC-BY-4.0 | Hugging Face |
| GPT-2 emparejado | Transformer con atención | no disponible | 4,47 perplejidad | no disponible | Hugging Face (dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched) |

El transformer emparejado supera a este modelo en 11,0 % de perplejidad, mientras que el gemelo de segundo orden queda en un −0,5 % respecto a este modelo.

## Limitaciones y advertencias
- El modelo está entrenado exclusivamente en TinyStories (cuentos infantiles sintéticos); no generaliza a textos complejos, código ni dominios generales.
- Solo soporta inglés.
- No es un transformer y no tiene bloque de atención; no se documentan capacidades de tool calling, agentes ni instrucciones.
- La perplejidad del transformer emparejado (4,47) es un 11,0 % mejor, por lo que no compite en calidad con arquitecturas estándar.
- Las métricas son declaradas por el autor y no están verificadas (verified: false); la variabilidad entre evaluaciones es de ±0,06.
- Es un artefacto de investigación pre-registrado, no un modelo destinado a producción.
- Riesgo de alucinación: no evaluado; el dominio restringido de TinyStories puede producir texto plausible pero sin rigor factual.
- Sesgos conocidos: no disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero la ausencia de robustez impide su uso en producción sin evaluación previa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Gemelo de segundo orden (PM2-TS): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- FO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- FO-b-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- OpenWebText PM2-PMX16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2
- OpenWebText FO-b-PM2-PMX16: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Código Python SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Código Python FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Código Python PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Código Python FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Notas del estudio (First_vs_Second_Order_Series.md): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
