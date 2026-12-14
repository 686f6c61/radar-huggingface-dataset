# crvscience/crvscience-labs

## Resumen

`crvscience/crvscience-labs` es un repositorio de Hugging Face asociado al proyecto CRV Science Labs, no un modelo de lenguaje en el sentido convencional. El contenido alojado corresponde a `bio-suite`, una colección de herramientas de línea de comandos escritas en Rust (edición 2021, GPL-3.0) orientadas a genómica comparativa, sistemática molecular, biofísica estructural de ácidos nucleicos y proteínas, grafos de variación de pangenoma, minería de resistencia antimicrobiana (AMR) y clusters de genes biosintéticos (BGC), genética estadística y síntesis de pipelines bayesianos. El autor del repositorio es el usuario `crvscience`.

El componente más relevante desde el punto de vista de inferencia es `RuNIE` (Rust Native Inference Engine), descrito en la model card como un sintetizador de pipelines bayesianos que combina `candle-core` con `rayon` para ejecutar un MCMC con templado paralelo (Parallel-Tempering GA-MCMC) de 4 cadenas sobre un DAG de etapas de análisis. La versión referenciada en el texto es v2.0.12 (con menciones a v2.0.26 en los badges), e incluye una etapa `ModelTest` con criterios BIC, AICc y RCFV ≤ 0.050 como puerta de validación.

El repositorio no declara pipeline, licencia en el campo estructurado de Hugging Face, idiomas ni parámetros de modelo. La información disponible lo sitúa como un proyecto de software científico y de infraestructura de inferencia bayesiana, no como un modelo generativo con pesos publicados. Por ello, varias de las filas de especificaciones técnicas no pueden completarse con datos verificables y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal con arquitectura de transformer; `RuNIE` es un motor de inferencia bayesiana (Parallel-Tempering GA-MCMC de 4 cadenas sobre DAG) implementado en Rust con `candle-core` y `rayon` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | GPL-3.0 (indicada en la model card mediante badge; el campo estructurado de Hugging Face figura como no disponible) |
| Formato de pesos | no disponible (el repositorio contiene código Rust y documentación, no pesos de modelo) |

## Arquitectura y entrenamiento

El repositorio describe `bio-suite` como un conjunto de 38 herramientas nativas en Rust con una aceleración reportada de 23,19× frente a herramientas de referencia, calibradas cara a cara contra `MAFFT`, `jModelTest`, `IQ-TREE 2`, `ASTRAL`, `PAML`, `BEAST`, `DIAMOND`, `Minimap2`, `Prodigal`, `HMMER3`, `ViennaRNA`, `US-align`, `fpocket`, `AutoDock Vina`, `minigraph`, `AMRFinderPlus`, `GECCO`, `MACSE`, `Biopython` y `SciPy`. Cada módulo se ejecuta en Rust multihilo nativo e incluye arneses de calibración (`*-compare`) contra la herramienta pública correspondiente.

`RuNIE` se presenta como un sintetizador de pipelines bayesianos con cuatro cadenas de templado paralelo, una política de Markov tensorial sobre `candle-core`, una etapa `ModelTest` (etapa 4) que aplica BIC, AICc y RCFV ≤ 0.050 como filtro, y modos de ejecución nativo, externo e híbrido. El texto menciona un bucle de investigación por generaciones (4-Generation Step-Up Investigation Loop) y comparaciones de log-verosimilitud de pipelines representativos (Best, Nearest-Best, Medium, Rejected). No se especifican datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el artefacto no es un modelo entrenado con esos procedimientos.

## Capacidades

- Ejecución de pipelines de genómica comparativa y sistemática molecular en Rust nativo multihilo.
- Biofísica estructural 1D/2D/3D de ácidos nucleicos y proteínas.
- Construcción y análisis de grafos de variación de pangenoma.
- Minería de resistencia antimicrobiana (AMR) y de clusters de genes biosintéticos (BGC).
- Genética estadística: `coloc.abf` y `MR-Egger`.
- Síntesis de pipelines bayesianos multi-etapa mediante `RuNIE` con templado paralelo y puerta `ModelTest`.
- Orquestación autónoma de estudios mediante `bio-suite-supervisor` y bucle de auto-reparación `Super-BLAST`.
- Interfaz gráfica de escritorio nativa Win32 de 5 pestañas (`bio-suite-supervisor gui` y `runie-align-view`).
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Alineamiento múltiple de secuencias a gran escala: sustituir `MAFFT` por el módulo nativo de `bio-suite` en pipelines de genómica comparativa, aprovechando la aceleración reportada y los arneses `*-compare` para validar la equivalencia de resultados.
- Selección de modelo evolutivo: usar la etapa `ModelTest` de `RuNIE` con BIC/AICc/RCFV ≤ 0.050 para elegir el modelo de sustitución antes de un análisis filogenético con `IQ-TREE 2` o `PAML`.
- Inferencia filogenética bayesiana: emplear el MCMC con templado paralelo de 4 cadenas para explorar el espacio de pipelines y comparar log-verosimilitudes entre configuraciones (Best, Nearest-Best, Medium, Rejected).
- Vigilancia de resistencia antimicrobiana: ejecutar el módulo AMR calibrado contra `AMRFinderPlus` sobre genomas bacterianos para detectar genes de resistencia en estudios de salud pública.
- Descubrimiento de clusters biosintéticos: aplicar el módulo BGC calibrado contra `GECCO` para identificar rutas secundarias en genomas microbianos.
- Genética estadística tras GWAS: ejecutar `coloc.abf` y `MR-Egger` en Rust para análisis de colocalización y aleatorización mendeliana con menor dependencia de SciPy o Biopython.
- Acoplamiento molecular y farmacóforos: usar los módulos calibrados contra `AutoDock Vina`, `fpocket` y `US-align` en cribados virtuales y comparación estructural.
- Orquestación reproducible de estudios: lanzar `bio-suite-supervisor` para ejecutar estudios multi-etapa con validación ciega SHA-256 de doble pasada y controles negativos registrados.

## Benchmarks y rendimiento

La model card reporta una aceleración agregada de 23,19× frente a herramientas de referencia y una matriz de calibración de 38 herramientas, pero no incluye en el texto proporcionado una tabla con resultados numéricos por herramienta (tiempos, precisión, sensibilidad). Los datos completos se remiten a `docs/tool_benchmark_matrix.md`, no incluido en la información disponible.

No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto es software de CPU (Rust nativo multihilo), no un modelo con pesos en GPU.
- GPU recomendadas: no disponibles; `candle-core` puede ejecutarse en CPU y, según configuración, en aceleradores, pero la model card no detalla requisitos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: binarios Rust de `bio-suite`, `bio-suite-supervisor` y `runie-align-view`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se indica la cifra agregada de 23,19× de aceleración; no se aportan medidas por herramienta.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|
| `crvscience/crvscience-labs` (`bio-suite` + `RuNIE`) | Toolkit bioinformático en Rust + motor bayesiano | GPL-3.0 | 38 herramientas nativas y síntesis de pipelines | Hugging Face, Zenodo, Figshare, portal propio |
| `MAFFT` | Alineador de secuencias | BSD (según distribución) | Alineamiento múltiple | Ampliamente distribuido |
| `IQ-TREE 2` | Filogenética de máxima verosimilitud | GPL-2.0 | Inferencia filogenética | Distribución estándar |
| `AMRFinderPlus` | Detección de AMR | Dominio público (NCBI) | Anotación de resistencia | Distribución NCBI |

La comparación se limita a las herramientas de referencia citadas en la model card; no se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje con pesos; no debe evaluarse como tal ni usarse para generación de texto.
- El campo de licencia estructurado de Hugging Face figura como no disponible; la GPL-3.0 solo aparece en la model card y debe verificarse antes de uso comercial.
- No se declaran idiomas soportados ni pipeline en los metadatos de Hugging Face.
- Las cifras de aceleración (23,19×) y el número de herramientas (38) provienen de la propia model card y no se han verificado de forma independiente en la información disponible.
- El proyecto referencia 36 preprints y 74–75 conjuntos de validación, pero no se aportan enlaces directos a los artefactos en el texto proporcionado.
- Riesgo de dependencia de un único autor y de un ecosistema propio (`RuNIE`, `bio-suite-supervisor`), con posible menor soporte comunitario que herramientas consolidadas como `MAFFT` o `IQ-TREE 2`.
- No se documentan sesgos, alucinaciones ni limitaciones de contexto por no tratarse de un modelo generativo.
- Para producción, conviene auditar la reproducibilidad de los pipelines y la validez de los controles negativos antes de sustituir herramientas de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/crvscience/crvscience-labs
- Portal CRV Science Labs: https://crvscience.com/labs
- DOI Zenodo: https://doi.org/10.5281/zenodo.23969275
- DOI Figshare: https://doi.org/10.6084/m9.figshare.34919469
- Documentación de arquitectura RuNIE: `docs/RUNIE_ARCHITECTURE_AND_STUDIES.md`
- Proceso de validación y calibración: `docs/validation_and_calibration_process.md`
- Matriz de benchmarks de herramientas: `docs/tool_benchmark_matrix.md`
- Índice de descubrimientos y preprints: `docs/DISCOVERIES_AND_CRITICAL_REPORTS.md`
- Guía de supervisor y GUI: `docs/SUPERVISOR_AND_GUI_GUIDE.md`
- Changelog de RuNIE: `RUNIE_CHANGELOG.md`
- Licencia GPL-3.0: https://www.gnu.org/licenses/gpl-3.0
