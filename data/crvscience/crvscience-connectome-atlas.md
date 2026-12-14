# crvscience/crvscience-connectome-atlas

## Resumen

`crvscience/crvscience-connectome-atlas` es un repositorio de Hugging Face que, pese a su identificador y a su publicacion en la plataforma, no contiene un modelo de lenguaje ni pesos de red neuronal. Segun su model card, se trata de **ConnectomeAtlas** (`connectome-atlas` v0.8.0), una aplicacion de escritorio y herramienta de linea de comandos escrita en Rust seguro (`#![forbid(unsafe_code)]`) para el analisis y visualizacion 3D de conectomas cerebrales multiescala.

El software integra un visor interactivo de resonancia magnetica y tractografia, un analizador headless, parsers binarios de neuroimagen (`NIfTI-1`, `TrackVis .trk`, `SWC`) y una base de datos SQLite en modo WAL. Incluye cuatro presets de conectomas de referencia: humano (`human_mni152`), raton (`mouse_ccfv3`), mosca de la fruta (`drosophila_flywire`) y *C. elegans* (`celegans_wormatlas`).

Su relevancia es cientifica y de dominio especifico: ofrece analisis de red estructural, criticidad neuronal (ratio de ramificacion de Kinouchi-Copelli), homologia persistente Z2, controlabilidad informada por receptores y rutas de senalizacion ponderadas por velocidad, todo reproducible desde CLI con salida JSON. No es un modelo generativo y no debe evaluarse como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion de escritorio y CLI en Rust (no es un modelo de red neuronal) |
| Parametros totales | No disponible (no es un modelo de parametros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles (interfaz y documentacion en ingles segun la model card) |
| Licencia | GNU General Public License v3.0 o posterior (`GPL-3.0-or-later`) |
| Formato de pesos | No aplica; formatos de entrada/salida: `.connectome.json`, `.swc`, `.trk`, `.nii`, `.nii.gz`, SQLite WAL (`connectome_vault.sqlite`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento. El proyecto es un workspace de Rust con, al menos, los paquetes `atlas-gui` (estacion de trabajo 3D interactiva) y `atlas-cli` (analizador headless). El nucleo esta marcado con `#![forbid(unsafe_code)]`, lo que garantiza que no se emplea codigo `unsafe` en el nucleo del proyecto.

Tecnicamente destacan: parsers binarios propios para `NIfTI-1`, `TrackVis .trk` y `SWC`; persistencia en SQLite con modo WAL; exportacion con verificacion SHA-256 en sobres `.connectome.json`; renderizado offscreen de capturas PNG RGBA de 1600x1000 sin ventana; y un conjunto de algoritmos de analisis de red (eficiencia global, betweenness de Brandes, coeficiente rich-club Phi, laplacianos armonicos, homologia persistente Z2, controlabilidad con normalizacion de Schur y ratio de ramificacion E/I). No se documenta ningun proceso de entrenamiento, dataset de entrenamiento ni ajuste por RLHF/DPO.

## Capacidades

- Visualizacion 3D interactiva de conectomas con camara estereotaxica (orbita, pan, zoom entre 65 y 520 mm) y vistas ortogonales (sagital, axial, coronal).
- Modos de sonda: `Inspect`, `Shortest Signaling Path` y `Lesion / Ablate`.
- Cortes quirurgicos 3D (`Intact`, `Octant`, `Left Hemisphere`, `Superior Dome`) y modo Zen de lienzo completo.
- Paleta de comandos con `Ctrl/Cmd + K` y busqueda de regiones.
- Ingesta por arrastrar y soltar de `.connectome.json`, `.swc`, `.trk`, `.nii` y `.nii.gz`.
- Analisis headless por CLI con salida JSON: metricas estructurales, criticidad (sigma y rango dinamico Delta en dB), topologia (cliques 3/4 y beta_1 persistente Z2), rutas mas cortas ponderadas con latencia escalada por velocidad, y lesiones (`LesionDeltaReport` con retencion de eficiencia y numero de componentes).
- Controlabilidad informada por receptores (`--receptor`, `--gain`) con energia de transicion.
- Harmonicos del laplaciano de grafo (`omega_k`).
- Exportacion a `.connectome.json` verificado con SHA-256 y a `.swc` de 7 columnas estilo NeuroMorpho.
- Benchmark nulo con semilla configurable (`--seed`).
- No soporta generacion de texto, codigo, vision artificial ni tool calling en el sentido de un LLM.

## Casos de uso

- Investigacion en neurociencia estructural: cargar un conectoma humano en espacio MNI152 y calcular eficiencia global, betweenness y coeficiente rich-club para comparar sujetos o condiciones patologicas.
- Simulacion de rutas de senalizacion: usar `shortest-path` entre regiones (por ejemplo, `LANG.Wernicke_L` a `LANG.Broca_L`) con una velocidad de conduccion de 9,6 m/s para estimar latencias y estudiar hipotesis de desconexion.
- Estudios de lesion virtual: emplear `lesion` con `--tract` o `--region` para obtener la retencion de eficiencia y el numero de componentes tras ablaciones, util en planificacion neuroquirurgica o modelado de dano.
- Analisis de criticidad neuronal: ejecutar `criticality` con distintos valores de `kappa` para estimar el ratio de ramificacion E/I y el rango dinamico, relevante en modelos de avalanchas neuronales.
- Topologia algebraica de redes: calcular cliques y cavidades `beta_1` persistentes Z2 para caracterizar la organizacion modular del conectoma.
- Controlabilidad con receptores: evaluar con `control --receptor ht --gain 1.2` como la distribucion de receptores modula la energia de transicion, util en farmacologia computacional.
- Docencia y divulgacion: usar los presets de mosca (*FlyWire*) y *C. elegans* (WormAtlas) para ensenar conceptos de conectomica con datos reales en un escritorio interactivo.
- Integracion en pipelines reproducibles: invocar `atlas-cli` desde scripts y consumir JSON, con exportacion SHA-256 para trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas de rendimiento, precision ni tiempos de ejecucion.

## Requisitos de hardware

- No aplica VRAM de inferencia de un modelo de lenguaje; el requisito real es memoria del sistema y GPU para renderizado 3D.
- GPU recomendadas: no disponibles en la informacion proporcionada. El renderizado offscreen de 1600x1000 RGBA sugiere que se beneficia de aceleracion grafica, pero no se especifica backend (Vulkan, OpenGL, wgpu) ni requisitos minimos.
- Cabe en GPU de consumo: no disponible; no se documentan requisitos de GPU.
- Opciones de despliegue: compilacion con `cargo` (`cargo test --workspace`, `cargo run --release -p atlas-gui`, `cargo run --release -p atlas-cli`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible como modelo de IA. Como software de conectomica, las alternativas habituales del dominio (por ejemplo, visores de tractografia o librerias de analisis de redes cerebrales) no se mencionan en la informacion proporcionada, por lo que no se ofrece comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo de IA: no genera texto, codigo ni respuestas; cualquier uso como LLM es un error de categoria.
- La licencia es `GPL-3.0-or-later`, copyleft fuerte: la distribucion de derivados obliga a liberar el codigo fuente bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- El repositorio no declara idiomas, pipeline ni metadatos de modelo en Hugging Face; la informacion disponible procede unicamente de la model card.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad cientifica; la validez de los resultados depende de la correccion de los presets y algoritmos, que no han sido auditados en la informacion proporcionada.
- Los presets incluidos son conectomas de referencia; su uso en contextos clinicos requeriria validacion independiente.
- Las capturas headless y el renderizado 3D pueden requerir controladores graficos y entorno de escritorio no especificados.
- El proyecto se encuentra en version 0.8.0, lo que sugiere una API y formatos aun en evolucion.

## Enlaces

- Hugging Face: https://huggingface.co/crvscience/crvscience-connectome-atlas
- Web del autor: https://crvscience.com
- Aplicaciones publicas: https://crvscience.com/apps
- Guia de usuario (relativa al repo): `docs/USER_GUIDE.md`
- Metodos cientificos (relativa al repo): `docs/SCIENTIFIC_METHODS.md`
- Preprints (relativa al repo): `Preprints/README.md`
- Licencia (relativa al repo): `LICENSE`
