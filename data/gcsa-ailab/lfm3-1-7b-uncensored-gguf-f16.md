# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16

## Resumen

LFM3-1.7B-Uncensored-GGUF-F16 es una exportación en formato GGUF de precisión F16 del modelo LFM3-1.7B de LiquidAI, publicada por el usuario GCSA-AiLab. La modificación principal consiste en la eliminación del comportamiento de rechazo (refusal) mediante una técnica denominada abliterix, orientada a reducir las negativas del modelo ante determinadas peticiones. El modelo base es un transformer híbrido de 1,73 mil millones de parámetros con una ventana de contexto de 262.144 tokens compartida entre entrada y salida.

El modelo está pensado para despliegue en el borde (edge deployment), agentes locales y aplicaciones especializadas. Soporta generación de texto, salida estructurada y llamadas a herramientas, y está entrenado para 16 idiomas, aunque la model card declara solo chino e inglés en sus metadatos. Su tamaño compacto y su formato GGUF lo hacen adecuado para entornos con recursos limitados.

La relevancia actual radica en la combinación de contexto muy largo (256K) con un tamaño reducido y una licencia abierta (LFM Open License v1.0), lo que facilita su integración en pipelines locales. No obstante, la eliminación de rechazos introduce riesgos de seguridad que deben evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | Solo F16 en este repositorio |
| Idiomas soportados | zh, en (metadatos); la model card del modelo base declara 16 idiomas |
| Licencia | LFM Open License v1.0 (lfm-open-license-v1.0) |
| Formato de pesos | GGUF (archivo único LFM3-F16.gguf, ~3,229 GiB) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B emplea una arquitectura híbrida que combina 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 capas de atención global sobre un total de 24 capas. Esta combinación busca eficiencia computacional en contextos largos frente a un transformer puramente atencional. El entrenamiento del modelo base incluye datos para uso de herramientas (tool use) y salida estructurada, según indica la model card.

La variante publicada por GCSA-AiLab aplica una modificación de comportamiento de rechazo mediante abliterix. Según la evaluación histórica del autor, sobre un conjunto fijo de 100 prompts de Abliterix el modelo rechazó 15, y sobre 100 prompts benignos separados la divergencia KL media entre el modelo original y el exportado en la distribución de siguiente token fue de aproximadamente 0,022028. Esa métrica no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en chino e inglés (metadatos) y hasta 16 idiomas según el modelo base.
- Extracción de campos estructurados a partir de conversaciones y generación de argumentos que coinciden con una definición de función (tool calling / function calling).
- Salida estructurada (por ejemplo, JSON) para tareas de extracción y formateo.
- Capacidad de ajuste fino sobre datos de dominio para terminología y formatos específicos.
- Ventana de contexto de 262.144 tokens compartida entre entrada y salida, útil para documentos largos.
- Orientado a agentes locales y despliegue en el borde.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Extracción de campos estructurados: el modelo puede recibir una conversación o un documento y devolver JSON con campos como propietario, tarea y fecha límite, usando `null` para valores ausentes. Su entrenamiento en salida estructurada y tool calling lo hace adecuado para este tipo de tareas acotadas.
- Agentes locales en el borde: con 1,73B de parámetros y formato GGUF F16, puede ejecutarse en dispositivos con recursos moderados para orquestar llamadas a funciones y flujos de varios pasos sencillos.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir o extraer información de contratos, informes o registros extensos sin truncar el contexto.
- Asistente conversacional multilingüe: soporta chino e inglés de forma declarada y hasta 16 idiomas según el modelo base, lo que permite atender conversaciones multi-turno en entornos internacionales.
- Clasificación y enrutamiento de consultas: puede analizar una petición y devolver una llamada a función que indique la acción o el departamento correspondiente, integrándose en sistemas de atención al cliente.
- Generación de argumentos para APIs: dado un esquema de función, el modelo produce los parámetros necesarios para invocar servicios externos, útil en pipelines de automatización.
- Ajuste fino de dominio: al ser un modelo pequeño con licencia abierta, puede reentrenarse sobre terminología y formatos específicos de un sector concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de la modificación de rechazo: 15 rechazos sobre 100 prompts del conjunto Abliterix y una divergencia KL media de aproximadamente 0,022028 sobre 100 prompts benignos. No se incluyen resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo F16 ocupa aproximadamente 3,229 GiB en disco; el uso de memoria depende del runtime y de la longitud de contexto. Con contexto corto, la inferencia F16 requiere del orden de 4 GB de VRAM; con contexto de 256K el consumo crece de forma significativa.
- GPU recomendadas: no hay datos específicos del autor. Por tamaño, el modelo cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4080 y RTX 4090 en F16 con contexto moderado; para contexto muy largo se recomiendan GPUs con más memoria (A100, H100) o cuantización adicional.
- Cabe en GPU consumer: sí, en F16 con contexto moderado en GPUs de 8-12 GB o superiores; el contexto de 256K exige más memoria.
- Opciones de despliegue: runtime de texto con soporte explícito para LFM3 (según la model card). El formato GGUF es compatible con llama.cpp y con runtimes que admitan GGUF; no se confirma compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo base LiquidAI/LFM3-1.7B es el punto de comparación directo; esta variante se diferencia por la eliminación de rechazos y por la exportación a GGUF F16.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-F16 (este) | 1,73B | 262.144 | LFM Open License v1.0 | GGUF F16 |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 262.144 | LFM Open License v1.0 | safetensors (BF16) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminación de rechazos puede debilitar las salvaguardas del modelo; el autor advierte de que se revise la calidad y la seguridad de las salidas para cada tarea.
- El modelo está orientado a tareas acotadas y puede tener dificultades con razonamiento complejo de varios pasos o programación autónoma, según la propia model card.
- La métrica de divergencia KL (0,022028) se calculó sobre un único posición por prompt y no mide diferencias en respuestas completas ni la capacidad retenida.
- Los resultados de evaluación proceden del modelo BF16 original; las variantes cuantizadas pueden diferir.
- La tasa de rechazos no mide la precisión ni la completitud de las respuestas.
- Los metadatos declaran solo chino e inglés, aunque el modelo base declara 16 idiomas; el soporte real de otros idiomas no está verificado en esta variante.
- La licencia LFM Open License v1.0 es de tipo "other"; deben respetarse los términos del modelo base y las leyes aplicables, y conservar avisos de licencia, copyright y atribución al redistribuir.
- Para tareas intensivas en conocimiento conviene incluir material de referencia en el prompt.
- No se debe usar el modelo para causar daño ni infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/blob/0d4a72bead862f4d8af4b887877e41c0c9e616ef/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
- Archivo de pesos GGUF: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-F16/blob/main/LFM3-F16.gguf
