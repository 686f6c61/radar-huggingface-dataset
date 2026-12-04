# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3

## Resumen

semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3 es un modelo de lenguaje de investigación desarrollado por el autor independiente dimitarpg13 dentro de su serie "Semantic Simulation" (semsimula). No es un transformer: se trata de un modelo de lenguaje conservativo basado en un potencial escalar y en mecánica lagrangiana, donde cada token se integra como una partícula amortiguada en un espacio de Fock. Esta variante concreta (SR3-crit) es un brazo de ablación de un estudio escalera pre-registrado sobre OpenWebText, en el que se modifica únicamente la regla de amortiguamiento de los modos rígidos del potencial respecto al modelo base SR2.

El modelo tiene una dimensión oculta de 384 y 2 capas (según el identificador d384-l2), no usa atención y opera con memoria constante durante la inferencia. Su propósito no es la producción, sino la investigación de mecanismos: medir si el amortiguamiento crítico de los modos de oscilación más rígidos mejora o empeora la perplejidad frente a un amortiguamiento ligero constante.

El resultado declarado por el autor es que el amortiguamiento crítico empeora la perplejidad un 8,5 % respecto a SR2 (63,28 frente a 58,32), lo que sugiere que la oscilación de los modos rígidos, y no la inercia en sí, es lo que aporta capacidad al modelo de segundo orden en este corpus. Es relevante ahora como evidencia empírica negativa dentro de una línea de investigación sobre alternativas sin atención a los transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje conservativo (energy-based, lagrangiano de segundo orden) con integración de partículas amortiguadas en espacio de Fock; sin transformer ni atención |
| Parametros totales | no disponible (el autor indica que esta variante no añade parámetros respecto a SR2; el recuento total no se publica en la información disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch (pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje conservativo: cada token se integra como una partícula con posición y velocidad en un potencial escalar gaussiano anisotrópico, mediante un integrador BAOAB con gradientes en vivo y espacio de Fock. El modelo es de segundo orden (conserva la velocidad entre capas), plenamente conservativo y sin atención, con memoria constante en inferencia. SR2 integra exactamente las 16 direcciones más rígidas del potencial de cada token como osciladores amortiguados a una tasa base γ₀ = 0,1; SR3-crit fija la tasa de cada modo rígido a γ₀ + 2ωᵢ (amortiguamiento crítico), mantiene γ₀ en el resto de direcciones y no añade parámetros. La tasa se aplica al mismo flujo amortiguado exacto de SR2 en ambas sub-etapas A, y el complemento conserva su fricción en la etapa O.

El entrenamiento usó exactamente 532.480.000 tokens de OpenWebText (32.500 pasos × 32 × 512), con la misma semilla (0), corpus y calendario que el resto de la escalera Gen 3, lo que permite una comparación controlada de una sola variable: la regla de amortiguamiento. El estudio está pre-registrado en el repositorio semsimula-paper, con predicciones explícitas (SC1′ a SC5) y su verificación posterior. El autor reporta salud del entrenamiento limpia: 0 activaciones del watchdog, 0 capturas de picos, monitor de fugas SCAF limpio en cada auditoría y norma de gradiente máxima inferior a 2.

## Capacidades

- Generación de texto en inglés: modelo de lenguaje autorregresivo para continuación de texto, evaluado mediante perplejidad en OpenWebText.
- Modelado de lenguaje a nivel de token con integración física determinista, sin mecanismo de atención.
- Inferencia con memoria constante: el coste de memoria no crece con la longitud de la secuencia, a diferencia de la atención cuadrática.
- Reproducibilidad de ablación: sirve como brazo controlado para aislar el efecto del amortiguamiento en la familia semsimula.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.
- Multilingüe: solo inglés.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Investigación sobre alternativas sin atención: el modelo sirve como evidencia empírica de que el amortiguamiento crítico degrada la perplejidad frente al ligero, útil para quien diseñe modelos conservativos de segundo orden.
- Reproducción de estudios pre-registrados: permite replicar la escalera Gen 3 con presupuesto de tokens y semilla fijos (532,48 M tokens, semilla 0) para validar los resultados declarados.
- Ablación de mecanismos en laboratorio: al no añadir parámetros respecto a SR2, aísla limpiamente el efecto de una sola regla de amortiguamiento sobre el rendimiento.
- Docencia y divulgación: ejemplo didáctico de modelo de lenguaje no transformer basado en mecánica lagrangiana y potenciales escalares.
- Experimentos de inferencia con memoria acotada: adecuado para estudiar despliegue con memoria constante en secuencias largas, aunque el contexto evaluado es de 512 tokens.
- Comparación de familias de modelos: referencia para contrastar primer orden (FO-b), segundo orden con amortiguamiento ligero (SR2) y amortiguamiento aprendido (learned ζ(h)) dentro de la misma arquitectura.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), perplejidad de validación en OpenWebText con bloque de 512, media de las tres últimas evaluaciones de 500 pasos:

| Modelo (brazo) | Amortiguamiento del modo más rígido | Perplejidad (settled) | Diferencia vs SR2 |
|---|---|---:|---:|
| SR2 | ligero: γ₀ = 0,1, ratio total ≈ 0,03 | 58,32 | — |
| learned ζ(h) | moderado: ratios ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7 % |
| FO-b | límite sobreamortiguado: sin velocidad | 61,16 | +4,9 % |
| SR3-crit (este modelo) | crítico: ratio total ≈ 1,03 | 63,28 | +8,5 % |

Para este modelo en concreto: perplejidad settled 63,28 (evaluaciones 63,15, 63,48 y 63,23) y mejor valor 61,27 en el paso 31.000. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,3 GB, lo que sugiere que los pesos caben holgadamente en cualquier GPU consumer, pero el autor no publica el recuento de parámetros ni la huella exacta.
- GPU recomendadas: no disponible; por el tamaño del repositorio, una GPU consumer moderna (RTX 3060 o superior) sería suficiente para cargar los pesos.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio de 0,3 GB; sin confirmación oficial.
- Opciones de despliegue: la librería declarada es PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no ser un transformer es improbable que estos motores lo soporten sin adaptación.
- Latencia y throughput: no disponibles. La arquitectura promete memoria constante en inferencia, pero no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia |
|---|---|---|---:|---:|---|
| SR3-crit (este modelo) | Conservativa, 2.º orden, sin atención | no disponible | no disponible | 63,28 | CC BY 4.0 |
| SR2 | Conservativa, 2.º orden, sin atención | no disponible | no disponible | 58,32 | CC BY 4.0 |
| FO-b | Conservativa, 1.er orden, sin atención | no disponible | no disponible | 61,16 | CC BY 4.0 |
| learned ζ(h) | Conservativa, 2.º orden, amortiguamiento aprendido | no disponible | no disponible | 59,29 | CC BY 4.0 |

Los tres comparadores pertenecen a la misma familia semsimula, comparten arquitectura, corpus, calendario y semilla, y difieren solo en la regla de amortiguamiento, por lo que la comparación es de ablación controlada. No se dispone de comparación con transformers de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento inferior al de su modelo base: 8,5 % peor perplejidad que SR2 y 3,6 % peor que el modelo sin inercia FO-b; no debe elegirse frente a SR2 para generación.
- Resultados no verificados: las métricas son declaradas por el autor (verified: false) y no han pasado revisión independiente.
- Solo inglés: no hay soporte multilingüe documentado.
- Contexto limitado en la evaluación: las métricas se obtienen con bloques de 512 tokens; no se documenta una ventana de contexto mayor.
- Riesgo de alucinación: no evaluado; no se publican métricas de factualidad ni de tareas de razonamiento.
- Sesgos: no documentados; el corpus OpenWebText es texto web en inglés con los sesgos habituales de ese tipo de datos.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo es de investigación y no está validado para producción.
- Ecosistema limitado: sin integración con motores de inferencia estándar (vLLM, llama.cpp, Ollama) y sin formatos GGUF ni safetensors declarados.
- Sin datos de tool calling, agentes ni capacidades multimodales; no apto para aplicaciones que requieran esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Modelo base SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante learned ζ(h): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Variante FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Colección position-dependent-damping: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3 (OpenWebText ladder): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Nota de pre-registro (settling and refinement): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Nota de experimentos de refinamiento y gates: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Nota del test de flujo por capa: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
