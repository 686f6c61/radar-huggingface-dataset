# Asimo/ARBITER-MS

## Resumen

ARBITER-MS (*Arbitrated Retrieval and Open-Set Identification for Mass Spectrometry*) es un pipeline de aprendizaje automatico desarrollado por el autor Asimo (repositorio GitHub `DrHB/ARBITER-MS`) para la identificacion de moleculas pequenas a partir de espectros de masas en tandem (LC-MS/MS). El modelo aborda dos tareas complementarias: la ordenacion de candidatos estructurales (ranking) y la deteccion de referencias ausentes (open-set / missing-reference detection) en metabolomica. No es un modelo de lenguaje, sino un conjunto de checkpoints de PyTorch que combinan redes neuronales de grafos, puntuacion de escisiones quimicas y simulacion de fragmentacion.

El pipeline integra cuatro modulos: `MatryoMS-GINE` (embeddings espectro-molecula multi-prefijo, 40,7 M de parametros), `SubFormDuel` (puntuacion de escisiones con tolerancias multiples de 5, 12 y 25 ppm, 206 K parametros), `SpecSet` (arbitro de conjunto Peak x Candidate, 747 K parametros, con variantes para las pistas "mass" y "formula") y el simulador de fragmentacion `PathDAG + IsoCL` con reranking `CEMix`, cargado desde el repositorio companion `Asimo/PathDAG`. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache-2.0.

Su relevancia radica en que mejora de forma sustancial el rendimiento de los metodos de recuperacion previos en el benchmark MassSpecGym v1.5: alcanza un 49,28 % de Mass Hit@1 y un 63,46 % de Mass Hit@5 en recuperacion cerrada, frente al 15,52 % del recuperador de embeddings aislado, y aporta deteccion open-set calibrada mediante adaptacion de prevalencia (SAERENS-EM) sobre cohortes no etiquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: GNN (`MatryoMS-GINE`), scorer de escisiones (`SubFormDuel`), simulador de fragmentacion (`PathDAG + IsoCL`) y arbitro de conjunto (`SpecSet`) |
| Parametros totales | 40.708.875 (`MatryoMS-GINE`) + 206.669 (`SubFormDuel`) + 747.253 (`SpecSet`, una variante por pista) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada como lista de picos m/z e intensidades) |
| Tipos de cuantizacion | no disponible; checkpoints en fp16 (almacenamiento de tabla vectorial calculado en fp16) |
| Idiomas soportados | no disponibles (modelo de dominio cientifico, sin interfaz de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), con `config.json` que incluye hiperparametros, normalizacion, parametros de Platt y SHA-256 |

## Arquitectura y entrenamiento

ARBITER-MS es un pipeline de cuatro etapas sobre espectros LC-MS/MS. `MatryoMS-GINE` produce embeddings espectro-molecula multi-prefijo de 512 dimensiones (y una variante standalone de 32 dimensiones para recuperacion a gran escala). `SubFormDuel` puntua escisiones quimicas con tolerancias multiples `[5, 12, 25] ppm` sobre los candidatos recuperados. A continuacion, el simulador companion `PathDAG v2 + IsoCL` con reranking `CEMix` genera espectros simulados a cinco energias de fragmentacion, y `SpecSet` actua como arbitro bidimensional Peak x Candidate sobre iones fragmentados observados y predichos-no-observados. El checkpoint de `MatryoMS-GINE` corresponde al paso 7.000 (mejor validacion); `SubFormDuel` usa un checkpoint SWA (Stochastic Weight Averaging); `SpecSet` se distribuye en dos variantes, "mass" y "formula", cada una con normalizacion y parametros de Platt congelados del conjunto de desarrollo.

El entrenamiento se evalua en MassSpecGym v1.5 (`MCES >= 10`, `n = 17.556`, `|C| <= 256`). La recuperacion cerrada se realiza sobre 91,05 M de estructuras; la tabla vectorial de 512 dimensiones ocuparia 93,24 GB frente a 5,83 GB en la variante de 32 dimensiones. Para la deteccion open-set se retiran 1.498 grupos `InChIKey[:14]` retenidos frente a 1.499 presentes (0 claves compartidas) y se aplica adaptacion de prevalencia por EM de Saerens sobre 180 cohortes de test no etiquetadas. No se han publicado detalles sobre el numero total de tokens o composicion del dataset de entrenamiento en la informacion disponible.

## Capacidades

- Ordenacion de candidatos estructurales (ranking) a partir de picos m/z e intensidades, precursor m/z, energia de colision (CE), aducto e instrumento.
- Deteccion open-set de referencias ausentes (`p_absent`, `p_absent_platt`) con calibracion de Platt congelada y adaptacion de prevalencia por EM de Saerens.
- Puntuacion de escisiones quimicas con tolerancias multiples de 5, 12 y 25 ppm.
- Simulacion de espectros de fragmentacion a cinco energias mediante `PathDAG + IsoCL` con reranking `CEMix`.
- Soporte de dos pistas de evaluacion: "mass" (masa) y "formula" (formula molecular).
- Interfaz Python (`ARBITERPipeline.from_pretrained`) y CLI (`arbiter-rank`).
- No soporta generacion de texto, codigo, vision, audio, tool calling ni agentes conversacionales.

## Casos de uso

- Identificacion de metabolitos en estudios de metabolomica no dirigida: el pipeline ordena candidatos estructurales a partir de espectros LC-MS/MS y detecta cuando la molecula no esta en la biblioteca de referencia, permitiendo priorizar compuestos para sintesis o aislamiento experimental.
- Analisis de muestras con bibliotecas incompletas: la deteccion open-set (`p_absent_platt`) con adaptacion SAERENS-EM permite estimar la prevalencia real de compuestos ausentes en cohortes no etiquetadas, util en estudios donde la biblioteca de referencia no cubre toda la diversidad quimica.
- Control de calidad en pipelines de espectrometria de masas: la puntuacion de escisiones con tolerancias de 5, 12 y 25 ppm permite filtrar asignaciones fragiles y detectar picos anomalos antes de la anotacion final.
- Priorizacion de candidatos en cribado de alto rendimiento: la variante standalone de 32 dimensiones de `MatryoMS-GINE` ocupa 5,83 GB para 91,05 M de estructuras (frente a 93,24 GB a 512 dimensiones), lo que la hace viable para recuperacion a gran escala en entornos con memoria limitada.
- Validacion cruzada de simuladores de fragmentacion: el modulo `PathDAG + IsoCL` permite comparar espectros simulados a cinco energias con espectros observados para evaluar la fidelidad de los modelos de fragmentacion.
- Integracion en flujos de anotacion automatica: la CLI `arbiter-rank` permite invocar el pipeline desde scripts de procesamiento por lotes, con parametros explicitos de CE, aducto e instrumento (por ejemplo Orbitrap).
- Investigacion en quimica analitica: los checkpoints y el codigo asociados permiten reproducir los resultados del benchmark MassSpecGym v1.5 y extender el pipeline a nuevas pistas de evaluacion.

## Benchmarks y rendimiento

MassSpecGym v1.5 (`MCES >= 10`, `n = 17.556`, `|C| <= 256`), recuperacion cerrada:

| Metodo | Mass Hit@1 | Mass Hit@5 | Mass MCES@1 | Formula Hit@1 | Formula Hit@5 | Formula MCES@1 |
|---|---:|---:|---:|---:|---:|---:|
| `JESTR` (reportado por el autor) | 15,13 % | 36,75 % | -- | 11,85 % | 32,95 % | -- |
| `MSAlign` | 16,24 % | -- | -- | -- | -- | -- |
| `MIST 4M-aug + MIST-CF` | 32,14 % | -- | -- | 40,31 % | 58,87 % | -- |
| `ICEBERG 2.0 w/ CF` | -- | -- | -- | 36,18 % | -- | -- |
| `GLACIER w/ CF` | -- | -- | -- | 39,47 % | -- | -- |
| Embedding retrieval (`MatryoMS-GINE`, d=512) | 15,52 % | 37,59 % | 17,06 | 12,17 % | 29,45 % | 11,18 |
| + cleavage scoring (`SubFormDuel`, Top-48) | 34,11 % | 55,72 % | 13,17 | 22,90 % | 44,81 % | 8,86 |
| + simulated spectra (`PathDAG + IsoCL`, Top-16) | 44,63 % | 61,55 % | 11,00 | 31,44 % | 51,77 % | 7,27 |
| + `SpecSet` (`ARBITER-MS`, Top-16) | 49,28 % | 63,46 % | 9,30 | 35,76 % | 53,95 % | 6,15 |

La variante standalone de 32 dimensiones de `MatryoMS-GINE` alcanza un 15,58 % de Mass Hit@1 y un 64,97 % de Hit@20. La tabla de deteccion open-set (AUROC, FPR@95, EM MAE por cohorte) aparece truncada en la model card y no se dispone de sus valores completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,2 GB de pesos, por lo que el checkpoint completo cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponibles; al tratarse de un pipeline de inferencia sobre grafos y simulacion, no requiere GPUs de gama alta como A100 o H100, aunque no se especifican requisitos minimos.
- Cabe en GPU consumer: si, dado el tamano del repositorio (0,2 GB); no se indican modelos concretos.
- Opciones de despliegue: Python con PyTorch 2.2+ y Python 3.10+; CLI `arbiter-rank`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mass Hit@1 (MassSpecGym v1.5) | Formula Hit@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `ARBITER-MS` | ~41,7 M (suma de modulos) | no aplica | 49,28 % | 35,76 % | Apache-2.0 | Hugging Face + GitHub |
| `MIST 4M-aug + MIST-CF` | no disponible | no aplica | 32,14 % | 40,31 % | no disponible | no disponible |
| `JESTR` | no disponible | no aplica | 15,13 % | 11,85 % | no disponible | no disponible |
| `MSAlign` | no disponible | no aplica | 16,24 % | no disponible | no disponible | no disponible |
| `ICEBERG 2.0 w/ CF` | no disponible | no aplica | no disponible | 36,18 % | no disponible | no disponible |
| `GLACIER w/ CF` | no disponible | no aplica | no disponible | 39,47 % | no disponible | no disponible |

`ARBITER-MS` lidera en Mass Hit@1 y Mass Hit@5, mientras que `MIST 4M-aug + MIST-CF` mantiene la mejor Formula Hit@1 (40,31 %) y Formula Hit@5 (58,87 %) del conjunto comparado.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de dominio cientifico, su rendimiento depende de la cobertura de la biblioteca de estructuras (91,05 M) y de la representatividad de MassSpecGym v1.5.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es la asignacion erronea de candidatos cuando la molecula real no esta en la biblioteca, mitigado parcialmente por la deteccion open-set.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural. La evaluacion se limita a espectros LC-MS/MS con condiciones especificadas (CE, aducto, instrumento).
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el simulador companion `Asimo/PathDAG` se carga desde otro repositorio y puede tener condiciones propias.
- Caveats para produccion: la tabla de deteccion open-set de la model card esta truncada; los parametros de Platt estan congelados del conjunto de desarrollo y la adaptacion SAERENS-EM requiere cohortes no etiquetadas; el checkpoint de `MatryoMS-GINE` corresponde al paso 7.000 y no se detalla la composicion del dataset de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Asimo/ARBITER-MS
- Codigo y CLI: https://github.com/DrHB/ARBITER-MS
- Manuscrito (PDF): https://github.com/DrHB/ARBITER-MS/blob/main/paper/ARBITER-MS.pdf
- Simulador companion en Hugging Face: https://huggingface.co/Asimo/PathDAG
- Codigo del simulador: https://github.com/DrHB/PathDAG
- Manuscrito del simulador: https://github.com/DrHB/PathDAG/blob/main/paper/PathDAG.pdf
- PyTorch: https://pytorch.org/
