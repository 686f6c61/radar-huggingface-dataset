# einarolafsson/toxoplasma-pv-segmentation-cpsam-r7

## Resumen

Toxoplasma PV v4 (clave `toxoplasma_pv_v4`, ronda de entrenamiento 7, pesos `cpsam_v2_toxo_r7`) es un modelo de segmentación de imagen especializado en vacuolas parasitóforas (PV) de *Toxoplasma gondii* en imágenes de fluorescencia de células huésped infectadas, con el parásito marcado mediante DsRed o una tinción anti-Toxoplasma. Lo desarrolla el autor de Hugging Face einarolafsson dentro del ecosistema spaCR, y está pensado como modelo por defecto para la segmentación de PV en ese proyecto.

Técnicamente es un ajuste fino del modelo base Cellpose-SAM (`cpsam_v2`, publicado por mouseland), por lo que hereda la arquitectura de segmentación de Cellpose con backbone tipo SAM adaptada a microscopía. El modelo se entrenó el 30 de septiembre de 2026 sobre los campos de la ronda 6 más 80 campos curados de una nueva placa de 384 pocillos (con correcciones registradas en 49 de los 80), divididos en 502 imágenes de entrenamiento y 123 de validación. La última actualización del repositorio es del 26 de diciembre de 2026.

Su relevancia es acotada pero concreta: cubre una necesidad de nicho en pipelines de cribado fenotípico de alto contenido (HCS) donde la segmentación fiable de vacuolas parasitóforas es un cuello de botella. El repositorio ocupa 1,2 GB y se distribuye bajo licencia CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (ajuste fino de `cpsam_v2`), segmentación de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); tamaño de entrada no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | no disponible (repositorio de 1,2 GB; compatible con el cargador de Cellpose-SAM de spaCR) |

Datos adicionales del repositorio: pipeline `image-segmentation`, descargas 0, likes 0, creado el 2026-09-30 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Cellpose-SAM, la variante de Cellpose que incorpora un backbone tipo Segment Anything Model (SAM) para la segmentación de instancias en microscopía. No se dispone en la información proporcionada de detalles sobre el número de parámetros, el tamaño de las imágenes de entrada ni los hiperparámetros de entrenamiento.

El conjunto de entrenamiento combina los campos de la ronda 6 con 80 campos curados de una nueva placa de 384 pocillos; de esos 80 campos, 49 incluyen correcciones registradas. La partición final es de 502 imágenes de entrenamiento y 123 de validación. El entrenamiento se realizó el 2026-09-30 y la ronda 7 se designa internamente como `cpsam_v2_toxo_r7`. No se indica en la información disponible si hubo refuerzo por retroalimentación humana, DPO u otras fases de ajuste, ni la composición detallada del dataset más allá de lo descrito.

## Capacidades

- Segmentación de instancias de vacuolas parasitóforas (PV) de *Toxoplasma gondii* en imágenes de fluorescencia de células huésped infectadas.
- Detección del parásito cuando está marcado con DsRed o con tinción anti-Toxoplasma.
- Segmentación de instancias orientada a microscopía, heredada de Cellpose-SAM.
- Integración directa con spaCR mediante la clave `pathogen_model_name = toxoplasma_pv_v4`, con descarga y verificación de pesos automáticas en el primer uso.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multimodalidad de texto: es exclusivamente un modelo de segmentación de imagen.
- Capacidades multilingües: no aplica (no procesa texto).
- Capacidad especial: modelo por defecto para PV dentro del zoo de modelos de spaCR.

## Casos de uso

- Cribado fenotípico de alto contenido en placas de 384 pocillos: el modelo segmenta vacuolas parasitóforas en cada campo de fluorescencia, permitiendo cuantificar número, área y distribución de PV por pocillo en pipelines automatizados como el de spaCR. Está entrenado específicamente con campos de una placa de 384 pocillos, lo que encaja con este escenario.
- Ensayos de inhibición del crecimiento de *Toxoplasma*: al segmentar PV de forma consistente, se puede medir el efecto de compuestos sobre la formación y el tamaño de las vacuolas en células huésped infectadas.
- Análisis de imagen en proyectos con spaCR: al ser el modelo PV por defecto del zoo de spaCR, su uso principal es la ejecución directa dentro de ese flujo de trabajo sin reconfiguración adicional.
- Estudios de infección con marcaje DsRed: el modelo está entrenado para imágenes donde el parásito se marca con DsRed, por lo que encaja en experimentos de seguimiento de la infección mediante fluorescencia roja.
- Estudios con tinción anti-Toxoplasma: igualmente cubre el caso de inmunotinciones anti-Toxoplasma en células infectadas.
- Reproducción y reentrenamiento de pipelines de segmentación: el repositorio publica los pesos y las cifras de partición (502/123), lo que facilita auditar o partir de este modelo para ajustes posteriores en el propio laboratorio.
- Preprocesado para análisis morfológico posterior: las máscaras de PV generadas pueden alimentar medidas de área, circularidad o colocalización con otras señales en el mismo campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona dos figuras con puntuaciones frente al modelo base (`cards/page1.png` y `cards/page2.png`), pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, pero no se detalla el peso real de los parámetros ni el consumo en ejecución.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: spaCR (carga y verificación automáticas de pesos); al estar basado en Cellpose-SAM, es presumible la compatibilidad con el ecosistema Cellpose, aunque no se confirma explícitamente en la información disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Toxoplasma PV v4 (este) | Ajuste de Cellpose-SAM para PV de *Toxoplasma* | no disponible | no aplica | no disponible (figuras sin cifras en la información) | CC-BY-4.0 | Hugging Face, 1,2 GB |
| cpsam_v2 (Cellpose-SAM stock) | Segmentación general de células con backbone SAM | no disponible | no aplica | no disponible | no disponible en la información | Hugging Face (`mouseland/cellpose-sam`) |
| Otros modelos de segmentación de microscopía | Segmentación de instancias | no disponible | no aplica | no disponible | no disponible | no disponible |

La única comparación explícita en la información disponible es frente al modelo base `cpsam_v2`, del que este modelo es un ajuste fino; no se detallan métricas comparativas numéricas.

## Limitaciones y advertencias

- Modelo de nicho: solo segmenta vacuolas parasitóforas de *Toxoplasma gondii* en los formatos y marcajes descritos (DsRed o anti-Toxoplasma en células huésped); no es un segmentador general.
- Dependencia del marcaje: el rendimiento puede degradarse si el parásito se marca con fluoróforos distintos de los usados en entrenamiento, aunque esto no se cuantifica en la información disponible.
- Sesgo de dominio: el entrenamiento se limita a los campos de la ronda 6 y a una única placa de 384 pocillos; la generalización a otras líneas celulares, microscopios o protocolos de tinción no está documentada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la segmentación, especialmente en campos con poco contraste o solapamiento de PV.
- Sin métricas publicadas: la ausencia de cifras de validación en la información disponible impide evaluar su precisión frente al modelo base.
- Licencia CC-BY-4.0: permite uso comercial, pero exige atribución y el cumplimiento de las condiciones de la licencia; conviene revisar los términos antes de distribuir derivados.
- Estado del proyecto: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor lo marca como modelo por defecto de spaCR; la madurez y el soporte a largo plazo no están garantizados.
- Idiomas: no aplica; cualquier documentación o metadato multilingüe no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-pv-segmentation-cpsam-r7
- Modelo base Cellpose-SAM (`cpsam_v2`): https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
