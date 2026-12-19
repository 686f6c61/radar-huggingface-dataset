# GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M

## Resumen

LFM3-1.7B-Uncensored-GGUF-Q4_K_M es una versión cuantizada en GGUF (formato Q4_K_M) del modelo LiquidAI/LFM3-1.7B, un modelo de lenguaje compacto de 1,73 mil millones de parámetros desarrollado originalmente por Liquid AI para despliegue en el borde y agentes locales. La variante publicada por GCSA-AiLab aplica una modificación de comportamiento de rechazo (etiquetada como "abliterix" y "uncensored") sobre el modelo base, reduciendo las negativas del modelo original a cambio de posibles efectos en la calidad de las respuestas.

El modelo emplea una arquitectura híbrida poco convencional: 24 capas que combinan 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención de ventana deslizante y 6 capas de atención global, lo que permite una ventana de contexto de 262.144 tokens compartida entre entrada y salida. Está orientado a tareas acotadas, generación de texto, salida estructurada y llamadas a herramientas, con soporte de 16 idiomas según el modelo original (los metadatos del Hub declaran chino e inglés).

Su relevancia actual radica en su tamaño reducido (unos 1,024 GiB en Q4_K_M), que permite ejecutarlo en hardware de consumo y en dispositivos de borde, junto con su contexto excepcionalmente largo para su escala. La licencia LFM Open License v1.0 impone condiciones específicas que deben revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas (13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante, 6 capas de atención global) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartida entre entrada y salida |
| Tipos de cuantizacion | Q4_K_M (única variante publicada en este repositorio) |
| Idiomas soportados | Chino (zh) e inglés (en) declarados en metadatos; el modelo original soporta 16 idiomas |
| Licencia | LFM Open License v1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (archivo LFM3-Q4_K_M.gguf, ~1,024 GiB) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-1.7B utiliza una arquitectura híbrida que mezcla convoluciones cortas con compuerta y capas de atención (de ventana deslizante y global) en lugar de un transformer puramente atencional. Esta combinación busca reducir el coste computacional y de memoria de la atención completa manteniendo capacidad de modelado de contexto largo, lo que explica que un modelo de 1,73B pueda sostener una ventana de 256K tokens.

El entrenamiento del modelo original incluye ajuste para uso de herramientas (tool use) y generación de salida estructurada, de modo que puede extraer campos de conversaciones y generar argumentos conformes a una definición de función. La variante de GCSA-AiLab se obtiene mediante una modificación de comportamiento de rechazo sobre el modelo BF16 fuente: según la model card, el modelo original rechazaba 15 de 100 prompts en un conjunto fijo de Abliterix. La evaluación comparativa reportada mide la divergencia KL media de distribuciones de siguiente token sobre 100 prompts benignos, con un valor aproximado de 0,022028 respecto al original, métrica que no mide diferencias de respuesta completa ni la capacidad retenida. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino (16 idiomas en el modelo original).
- Salida estructurada: generación de JSON y extracción de campos a partir de conversaciones o documentos.
- Llamadas a herramientas y funciones (tool calling / function calling), con generación de argumentos ajustados a una definición de función.
- Contexto largo de hasta 262.144 tokens para tareas que requieren referencia extensa.
- Ajuste fino sobre datos de dominio para terminología y formatos específicos.
- Comportamiento de rechazo reducido respecto al modelo original ("uncensored"), con las advertencias de seguridad correspondientes.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- Extracción de datos estructurados de conversaciones: el modelo puede recibir un diálogo o documento y devolver JSON con campos como propietario, tarea y fecha límite, usando null para valores ausentes, tal como se muestra en el ejemplo de la model card.
- Agentes locales en dispositivos de borde: su tamaño de ~1 GiB en Q4_K_M y su soporte de tool calling lo hacen apto para asistentes que ejecutan llamadas a funciones en portátiles, mini-PC o hardware embebido con memoria limitada.
- Procesamiento de documentos largos con contexto de 256K: resumen, búsqueda de información y preguntas sobre contratos, informes o registros extensos que no caben en modelos de contexto corto.
- Clasificación y enrutamiento de consultas: generación de etiquetas o decisiones estructuradas en pipelines de atención al cliente o triaje de tickets, aprovechando la salida JSON.
- Prototipado y experimentación con modelos sin censura: investigación sobre comportamiento de rechazo y evaluación de salvaguardas, dado que la variante reduce las negativas del modelo original.
- Ajuste fino de dominio: punto de partida para fine-tuning en terminología técnica o formatos propietarios, con la ventaja de un modelo pequeño y rápido de entrenar.
- Generación de texto en aplicaciones con presupuesto de memoria reducido: chatbots o asistentes embebidos donde un modelo de 7B o superior no cabe en VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única evaluación reportada es la tasa de rechazo sobre 100 prompts del conjunto Abliterix (15 rechazos en el modelo BF16 original) y la divergencia KL media de ~0,022028 sobre 100 prompts benignos respecto al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,5 GiB para el archivo Q4_K_M (~1,024 GiB), más memoria adicional según la longitud de contexto; con 256K tokens la caché KV puede incrementar sustancialmente el consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GiB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque el modelo está claramente orientado a hardware de consumo y borde.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes GGUF con soporte explícito de LFM3; la model card advierte de usar un runtime de texto con soporte explícito para LFM3.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B-Uncensored-GGUF-Q4_K_M | 1,73B | 262.144 tokens | LFM Open License v1.0 | GGUF Q4_K_M en Hugging Face |
| LiquidAI/LFM3-1.7B (original) | 1,73B | 262.144 tokens | LFM Open License v1.0 | Pesos originales en Hugging Face |
| Modelos de ~1-2B con contexto estándar (p. ej. familias Qwen o Llama de ese tamaño) | ~1-2B | Típicamente 8K-128K | Variables según modelo | No disponible en la información proporcionada |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base LiquidAI/LFM3-1.7B, del que esta variante difiere por la cuantización Q4_K_M y la modificación del comportamiento de rechazo.

## Limitaciones y advertencias

- La modificación del comportamiento de rechazo puede debilitar las salvaguardas del modelo; la model card recomienda revisar la calidad y seguridad de las salidas para cada tarea.
- El modelo está orientado a tareas acotadas y puede tener dificultades con razonamiento complejo de varios pasos o programación autónoma.
- La evaluación de la modificación se limita a una métrica de divergencia KL sobre 100 prompts benignos, que no mide la capacidad retenida ni la calidad de las respuestas completas.
- Los resultados de evaluación corresponden al modelo BF16 original; las variantes cuantizadas pueden comportarse de forma distinta.
- La cuantización Q4_K_M introduce pérdida de precisión respecto al modelo BF16 fuente.
- El contexto útil real depende del runtime, la memoria disponible y los archivos utilizados, no solo de la ventana nominal de 256K.
- La licencia LFM Open License v1.0 impone condiciones específicas; deben revisarse los términos antes de cualquier uso comercial y conservarse los avisos de licencia, copyright y atribución al redistribuir.
- El modelo está entrenado principalmente para inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos de este tamaño; la model card recomienda incluir material de referencia en tareas intensivas en conocimiento.
- No debe usarse para causar daño ni infringir la ley.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M
- Archivo de pesos: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/LFM3-Q4_K_M.gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/LICENSE
- Evaluación técnica (archivo): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Q4_K_M/blob/main/docs/pt.md
- Repositorio de archivo: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-GGUF-Archive/tree/0d4a72bead862f4d8af4b887877e41c0c9e616ef
