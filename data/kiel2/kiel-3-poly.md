# kiel2/Kiel-3-Poly

## Resumen

Kiel-3-Poly es un modelo de embeddings densos de 3.000 millones de parámetros desarrollado por KielTech (`kiel2`), construido sobre el backbone `Qwen/Qwen2.5-3B-Instruct` y ajustado mediante QLoRA con aceleración de Unsloth. Su propósito es mapear texto multilingüe, fragmentos de código Python y documentación de seguridad a un espacio vectorial denso de 2.048 dimensiones, optimizado para similitud coseno.

El modelo está orientado a tareas de recuperación semántica cross-lingüe, generación aumentada por recuperación (RAG), auditoría automática de código y razonamiento en el dominio de ciberseguridad. A diferencia de los embeddings ligeros tipo BERT (768 dimensiones, 110-335M parámetros), Kiel-3-Poly apuesta por una representación de mayor capacidad (2.048 dimensiones) apoyada en un decoder transformer de 3B, lo que permite capturar matices en consultas técnicas y código.

Su relevancia actual radica en la combinación de tres dominios poco cubiertos conjuntamente por los modelos de embeddings convencionales: multilingüismo, código Python y seguridad. La licencia Apache 2.0 y la compatibilidad con `sentence-transformers` y Text Embeddings Inference facilitan su integración en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2), adaptado como sentence transformer |
| Parametros totales | 3B (según model card; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | 4-bit (usada durante el fine-tuning QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | Multilingüe e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`) |
| Dimension de salida | 2.048 |
| Funcion de similitud | Similitud coseno |
| Pipeline | feature-extraction |
| Tamano del repo | 6,2 GB |

## Arquitectura y entrenamiento

Kiel-3-Poly parte de `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder de 3B parámetros, y lo convierte en un modelo de embeddings densos mediante fine-tuning con QLoRA (cuantización 4-bit, gradient checkpointing y filtrado estricto por longitud) acelerado con Unsloth. La salida se proyecta a un vector de 2.048 dimensiones y se compara mediante similitud coseno.

El entrenamiento emplea Multiple Negatives Ranking Loss sobre cuatro corpus diferenciados: tripletas QQP para equivalencia semántica y paráfrasis; CodeSearchNet (Python) para alinear documentación con sintaxis de código; corpus multilingües para alineamiento cross-lingüe; y corpus curados de ciberseguridad que incluyen trazas de revisión automática de código, comprobaciones de validación de JWT y patrones de mitigación de vulnerabilidades. No se especifican en la documentación disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Generación de embeddings densos de 2.048 dimensiones para texto, código Python y documentación de seguridad.
- Recuperación semántica cross-lingüe y alineamiento entre idiomas.
- Búsqueda semántica de código (code search) alineando consultas en lenguaje natural con funciones Python.
- Similitud y detección de paráfrasis entre fragmentos de texto.
- Soporte para RAG (generación aumentada por recuperación) como encoder de documentos y consultas.
- Análisis de seguridad: representación de trazas de revisión de código, validación de JWT y patrones de vulnerabilidades.
- Integración con `sentence-transformers` y Text Embeddings Inference (endpoints compatibles).
- No dispone de capacidades generativas de chat, tool calling ni razonamiento multi-paso: el pipeline es exclusivamente `feature-extraction`.

## Casos de uso

- Búsqueda semántica de código en repositorios Python: indexar funciones y docstrings con embeddings de 2.048 dimensiones y recuperar fragmentos relevantes a partir de consultas en lenguaje natural, aprovechando el entrenamiento específico sobre CodeSearchNet.
- RAG para documentación técnica multilingüe: usar el modelo como encoder de chunks y consultas en pipelines de recuperación cross-lingüe, con ventana de 8.192 tokens que permite indexar documentos largos sin troceado agresivo.
- Auditoría automática de código de seguridad: representar trazas de revisión, comprobaciones de JWT y patrones de mitigación para recuperar casos similares ante nuevas vulnerabilidades detectadas.
- Detección de duplicados y paráfrasis en bases de conocimiento: comparar embeddings con similitud coseno para identificar entradas redundantes o consultas equivalentes en sistemas de soporte.
- Clasificación y clustering de incidencias de seguridad: agrupar informes y alertas por similitud semántica para priorizar triaje en equipos SOC.
- Motor de recomendación de fragmentos de código: dada una descripción funcional, recuperar implementaciones existentes en el repositorio para reutilización o revisión.
- Enrutamiento de consultas en asistentes técnicos: usar la representación vectorial para dirigir preguntas de usuario a la base de conocimiento o al módulo especializado correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 6-7 GB para los 3B parámetros más overhead de activaciones; el repo ocupa 6,2 GB en safetensors.
- VRAM estimada en cuantización 4-bit: aproximadamente 2-3 GB, viable en GPUs consumer de gama media.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto throughput; RTX 4090 o RTX 3090 para inferencia en fp16; RTX 3060/4060 Ti (12-16 GB) para cuantización 4-bit.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización 4-bit y en 12-16 GB en fp16.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), y servidores compatibles con endpoints de embeddings; no se documenta soporte específico para vLLM, llama.cpp u Ollama (el pipeline es feature-extraction, no generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Notas |
|---|---|---|---|---|---|
| Kiel-3-Poly | 3B | 8.192 | 2.048 | Apache 2.0 | Multilingüe + código + seguridad |
| Qwen3-Embedding-0.6B | 0,6B | 32.768 | 1.024 | Apache 2.0 | Multilingüe, más ligero |
| BGE-M3 | 0,57B | 8.192 | 1.024 | MIT | Multilingüe, multi-función (dense/sparse/colbert) |
| CodeBERT / GraphCodeBERT | 0,125B | 512 | 768 | MIT | Específico de código, contexto corto |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparación se limita a parámetros, contexto, dimensión y licencia.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad de recuperación; el rendimiento real en tareas downstream no está verificado.
- El recuento de parámetros (3B) procede de la model card y está marcado como no verificado.
- El modelo está especializado en Python y seguridad; su rendimiento en otros lenguajes de programación o dominios no está documentado.
- Aunque se declara multilingüe, solo se especifica inglés como idioma concreto; la cobertura real de otros idiomas no está detallada.
- Al ser un modelo de embeddings, no genera texto ni soporta tool calling; no debe usarse como LLM conversacional.
- Riesgo de sesgos heredados del backbone Qwen2.5-3B-Instruct y de los corpus de entrenamiento (QQP, CodeSearchNet) no evaluado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen2.5-3B-Instruct (Apache 2.0) en el despliegue final.
- No se documentan cuantizaciones de inferencia oficiales (GGUF, AWQ, GPTQ); el usuario deberá generarlas si las necesita.
- El identificador del modelo en la model card (`kieltech-models/Kiel-3-Poly`) difiere del ID del repositorio (`kiel2/Kiel-3-Poly`), lo que puede causar errores al cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-3-Poly
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
- Unsloth: https://github.com/unslothai/unsloth
