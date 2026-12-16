# abhimanyu12/cellgemma-pairing-qc

## Resumen

LockStep es un adaptador LoRA entrenado sobre el modelo base google/cellgemma-e4b, desarrollado por el usuario abhimanyu12 (equipo liderado por @Abm32) en el marco de la competición White Circle Halo (track ft-gemma). Su propósito es detectar registros de ARN y de proteína de superficie emparejados con la célula equivocada en conjuntos de datos CITE-seq, un problema habitual en flujos de control de calidad de célula única.

El adaptador recibe 128 características de ARN filtradas de una célula (sin genes housekeeping RPL/RPS/MT-, con marcadores inmunitarios canónicos priorizados) y predice los 17 cuartiles de log-ratio centrado (CLR) de anticuerpos por célula. Un revisor puntúa cada unión existente mediante la log-verosimilitud negativa de sus cuartiles observados e inspecciona el 1 % de filas más sospechosas. La versión final publicada corresponde a la revisión v2 (`impute1600-s44-clr-filtered`), que sustituye a la v1 (`log1p`, top-128) y mejora la transferencia entre donantes y entre librerías.

El modelo es relevante porque demuestra que un adaptador LoRA de bajo coste (repo de 0,4 GB) sobre un modelo biológico especializado puede superar a baselines estadísticos clásicos (regresión ridge, regresión logística) en una tarea de auditoría de datos, con 150 de 288 intercambios detectados frente a 135 de la logística y 5 del modelo base CellGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre google/cellgemma-e4b (transformer, detalles internos del base no disponibles) |
| Parametros totales | no disponible (el adaptador ocupa 0,4 GB en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (tarea numérica/científica, no multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería peft) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA aplicado sobre el modelo base google/cellgemma-e4b, entrenado con Halo 1.3.0 (SFT) según la model card. El adaptador se ha entrenado sobre el conjunto de datos abhimanyu12/cellgemma-pairing-qc-data, con la configuración `impute1600-s44-clr-filtered` (`--gene-view filtered --protein-norm clr`). La vista de genes elimina genes housekeeping (RPL/RPS/MT-) y prioriza marcadores inmunitarios canónicos; la normalización de proteína usa log-ratio centrado (CLR) por célula, lo que elimina la dilución de captura de gota y de cocktail de anticuerpos por célula sin estadísticas del lote objetivo y con equivariancia total a permutaciones de filas.

La model card documenta tres semillas de entrenamiento (s42, s43, s44) con resultados reproducibles, así como una verificación con semillas nuevas (101, 202, 303) y un modo de puntuación alternativo (`--score-mode martingale` en `assay.py`) que, sin reentrenamiento, eleva la detección a 143 de 288 intercambios. También se menciona un conjunto de pesos complementario `aoarm/` (Universal Any-Order + Amortized PMI) y una tarea de perturbación nativa evaluada con `regression.py` (KL de 0,0102 nats en Tahoe y 0,0186 nats en K562, con 86,1 % y 89,7 % de acuerdo greedy con el modelo base).

## Capacidades

- Predicción de los 17 cuartiles de CLR de anticuerpos por célula a partir de 128 características de ARN filtradas.
- Puntuación de uniones ARN-proteína existentes mediante log-verosimilitud negativa para priorizar filas sospechosas de intercambio.
- Detección de intercambios plantados en datos CITE-seq con presupuesto de revisión del 1 %.
- Transferencia entre librerías (Next GEM 5′) y entre laboratorios/donantes (GSE161918, 11 donantes nuevos) sin estadísticas del lote objetivo.
- Modo de puntuación alternativo "martingale" sin reentrenamiento.
- Tarea de perturbación nativa (regresión) con bajo drift respecto al modelo base.
- Capacidad de generación de texto heredada del modelo base CellGemma (pipeline text-generation), aunque el adaptador está especializado en la tarea de control de calidad.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles (el adaptador no los declara).

## Casos de uso

- Auditoría de control de calidad en CITE-seq: el adaptador puntúa cada unión ARN-proteína mediante la log-verosimilitud negativa de los cuartiles CLR observados y permite revisar solo el 1 % de filas más sospechosas, reduciendo el coste de revisión manual en experimentos de miles de células.
- Detección de intercambios de etiquetas en flujos de producción: en un pipeline de procesamiento de datos de célula única, el adaptador puede ejecutarse tras la alineación y el recuento para marcar filas candidatas a intercambio antes de publicar la matriz final.
- Validación cruzada entre librerías: gracias a la equivariancia a permutaciones y a la normalización CLR por célula, el adaptador entrenado en una librería 10x 5′ puede aplicarse a datos Next GEM 5′ sin reentrenamiento (371 de 1.062 intercambios detectados en la evaluación documentada).
- Transferencia entre laboratorios: en conjuntos de 11 donantes nuevos de otro laboratorio (GSE161918, 33.242 células), el adaptador detecta 593 de los intercambios plantados en modo raw y 663 en modo ratio, útil para estudios multicéntricos.
- Integración con baselines estadísticos: el adaptador se combina con una regresión ridge sobre ARN completo (configuración `tuned_plus_ridge`) para alcanzar 150 de 288 intercambios en 18 ensayos, por lo que puede desplegarse como componente de un ensemble en herramientas de QC.
- Evaluación de perturbaciones nativas: el script `regression.py` permite medir el drift del adaptador frente al modelo base en tareas de perturbación (Tahoe, K562), útil para validar que el ajuste fino no degrada capacidades del modelo base.
- Investigación en modelos biológicos especializados: el adaptador sirve como referencia reproducible (tres semillas, semillas nuevas, CI documentados) para estudiar cómo el ajuste fino LoRA afecta a tareas de auditoría de datos científicos.

## Benchmarks y rendimiento

Resultados en 18 ensayos con semillas comprometidas antes de ejecutar (717/818/919/1717/1818/1919; 288 intercambios plantados; 17 de 1.652 filas revisadas por ensayo):

| Metodo | Intercambios detectados (de 288) |
|---|---:|
| LockStep (adaptador + ridge) | 150 |
| Logistica de cuartiles (NLL) | 135 |
| Ridge, ARN completo | 132 |
| Este adaptador solo | 131 |
| CellGemma base | 5 |

Resultados en células fuente retenidas (10x PBMC 5′, 1.652 células, 9 ensayos, 144 intercambios plantados):

| Metodo | Val detectados (de 480) | Test detectados (de 144) | AP medio en test | Alertas en datos limpios (de 1.652) |
|---|---:|---:|---:|---:|
| CellGemma base | 3 (0,0127) | 3 | 0,0141 | 30 |
| v1 `log1p` top | 198 (0,4172) | 62 | 0,4307 | 23 |
| Ridge, ARN completo → residuo CLR de proteína | 223 (0,4689) | 67 | 0,4527 | 19 |
| Logística de cuartiles (NLL) sobre vista de ARN emparejada | 211 (0,4435) | 69 | 0,4776 | 17 |
| Este adaptador (`impute1600-s44-clr-filtered`) | 214 (0,4608) | 68 | 0,4832 | 19 |
| Este adaptador + Ridge CLR de ARN completo (ponderado por val) | 232 (0,5141) | 71 | 0,4999 | 17 |
| Companion `aoarm/` | 222 (0,4661) | 67 | 0,4699 | 16 |

Transferencia entre librerías y laboratorios (adaptador congelado, entrenado solo con células fuente):

| Cohorte retenida | v1 `log1p` | Este adaptador | Companion `aoarm/` | Híbrido CellGemma puro |
|---|---:|---:|---:|---:|
| Next GEM 5′ (11.715 células, 1.062 plantados) | 222 raw / 293 ratio (0,2579) | 371 raw / 379 ratio (0,3537); +ridge: 472 (0,4469) | 375 raw / 374 amortized PMI / 376 ratio (0,3558) | 407 (0,3794) |
| GSE161918 (11 donantes nuevos, 33.242 células, 15ch, sin estadísticas objetivo) | 122 (0,0229) | 593 raw / 663 ratio (0,1712); media de 3 semillas 653,3 | 674 raw / 688 2-order / 710 ratio (0,1955) | 715 (0,1844) |

Otros datos de la model card: seis reentrenamientos nuevos dan 142,8 ± 2,8 (adaptador solo 133,8 ± 2,4) frente a unos 130 de los baselines; en 11 donantes nuevos de otro laboratorio (GSE161918) se detectan 849 de 3.006 frente a 601 de ridge; el coste en datos limpios es de 18 de 1.652 células intactas que cruzan el umbral de alerta (1,1 %); el modo martingale detecta 73/144 (AP 0,5060) en semillas canónicas y 70/144 (AP 0,4943) en semillas nuevas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio del adaptador ocupa 0,4 GB y el modelo base google/cellgemma-e4b no detalla su huella en la información proporcionada.
- GPU recomendadas: la model card menciona evaluación "tokenless A100" para el modo martingale, por lo que A100 está validada; no se documentan otras GPU.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se detallan (vLLM, llama.cpp, Ollama o TGI no aparecen en la información); el adaptador se carga con la librería peft sobre el modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LockStep (este adaptador) | no disponible (repo 0,4 GB) | no disponible | 150/288 (adaptador + ridge); 131/288 solo adaptador | Apache 2.0 | Hugging Face (abhimanyu12/cellgemma-pairing-qc) |
| google/cellgemma-e4b (base) | no disponible | no disponible | 5/288 | no disponible en esta ficha | Hugging Face (google/cellgemma-e4b) |
| Regresión logística de cuartiles (baseline) | no disponible | no aplica | 135/288 | no disponible | Baseline estadístico, no es un modelo publicado |
| Ridge sobre ARN completo (baseline) | no disponible | no aplica | 132/288 | no disponible | Baseline estadístico, no es un modelo publicado |
| Companion `aoarm/` (mismo autor) | no disponible | no disponible | 67/144 en test; 674 raw en GSE161918 | no disponible | Incluido en el repositorio del autor (carpeta `aoarm/`) |

## Limitaciones y advertencias

- Los intercambios evaluados son plantados artificialmente, no proceden de ejecuciones reales defectuosas; el rendimiento en datos reales con errores de emparejamiento podría diferir.
- El adaptador solo iguala a los baselines en el donante de entrenamiento; la ganancia principal proviene de la combinación con la regresión ridge, no del adaptador aislado.
- En datos limpios, 18 de 1.652 células intactas cruzan el umbral de alerta (1,1 %), por lo que existe una tasa de falsos positivos no despreciable en el presupuesto de revisión del 1 %.
- La evaluación se centra en datos CITE-seq con 128 características de ARN filtradas y 17 cuartiles CLR de anticuerpos; el adaptador no está diseñado para otras modalidades ni para generación de texto general.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma específicas; al ser una tarea numérica, el riesgo de alucinación textual es bajo pero no evaluado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base google/cellgemma-e4b, no detallada en la información proporcionada.
- El adaptador depende de la versión concreta del modelo base y de la librería peft; cambios en el base o en el pipeline de preprocesado (vista de genes filtrada, normalización CLR) pueden alterar los resultados.
- La model card indica que el adaptador se entrenó con Halo 1.3.0 y que el modo martingale requiere `assay.py`; no se documenta compatibilidad con otros frameworks de inferencia.
- Los resultados de transferencia entre laboratorios (GSE161918) muestran una caída notable respecto al rendimiento en el donante fuente (AP 0,1712 frente a 0,4832), por lo que la generalización fuera de dominio debe validarse caso por caso.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/abhimanyu12/cellgemma-pairing-qc
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Dataset de entrenamiento: https://huggingface.co/datasets/abhimanyu12/cellgemma-pairing-qc-data
- Writeup completo (Space): https://huggingface.co/spaces/abhimanyu12/lockstep
- Visor de informes: https://lockstep-swap-insight.lovable.app
- Repositorio Halo: https://github.com/whitecircle/halo
