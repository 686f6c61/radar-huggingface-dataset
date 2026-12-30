# GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16

## Resumen

LFM3-1.7B-Uncensored-MLX-BF16 es una exportación a formato MLX en precisión BF16 del modelo LiquidAI/LFM3-1.7B, publicada por GCSA-AiLab el 15 de diciembre de 2026. El modelo subyacente es un transformer híbrido de 1,73 mil millones de parámetros diseñado por Liquid AI para despliegue local en el borde (edge deployment) y agentes especializados. La variante aquí descrita aplica un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) que reduce la tasa de negativas del modelo original.

Se trata de un modelo de generación de texto a texto con soporte de salida estructurada y tool calling, orientado a tareas acotadas como extracción de campos, generación de argumentos para funciones y conversación en entornos locales. Su contexto nominal es de 262.144 tokens compartidos entre entrada y salida, aunque el contexto utilizable depende del runtime y de la memoria disponible.

La relevancia de esta publicación radica en dos factores: primero, ofrece una versión sin filtros de seguridad reforzados del modelo de Liquid AI, lo que puede interesar a investigadores en seguridad y alineación; segundo, está empaquetada específicamente para MLX, el framework de Apple silicon, lo que facilita su ejecución en Macs con chips M-series sin conversión adicional. El repositorio ocupa 3,5 GB y contiene un único archivo de pesos de aproximadamente 3,237 GiB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas con 13 convoluciones cortas con compuerta (gated short convolutions), 5 capas de atención con ventana deslizante y 6 capas de atención global |
| Parámetros totales | 1.728.801.536 (aproximadamente 1,73B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K), compartidos entre entrada y salida |
| Tipos de cuantización | BF16 (única versión incluida en este repositorio); el autor menciona variantes cuantizadas en otros repositorios de la serie |
| Idiomas soportados | zh, en según metadatos; la model card upstream cita soporte para 16 idiomas, incluidos inglés, chino y japonés |
| Licencia | LFM Open License v1.0 (campo license: other en metadatos) |
| Formato de pesos | safetensors (MLX), BF16 |

Otros datos: librería mlx, pipeline text-generation, tamaño del repositorio 3,5 GB, archivo de pesos único de aproximadamente 3,237 GiB, 291 descargas y 0 likes en el momento de la consulta. Modelo base: LiquidAI/LFM3-1.7B.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida poco convencional para su tamaño: de las 24 capas, 13 son convoluciones cortas con compuerta, 5 son capas de atención con ventana deslizante y 6 son capas de atención global. Esta combinación busca reducir el coste computacional y de memoria de la atención completa manteniendo la capacidad de recuperar información a largo plazo, algo coherente con la ventana de contexto de 256K tokens. No se trata de un MoE, ya que los 1,73B parámetros están todos activos en cada paso.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo upstream. La model card sí indica que el entrenamiento incluye uso de herramientas (tool use) y salida estructurada, y que el modelo puede ajustarse (fine-tuning) con datos de dominio para terminología y formatos concretos. La variante aquí publicada incorpora una modificación de comportamiento de rechazo mediante abliteration, técnica que proyecta fuera de los pesos las direcciones asociadas a respuestas de negativa.

## Capacidades

- Generación de texto conversacional en inglés y chino (y potencialmente otros idiomas según la model card upstream, que cita 16).
- Salida estructurada: generación de JSON y otros formatos con campos definidos, incluido uso de null para valores ausentes.
- Tool calling y function calling: la model card upstream indica entrenamiento específico para extraer campos de conversaciones y generar argumentos compatibles con una definición de función.
- Extracción de información de conversaciones: el ejemplo oficial pide devolver JSON con propietario, tarea y fecha límite a partir de un texto.
- Soporte de agentes en tareas acotadas: el modelo está pensado para aplicaciones locales y flujos con pasos bien definidos.
- Capacidad multilingüe nominal en chino e inglés; el japonés y otros idiomas se mencionan en la documentación upstream pero no se garantizan en esta exportación.
- Comportamiento de rechazo reducido respecto al modelo base: en el conjunto fijo de 100 prompts de Abliterix, el modelo rechazó 15.

## Casos de uso

- Extracción de campos estructurados en pipelines de procesamiento documental: el modelo puede recibir un texto libre (correos, transcripciones, notas) y devolver JSON con campos predefinidos, usando null para ausentes. Es adecuado porque fue entrenado con salida estructurada y su tamaño permite ejecutarlo en local sin GPU dedicada.
- Asistentes de función en aplicaciones de escritorio para Mac: al estar en formato MLX, puede cargarse directamente en un runtime MLX de Apple silicon y usarse para decidir qué función invocar y con qué argumentos en una app local.
- Clasificación y etiquetado de conversaciones: con contexto de 256K tokens nominal, puede procesar hilos largos de chat y emitir etiquetas o resúmenes estructurados; su tamaño de 1,73B mantiene el coste de inferencia bajo.
- Prototipado de agentes locales en investigación: investigadores que necesitan un modelo sin rechazos reforzados para estudiar comportamiento, sesgos o robustez pueden usar esta variante en entornos controlados.
- Generación de plantillas y argumentos de API en herramientas internas: dado el entrenamiento en tool use, puede convertir lenguaje natural en llamadas con parámetros tipados, integrándose en scripts de automatización.
- Evaluación de seguridad y alineación: el repositorio incluye métricas de KL (aproximadamente 0,022028 de divergencia media frente al original en 100 prompts benignos) que sirven como referencia para estudiar el efecto de la abliteration.
- Generación de texto en chino e inglés en entornos sin conexión: para aplicaciones de escritorio o dispositivos con memoria limitada que requieran respuestas en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos aportados por el autor son:

| Métrica | Valor | Notas |
|---|---|---|
| Tasa de rechazo en Abliterix (100 prompts) | 15 rechazos | Medido sobre el modelo BF16 de origen |
| Divergencia KL media frente al original | ~0,022028 | 100 prompts benignos, distribución de siguiente token en una posición por prompt |
| Diferencia de pesos exportados | No disponible | El autor no publica comparación de pesos |

El propio autor advierte que la KL no mide diferencias en respuestas completas ni el porcentaje de capacidad retenida, y que las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: con pesos BF16 de aproximadamente 3,24 GiB, se necesita al menos 4 GB de memoria libre para cargar el modelo; el contexto largo (hasta 256K tokens) incrementa el consumo de forma significativa y no es viable en configuraciones de poca memoria.
- GPU recomendadas: al estar en formato MLX, está orientado a Apple silicon (chips M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No se proporcionan requisitos para GPU NVIDIA o AMD en esta publicación.
- ¿Cabe en GPU de consumo? En Macs con memoria unificada de 8 GB o superior es viable con contexto corto; en tarjetas gráficas convencionales requeriría conversión a otro formato (por ejemplo GGUF) no incluida en este repositorio.
- Opciones de despliegue: runtime MLX con soporte explícito para LFM3 (la model card advierte que se use un runtime de texto con soporte explícito para esta arquitectura). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta exportación concreta.
- Latencia y throughput: no disponibles.
- Descarga: `hf download GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16 --local-dir ./LFM3-1.7B-Uncensored-MLX-BF16`, con opción `--dry-run` para previsualizar archivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| LFM3-1.7B-Uncensored-MLX-BF16 | 1,73B | 262.144 tokens | Híbrida (convoluciones + atención deslizante + global) | LFM Open License v1.0 | safetensors MLX BF16 | Variante sin filtros reforzados, solo MLX |
| LiquidAI/LFM3-1.7B | 1,73B | 262.144 tokens | Híbrida | LFM Open License v1.0 | safetensors (formato original) | Modelo base con filtros de seguridad estándar |
| Otros modelos de ~1,7B (p. ej. familias tipo Qwen o Llama de tamaño similar) | ~1,5-2B | Variable, típicamente 8K-128K | Transformer denso | Variables | safetensors, GGUF | No se dispone de datos comparativos específicos en la información proporcionada |

No se dispone de comparativas de rendimiento publicadas entre esta variante y alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Filtrado de seguridad reducido: el proceso de abliteration elimina parte de los mecanismos de rechazo. El modelo puede generar contenido sensible, controvertido o inapropiado. El autor recomienda uso en investigación, pruebas o entornos controlados, y evitar producción o aplicaciones comerciales de cara al público.
- Riesgo de alucinación: al ser un modelo de 1,73B, el autor advierte que es adecuado para tareas acotadas y puede tener dificultades con razonamiento complejo de varios pasos o programación autónoma. Para tareas intensivas en conocimiento recomienda incluir material de referencia en el prompt.
- Limitaciones de idioma: oficialmente soporta chino e inglés en esta exportación; la model card upstream menciona 16 idiomas pero no se garantiza su calidad en esta variante.
- Restricciones de licencia: LFM Open License v1.0 (campo license: other). Es obligatorio conservar avisos de licencia, copyright y atribución al redistribuir; deben cumplirse los términos upstream y la legislación aplicable. No se detallan aquí las cláusulas específicas de uso comercial más allá de la advertencia del autor.
- Dependencia de runtime: requiere un runtime MLX con soporte explícito para LFM3; otros runtimes (llama.cpp, vLLM, TGI) no están contemplados en esta publicación.
- Las métricas de evaluación del autor (tasa de rechazo y KL) se midieron sobre el modelo BF16 de origen en configuraciones concretas y no miden calidad de respuesta ni capacidad retenida.
- Responsabilidad legal y ética: el autor declara no asumir responsabilidad por las consecuencias del uso del modelo.

## Enlaces

- Repositorio principal: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Configuración oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/config.json
- Licencia: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/LICENSE
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/en.md
- Documentación en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/zh-CN.md
- Documentación en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/zh-TW.md
- Documentación en japonés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/ja.md
- Documentación en coreano: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/ko.md
- Documentación en francés: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/fr.md
- Documentación en portugués: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-BF16/blob/main/docs/pt.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-Archive/blob/main/docs/technical-en.md#modification-and-bf16-evaluation
- Archivo del README original: https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/blob/f1801f213782caa8fd0e127f943ed496375fc3d3/README.md
- Archivos fuente (commit f1801f21): https://huggingface.co/GCSA-AiLab/LFM3-1.7B-Uncensored-MLX-Archive/tree/f1801f213782caa8fd0e127f943ed496375fc3d3
