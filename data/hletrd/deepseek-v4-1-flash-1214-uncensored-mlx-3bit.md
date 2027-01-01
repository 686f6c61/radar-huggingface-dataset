# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario hletrd en Hugging Face. Se trata de una variante "uncensored/abliterated", es decir, con las capas de rechazo intervenidas para reducir las negativas del modelo a peticiones sensibles, orientada a ejecución local en hardware Apple Silicon mediante el framework MLX.

El modelo es multimodal de tipo image-text-to-text (acepta imagen y texto y genera texto) y está pensado para uso conversacional. Los metadatos del Hub declaran 112.073.615.154 parámetros totales de pesos completos, y el repositorio ocupa 381,1 GB, lo que indica que el checkpoint almacena además del peso cuantizado otros artefactos (posiblemente safetensors originales o ficheros auxiliares), ya que una cuantización de 3 bits de 112.000 millones de parámetros debería ocupar del orden de 42 GB.

La relevancia práctica de esta ficha es acotada: el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face, la información publicada en el Hub es mínima y no se dispone de memoria técnica del modelo base en esta consulta, por lo que numerosos apartados se documentan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de arquitectura: deepseek_v41; tipo multimodal image-text-to-text) |
| Parametros totales | 112.073.615.154 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX), segun el nombre del repositorio |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La ficha del Hub únicamente identifica la arquitectura mediante la etiqueta `deepseek_v41` y clasifica el pipeline como `image-text-to-text`, lo que confirma que el modelo base acepta entradas de imagen y texto. No se publica en la información disponible el detalle de la arquitectura interna (transformer denso, mezcla de expertos, híbrido con atención lineal u otra), ni el número de capas, cabezas o dimensión oculta. Los metadatos declaran 112.073.615.154 parámetros de pesos completos, dato que no permite distinguir entre un modelo denso y un modelo de mezcla de expertos sin información adicional.

Tampoco se dispone de datos sobre el entrenamiento del modelo base: número de tokens, composición del corpus, uso de RLHF, DPO u otras técnicas de alineación. Lo único documentado es la naturaleza derivada del checkpoint: es una cuantización a 3 bits en MLX del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214 y ha sido objeto de una modificación del tipo "abliterated/uncensored", consistente habitualmente en la ortogonalización de los vectores de dirección de rechazo para reducir las negativas del modelo. No se especifica en la información disponible qué método exacto se aplicó ni si se realizó un ajuste posterior tras la intervención.

## Capacidades

- Generación de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Entrada multimodal de imagen y texto con salida de texto, segun el pipeline `image-text-to-text`.
- Comportamiento "uncensored": la intervención de tipo abliteration reduce las negativas ante peticiones que el modelo base rechazaría.
- Ejecución en hardware Apple Silicon mediante el framework MLX, con cuantización de 3 bits.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: no disponible; el campo de idiomas del Hub está vacío.
- Modo de razonamiento explícito o etiquetas think: no disponible en la información publicada.
- Capacidades de audio u otras modalidades distintas de imagen y texto: no disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX con cuantización de 3 bits está diseñado para ejecutarse con la librería MLX de Apple sobre chips M-series, lo que permite desplegar un modelo de 112.000 millones de parámetros declarados sin depender de GPUs dedicadas ni de servicios en la nube.
- Automatización de escritorio con entrada visual: al ser image-text-to-text, el modelo puede recibir capturas de pantalla o imágenes y generar descripciones o respuestas textuales dentro de flujos locales en macOS.
- Asistentes conversacionales sin filtros de contenido restrictivos: la variante abliterated está orientada a escenarios donde el equipo desarrollador asume la responsabilidad del contenido y necesita evitar rechazos automáticos en dominios legítimos pero sensibles (seguridad, redacción, análisis de contenido).
- Investigación sobre alineación y seguridad: el checkpoint permite estudiar empíricamente el efecto de la abliteración en modelo grande y cuantizado, comparando sus respuestas con las del modelo base.
- Evaluación de cuantización de 3 bits: sirve como caso de estudio para medir la degradación de calidad que introduce una cuantización agresiva sobre un modelo de este tamaño en MLX.
- Prototipado rápido en estación de trabajo: con 1.119 descargas registradas en el Hub, el repositorio se usa como punto de partida para pruebas de concepto sin necesidad de infraestructura de servidor.
- Procesamiento de documentos con imagen y texto: entrada de páginas escaneadas o diagramas con petición textual asociada, siempre que el requisito de contexto y calidad lo permita (sin datos de contexto disponibles).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales en la ficha del repositorio, ni métricas comparativas frente al modelo base.

## Requisitos de hardware

- VRAM/memoria unificada estimada: con 112.073.615.154 parámetros y cuantización de 3 bits, el peso teórico se sitúa en torno a 42 GB, más overhead de caché KV; no hay mediciones publicadas en la información disponible.
- Repositorio en disco: 381,1 GB segun el Hub, por lo que es necesario espacio de almacenamiento muy superior al de los pesos cuantizados.
- GPU recomendadas: no disponible. El formato MLX se orienta a Apple Silicon; no se indica compatibilidad con CUDA ni con GPUs como A100, H100 o RTX 4090.
- Cabida en GPU consumer: no disponible. Requeriría al menos ~42 GB de memoria de GPU o memoria unificada, lo que supera las RTX 4090 (24 GB) y similares; en Apple Silicon, los casos con 64 GB o más serían los candidatos, sin confirmación en la información disponible.
- Opciones de despliegue: librería MLX; la etiqueta `omlx` aparece en el repositorio. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit | 112.073.615.154 | no disponible | MIT | safetensors/MLX 3 bits | gated en HF |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras variantes uncensored/MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento, contexto o calidad con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de la descarga.
- Cuantización de 3 bits: es una compresión agresiva que previsiblemente degrada la calidad respecto al modelo base; no hay mediciones publicadas del impacto.
- Variante uncensored/abliterated: la reducción de las negativas del modelo implica mayor riesgo de generar contenido dañino, sesgado o inapropiado; el despliegue en producción requiere controles externos.
- Riesgo de alucinación: inherente a los modelos conversacionales y presumiblemente amplificado por la cuantización y por la intervención sobre la alineación; no disponible su cuantificación.
- Idiomas soportados no documentados: el campo de idiomas está vacío, por lo que se desconoce la cobertura multilingüe real.
- Longitud de contexto no documentada: se desconoce la ventana máxima y no debe asumirse un contexto largo.
- Licencia MIT: permite uso comercial, pero el modelo base y su alcance de aplicación no están documentados en la información disponible.
- Tamaño del repositorio (381,1 GB) y número de parámetros declarado (112.000 millones) implican requisitos de memoria muy altos; no hay evidencia publicada de que la cuantización de 3 bits permita ejecutarlo en equipos de consumo convencionales.
- No se especifica si la abliteración se realizó sobre el modelo base en precisión completa antes de cuantizar o sobre el checkpoint cuantizado, lo que afecta a la interpretación de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-3bit
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en los metadatos; no se dispone de URL verificada en la información proporcionada)
