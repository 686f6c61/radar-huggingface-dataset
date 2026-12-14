# einarolafsson/toxoplasma-pv-segmentation-cpsam-r5

## Resumen

Toxoplasma PV v2 es un modelo de segmentación de imágenes de microscopía especializado en la detección de vacuolas parasitóforas (PVs) de *Toxoplasma gondii* en células hospedadoras infectadas, con el parásito marcado mediante DsRed o una tinción anti-Toxoplasma. Lo desarrolla einarolafsson como parte del proyecto spaCR (un modelo-zoo de segmentación celular construido sobre Cellpose-SAM) y corresponde a la ronda de entrenamiento 5 del modelo `toxoplasma_pv_v2`, con pesos `cpsam_v2_toxo_r5`.

El modelo se afina a partir de `cpsam_v2` (Cellpose-SAM) y se distribuye con licencia MIT. Es una versión anterior conservada para reproducir experimentos ya registrados; el modelo PV por defecto en spaCR es `toxoplasma_pv_v4`. Se entrenó el 15 de septiembre de 2026 sobre 556 campos curados procedentes de cuatro cribados de laboratorio de PVs y recortes de figuras publicadas, incluyendo 11 pocillos ancla.

Su relevancia radica en que ofrece un segmentador reproducible y de código abierto para un fenotipo experimental concreto (vacuolas de *Toxoplasma*), integrado en un pipeline de análisis de imagen (spaCR) que descarga y verifica los pesos automáticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam_v2), red de segmentación de instancias basada en SAM adaptada a microscopía |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos del repositorio spaCR, 1.2 GB; se cargan mediante la librería `spacr`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Cellpose-SAM (`cpsam_v2`), un segmentador de instancias para imágenes de microscopía basado en la familia SAM (Segment Anything Model) adaptada por Cellpose. El autor no detalla en la model card el número de parámetros, la composición exacta del dataset ni si hubo fases de ajuste fino con refuerzo; únicamente indica que se afinó desde el modelo stock `cpsam_v2`.

El entrenamiento se realizó el 15 de septiembre de 2026 sobre 556 campos curados, provenientes de cuatro cribados de laboratorio de vacuolas parasitóforas y de recortes de figuras publicadas, e incluye 11 pocillos ancla. Esta versión es la ronda 5 (`cpsam_v2_toxo_r5`) y se mantiene como versión anterior para reproducibilidad; la versión por defecto en spaCR es `toxoplasma_pv_v4`.

## Capacidades

- Segmentación de instancias de vacuolas parasitóforas de *Toxoplasma gondii* en imágenes de fluorescencia de células hospedadoras infectadas.
- Detección del parásito marcado con DsRed o con tinción anti-Toxoplasma.
- Integración directa con el pipeline spaCR: se selecciona con `pathogen_model_name = "toxoplasma_pv_v2"` y spaCR descarga y verifica los pesos en el primer uso.
- Reproducibilidad de experimentos: al ser una versión anterior conservada, permite repetir ejecuciones registradas con la ronda 5.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo puramente de visión/segmentación.

## Casos de uso

- Cribado fenotípico de alto contenido: segmentar automáticamente vacuolas parasitóforas en placas de fluorescencia para cuantificar infección por pocillo, usando los 556 campos curados como referencia de entrenamiento.
- Reproducción de experimentos publicados: al conservarse la ronda 5, permite volver a ejecutar análisis ya registrados con exactamente los mismos pesos y obtener resultados idénticos.
- Análisis de imágenes con marcaje DsRed: detectar el parásito marcado en rojo y delimitar la vacuola que lo contiene en células hospedadoras.
- Análisis con tinción anti-Toxoplasma: segmentar PVs en muestras teñidas por inmunofluorescencia, un caso cubierto explícitamente por la model card.
- Integración en pipelines de spaCR: usar el modelo como componente de un flujo de análisis de imagen reproducible, aprovechando la descarga y verificación automática de pesos.
- Comparación de versiones del modelo-zoo: evaluar diferencias entre la ronda 5 y versiones posteriores (`toxoplasma_pv_v4`) en el mismo conjunto de datos para validar mejoras de segmentación.
- Docencia y prototipado en bioimagen: disponer de un segmentador MIT de código abierto para experimentos de laboratorio con *Toxoplasma* sin depender de modelos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imágenes (`cards/page1.png`, `cards/page2.png`, `cards/page3.png`) que, según su título, muestran puntuaciones frente al modelo stock y datos de entrenamiento, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1.2 GB, lo que da una cota superior aproximada del espacio en disco de los pesos, pero no se especifica el consumo de VRAM.
- GPU recomendadas: no disponible. Al estar basado en Cellpose-SAM, es razonable esperar ejecución en GPU con al menos varios GB de VRAM, pero el autor no publica requisitos concretos.
- ¿Cabe en GPU de consumo? no disponible; no se confirma ni descarta.
- Opciones de despliegue: carga mediante la librería `spacr` (el autor indica que spaCR descarga y verifica los pesos en el primer uso). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imágenes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toxoplasma PV v2 (`toxoplasma-pv-segmentation-cpsam-r5`) | Segmentación de PVs de *Toxoplasma* (Cellpose-SAM afinado) | no disponible | no aplica | MIT | Hugging Face + spaCR |
| `cpsam_v2` (Cellpose-SAM, modelo stock) | Segmentación celular general | no disponible | no aplica | no disponible en la informacion | Hugging Face (`mouseland/cellpose-sam`) |
| `toxoplasma_pv_v4` (spaCR, versión por defecto) | Segmentación de PVs de *Toxoplasma* | no disponible | no aplica | no disponible en la informacion | spaCR model-zoo |

El modelo stock `cpsam_v2` es la base sobre la que se afinó esta versión; `toxoplasma_pv_v4` es la versión por defecto actual en spaCR y sustituye a esta ronda 5. No se dispone de datos numéricos de rendimiento para comparar.

## Limitaciones y advertencias

- Es una versión anterior: el autor recomienda usar `toxoplasma_pv_v4` como modelo PV por defecto en spaCR; la ronda 5 solo se conserva para reproducir ejecuciones registradas.
- Dominio muy restringido: solo segmenta vacuolas parasitóforas de *Toxoplasma gondii* en imágenes de fluorescencia con marcaje DsRed o tinción anti-Toxoplasma; no es un segmentador general.
- El rendimiento fuera de la distribución de entrenamiento (otros marcadores, otras condiciones de imagen, otras especies) no está documentado y puede degradarse.
- No se publican métricas de benchmarks ni requisitos de hardware, lo que dificulta estimar su calidad frente al modelo stock o a versiones posteriores.
- Riesgo de falsos positivos/negativos en imágenes con bajo contraste o solapamiento de vacuolas: no disponible en la información proporcionada, pero es un caveat habitual en segmentación de instancias.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (cribados de laboratorio y figuras publicadas) si se va a redistribuir el modelo.
- No se especifica la composición detallada del dataset ni posibles sesgos de los 556 campos curados, lo que limita la evaluación de su generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam-r5
- Modelo stock base (Cellpose-SAM `cpsam_v2`): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
