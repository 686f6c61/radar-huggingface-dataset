# einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5-geldoc

## Resumen

Toxoplasma Plaque v3 es un modelo de segmentación de imágenes especializado en la detección de placas de *Toxoplasma gondii* en ensayos de placa teñidos con violeta de cristal. Lo desarrolla el autor einarolafsson como parte del model zoo de spaCR, una herramienta de análisis para ensayos de placas, y se publica en Hugging Face con el identificador `einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5-geldoc`.

El modelo se construye a partir de `cpsam` (Cellpose-SAM, de mouseland) mediante ajuste fino sobre 496 campos curados, 34 de los cuales son vacíos revisados, procedentes de figuras publicadas, pocillos de NAS de laboratorio, placas de laboratorio capturadas con un Bio-Rad Gel Doc y recortes de literatura preparados. La segmentación resultante es directamente utilizable en el pipeline de spaCR para cuantificar placas en placas de ensayo.

Es relevante ahora porque corresponde a la ronda 5 de entrenamiento (Gel Doc) y tiene estado "Alternative", no el modelo por defecto del zoo (el modelo por defecto es `toxoplasma_plaque_v4` desde el 2026-10-11). Su interés radica en la especialización en un dominio de microscopía muy concreto y en la reutilización de un backbone de segmentación celular de propósito general (Cellpose-SAM) adaptado a un ensayo fenotípico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (backbone `cpsam`), ajuste fino para segmentación de imágenes |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen); no disponible la resolución de entrada |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (tamaño del repositorio: 1,2 GB) |

## Arquitectura y entrenamiento

El modelo deriva del backbone `cpsam` de Cellpose-SAM, un modelo de segmentación de imágenes de microscopía, y se ha ajustado específicamente para segmentar placas de *Toxoplasma gondii* en ensayos de placa teñidos con violeta de cristal. El objetivo es producir máscaras de segmentación de las placas dentro de los pocillos de ensayo.

El entrenamiento se realizó el 2026-10-08 (ronda 5, denominada "Gel Doc") sobre 496 campos curados, de los cuales 34 son campos vacíos revisados. Las fuentes de los datos incluyen figuras publicadas, pocillos de NAS de laboratorio, placas de laboratorio obtenidas con un Bio-Rad Gel Doc y recortes de literatura preparados. Las máscaras utilizadas están curadas, lo que indica un proceso de anotación manual revisada. No se dispone de información sobre el número de tokens de imagen, la composición detallada del dataset, ni sobre si se empleó RLHF/DPO u otras técnicas de alineación, que no aplican en un modelo de segmentación.

## Capacidades

- Segmentación de placas de *Toxoplasma gondii* en ensayos de placa teñidos con violeta de cristal.
- Salida como máscaras de segmentación (tarea `image-segmentation`).
- Integración nativa con spaCR mediante la clave `toxoplasma_plaque_v3` y los pesos `cpsam_plaque_r5_geldoc`.
- Descarga y verificación automática de pesos al primer uso en spaCR.
- Soporte de campos vacíos: el modelo está entrenado para reconocer pocillos sin placas (34 campos vacíos revisados).
- Capacidad de ajuste fino posterior sobre el backbone Cellpose-SAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni texto, al tratarse de un modelo de imagen.

## Casos de uso

- Cuantificación de ensayos de placa de *Toxoplasma gondii*: segmentar automáticamente las placas de cada pocillo para obtener recuentos y áreas de placa a partir de imágenes teñidas con violeta de cristal, reduciendo la revisión manual.
- Integración en el pipeline de spaCR: sustituir el modelo por defecto por `toxoplasma_plaque_v3` cuando se quiera reproducir análisis con la ronda 5 (Gel Doc), por ejemplo para comparar resultados frente a `toxoplasma_plaque_v4`.
- Análisis de placas capturadas con Bio-Rad Gel Doc: el modelo fue entrenado específicamente con placas de laboratorio de este equipo, por lo que es adecuado para digitalizaciones de ese lector.
- Reanálisis de figuras publicadas: dado que el dataset de entrenamiento incluye recortes de literatura y figuras publicadas, el modelo sirve para extraer métricas de imágenes tomadas de artículos.
- Cribado de fenotipos en pocillos de NAS de laboratorio: segmentar campos de placas de laboratorio para detectar diferencias de tamaño o número de placas entre condiciones.
- Detección de pocillos negativos: aprovechar los campos vacíos revisados para identificar pocillos sin placas y evitar falsos positivos en el recuento.
- Punto de partida para ajuste fino: reutilizar el backbone `cpsam` ajustado como base para nuevas rondas de entrenamiento con otras condiciones de tinción o equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye imágenes de tarjetas (por ejemplo, "Page 1: scores against the stock model") que presumiblemente contienen comparativas frente al modelo de referencia, pero no se proporcionan valores en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,2 GB, lo que orienta sobre el tamaños de los pesos, pero no se especifica la VRAM necesaria.
- GPU recomendadas: no disponible. Dado el tamaño del repositorio (1,2 GB) y la naturaleza del backbone Cellpose-SAM, es plausible que el modelo quepa en GPU de consumo, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; la vía documentada es spaCR, que descarga y verifica los pesos en el primer uso.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Toxoplasma Plaque v3 (`cpsam_plaque_r5_geldoc`) | no disponible | no aplica | no disponible | CC-BY-4.0 | Hugging Face; estado "Alternative" en spaCR |
| Toxoplasma Plaque v4 (`toxoplasma_plaque_v4`) | no disponible | no aplica | no disponible | no disponible | modelo por defecto en spaCR desde 2026-10-11 |
| Cellpose-SAM (`cpsam`) | no disponible | no aplica | no disponible | no disponible | Hugging Face (`mouseland/cellpose-sam`) |

El modelo se posiciona como alternativa especializada al stock `cpsam` y como versión anterior a `toxoplasma_plaque_v4`, el modelo por defecto del zoo de spaCR. No hay datos comparativos de rendimiento en el texto disponible.

## Limitaciones y advertencias

- No es el modelo por defecto: en spaCR el modelo por defecto es `toxoplasma_plaque_v4` desde el 2026-10-11; esta versión está marcada como "Alternative".
- Dominio muy restringido: entrenado específicamente en placas de *Toxoplasma gondii* en ensayos con violeta de cristal; no se ha validado en otras tinciones, patógenos ni protocolos.
- Cobertura de condiciones de captura: incluye placas de Bio-Rad Gel Doc, pocillos de NAS y recortes de literatura, pero no se documenta su robustez frente a equipos, iluminación o escalas no representados en el entrenamiento.
- Tamaño de dataset: 496 campos curados es un conjunto pequeño, con 34 campos vacíos; el riesgo de sesgo hacia las condiciones de laboratorio concretas es razonablemente alto.
- Alucinación / falsos positivos: no hay métricas publicadas en el texto que permitan estimar la tasa de falsos positivos o negativos.
- Licencia: CC-BY-4.0 permite uso comercial y modificaciones con atribución; conviene verificar la licencia de los datos de origen (figuras publicadas y recortes de literatura) para su redistribución.
- Idiomas: no aplica, es un modelo de imagen.
- No hay información sobre cuantización, formato de pesos ni requisitos de hardware, lo que limita la planificación de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam-r5-geldoc
- Modelo base Cellpose-SAM: https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
