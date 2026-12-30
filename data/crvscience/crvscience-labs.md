# crvscience/crvscience-labs

## Resumen

`crvscience/crvscience-labs` no es un modelo de lenguaje en el sentido habitual, sino un repositorio de Hugging Face que aloja la documentación y el ecosistema de software de CRV Science Labs. Su pieza central es `bio-suite`, un conjunto de herramientas de línea de comandos escrito en Rust (edición 2021) para bioinformática comparativa: genómica comparada, sistemática molecular, biofísica estructural de ácidos nucleicos y proteínas en 1D/2D/3D, grafos de variación de pangenomas, minería de resistencia antimicrobiana (AMR) y de clústeres biosintéticos (BGC), y genética estadística (`coloc.abf`, `MR-Egger`).

Junto a `bio-suite` se distribuye `RuNIE` (Rust Native Inference Engine), un sintetizador bayesiano de pipelines multi-etapa construido sobre `candle-core` y `rayon`. Según la model card, `RuNIE` implementa un sintetizador de DAG mediante MCMC con templado paralelo y algoritmos genéticos (GA-MCMC) de 4 cadenas, con una etapa 4 de `ModelTest` basada en puertas BIC/AICc/RCFV, y ofrece ejecución en tres modos: nativa, externa e híbrida.

La relevancia del repositorio es de tipo metodológico: declara 38 herramientas nativas calibradas frente a referencia (MAFFT, IQ-TREE 2, PAML, BEAST, HMMER3, ViennaRNA, AMRFinderPlus, entre otras), una aceleración agregada de 23,19 veces, 44 preprints y 84 conjuntos de validación. No obstante, la información disponible no permite verificar ninguno de estos números de forma independiente, y el repositorio no declara pesos de modelo, arquitectura de red neuronal ni datos de entrenamiento en términos de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal con arquitectura de red declarada; el componente de inferencia es `RuNIE` (Rust Native Inference Engine) sobre `candle-core` + `rayon`, con policy de Markov tensorial y GA-MCMC con templado paralelo de 4 cadenas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card está en inglés; el repositorio no declara cobertura lingüística) |
| Licencia | GNU GPL-3.0 (según la insignia de la model card; el campo de licencia del repositorio figura como no disponible) |
| Formato de pesos | no aplica / no disponible: el repositorio contiene código fuente y documentación, no pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

`bio-suite` es un conjunto de 38 módulos ejecutables en Rust nativo y multihilo, sin dependencias externas declaradas, con arneses de comparación (`*-compare`) frente a herramientas públicas de referencia como MAFFT, jModelTest, IQ-TREE 2, ASTRAL, PAML, BEAST, DIAMOND, Minimap2, Prodigal, HMMER3, ViennaRNA, US-align, fpocket, AutoDock Vina, minigraph, AMRFinderPlus, GECCO, MACSE, Biopython y SciPy.

`RuNIE` se describe como un sintetizador de pipelines bayesiano organizado en cuatro etapas, con MCMC de templado paralelo combinado con algoritmos genéticos sobre un DAG, y una etapa final de `ModelTest` con criterios BIC, AICc y RCFV (umbral declarado de 0,050). No se aportan datos de entrenamiento en el sentido de modelos fundacionales: no hay número de tokens, composición de dataset, ni fases de RLHF o DPO, porque el sistema no se presenta como un modelo entrenado con esos procedimientos.

## Capacidades

- Orquestación y síntesis automática de pipelines bioinformáticos multi-etapa mediante `bio-suite runie`, con selección de modelo evolutivo y puerta de validación estadística.
- Alineamiento y filogenia molecular: comparación calibrada con MAFFT, ASTRAL e IQ-TREE 2.
- Genómica comparada y grafos de variación de pangenomas (comparación con minigraph).
- Anotación y minería genómica: predicción de CDS, búsqueda por perfil HMM, detección de genes de resistencia antimicrobiana (AMR) y de clústeres biosintéticos (BGC).
- Biofísica estructural: plegamiento y comparación estructural (US-align), predicción de bolsillos (fpocket), acoplamiento molecular (AutoDock Vina) y estructura de ARN (ViennaRNA).
- Genética estadística: colocación bayesiana (`coloc.abf`) y aleatorización mendeliana con `MR-Egger`.
- Orquestación autónoma de estudios mediante `bio-suite-supervisor`, con bucle de auto-corrección denominado `Super-BLAST`.
- Interfaz gráfica nativa Win32 con 5 pestañas (`bio-suite-supervisor gui` y `runie-align-view`).
- No se declara soporte de tool calling, agentes conversacionales, razonamiento multi-paso en lenguaje natural, visión, audio ni modo de pensamiento con etiquetas think.

## Casos de uso

- Calibración de herramientas bioinformáticas propias: el arnés `*-compare` permite ejecutar la misma tarea con `bio-suite` y con la herramienta de referencia para medir tiempo de ejecución, precisión y estabilidad de los resultados antes de adoptar el pipeline nativo.
- Selección de modelo evolutivo en filogenia: la etapa 4 de `RuNIE` aplica criterios BIC/AICc y un umbral RCFV para descartar modelos de sustitución mal especificados, lo que resulta útil en estudios filogenéticos con matrices de alineamiento heterogéneas.
- Minería de genes de resistencia antimicrobiana en cepas bacterianas: los módulos de anotación y comparación con AMRFinderPlus permiten cribar genomas ensamblados en busca de determinantes de resistencia en un flujo reproducible desde línea de comandos.
- Análisis de pangenomas bacterianos: los grafos de variación construidos con el módulo equivalente a minigraph permiten representar variación estructural entre cepas, algo que un alineamiento de referencia lineal no captura.
- Acoplamiento molecular y cribado de bolsillos: la combinación de fpocket y un motor compatible con AutoDock Vina permite priorizar candidatos en un cribado virtual sin salir del ecosistema Rust.
- Estudios de asociación y colocación bayesiana: `coloc.abf` y `MR-Egger` cubren análisis de aleatorización mendeliana y colocación de señales GWAS en un flujo estadístico reproducible.
- Automatización de estudios con `bio-suite-supervisor`: el orquestador ejecuta experimentos en bucle, detecta fallos y reintenta con variantes del pipeline, lo que reduce la intervención manual en campañas de validación largas.
- Reproducibilidad de resultados: los conjuntos de validación VAL-SET y la validación con doble pasada ciega y SHA-256 apuntan a flujos auditables, útiles en entornos donde se exige trazabilidad de la evidencia computacional.

## Benchmarks y rendimiento

La model card declara una aceleración agregada de 23,19 veces para el conjunto de 38 herramientas nativas frente a las herramientas de referencia, y una matriz de benchmark completo en `docs/TOOL_BENCHMARK_MATRIX.md`. No se proporcionan, en la información disponible, cifras desglosadas por herramienta ni resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros), que además no aplicarían a este tipo de software.

| Metrica declarada | Valor | Fuente |
|---|---|---|
| Herramientas nativas validadas | 38 | Model card (tabla AUTO-FRONTPAGE-STATUS) |
| Aceleracion agregada declarada | 23,19x | Model card |
| Preprints verificados | 44 | Model card |
| Conjuntos de validacion | 84 (VAL-SET-001 a VAL-SET-084) | Model card |
| Controles negativos registrados | 55 | Model card |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica ni está disponible; no se declara ejecución en GPU ni pesos de modelo neuronal.
- GPU recomendadas: no disponible. El proyecto se presenta como Rust nativo multihilo sobre CPU (`rayon`).
- Ejecución en GPU de consumo: no corresponde a este artefacto; no hay inferencia de red neuronal declarada.
- Opciones de despliegue: binarios nativos de línea de comandos (`bio-suite`, `bio-suite-supervisor`, `runie`, `runie-align-view`), con modo de ejecución nativo, externo o híbrido frente a herramientas de terceros.
- Latencia y throughput: no disponible de forma desglosada; solo la cifra agregada de 23,19 veces de aceleración declarada por el autor.

## Comparativa con modelos similares

No aplica en sentido estricto, porque el artefacto no es un modelo de lenguaje sino una suite bioinformática. Se compara con los equivalentes funcionales que el propio proyecto usa como referencia:

| Herramienta | Tipo | Lenguaje / ecosistema | Licencia | Estado en la informacion disponible |
|---|---|---|---|---|
| `bio-suite` (este repositorio) | Suite bioinformatica CLI | Rust 2021 nativo | GNU GPL-3.0 | Declarada, no verificada |
| MAFFT | Alineamiento multiple | C / Perl | GPL / BSD (no confirmado aqui) | Referencia de comparacion |
| IQ-TREE 2 | Filogenia y seleccion de modelo | C++ | GPL-2.0 | Referencia de comparacion |
| HMMER3 | Busqueda por perfiles HMM | C | BSD-3 (no confirmado aqui) | Referencia de comparacion |
| ViennaRNA | Estructura de ARN | C | Licencia propia de la suite | Referencia de comparacion |
| AMRFinderPlus | Deteccion de AMR | Perl / C++ | Dominio publico NCBI | Referencia de comparacion |

No se dispone de datos comparativos de rendimiento desglosados por herramienta ni de terceros independientes que permitan contrastar las cifras declaradas.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 0 likes, creado el 20 de noviembre de 2026 y actualizado el 26 de diciembre de 2026: no hay evidencia pública de uso o revisión por terceros.
- No existe revisión por pares verificable en la información disponible; los 44 preprints se describen como «empíricamente verificados» por el propio autor, no por una entidad independiente.
- La licencia aparece como GNU GPL-3.0 en la model card pero como «no disponible» en el campo de licencia del repositorio; la condición copyleft de GPL-3.0 es restrictiva para su incorporación en productos propietarios.
- La documentación está exhaustivamente auto-promocionada (DOI de Zenodo y Figshare, portal propio), con cifras agregadas sin desglose público en la información disponible.
- No se declaran sesgos, límites de contexto ni cobertura lingüística porque el artefacto no es un modelo de lenguaje generativo.
- Riesgo de alucinación no aplica en el sentido convencional, pero sí existe riesgo de confiar sin réplica independiente en las métricas declaradas.
- La etiqueta del repositorio es únicamente `region:us`; no hay pipeline, idiomas ni metadatos de tarea asignados, lo que sugiere un repositorio de código/documentación más que un modelo alojado.
- Para producción, conviene tratar el repositorio como software científico en fase temprana de adopción y ejecutar sus propios arneses de calibración antes de depender de él en flujos clínicos, regulatorios o de publicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crvscience/crvscience-labs
- Portal del proyecto: https://crvscience.com/labs
- DOI Zenodo: https://doi.org/10.5281/zenodo.23969275
- DOI Figshare: https://doi.org/10.6084/m9.figshare.34919469
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0
- Documentación de arquitectura de RuNIE (referenciada en la model card): `docs/RUNIE_ARCHITECTURE_AND_STUDIES.md`
- Proceso de validación y calibración: `docs/VALIDATION_AND_CALIBRATION_PROCESS.md`
- Matriz de benchmarks de herramientas: `docs/TOOL_BENCHMARK_MATRIX.md`
- Descubrimientos e informes críticos: `docs/DISCOVERIES_AND_CRITICAL_REPORTS.md`
- Guía del supervisor y de la interfaz gráfica: `docs/SUPERVISOR_AND_GUI_GUIDE.md`
- Registro de cambios de RuNIE: `RUNIE_CHANGELOG.md`
