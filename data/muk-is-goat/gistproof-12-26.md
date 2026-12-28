# MUK-IS-GOAT/GistProof-12.26

## Resumen
GistProof-12.26 es un modelo de lenguaje causal orientado a la suma­rización y verificación de documentos legislativos y de políticas públicas, desarrollado por MUK-IS-GOAT (identificado en la model card como GistProof AI). Se construye como un fusión (merge) de pesos en 16 bits de Qwen2.5-7B-Instruct, ajustado sobre el conjunto de datos FiscalNote/billsum, y genera resúmenes estructurados en inglés divididos en tres secciones: resumen ejecutivo, datos clave y marcas de verificación.

El modelo resuelve un problema concreto: convertir textos densos de facturas legislativas en briefings ejecutivos con señales de cumplimiento y auditoría, incluyendo fechas, plazos, referencias externas y cláusulas de obligación o prohibición. Su relevancia radica en que ataca una tarea de nicho legal con un modelo de 7.615.616.512 pesos y licencia Apache-2.0, lo que permite despliegue autocontenido.

Con solo 13 descargas y 0 likes desde su creación el 24 de diciembre de 2026, se trata de un artefacto reciente y poco validado por la comunidad. La ventana de contexto no está declarada explícitamente en la información disponible, aunque hereda la de Qwen2.5-7B-Instruct; en esta ficha se marca como no disponible en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos distribuidos en 16 bits; el repo pesa 15,2 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only causal de la familia Qwen2, derivado de Qwen/Qwen2.5-7B-Instruct mediante fusión de pesos en 16 bits (merged) y ajuste adicional. La model card indica que no requiere PEFT para su carga, ya que los pesos están fusionados en el repositorio. La arquitectura subyacente emplea atención estándar con decoder causal y plantilla de chat de Qwen, con atención a tokens especiales de rol system/user.

El ajuste se realizó sobre el conjunto FiscalNote/billsum, orientado a documentos legislativos en inglés. Los datos de entrenamiento reportados son: pérdida de entrenamiento 0,5616, pérdida de validación 0,5021, tiempo aproximado de entrenamiento de 5,3 minutos y VRAM pico de 27,3 GB. No se declara en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades
- Generación de texto y suma­rización estructurada en tres secciones (Executive Summary, Key Facts & Figures, Verification Flags).
- Extracción de métricas cuantitativas, fechas e identificadores presentes en el documento fuente.
- Marcado de auditoría: señales sobre fechas y plazos, referencias a provisiones externas y cláusulas de obligación o prohibición.
- Análisis de documentos legales y legislativos en inglés.
- Conversación por turnos mediante plantilla de chat de Qwen (roles system y user).
- Generación en modo determinista si se configura `do_sample=False`.
- Soporte de tool calling / function calling: no declarado en la información disponible.
- Capacidades de agentes o razonamiento multi-paso: no declarado en la información disponible.
- Capacidades multilingües: solo inglés declarado; no se reporta soporte de otros idiomas.
- Modelo de razonamiento con modo thinking: no declarado en la información disponible (no se mencionan etiquetas think).

## Casos de uso
- Resumen automático de facturas legislativas para equipos de asuntos públicos: el modelo recibe el texto completo de un proyecto de ley y devuelve un briefing de tres secciones, permitiendo filtrar grandes volúmenes documentales antes de la revisión humana.
- Auditoría de plazos y obligaciones: la sección de Verification Flags permite localizar fechas límite y cláusulas de prohibición, utilizables como primera pasada para departamentos de cumplimiento normativo.
- Generación de informes ejecutivos para despachos jurídicos: a partir de contratos o políticas internas, el modelo produce un executive summary con datos cuantitativos extraídos, reduciendo el tiempo de lectura inicial.
- Control de calidad documental en pipelines de ingestión: integrar el modelo tras un extractor de texto (PDF/HTML) para producir anotaciones estructuradas que luego se almacenan en bases de datos de compliance.
- Preparación de briefings para stakeholders internos: el modelo traduce lenguaje técnico-legal en un formato consumible por dirección, con secciones fijas y consistencia entre ejecuciones gracias a temperatura baja y decodificación determinista.
- Servicio de API de suma­rización especializada: el repositorio declara compatibilidad con Text Generation Inference y endpoints, por lo que puede desplegarse como servicio HTTP para equipos que envíen documentos en inglés.
- Detección de referencias cruzadas: las marcas de verificación señalan provisiones externas que requieren revisión, útiles en flujos de análisis de impacto regulatorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de entrenamiento y validación (0,5616 y 0,5021) y no incluye MMLU, HumanEval, GSM8K, ROUGE ni otras métricas comparables.

## Requisitos de hardware
- VRAM estimada en 16 bits (bfloat16): aproximadamente 15-16 GB para los pesos del modelo, con overhead adicional según longitud de secuencia y tamaño de lote; la model card reporta un pico de 27,3 GB durante el entrenamiento.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs con al menos 24 GB para inferencia en 16 bits con overhead holgado.
- Caben en GPU de consumo: sí en RTX 4090 (24 GB) con margen limitado; en tarjetas de 12-16 GB se requeriría cuantización a 8 o 4 bits, técnica no declarada explícitamente pero compatible con el pipeline de transformers.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `device_map="auto"`; Text Generation Inference (declarado en los tags); endpoints compatibles declarados. No se declara soporte de GGUF, llama.cpp ni Ollama, aunque serían reproducibles con herramientas externas.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|---|
| GistProof-12.26 | 7.615.616.512 | No disponible | Inglés | Apache-2.0 | Suma­rización legislativa con marcas de verificación | Hugging Face (13 descargas) |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | No disponible en la información proporcionada | Multilingüe | Apache-2.0 | Instrucción general | Amplia, soporte oficial |
| FiscalNote/billsum (datos) | No aplica (dataset) | No aplica | Inglés | No disponible en la información | Suma­rización legislativa | Hugging Face Datasets |

La comparación relevante es con el modelo base Qwen2.5-7B-Instruct: GistProof añade un ajuste específico sobre billsum y un formato estructurado de salida, pero hereda la licencia Apache-2.0. No hay información suficiente para comparar rendimiento contra otros modelos especializados en resumen legal.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan en la información disponible; cabe esperar sesgos heredados de Qwen2.5-7B-Instruct y del corpus FiscalNote/billsum (documentos legislativos estadounidenses en inglés).
- Riesgo de alucinación: el modelo extrae métricas y fechas; cualquier cifra o identificador generado debe validarse contra el documento fuente antes de uso en producción.
- Contexto e idioma: solo inglés declarado; documentos largos pueden exceder la ventana de contexto, que no está documentada en la información proporcionada.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar los términos de FiscalNote/billsum y de Qwen2.5-7B-Instruct por si imponen obligaciones de atribución adicionales.
- Advertencia de producción: con 13 descargas y 0 likes desde su creación, el modelo carece de validación externa; se recomienda evaluar en muestras propias antes de desplegar.
- La model card cita un identificador de repositorio (`GistProof-AI/GistProof-12.26`) distinto del ID real (`MUK-IS-GOAT/GistProof-12.26`), lo que puede causar errores al cargar el modelo.
- La etiqueta del pipeline es `summarization`, pero la carga recomendada usa `AutoModelForCausalLM`, no `AutoModelForSeq2SeqLM`; es necesario ajustar la integración en consecuencia.
- El formato de salida depende del prompt system; no hay garantía de que el modelo respete las tres secciones sin ese prompt.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/MUK-IS-GOAT/GistProof-12.26
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/FiscalNote/billsum
