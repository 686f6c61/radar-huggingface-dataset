# crvscience/crvscience-causal-atlas

## Resumen

Causal Atlas (versión 0.2.0) es una aplicación de escritorio, interfaz de terminal y CLI escrita en Rust para el análisis de rutas biológicas causales, reguladores upstream, redes mecanicistas y firmas de perturbación. No se trata de un modelo de lenguaje ni de una red neuronal: es una herramienta de bioinformática que implementa cinco motores de inferencia causal sobre datos biomédicos de fuentes abiertas. La desarrolla el autor independiente "crvscience" bajo un enfoque de implementación limpia ("clean-room") a partir de publicaciones revisadas por pares.

El proyecto se distribuye a través de Hugging Face como repositorio de artefactos, pero su naturaleza es la de un binario de software con motor de caché SQLite 3 en modo WAL, no la de un modelo con pesos entrenados. Implementa métodos estadísticos como el enriquecimiento de Fisher con corrección de Benjamini-Hochberg, los Z-scores de activación de Krämer et al. (2014) y el análisis de conectividad de firmas CMap/L1000 mediante Kolmogorov-Smirnov.

Su relevancia radica en ofrecer una alternativa autocontenida, sin dependencias de runtime externas (ni R, ni Python, ni Java, ni OpenSSL), para flujos de trabajo de biología de sistemas. Al no ser un modelo de IA, las secciones de arquitectura neuronal, benchmarks de lenguaje y requisitos de GPU no aplican en el sentido habitual; se documentan a continuación sus equivalentes técnicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación nativa en Rust con cinco motores de inferencia estadística (no es un modelo neuronal) |
| Parametros totales | no disponible (no aplica; no hay pesos de modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (interfaz presumiblemente en inglés; no se especifica) |
| Licencia | no disponible (la model card no la declara) |
| Formato de pesos | no aplica; se distribuye como código fuente/binario Rust y base de datos SQLite 3 WAL |
| Dependencias de runtime | Ninguna externa: SQLite 3 embebido, TLS en Rust puro (`ureq` + `rustls`), descompresión `.zip`/`.gz` en Rust puro |
| Garantías de seguridad de memoria | `#![forbid(unsafe_code)]` en `ca-core`, `ca-streams` y módulos de UI/exportación de `ca-app` |
| Backend gráfico | `wgpu` (renderizado nativo, capturas offscreen de 1600x1000) |
| Almacenamiento | SQLite 3 en modo WAL, embebido vía `rusqlite` con feature `bundled` |

## Arquitectura y entrenamiento

No existe entrenamiento de modelo. La "arquitectura" es una aplicación Rust organizada en crates (`ca-core`, `ca-streams`, `ca-app`) que implementa cinco motores de inferencia causal más un módulo de estadística de cola de alta precisión. El motor `canonical.rs` realiza enriquecimiento de rutas mediante test exacto de Fisher de cola derecha con corrección FDR de Benjamini-Hochberg sobre el total de rutas testadas `m`, combinado con Z-score de activación con signo y propagación iterativa del Molecule Activity Predictor. El motor `ura.rs` implementa los Z-scores de activación de Krämer et al. (2014) con ajuste por asimetría, excluyendo miembros sin dirección (`Ambiguous` o `expected_dir == 0`) de numeradores y denominadores, y construye redes mecanicistas por triángulos transitivos.

El motor `cna.rs` realiza búsqueda de caminos más cortos acotada (`K = 1..=3`) sobre aristas de señalización (`E_a`) y transcripcionales (`E_t`), con p-valores de permutación Monte Carlo muestreados mediante barajado parcial de Fisher-Yates insesgado y binning de grado de entrada en `log2`. El motor `dea.rs` calcula enriquecimiento con signo de Gene Ontology y Open Targets, representado como TreeMap jerárquico y puenteado con objetivos URA en cascadas de Regulator Effects de tres niveles. El motor `perturb.rs` aplica enriquecimiento CMap/L1000 de dos muestras con Kolmogorov-Smirnov con signo sobre rangos `log2FC` descendentes finitos, con guardas explícitas para `NaN`/`Inf`, clasificando Reversers (`<= -25`) frente a Mimickers (`>= +25`). El módulo `stats.rs` usa tests hipergeométricos exactos de Fisher vía `ln(k!)` y una aproximación `erfc_approx` que combina Abramowitz & Stegun 7.1.26 (`|x| <= 5`) con una cola de fracción continua de gamma incompleta (`|x| > 5`), preservando unos 15 dígitos de precisión relativa en colas extremas.

## Capacidades

- Análisis de enriquecimiento de rutas biológicas canónicas con test exacto de Fisher y corrección FDR de Benjamini-Hochberg sobre el total de rutas testadas.
- Análisis de reguladores upstream con Z-scores de activación con signo y ajuste por asimetría según Krämer et al. (2014).
- Construcción de redes mecanicistas mediante triángulos transitivos entre reguladores y objetivos.
- Análisis de red causal multi-salto con búsqueda de caminos acotada (K de 1 a 3) y p-valores de permutación Monte Carlo.
- Análisis de efectos downstream con enriquecimiento de Gene Ontology y Open Targets representado como TreeMap jerárquico.
- Cascadas de Regulator Effects de tres niveles que integran objetivos URA consistentes.
- Conectividad de perturbación con signo basada en rangos (CMap/L1000) mediante Kolmogorov-Smirnov, con clasificación de Reversers y Mimickers.
- Estadística de cola de alta precisión con tests hipergeométricos exactos y aproximación `erfc` de unos 15 dígitos.
- Interfaz gráfica nativa con cinco pilares de trabajo, interfaz de terminal y CLI con subcomandos.
- Captura de pantalla offscreen mediante `wgpu` sin abrir ventana (`--screenshot`, `--screenshot-view`).
- Importación de datasets de expresión CSV/TSV y exportación de informes `CoreAnalysisReport` en JSON y de diagramas en SVG vectorial.
- Sincronización por lotes de GPML y GMT desde flujos de datos biomédicos abiertos vía TLS en Rust puro.

## Casos de uso

- Análisis de expresión diferencial en investigación traslacional: el usuario importa un CSV/TSV de expresión, aplica los presets de cutoff (`Stringent`: `|log2FC| >= 1.5, FDR <= 0.01`; `Standard`: `1.0, 0.05`; `Exploratory`: `0.5, 0.10`) y obtiene rutas enriquecidas con FDR corregido sobre el total de rutas testadas, adecuado para estudios con múltiples hipótesis.
- Identificación de reguladores upstream en datos de transcriptómica: el motor `ura.rs` calcula Z-scores de activación con signo y concordancia de objetivos, permitiendo inferir qué factores de transcripción o receptores explican un patrón de expresión observado.
- Descubrimiento de mecanismos mediante redes causales: con `cna.rs` se buscan caminos de 1 a 3 saltos entre moléculas de interés sobre aristas de señalización y transcripcionales, útil para formular hipótesis mecanicistas en biología de sistemas.
- Reposicionamiento de fármacos: el motor `perturb.rs` compara la firma de expresión del usuario con firmas CMap/L1000 y clasifica compuestos como Reversers (`<= -25`) o Mimickers (`>= +25`), orientando candidatos terapéuticos.
- Interpretación funcional de resultados ómicos: `dea.rs` genera un TreeMap jerárquico de procesos biológicos y enfermedades enriquecidos, puenteado con objetivos URA en cascadas de Regulator Effects, facilitando la comunicación de resultados en informes.
- Flujos automatizados y reproducibles: la CLI `causal-atlas` con flags globales `--db`, `--screenshot` y `--screenshot-view` permite integrar el análisis en pipelines y generar capturas de 1600x1000 sin entorno gráfico, útil en servidores y CI.
- Auditoría de resultados estadísticos en colas extremas: `stats.rs` ofrece tests hipergeométricos exactos y `erfc_approx` con precisión de unos 15 dígitos, relevante cuando los p-valores son muy pequeños y las aproximaciones estándar pierden precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una carpeta `validation/` con documentación de validación headless y una captura `validation/headless_screenshot.png`, pero no se proporcionan métricas numéricas de rendimiento, precisión ni comparativas cuantitativas.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU para inferencia de modelo, ya que no hay modelo neuronal.
- El renderizado gráfico usa `wgpu`, por lo que la GUI requiere una GPU compatible con Vulkan, Metal o DirectX 12; la captura offscreen de 1600x1000 también pasa por `wgpu`.
- El modo CLI y la interfaz de terminal no requieren GPU dedicada.
- Al no tener dependencias de runtime externas (sin R, Python, Java, OpenSSL ni `libsqlite3` del sistema), el despliegue se reduce a ejecutar el binario Rust con su base de datos SQLite 3 WAL.
- Opciones de despliegue: binario nativo con subcomando `gui` (por defecto) o modo headless con `--screenshot`; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Causal Atlas no es un modelo de lenguaje ni una red neuronal, por lo que no procede compararlo con modelos de parámetros y contexto. Sus alternativas funcionales serían herramientas de análisis de rutas y conectividad biológica (por ejemplo, suites de análisis de enriquecimiento y reposicionamiento farmacológico), pero la información proporcionada no incluye datos comparativos con ellas.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona en lenguaje natural ni procesa visión; cualquier expectativa de uso como LLM es incorrecta.
- La licencia no está declarada en la información disponible; no se puede confirmar el uso comercial sin consultar el repositorio.
- Los idiomas de la interfaz no se especifican; la documentación está en inglés.
- Los resultados dependen de la calidad y cobertura de los flujos de datos biomédicos abiertos sincronizados (GPML, GMT, Gene Ontology, Open Targets, CMap/L1000); datos desactualizados o incompletos afectan a las inferencias.
- Los métodos estadísticos (Fisher, Z-scores de activación, permutaciones Monte Carlo, Kolmogorov-Smirnov) producen hipótesis, no validación experimental; requieren confirmación en laboratorio.
- Los umbrales de clasificación de Reversers (`<= -25`) y Mimickers (`>= +25`) son heurísticos y deben interpretarse con cautela.
- El proyecto está en versión 0.2.0, con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere madurez y adopción limitadas.
- La garantía `#![forbid(unsafe_code)]` no cubre `ca-app/src/main.rs`, que usa `#![deny(unsafe_code)]` con una llamada acotada a `AttachConsole` en Windows.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crvscience/crvscience-causal-atlas
- Guía de usuario: `docs/USER_GUIDE.md` (dentro del repositorio)
- Métodos científicos: `docs/SCIENTIFIC_METHODS.md` (dentro del repositorio)
- Validación headless: `validation/README.md` (dentro del repositorio)
- Krämer et al., 2014: https://pmc.ncbi.nlm.nih.gov/articles/PMC3928520/
- Benjamini & Hochberg, 1995: https://doi.org/10.1111/j.2517-6161.1995.tb02031.x
- Lamb et al., 2006: https://doi.org/10.1126/science.1132939
