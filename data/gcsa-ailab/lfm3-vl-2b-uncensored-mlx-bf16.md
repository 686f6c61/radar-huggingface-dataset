# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16

## Resumen

LFM3-VL-2B-Uncensored-MLX-BF16 es una variante "uncensored" del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por GCSA-AiLab en formato MLX BF16 para ejecucion en hardware Apple Silicon. El modelo base pertenece a la familia LFM3 (Liquid Foundation Models 3) de LiquidAI, disenada para despliegue en el borde (edge) con un tamano de aproximadamente 1.918 millones de parametros y capacidad de procesamiento imagen-texto.

La modificacion principal respecto al modelo original es la eliminacion o atenuacion de comportamientos de rechazo (abliteracion), lo que permite obtener respuestas sin las salvaguardas habituales del modelo base. Se distribuye exclusivamente en formato MLX BF16 (un unico archivo de pesos, aproximadamente 3,590 GiB) y requiere MLX-VLM con soporte para LFM3-VL para su ejecucion.

El modelo esta orientado a tareas de image-text-to-text conversacionales, con soporte declarado para ingles y chino. Su relevancia radica en ofrecer una alternativa sin filtros de seguridad para investigacion y casos de uso que requieren menor censura, aunque con los riesgos asociados a la eliminacion de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (familia Liquid Foundation Models 3, multimodal imagen-texto); detalles internos no disponibles |
| Parametros totales | 1.918.181.888 (~1,92 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unica version publicada en este repo) |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (LFM Open License v1.0, licencia "other") |
| Formato de pesos | safetensors (MLX, BF16) |

## Arquitectura y entrenamiento

El modelo deriva de LiquidAI/LFM3-VL-2B, un modelo multimodal de la familia LFM3 de LiquidAI orientado a despliegue en el borde. La model card no proporciona detalles sobre la arquitectura interna (tipo de transformer, atencion, componentes de vision), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La variante publicada por GCSA-AiLab incorpora una modificacion de comportamiento de rechazo (etiquetada como "abliterix" en los tags y "Uncensored" en el nombre), que altera las respuestas del modelo ante solicitudes que el modelo original rechazaria. No se documenta el metodo exacto de abliteracion ni los datos utilizados para ello. La evaluacion de origen, segun la model card, cubre el checkpoint BF16 original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y dialogos multimodales.
- Comportamiento "uncensored": menor tasa de rechazos ante solicitudes que el modelo base filtraria.
- Ejecucion en hardware Apple Silicon mediante MLX y MLX-VLM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la abliteracion comparando sus respuestas con las del modelo base LiquidAI/LFM3-VL-2B en las mismas entradas, lo que resulta util para analizar como se degradan o modifican las salvaguardas.
- Prototipado multimodal en Mac: gracias al formato MLX BF16, se puede ejecutar localmente en equipos Apple Silicon con MLX-VLM para experimentar con tareas de imagen-texto sin depender de la nube.
- Descripcion y analisis de imagenes en aplicaciones de borde: el tamano de ~1,92 mil millones de parametros permite integrar el modelo en flujos locales de captioning y VQA donde la privacidad de los datos es prioritaria.
- Asistentes conversacionales bilingues (en/zh): el soporte declarado de ingles y chino lo hace apto para dialogos multi-turno en esos dos idiomas, aunque el contexto maximo no esta documentado.
- Generacion de contenido creativo sin filtros: para casos donde se requiere flexibilidad expresiva y el modelo base resultaria demasiado restrictivo, siempre que se cumplan los requisitos legales y eticos aplicables.
- Evaluacion comparativa de checkpoints: util como referencia en benchmarks internos que midan el impacto de la eliminacion de rechazos sobre la calidad y la coherencia de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repo pesa aproximadamente 3,590 GiB en BF16; en Apple Silicon se requiere memoria unificada suficiente para cargar los pesos mas el overhead de runtime (orientativamente 4-5 GB).
- GPU recomendadas: hardware Apple Silicon (series M) con soporte MLX; no se proporcionan recomendaciones para GPU NVIDIA/AMD.
- Cabe en consumer GPU: no aplica directamente, ya que el formato publicado es MLX (Apple Silicon). No se ofrece version GGUF u otra para GPU convencionales.
- Opciones de despliegue: MLX-VLM con soporte LFM3-VL (requiere conservar el image processor); la model card advierte que una descarga correcta no garantiza que oMLX u otro backend pueda ejecutar el modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16 | ~1,92 mil millones | no disponible | imagen-texto | lfm1.0 | MLX BF16 |
| LiquidAI/LFM3-VL-2B (modelo base) | ~1,92 mil millones (no confirmado en la informacion) | no disponible | imagen-texto | lfm1.0 | Hugging Face |
| GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX | no disponible | no disponible | imagen-texto | lfm1.0 | MLX (version previa referenciada) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de comportamientos de rechazo puede debilitar las salvaguardas del modelo; la propia model card advierte de revisar la calidad y la seguridad de las salidas para cada tarea.
- Riesgo de alucinacion: no se documenta, pero es inherente a modelos de este tamano; no hay evaluaciones publicadas en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: LFM Open License v1.0; es necesario revisar los terminos para uso comercial y conservar los avisos de licencia, copyright y atribucion al redistribuir.
- El modelo solo se distribuye en MLX BF16; no hay versiones GGUF ni cuantizadas en este repositorio, lo que limita su despliegue fuera de Apple Silicon.
- La model card indica que no se debe usar el modelo para causar dano o infringir la ley.
- No se documentan la longitud de contexto ni las capacidades de tool calling o agentes, lo que dificulta su planificacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Version MLX previa referenciada: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-BF16/blob/main/docs/zh-CN.md
