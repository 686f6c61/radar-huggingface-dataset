# dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob

## Resumen

`semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario de Hugging Face `dimitarpg13` dentro de la familia SemSimula. No es un transformer: carece de bloque de atención y se formula como un sistema físico con potencial escalar y mecánica lagrangiana, entrenado como un flujo de gradiente de primer orden verdadero (FO-b) sobre el corpus TinyStories. Forma parte de un estudio pre-registrado de "escalera" (ladder study) que compara dinámicas de primer y segundo orden con presupuesto de tokens emparejado.

El modelo tiene 384 dimensiones de estado, 2 capas y ningún componente de "wells" (sin pozos de potencial), y se entrenó exactamente con 315.392.000 tokens en una única sesión siguiendo el mismo calendario WSD (warmup-stable-decay) que sus pares. Su relevancia es fundamentalmente de investigación: sirve como punto de control para medir si la dinámica de segundo orden (con velocidad e inercia) aporta ventajas frente a un flujo de primer orden puro cuando el resto de factores se mantiene constante.

El resultado principal del autor es que la dinámica de segundo orden gana también sin pozos en TinyStories: la perplejidad de validación asentada de este modelo es 5,28 frente a 5,16 del modelo de segundo orden equivalente (SO-TS), una diferencia del +2,3 %. Frente a un GPT-2 emparejado en tokens y calendario (4,47), este modelo queda un 18,0 % por detrás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SemSimula "conservative language model": no transformer, sin bloque de atención, potencial gaussiano anisotrópico, formulación lagrangiana/energética con geometría riemanniana (métrica de Jacobi) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloque 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | pesos PyTorch (librería `pytorch`; tamaño del repo 0,3 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la generación 3 de la familia SemSimula y se describe como un "conservative language model" basado en un potencial escalar y mecánica lagrangiana. En lugar de un transformer con atención, emplea un núcleo físico informado por energía (energy-based model) con un potencial gaussiano anisotrópico, integrado mediante un esquema BAOAB (dinámica de Langevin) y geometría riemanniana con geodésicas y métrica de Jacobi. El tag `first-order` y el sufijo `fob` indican que se entrenó como un flujo de gradiente de primer orden verdadero: los modos rígidos se relajan exactamente y no hay variable de velocidad en ninguna parte. El sufijo `none` corresponde a la ausencia de pozos de potencial, y `d384-l2` a 384 dimensiones de estado y 2 capas.

El entrenamiento se realizó sobre TinyStories con exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) en una sola sesión, con el calendario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales a la tasa de aprendizaje mínima, la misma curva que SO-TS y FO-TS, partiendo del paso 0 con semilla 0. La evaluación se hace con perplejidad de validación en bloque 512 sobre los primeros 2 millones de tokens del split de validación de TinyStories. El estudio está pre-registrado en notas de acompañamiento del repositorio `semsimula-paper`; la predicción TS1 (FO-b-TS dentro de ±2 % de SO-TS) se declaró con un 55 % de confianza y resultó fallida por poco margen.

## Capacidades

- Generación de texto en inglés, orientada a textos cortos y sencillos del dominio TinyStories.
- Modelado de lenguaje autoregresivo con perplejidad de validación de 5,2767 en bloque 512 (media de las tres últimas evaluaciones de 500 pasos; 5,35, 5,23 y 5,25 en los pasos 18.000, 18.500 y 19.000).
- Capacidad de investigación controlada: permite comparar dinámicas de primer y segundo orden con presupuesto de tokens y calendario emparejados.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe (solo inglés).
- No se documenta modo de razonamiento (etiquetas think), visión ni audio.

## Casos de uso

- Estudio de ablación de mecanismos: el modelo sirve como control de primer orden en pares experimentales para aislar el efecto de la dinámica de segundo orden, manteniendo constantes arquitectura, datos y calendario de aprendizaje.
- Investigación en modelos de lenguaje no transformer: permite evaluar si un núcleo conservativo basado en energía y mecánica lagrangiana puede aprender distribución de lenguaje sin bloque de atención.
- Validación de estudios pre-registrados: el modelo forma parte de una serie con predicciones registradas de antemano (TS-K2), útil para metodologías de reproducibilidad en IA.
- Generación de texto sintético en dominio restringido: con perplejidad 5,28 en TinyStories, puede generar continuaciones de historias cortas para experimentos de datos sintéticos, aunque con calidad inferior a un transformer emparejado.
- Banco de pruebas de integradores físicos: el esquema BAOAB y la métrica de Jacobi permiten estudiar estabilidad y coste de integración en modelos de lenguaje.
- Evaluación comparativa de pozos de potencial: al existir pares con y sin pozos (PM2-TS frente a SO-TS), sirve para cuantificar cómo los pozos afectan la perplejidad en primer orden (ganancia 1,8 veces mayor en primer orden en TinyStories).

## Benchmarks y rendimiento

| Modelo | Corpus, tokens | Orden | Perplejidad (validación, bloque 512) | Diferencia frente a segundo orden |
|---|---|---:|---:|---:|
| SO-TS | TinyStories, 315M | Segundo | 5,16 | referencia |
| FO-TS (FO-a, primer orden entre capas) | TinyStories, 315M | Primero | 5,13 | −0,6 % |
| **FO-b-TS (este modelo)** | TinyStories, 315M | Primero (FO-b) | **5,28** | **+2,3 %** |
| PM2-TS | TinyStories, 315M, 2 pozos | Segundo | 4,99 | referencia |
| FO-b-PM2-TS | TinyStories, 315M, 2 pozos | Primero | 4,96 | −0,5 % |
| SR2 (OpenWebText) | OpenWebText, 532,5M | Segundo | 58,32 | referencia |
| FO-b-OWT | OpenWebText, 532,5M | Primero | 61,16 | +4,9 % |
| SO-CODE | Python, 315M | Segundo | 6,00 | referencia |
| FO-b-CODE | Python, 315M | Primero | 6,55 | +9,2 % |
| PM2-CODE | Python, 315M, 2 pozos | Segundo | 5,71 | referencia |
| FO-b-PM2-CODE | Python, 315M, 2 pozos | Primero | 5,62 | −1,6 % |
| GPT-2 emparejado | TinyStories, mismos tokens y calendario | Transformer | 4,47 | este modelo +18,0 % por detrás |

Datos adicionales del autor: el mejor valor de este modelo fue 5,10 en el paso 16.500; la evaluación de TinyStories presenta una variación de aproximadamente ±0,06, por lo que la media de tres evaluaciones es la cifra de referencia. El emparejamiento por paso frente a SO-TS da +1,97 % durante la fase estable (dispersión 0,27 %); a partir del paso 15.000 la comparación es débil (+1,4 %, dispersión 1,6 %) porque SO-TS se reanudó desde el paso 15.000 en una sesión de extensión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,3 GB, lo que sugiere que el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no disponible; por el tamaño del repositorio, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna, dado el tamaño de 0,3 GB del repositorio.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; la librería declarada es `pytorch`, por lo que el despliegue sería mediante código PyTorch propio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Perplejidad TinyStories (bloque 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **FO-b-TS (este modelo)** | SemSimula conservativo, primer orden, sin atención | no disponible | no disponible | 5,28 (asentada) | cc-by-4.0 | Hugging Face |
| SO-TS | SemSimula conservativo, segundo orden, sin atención | no disponible | no disponible | 5,16 | cc-by-4.0 | Hugging Face |
| FO-TS | SemSimula conservativo, primer orden entre capas | no disponible | no disponible | 5,13 | cc-by-4.0 | Hugging Face |
| GPT-2 emparejado | Transformer | no disponible | no disponible | 4,47 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a TinyStories, un corpus de historias infantiles sintéticas, por lo que el dominio y el registro están muy restringidos.
- Riesgo de alucinación: no se evalúa; en un modelo de este tamaño y dominio, la generación fuera de distribución no está caracterizada.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada y las evaluaciones se realizan con bloque 512.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el modelo es de investigación y no se ha validado para producción.
- Caveat importante: el modelo queda un 18,0 % por detrás de un GPT-2 emparejado en tokens y calendario (5,28 frente a 4,47), por lo que no es competitivo como generador de texto general.
- La evaluación de TinyStories tiene una variación de ±0,06, y parte del emparejamiento con SO-TS a partir del paso 15.000 es débil, con dispersión del 1,6 %.
- El modelo no incluye bloque de atención ni mecanismos estándar de tool calling o agentes; su uso en pipelines convencionales requeriría adaptación propia.
- La predicción pre-registrada TS1 falló por un margen estrecho (+2,3 % asentado frente al ±2 % declarado), lo que conviene tener en cuenta al interpretar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fob
- Par de segundo orden SO-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2
- Par FO-TS (FO-a): https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-sr2-fo
- Par con pozos PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2
- Par con pozos FO-b-PM2-TS: https://huggingface.co/dimitarpg13/semsimula-ladder-live-ts-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Par OpenWebText SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Par OpenWebText FO-b-OWT: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Par Python SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Par Python FO-b-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-fob
- Par Python PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2
- Par Python FO-b-PM2-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-ts-d384-gpt2-matched
- Colección primer vs segundo orden: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Notas pre-registradas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/First_vs_Second_Order_Series.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
