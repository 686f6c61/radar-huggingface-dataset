# laputazz/R-Splatting

## Resumen

R-Splatting es un método de reconstrucción de escenas 3D a partir de imágenes submarinas que combina restauración de imagen con 3D Gaussian Splatting (3DGS). Lo desarrolla el autor identificado como laputazz (usuario de Hugging Face asociado al repositorio GitHub `edhuang1/R-Splatting`), y se publica junto al artículo arXiv 2509.17789, titulado *From Restoration to Reconstruction: Rethinking 3D Gaussian Splatting for Underwater Scenes*.

El repositorio no contiene pesos de un modelo de lenguaje, sino checkpoints de escenas 3D ya optimizadas (formato *Compact Prefix Storage*, CPS RGB8 con ordenación 3D Morton) junto con tablas de apariencia multi-medio cacheadas de un campo neuronal compartido entre vistas (VSNF). El objetivo es resolver el problema de la síntesis de vistas noveles (novel view synthesis) en entornos submarinos, donde la absorción y dispersión del agua degradan gravemente las imágenes y rompen los supuestos de los métodos 3DGS estándar.

Su relevancia actual radica en que permite visualización interactiva de escenas submarinas reconstruidas directamente en navegador mediante WebGL2, sin necesidad de servidor de renderizado, y con almacenamiento compacto (el repositorio completo ocupa 0,4 GB e incluye varias escenas). Esto lo hace útil para investigación en reconstrucción 3D submarina, arqueología subacuática, biología marina y demostraciones web de gaussian splatting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D Gaussian Splatting con campo neuronal de apariencia compartido entre vistas (VSNF) y etapa de restauración de imagen submarina |
| Parametros totales | No disponible (no es un modelo de lenguaje; son checkpoints de escena y tablas de apariencia) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | CPS RGB8 (Compact Prefix Storage, 8 bits por canal RGB) con ordenación 3D Morton; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | inria-3dgs-research (licencia de investigación derivada de la de INRIA para 3DGS) |
| Formato de pesos | Checkpoints CPS RGB8 + tablas de apariencia VSNF; repo de 0,4 GB |

## Arquitectura y entrenamiento

R-Splatting se plantea como una revisión del pipeline 3DGS para escenas submarinas: en lugar de reconstruir directamente sobre imágenes degradadas, incorpora una etapa de restauración de imagen submarina y un campo neuronal de apariencia compartido entre vistas (View-Shared Neural Field, VSNF) con tablas multi-medio cacheadas. La representación final son gaussianas 3D almacenadas en formato Compact Prefix Storage con cuantización RGB8 y ordenación 3D Morton, lo que reduce el tamaño en disco y facilita la carga en el visor WebGL2.

El repositorio incluye checkpoints ya entrenados para ocho escenas: cuatro de SeaThru-NeRF (`curacao`, `panama`, `iui3_redsea`, `japanese_gardens`) y cuatro de BlueCoral3D en 360° (`bluecoral_s1` a `bluecoral_s4`). No se detallan en la información disponible el número de iteraciones de entrenamiento, la composición exacta del dataset ni si se emplean técnicas de regularización adicionales más allá de lo indicado en el artículo. Los datasets asociados se publican por separado en `laputazz/R-Splatting-Datasets`.

## Capacidades

- Síntesis de vistas noveles (novel view synthesis) de escenas submarinas a partir de conjuntos de imágenes.
- Restauración de imagen submarina integrada en el pipeline de reconstrucción (corrección de absorción y dispersión del medio acuático).
- Representación multi-medio mediante tablas de apariencia VSNF cacheadas.
- Renderizado interactivo en navegador con WebGL2, sin backend de servidor.
- Almacenamiento compacto de checkpoints (CPS RGB8 + Morton) para distribución y carga rápida.
- No es un modelo de lenguaje: no ofrece generación de texto, código, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en reconstrucción 3D submarina: punto de partida reproducible con checkpoints preentrenados de SeaThru-NeRF y BlueCoral3D para comparar métodos de 3DGS en medios con turbidez.
- Arqueología subacuática: reconstrucción de pecios o estructuras sumergidas a partir de vídeo o fotografías, con visualización interactiva en navegador para revisión por parte de investigadores no técnicos.
- Biología marina y seguimiento de arrecifes: generación de modelos 3D de colonias de coral (escenas `bluecoral_s1` a `s4`) para monitorización de cambios estructurales entre campañas.
- Demostraciones web de gaussian splatting: integración de las escenas en un visor WebGL2 sin servidor, útil para publicaciones, portales de museo o materiales divulgativos.
- Benchmarking de restauración de imagen: las tablas VSNF y los checkpoints permiten evaluar el impacto de la etapa de restauración frente a 3DGS estándar en condiciones de agua real.
- Formación y docencia: ejemplo práctico de pipeline completo (restauración, optimización de gaussianas, compresión CPS y render en cliente) para cursos de visión por computador y gráficos.
- Prototipado de visores 360°: las escenas BlueCoral3D en 360° sirven como base para desarrollar experiencias inmersivas en WebGL2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 0,4 GB en disco, pero el consumo en GPU durante el render depende del número de gaussianas por escena, dato no especificado.
- GPU recomendadas: no disponibles. El render se realiza en el cliente mediante WebGL2, por lo que la carga recae en la GPU del navegador; no se indican modelos concretos.
- Compatibilidad con GPU de consumo: el visor WebGL2 está pensado para ejecutarse en navegador, lo que sugiere compatibilidad con GPU de consumo, pero no se documentan requisitos mínimos.
- Opciones de despliegue: visor WebGL2 incluido en el proyecto (`edhuang1.github.io/R-Splatting/viewer/`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|
| R-Splatting (este) | 3DGS + restauración submarina + VSNF | 8 escenas preentrenadas; repo de 0,4 GB | inria-3dgs-research | Hugging Face + visor WebGL2 |
| 3D Gaussian Splatting original (INRIA) | 3DGS estándar | No orientado a medios con turbidez | inria-3dgs-research | GitHub INRIA |
| SeaThru-NeRF | NeRF con modelo de medio acuático | Escenas de referencia submarinas | no disponible | Proyecto de investigación |
| BlueCoral3D | Dataset 360° submarino | 4 escenas (`s1`-`s4`) | no disponible | Hugging Face Datasets |

La comparación cuantitativa de rendimiento (PSNR, SSIM, LPIPS) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia `inria-3dgs-research`: restringe el uso comercial; es necesario revisar los términos en el enlace de licencia antes de cualquier despliegue productivo.
- El modelo no es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de artefacto.
- El rendimiento del render WebGL2 depende del navegador y de la GPU del cliente; no se especifican requisitos mínimos ni degradaciones esperadas.
- Los checkpoints están limitados a las ocho escenas incluidas; no se garantiza generalización a otras condiciones de agua o escenas sin reentrenamiento.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica que el repositorio es reciente y sin validación comunitaria extensa.
- La fecha de creación del repositorio es el 25 de diciembre de 2026, por lo que la documentación y los artefactos pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/laputazz/R-Splatting
- Paper (arXiv): https://arxiv.org/abs/2509.17789
- Paper en Hugging Face: https://huggingface.co/papers/2509.17789
- Visor WebGL2 3D Studio: https://edhuang1.github.io/R-Splatting/viewer/
- Página del proyecto: https://edhuang1.github.io/R-Splatting/
- Repositorio GitHub: https://github.com/edhuang1/R-Splatting
- Datasets (BlueCoral3D y SeaThru-NeRF): https://huggingface.co/datasets/laputazz/R-Splatting-Datasets
- Licencia: https://github.com/edhuang1/R-Splatting
