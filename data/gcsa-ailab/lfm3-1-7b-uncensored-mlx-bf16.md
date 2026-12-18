# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16

## Resumen

LFM3-1.7B-Uncensored-MLX-BF16 es una redistribución en formato MLX BF16 del modelo LFM3-1.7B de LiquidAI, publicada por GCSA-AiLab con las salvaguardas de rechazo atenuadas mediante la técnica Abliterix. Se trata de un modelo de 1.728.801.536 parámetros (1,73B) orientado a despliegue en el borde, con una ventana de contexto de 262.144 tokens compartida entre entrada y salida y capacidad de generar texto, datos estructurados y llamadas a herramientas.

El interés de esta versión reside en dos factores: por un lado, el formato MLX permite ejecutarlo de forma nativa en hardware Apple Silicon con el runtime de MLX; por otro, la atenuación de rechazos reduce la tasa de negativas del modelo original (15 rechazos sobre un conjunto fijo de 100 prompts en la evaluación histórica) a costa de debilitar las salvaguardas. El modelo base está entrenado para agentes locales y aplicaciones especializadas, con soporte declarado de 16 idiomas en el original, aunque esta ficha solo declara zh y en en sus metadatos.

Es relevante ahora porque los modelos pequeños de menos de 2B parámetros con contexto muy largo y soporte de tool calling son una alternativa viable para agentes locales y extracción de datos estructurados sin depender de la nube, y esta variante añade la opción de ejecución en Mac sin cuantización adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | BF16 (esta release); el modelo base admite otras, pero esta release solo contiene BF16 MLX |
| Idiomas soportados | zh, en (metadatos); el original declara 16 idiomas |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | MLX safetensors (1 archivo de pesos, ~3,237 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global. Esta mezcla reduce el coste computacional de la atención completa manteniendo la capacidad de modelar dependencias de largo alcance, lo que explica que un modelo de solo 1,73B parámetros pueda sostener una ventana de 262.144 tokens. La salida no se limita a texto libre: el modelo está entrenado para producir datos estructurados y llamadas a herramientas, con extracción de campos a partir de conversaciones y generación de argumentos que se ajustan a una definición de función.

El entrenamiento upstream fue realizado por LiquidAI; la model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La modificación de esta release consiste en la atenuación de rechazos con Abliterix sobre el modelo fuente BF16. Según la evaluación histórica recogida en la model card, sobre un conjunto fijo de 100 prompts el modelo rechazó 15, y sobre 100 prompts benignos separados la divergencia KL media entre las distribuciones de siguiente token del original y del exportado fue de aproximadamente 0,022028 en una posición por prompt. Ese dato mide divergencia de distribución, no retención de capacidades ni diferencias en respuestas completas.

## Capacidades

- Generación de texto en inglés y chino (y, según el original, hasta 16 idiomas).
- Generación de datos estructurados y extracción de campos desde conversaciones.
- Tool calling y function calling: genera argumentos que coinciden con una definición de función.
- Soporte de agentes locales y flujos de varios pasos acotados.
- Contexto muy largo (256K tokens) para documentos extensos o historiales de conversación.
- Ajuste fino sobre datos de dominio para terminología y formatos específicos.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Extracción de datos estructurados de conversaciones: el modelo convierte diálogos en JSON con campos como propietario, tarea y fecha límite, usando null para valores ausentes, gracias a su entrenamiento específico en salida estructurada.
- Agentes locales en Apple Silicon: al estar en formato MLX BF16, se carga directamente con el runtime de MLX en un Mac, sin necesidad de cuantización adicional, para tareas acotadas de automatización.
- Enrutado de llamadas a herramientas en pipelines: dado un conjunto de definiciones de función, el modelo genera los argumentos correctos para invocar la herramienta adecuada en un flujo de automatización.
- Procesamiento de documentos largos: con 262.144 tokens de contexto compartido, puede resumir o consultar contratos, informes o historiales completos sin trocear.
- Clasificación y normalización de texto en entornos multilingües inglés-chino: útil en atención al cliente o back-office con contenido en ambos idiomas.
- Prototipado de asistentes conversacionales en el borde: su tamaño de 1,73B permite ejecutarlo en portátiles y dispositivos con recursos limitados para demos y pruebas internas.
- Fine-tuning de dominio: la model card indica que puede ajustarse sobre datos propios para terminología y formatos específicos, por ejemplo en sectores con jerga técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge la evaluación de rechazos (15 de 100 prompts en el conjunto Abliterix) y la divergencia KL media de 0,022028 sobre 100 prompts benignos; no incluye MMLU, HumanEval, GSM8K ni métricas de calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3,5 GB de pesos más overhead de contexto; con 256K tokens de contexto el consumo de memoria crece de forma significativa y depende del runtime.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con runtime MLX, que es el objetivo declarado de esta release.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM si se ejecuta con un runtime compatible; en Mac, en equipos con 8 GB de memoria unificada o más para contexto moderado.
- Opciones de despliegue: MLX (runtime nativo de esta release); para el modelo base, los runtimes habituales con soporte explícito de LFM3. La model card advierte de usar un runtime de texto con soporte explícito de LFM3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-BF16 | 1,73B | 262.144 | lfm-open-license-v1.0 | MLX BF16 | Rechazos atenuados con Abliterix; solo zh/en en metadatos |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 | lfm-open-license-v1.0 | safetensors | Modelo original con salvaguardas intactas; 16 idiomas declarados |
| Alternativas de ~1-2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La atenuación de rechazos debilita las salvaguardas; la model card advierte explícitamente de revisar la calidad y la seguridad de las salidas para la tarea concreta.
- Riesgo de alucinación: es un modelo pequeño; la model card recomienda incluir material de referencia en tareas intensivas en conocimiento y señala que puede tener dificultades con razonamiento complejo de varios pasos o programación autónoma.
- Contexto e idioma: aunque el original declara 16 idiomas, esta release solo declara zh y en en sus metadatos; el contexto usable real depende de los archivos, el runtime y la memoria.
- Licencia: lfm-open-license-v1.0 (etiquetada como "other" en el Hub); hay que conservar avisos de licencia, copyright y atribución al redistribuir, y respetar los términos del modelo upstream y la legislación aplicable.
- La evaluación de rechazos no mide la precisión ni la completitud de las respuestas; la divergencia KL de 0,022028 no cuantifica la capacidad retenida.
- Las variantes cuantizadas pueden comportarse de forma distinta a esta release BF16.
- El repositorio contiene un único archivo de pesos BF16 de unos 3,237 GiB; hay que descargar todos los archivos juntos y cargar la carpeta que contiene config.json.
- No se han publicado benchmarks de calidad, por lo que la idoneidad para producción debe validarse en las tareas propias.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración del original: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
