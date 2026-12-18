# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit

## Resumen

LFM3-1.7B-Uncensored-MLX-8bit es una versión cuantizada a 8 bits en formato MLX del modelo LFM3-1.7B de LiquidAI, publicada por GCSA-AiLab. El modelo base es un transformer híbrido de 1,73 mil millones de parámetros diseñado para despliegue en el borde (edge deployment) y aplicaciones locales, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Esta variante concreta aplica un proceso de "abliteration" (eliminación de comportamientos de rechazo) y cuantización a 8 bits para ejecución en Apple Silicon mediante MLX.

El modelo está orientado a tareas acotadas: extracción de campos estructurados, generación de llamadas a herramientas y salidas en formato JSON, con soporte declarado para 16 idiomas en el modelo original (aunque la model card de esta versión lista chino e inglés como idiomas principales). Su relevancia actual radica en la combinación de contexto muy largo (256K) con un tamaño reducido que permite inferencia local en hardware de consumo, algo poco común en modelos de menos de 2B parámetros.

Es importante señalar que esta es una modificación de terceros sobre el modelo original de LiquidAI, con cambios en el comportamiento de rechazo que pueden debilitar las salvaguardas del modelo base. La licencia es la LFM Open License v1.0, que impone condiciones específicas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global |
| Parametros totales | 1,73B (1.730 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | 8 bits (formato MLX); el modelo base admite BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) según tags de esta versión; el modelo original declara 16 idiomas |
| Licencia | LFM Open License v1.0 (licencia "other" en Hugging Face) |
| Formato de pesos | MLX (safetensors), 1 archivo de pesos, ~1,728 GiB en disco |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura híbrida que combina capas de convolución corta con compuerta (13 capas) con capas de atención, de las cuales 5 usan ventana deslizante y 6 son de atención global. Esta mezcla busca reducir el coste computacional de la atención completa manteniendo capacidad de modelado de largo alcance, lo que explica que un modelo de solo 1,73B parámetros pueda sostener una ventana de 262.144 tokens. El entrenamiento del modelo original incluyó específicamente datos para uso de herramientas y salida estructurada, según indica la model card.

Sobre esta base, GCSA-AiLab aplicó dos transformaciones: abliteration (una técnica que modifica los pesos para reducir la tasa de rechazo ante peticiones) y cuantización a 8 bits en formato MLX para ejecución en Apple Silicon. La model card reporta que, sobre el modelo BF16 original, la tasa de rechazo en un conjunto fijo de 100 prompts de Abliterix fue de 15 rechazos. También reporta una divergencia media de KL de aproximadamente 0,022028 entre el modelo original y el exportado, medida sobre distribuciones de siguiente token en 100 prompts benignos (un punto por prompt). Este dato mide divergencia de distribución, no diferencias en respuestas completas ni porcentaje de capacidad retenida. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en chino e inglés (16 idiomas declarados en el modelo original).
- Extracción de campos estructurados a partir de conversaciones (por ejemplo, devolver JSON con propietario, tarea y fecha límite).
- Generación de argumentos que coinciden con una definición de función (tool calling / function calling), según el entrenamiento del modelo base.
- Salida en datos estructurados (JSON) además de texto plano.
- Ventana de contexto de 262.144 tokens, útil para documentos largos o conversaciones extensas.
- Ajuste fino sobre datos de dominio para terminología y formatos específicos.
- Comportamiento de rechazo reducido respecto al modelo original (15 rechazos en 100 prompts del conjunto Abliterix).
- No se declara soporte de visión, audio, modo de razonamiento explícito ni capacidades de agente autónomo multi-paso; la model card advierte que el modelo puede tener dificultades con razonamiento complejo multi-paso y programación autónoma.

## Casos de uso

- Extracción de información estructurada de conversaciones: el modelo puede recibir un diálogo o texto y devolver JSON con campos concretos (propietario, tarea, fecha límite), usando `null` para valores ausentes. Es adecuado porque el modelo base fue entrenado para salida estructurada y tareas acotadas.
- Generación de llamadas a funciones en asistentes locales: dado un esquema de función, el modelo produce argumentos compatibles, lo que permite integrarlo en agentes de escritorio o automatizaciones en Apple Silicon sin depender de la nube.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto, puede resumir o extraer datos de contratos, informes o registros extensos en un Mac con memoria unificada suficiente.
- Clasificación y etiquetado de texto en pipelines de datos: su tamaño reducido y cuantización a 8 bits permiten ejecutarlo en lotes sobre CPU/GPU de Apple para tareas de etiquetado con formatos de salida fijos.
- Prototipado de asistentes conversacionales en chino e inglés: útil para pruebas locales de chatbots con contexto largo antes de escalar a modelos mayores.
- Automatización de formularios y correos: extraer campos de mensajes entrantes y generar respuestas estructuradas en flujos de trabajo personales o de pequeña empresa.
- Evaluación de comportamiento sin rechazos: investigadores que necesitan estudiar respuestas del modelo ante prompts que el modelo original rechazaría, con la advertencia de que esto puede debilitar salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas del proceso de modificación: 15 rechazos sobre 100 prompts del conjunto Abliterix y una divergencia KL media de ~0,022028 en 100 prompts benignos. No hay datos de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repositorio ocupa ~1,728 GiB en disco (1 archivo de pesos a 8 bits). El consumo en memoria depende del runtime y de la longitud de contexto; con contexto completo de 262.144 tokens el uso de memoria crece de forma significativa por la caché KV.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4 y sus variantes Pro/Max/Ultra). No es un formato pensado para GPUs NVIDIA; para esas plataformas habría que usar el modelo base en otro formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; un Mac con 8-16 GB de memoria unificada debería poder cargar los pesos a 8 bits, aunque el contexto largo requerirá más memoria.
- Opciones de despliegue: runtime MLX con soporte explícito de LFM3 (la model card indica que se use un runtime de texto con soporte LFM3). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-8bit | 1,73B | 262.144 | LFM Open License v1.0 | MLX 8-bit | Variante abliterada y cuantizada para Apple Silicon |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 | LFM Open License v1.0 | BF16 (original) | Modelo base oficial, sin modificación de rechazo |
| Modelos de ~1-2B en MLX (por ejemplo, variantes cuantizadas de Llama o Qwen) | ~1-2B | Variable | Variable | MLX | No se dispone de datos concretos en la información proporcionada para una comparación numérica |

No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones.

## Limitaciones y advertencias

- La abliteration modifica el comportamiento de rechazo y puede debilitar las salvaguardas del modelo original; la propia model card advierte de revisar la calidad y seguridad de las salidas para cada tarea.
- Riesgo de alucinación: es un modelo pequeño (1,73B) y la model card recomienda incluir material de referencia en tareas intensivas en conocimiento.
- Limitaciones de razonamiento: la model card indica que puede tener dificultades con razonamiento complejo multi-paso y programación autónoma; está pensado para tareas acotadas.
- Idiomas: esta versión lista chino e inglés; el modelo original declara 16 idiomas, pero no se garantiza el rendimiento en otros idiomas tras la cuantización y la modificación.
- Contexto: aunque la ventana es de 262.144 tokens, el contexto usable depende de los archivos, el runtime y la memoria disponible.
- Licencia: LFM Open License v1.0 impone términos específicos; hay que conservar avisos de licencia, copyright y atribución al redistribuir, y cumplir las condiciones de uso comercial de la licencia.
- Cuantización: los resultados de evaluación reportados corresponden al modelo BF16 original; las variantes cuantizadas pueden diferir.
- Formato: MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a GPUs NVIDIA sin reconversión.
- La métrica de divergencia KL reportada no mide la calidad de las respuestas completas ni el porcentaje de capacidad retenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-8bit/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
