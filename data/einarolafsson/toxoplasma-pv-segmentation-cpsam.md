# einarolafsson/toxoplasma-pv-segmentation-cpsam

## Resumen

Toxoplasma PV v1 es un modelo de segmentación de instancias especializado en vacuolas parasitóforas (PVs) de *Toxoplasma gondii* en imágenes de fluorescencia de células hospedadoras infectadas, con el parásito marcado mediante DsRed o una tinción anti-Toxoplasma. Lo desarrolla Einar Ólafsson y se distribuye como parte del model zoo de spaCR, una librería de análisis de imagen para microscopía.

El modelo está afinado a partir de `cpsam_v2` de Cellpose-SAM (repo `mouseland/cellpose-sam`), una arquitectura de segmentación basada en SAM adaptada a microscopía celular. Se entrenó el 2026-08-31 sobre 229 campos de laboratorio: 104 pozos gold de NAS de la ronda 1 y 125 campos nuevos de aislados RH y ME49, con máscaras curadas en 125 de los 229 casos.

Es relevante porque los segmentadores genéricos de Cellpose fallan en vacuolas parasitóforas, que presentan morfologías irregulares y ROI pequeñas en campos de fluorescencia densos. Esta versión es una ronda temprana (ronda 2, pesos `cpsam_v2_toxo_r2`) que se conserva para reproducir experimentos; el modelo por defecto en spaCR para PVs es la versión v4. El repositorio ocupa 1,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (`cpsam_v2`) adaptada a segmentacion de PVs de Toxoplasma; transformer de segmentacion derivado de SAM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin salida textual) |
| Licencia | MIT |
| Formato de pesos | pesos del repo Hugging Face (formato no especificado; cargados mediante la libreria spacr) |

## Arquitectura y entrenamiento

El modelo deriva de `cpsam_v2` del proyecto Cellpose-SAM, que combina el encoder de visión de SAM con el pipeline de segmentación de instancias de Cellpose. No es un transformer de lenguaje ni un MoE: es un modelo de visión para segmentación de instancias en microscopía. No se dispone de detalle sobre el número de parámetros, el tamaño del backbone ni la resolución de entrada.

El entrenamiento se realizó sobre 229 campos de laboratorio: 104 pozos gold de NAS de la ronda 1 más 125 campos recién curados de aislados RH y ME49 de *Toxoplasma gondii*. Las máscaras están curadas (se encontró registro "done" para 125 de los 229 campos). No se detalla el número de épocas, la función de pérdida, la composición por pose ni si hubo aumentos de datos; no se menciona RLHF ni DPO, que no aplican a este tipo de modelo.

## Capacidades

- Segmentación de instancias de vacuolas parasitóforas (PVs) de *Toxoplasma gondii* en imágenes de fluorescencia de células hospedadoras infectadas.
- Detección con marcaje DsRed o tinción anti-Toxoplasma.
- Integración directa en el pipeline de spaCR mediante la clave de model zoo `toxoplasma_pv_v1`; spaCR descarga y verifica los pesos en el primer uso.
- Compatibilidad con la familia Cellpose: se carga como modelo de Cellpose-SAM afinado.
- No soporta tool calling, razonamiento multi-paso ni capacidades de agente (es un modelo de visión puro).
- No dispone de modo thinking ni de salida en lenguaje natural.

## Casos de uso

- Cuantificación de infección en cribados: contar PVs por campo en placas multi-pozo (por ejemplo, pozos gold de NAS) para estimar la carga parasitaria de cada condición, aprovechando el afinado específico sobre los 104 pozos gold de la ronda 1.
- Seguimiento de ensayos con aislados RH y ME49: el modelo se entrenó con 125 campos de estos aislados, por lo que es adecuado para comparar el número y el tamaño de PVs entre cepas virulentas y de tipo II en experimentos de laboratorio.
- Reproducción de experimentos registrados: al conservarse como versión temprana (ronda 2, pesos `cpsam_v2_toxo_r2`), permite reproducir los análisis ya publicados o registrados que usaron esta versión en lugar de toxoplasma_pv_v4.
- Integración en pipelines de análisis de imagen con spaCR: configurar `pathogen_model_name = "toxoplasma_pv_v1"` y procesar lotes de imágenes de fluorescencia de forma programática, con descarga y verificación automática de pesos.
- Segmentación previa a mediciones morfológicas: extraer máscaras de PV para cuantificar área, circularidad y número de vacuolas por célula antes de hacer estudios de fenotipado.
- Base para afinado adicional: al estar bajo licencia MIT y derivar de Cellpose-SAM, sirve como punto de partida para reentrenar con nuevos marcajes o formatos de imagen del mismo laboratorio.
- Comparación de versiones del model zoo: ejecutar el mismo conjunto de campos con `toxoplasma_pv_v1` y `toxoplasma_pv_v4` para evaluar la mejora introducida entre rondas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una imagen (`cards/page1.png`) con puntuaciones frente al modelo stock, pero las puntuaciones no aparecen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 1,2 GB, lo que da una cota inferior aproximada del tamaño de los pesos, pero no se especifica el consumo en inferencia.
- GPU recomendadas: no disponibles; al derivar de Cellpose-SAM (SAM), es esperable que requiera una GPU con varios GB de VRAM, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; por el tamaño del repo (1,2 GB) es plausible en GPUs de consumo con 8 GB o más, pero no hay datos del autor.
- Opciones de despliegue: librería `spacr` (carga mediante clave de model zoo); al ser un modelo Cellpose-SAM, es compatible con el ecosistema Cellpose. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toxoplasma_pv_v1 (este) | Cellpose-SAM afinado | no disponible | 229 campos (RH, ME49, pozos NAS gold) | MIT | Hugging Face, via spaCR |
| toxoplasma_pv_v4 | Cellpose-SAM afinado | no disponible | no disponible (version por defecto en spaCR) | no disponible | via spaCR |
| cpsam_v2 (stock) | Cellpose-SAM | no disponible | dataset general de Cellpose | no disponible | `mouseland/cellpose-sam` en Hugging Face |

No se dispone de datos de rendimiento que permitan comparar cuantitativamente estas alternativas.

## Limitaciones y advertencias

- Es una versión temprana (ronda 2); el autor indica que el modelo por defecto en spaCR es `toxoplasma_pv_v4`, por lo que esta versión no es la recomendada para nuevos análisis.
- Entrenado solo con dos aislados de *Toxoplasma gondii* (RH y ME49) y con marcaje DsRed o anti-Toxoplasma; el rendimiento fuera de esas condiciones no está documentado.
- Solo se encontró registro de máscaras curadas para 125 de los 229 campos de entrenamiento, lo que deja 104 campos con estado de curado no confirmado.
- Riesgo de sobreajuste a las condiciones de laboratorio del conjunto de entrenamiento; no se han publicado métricas externas.
- No hay datos sobre parámetros, resolución de entrada, latencia ni rendimiento, lo que dificulta planificar recursos en producción.
- La licencia MIT permite uso comercial sin restricciones declaradas, pero conviene verificar la licencia de los datos de origen (imágenes y máscaras de laboratorio) antes de reutilizar el modelo fuera del grupo autor.
- Al ser un modelo de visión sin salida textual, no puede usarse para tareas de lenguaje, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam
- Modelo base Cellpose-SAM (cpsam_v2): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
