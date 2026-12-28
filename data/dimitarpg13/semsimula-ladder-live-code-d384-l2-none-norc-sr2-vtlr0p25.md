# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25

## Resumen
semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25 es un modelo de lenguaje de investigación desarrollado por dimitarpg13 dentro de la familia "semsimula", basado en una arquitectura no transformer sin bloque de atención. Se enmarca en un estudio de ablación ("ladder study") sobre modelos de lenguaje conservativos con potencial escalar y mecánica lagrangiana, entrenado sobre código Python del dataset CodeParrot.

El modelo es un control experimental: parte del baseline SO-CODE (5 canales de contexto, 76.572.109 parámetros) pero entrenado con la tasa de aprendizaje de su potencial V_θ multiplicada por 0,25. Su propósito no es el rendimiento de producción, sino verificar si frenar el aprendizaje de V_θ mitiga el fallo de "pozos muertos" (dead wells) que penalizaba la variante de seis canales, y confirmar si el sexto canal de contexto aporta algo en código.

Es relevante como evidencia negativa: el modelo alcanza una perplejidad de validación de 6,09, un 1,6% peor que el baseline, y su variante hermana de seis canales queda a un nivel similar (5,98), lo que indica que el sexto canal no aporta ganancia en esta tarea. La arquitectura usa un modelo de energía con potencial gaussiano anisotrópico y geometría riemanniana, y se entrenó con 315.392.000 tokens exactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo con potencial escalar, mecanica lagrangiana, espacio de Fock y geometria riemanniana (metricas de Jacobi, geodesicas) |
| Parametros totales | 76.572.109 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (las evaluaciones se hacen con bloque de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (codigo Python) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria declarada: pytorch); no se especifica el formato exacto de pesos |

## Arquitectura y entrenamiento
El modelo pertenece a la familia "semsimula" de "conservative language models": una arquitectura no transformer que sustituye el bloque de atención por un esquema de dinámica lagrangiana (integrada con esquemas tipo BAOAB) sobre un potencial escalar gaussiano anisotrópico. Utiliza "live gradients", cinco canales de contexto (frente a los seis de las variantes XI6) y, según las etiquetas del autor, conceptos de espacio de Fock, cFc, geometría riemanniana con métricas de Jacobi y geodesicas. El número de parámetros (76.572.109) es idéntico al del baseline SO-CODE: el cambio es solo de optimización.

El entrenamiento usó exactamente 315.392.000 tokens (19.250 pasos × 32 × 512) sobre Codeparrot clean de Python, con un schedule WSD de 16.250 pasos y después 3.000 pasos a la tasa mínima. La particularidad de este modelo es que la tasa de aprendizaje de V_θ se escala a ×0,25, con el objetivo de mantener vivos los pozos del potencial. Se pre-registraron cuatro predicciones (VT1–VT4) con probabilidades declaradas, todas confirmadas según el autor. El entrenamiento completó 19.250 pasos en 5,98 h en una sola sesión, sin triggering del watchdog.

## Capacidades
- Generacion de texto condicionada en el dominio de codigo Python (modelo de investigacion, no ajustado para instrucciones).
- Modelado de lenguaje autoregresivo con bloque de 512 tokens en evaluacion.
- Pertenece a una ablacion controlada sobre mecanismos de contexto (5 canales), util para estudiar dinamica de optimizacion de modelos energeticos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles (y codigo), segun el campo language.
- Capacidades especiales: ninguna documentada de vision, audio o modo pensamiento; su interes es arquitectonico (modelo conservativo, no transformer).

## Casos de uso
- Investigacion en alternativas a transformers: permite reproducir y comparar una arquitectura no atencional con presupuesto de tokens y datos emparejados frente al baseline SO-CODE y frente a un GPT-2 de 76 M.
- Estudio de estabilidad de optimizacion: sirve para analizar el efecto de escalar la tasa de aprendizaje de un potencial V_θ sobre perplejidad y salud de los pozos (nearest-well ratio y removal cost).
- Linea base de ablacion en articulos academicos: al compartir semillas, lotes y tokens con SO-CODE y las variantes XI6, permite comparaciones paso a paso pareadas.
- Analisis de perplejidad en codigo Python: evalúa modelado de lenguaje sobre CodeParrot clean (validacion) como proxy de calidad.
- Reproduccion de experimentos pre-registrados: util para grupos que quieran validar hipotesis registradas sobre mecanismos de contexto en modelos energeticos.
- Docencia e investigacion sobre modelos de energia: ejemplo concreto de modelo de lenguaje lagrangiano/q conservativo para ilustrar espacio de Fock y metricas de Jacobi.
- No se recomienda como base para aplicaciones de generacion de codigo en produccion (ver limitaciones).

## Benchmarks y rendimiento
Resultados declarados por el autor en el model-index (perplejidad no verificada):

| Modelo | Canales de contexto | LR de V_θ | Perplejidad (settled) | vs SO-CODE |
|---|---|---|---|---|
| SO-CODE (baseline) | 5 | ×1 | 6,00 | — |
| XI6-CODE (no en el Hub) | 6 | ×1 | 8,55 | +42,6% |
| screen B | 6 | ×0,25 | 5,98 | −0,3% |
| SO-CODE-VTLR (este modelo) | 5 | ×0,25 | 6,09 | +1,6% |
| screen A (unit-norm input) | 6 | ×1 | 5,95 | −0,7% |
| SO-CODE-VTUN (control) | 5 | ×1 | 6,34 | +5,8% |

Perplejidad de validacion de este modelo: 6,0882, media de las evaluaciones de los pasos 18.000, 18.500 y 19.000 (5,96; 6,11; 6,20) sobre los primeros 2M tokens de la validacion de CodeParrot (split a nivel de fichero). Mejor valor: 5,96 en el paso 18.000. Referencia externa citada por el autor: un GPT-2 emparejado sobre los mismos tokens se queda en 4,96.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; con 76,57 M de parametros, un checkpoints en fp16 ocuparia aproximadamente 0,15 GB, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: si, cualquier GPU actual podria alojar los pesos (tamano de repo 0,3 GB), aunque la libreria declarada es pytorch y no hay soporte documentado de runtime optimizado.
- Opciones de despliegue: solo PyTorch (libreria declarada); no disponible informacion sobre vLLM, llama.cpp, Ollama o TGI, y probablemente no son compatibles por ser una arquitectura personalizada no transformer.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (validacion CodeParrot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-CODE-VTLR (este modelo) | 76.572.109 | no disponible (bloque 512 en eval) | 6,09 | CC-BY-4.0 | HF (dimitarpg13) |
| SO-CODE (baseline) | 76.572.109 | no disponible | 6,00 | no disponible | HF (dimitarpg13) |
| screen A / screen B | no disponible | no disponible | 5,95 / 5,98 | no disponible | HF (dimitarpg13) |
| GPT-2 emparejado | no disponible | no disponible | 4,96 | no disponible | no disponible |

Nota: todos los modelos de la familia comparten arquitectura no transformer y presupuesto de 315,392M tokens; el GPT-2 emparejado es la referencia de base del autor.

## Limitaciones y advertencias
- Modelo de investigacion ("research"), no ajustado por instrucciones ni RLHF/DPO; no es adecuado como base de produccion.
- Perplejidad 6,09, peor que su propio baseline (6,00) y que las dos correcciones (5,95 y 5,98); el sexto canal no aporta en codigo.
- Performa peor que un GPT-2 emparejado (4,96) en el mismo corpus, segun datos del autor.
- Solo ingles y codigo Python; no hay soporte multilingue.
- Resultados no verificados (verified: false en el model-index); las metricas proceden del autoinforme del autor.
- Arquitectura no estandar: falta soporte en ecosistemas de inferencia habituales; riesgo de friccion de despliegue.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo no se ha evaluado para uso comercial.
- Riesgo de alucinacion no evaluado; no hay informacion sobre sesgos.
- Las comprobaciones de salud del entrenamiento solo reportan metricas de optimizacion, no calidad de generacion.

## Enlaces
- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtlr0p25
- Baseline SO-CODE: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2
- Screen B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtlr0p25
- Screen A: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-xi6long-sr2-wr3-vtun
- SO-CODE-VTUN: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-sr2-vtun
- Coleccion del estudio: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-dead-wells-in-the-v-bank-6ae5275768c02fe9f540c5a3
- Nota de analisis (Dead wells): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Dead_Wells_in_the_Joint_V_theta_Bank.md
- Nota de pre-registro: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Code_Dead_Wells_and_Screens.md
- Costes de eliminacion de acoplamiento: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/Coupling_Removal_Costs_CD.md#n-removal-cost
