# dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3

## Resumen

`semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3` es un modelo de lenguaje de investigación desarrollado por el usuario de Hugging Face `dimitarpg13`, perteneciente a la familia SemSimula. No es un transformer: se trata de un modelo de lenguaje conservativo basado en mecánica lagrangiana y potencial escalar, donde cada token se integra como una partícula amortiguada. La variante concreta de esta ficha, denominada SR3-crit, aplica amortiguación crítica a los modos rígidos del potencial, manteniendo la velocidad entre capas y sin añadir parámetros nuevos.

El modelo forma parte de un estudio de ablación pre-registrado (ladder study) sobre OpenWebText, con un presupuesto de entrenamiento fijo de 532.480.000 tokens (32.500 pasos × 32 × 512) y semilla 0. Su relevancia es metodológica: sirve para aislar el papel de la oscilación de los modos rígidos en el rendimiento de los modelos de segunda orden de la familia, comparándolo con variantes de amortiguación ligera (SR2), aprendida (`learned ζ(h)`) y sobreamortiguada (FO-b).

El resultado principal es negativo para esta variante: la amortiguación crítica empeora la perplejidad de validación en un 8,5% respecto a SR2 (63,28 frente a 58,32), lo que sugiere que la ganancia del modelo de segunda orden procede de la oscilación de sus modos rígidos y no de la inercia en sí. El repositorio ocupa 0,3 GB y la arquitectura tiene dimensión d384 con 2 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atención; modelo de lenguaje conservativo de segunda orden con potencial escalar lagrangiano y flujo amortiguado exacto (etiquetas: conservative-language-model, energy-based-model, physics-informed, riemannian-geometry) |
| Parametros totales | No disponible (el repositorio ocupa 0,3 GB; la model card indica que esta variante no añade parámetros respecto a SR2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan con bloque de 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Pesos PyTorch (libreria: pytorch) |

## Arquitectura y entrenamiento

La arquitectura se describe como un modelo de lenguaje conservativo de segunda orden: en lugar de bloques de atención, integra cada token como una partícula con potencial escalar, usando mecánica lagrangiana y flujo amortiguado. La variante SR3-crit fija la tasa de amortiguación de cada modo rígido a γ₀ + 2ωᵢ (amortiguación crítica sobre la tasa base γ₀ = 0,1), de modo que el modo se asienta en su pozo sin sobreoscilación. La velocidad entre capas se conserva, las direcciones fuera de los modos rígidos mantienen γ₀, y la tasa se introduce en el mismo flujo amortiguado exacto que usa SR2 en ambas sub-etapas A, con la fricción del complemento en el paso O. La model card indica que el interruptor se verificó antes de la ejecución: apagado es idéntico bit a bit a SR2.

El entrenamiento se realizó sobre OpenWebText con exactamente 532.480.000 tokens (32.500 pasos × 32 × 512), el presupuesto y calendario de la escalera Gen 3, con semilla 0. El estudio está pre-registrado en el repositorio `semsimula-paper` (nota `SR_Series_Settling_and_Refinement.md`). El estado de salud del entrenamiento reportado es: 0 activaciones de watchdog, 0 capturas de picos, monitor de fuga SCAF limpio en cada auditoría y norma de gradiente máxima inferior a 2. No se mencionan RLHF, DPO ni datos adicionales de alineación.

## Capacidades

- Generación de texto en inglés mediante el pipeline `text-generation`.
- Modelado de lenguaje autorregresivo evaluado con perplejidad sobre OpenWebText (bloque de 512 tokens).
- Integración numérica de dinámica de partículas amortiguadas con potencial anisotrópico gaussiano (etiquetas: anisotropic-gaussian-potential, fock-space, parflm, baoab, cfc).
- Amortiguación dependiente de la posición (position-dependent-damping) y estudio de ablación de mecanismos (mechanism-ablation).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas no transformer: el modelo sirve como punto de comparación controlado en estudios sobre modelos de lenguaje basados en física (energía, lagrangianos, potenciales escalares), permitiendo medir el efecto de la amortiguación crítica frente a la ligera con el mismo presupuesto de tokens y semilla.
- Reproducción de ablaciones pre-registradas: al estar el protocolo documentado en `SR_Series_Settling_and_Refinement.md` y fijado el presupuesto en 532.480.000 tokens, se puede replicar el experimento y verificar los criterios SC1′–SC5 y Gate 1.
- Evaluación de perplejidad en OpenWebText: útil como referencia de línea base para medir el impacto de cambiar el esquema de amortiguación en modelos de segunda orden de la familia SemSimula.
- Estudio de estabilidad numérica de integradores: las etiquetas `baoab` y `cfc` apuntan a integradores de dinámica molecular; el modelo permite estudiar el comportamiento de los modos rígidos bajo distintos regímenes de amortiguación.
- Docencia y divulgación sobre modelos de lenguaje alternativos a la atención: la arquitectura sin bloque de atención y con formulación lagrangiana es un caso didáctico concreto para explicar modelos basados en energía.
- Análisis de la relación entre oscilación e inercia: comparando SR2, `learned ζ(h)`, FO-b y SR3-crit se puede caracterizar empíricamente qué componente del modelo de segunda orden aporta la ganancia de perplejidad.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados externamente):

| Modelo | Amortiguación del modo rígido típico | Perplejidad asentada (OpenWebText, bloque 512) | Diferencia frente a SR2 |
|---|---|---:|---:|
| SR2 | Ligera: γ₀ = 0,1, ratio total ≈ 0,03 | 58,32 | — |
| learned ζ(h) | Moderada: ratios ≈ 0,59 (capa 0) y 0,39 (capa 1) | 59,29 | +1,7% |
| FO-b | Sobreamortiguada: sin velocidad en ninguna dirección | 61,16 | +4,9% |
| SR3-crit (este modelo) | Crítica: ratio total ≈ 1,03 | 63,28 | +8,5% |

Para SR3-crit, la perplejidad asentada de 63,28 es la media de las tres últimas evaluaciones (63,15; 63,48; 63,23); la mejor perplejidad fue 61,27 en el paso 31.000. Los cuatro modelos comparten arquitectura, corpus, calendario y semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,3 GB, lo que sugiere que los pesos caben en GPU de consumo, pero no se publica el desglose por cuantización).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tamaño del repositorio (0,3 GB) es plausible en tarjetas consumer, aunque no hay confirmación del autor.
- Opciones de despliegue: librería PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al no ser un transformer estándar, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | Contexto | Perplejidad OpenWebText (bloque 512) | Licencia |
|---|---|---|---|---|---|
| SR2 | SemSimula Gen 3 | No disponible | No disponible | 58,32 | CC-BY-4.0 |
| learned ζ(h) | SemSimula Gen 3 | No disponible | No disponible | 59,29 | CC-BY-4.0 |
| FO-b | SemSimula Gen 3 | No disponible | No disponible | 61,16 | CC-BY-4.0 |
| SR3-crit (este modelo) | SemSimula Gen 3 | No disponible | No disponible | 63,28 | CC-BY-4.0 |

No se dispone de comparación con modelos transformer de tamaño equivalente en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento negativo en su eje de ablación: la amortiguación crítica empeora la perplejidad un 8,5% respecto a SR2 y queda por detrás incluso de FO-b (sin inercia), por lo que no es la variante recomendada de la familia.
- Entrenamiento limitado a 532.480.000 tokens y 32.500 pasos, con una arquitectura de solo 2 capas y dimensión d384; no está pensado para producción general.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación y sesgos: no disponible; el autor no publica evaluaciones de seguridad, sesgo ni tasas de alucinación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no se documentan términos adicionales de uso responsable.
- Resultados de benchmarks no verificados (`verified: false` en el model-index); las cifras provienen del propio autor.
- Arquitectura no transformer sin bloque de atención: la compatibilidad con ecosistemas de inferencia estándar (vLLM, TGI, llama.cpp) no está confirmada.
- Modelo de investigación con 684 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-sr3
- Modelo de referencia SR2: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2
- Variante learned ζ(h): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-gzh
- Variante FO-b: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc-sr2-fob
- Colección position-dependent-damping: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-position-dependent-damping-6ada61f0754754e2f2deae3c
- Colección Gen 3 (cfc, baoab, live gradients): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Colección first-vs-second-order: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-first-vs-second-order-6ad7681596d9a670c268b524
- Repositorio del paper: https://github.com/dimitarpg13/semsimula-paper
- Nota de pre-registro SR_Series_Settling_and_Refinement.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/SR_Series_Settling_and_Refinement.md
- Nota Refinement_Experiments_and_Variable_Step_Training.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Refinement_Experiments_and_Variable_Step_Training.md
- Nota The_Per_Layer_Flow_Test.md: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/The_Per_Layer_Flow_Test.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
