# MaCC1105/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una reedición sin censura del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario MaCC1105 y cuantizada por AtomicChat. Se distribuye en formato GGUF para su ejecución local con llama.cpp y aplicaciones compatibles como Atomic Chat. El modelo base es un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura "35B-A3B", y con capacidad de entrada imagen-texto.

La variante "Uncensored" se obtiene mediante técnicas de abliteration, que eliminan direcciones del espacio de activaciones asociadas a rechazos de contenido, y se acompaña de una tabla de cuantización con imatrix (importancia matricial) para preservar calidad en bits bajos. El repositorio ofrece dos versiones (v1.8 original y v6 actual con un LoRA de reparación opcional), ocho formatos de cuantización GGUF (desde IQ2_XXS hasta Q4_K_M y superiores) y pesos safetensors en BF16, FP8 y NVFP4 para la versión 1.8.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B con activación de 3B en hardware de consumo, con capacidad multimodal y sin las restricciones de contenido del modelo original, lo que interesa a desarrolladores que necesitan modelos locales sin filtros para investigación, generación creativa o análisis de contenido sensible. La licencia Apache 2.0 facilita el uso comercial, aunque la ausencia de salvaguardas de seguridad implica riesgos que deben gestionarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, multimodal (image-text-to-text) |
| Parametros totales | ~35.000 millones (según nomenclatura del modelo base) |
| Parametros activos | ~3.000 millones por token (según nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XXS, AD-IQ2_XS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M y otros formatos AD; Safetensors: BF16, FP8, NVFP4 (v1.8); MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 archivos), Safetensors, MLX |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El pipeline declarado es image-text-to-text, lo que indica soporte multimodal de entrada de imágenes y texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La variante Uncensored se genera mediante abliteration, una técnica que identifica y elimina las direcciones de activación responsables de los comportamientos de rechazo, y se cuantiza con imatrix (importancia matricial) para minimizar la pérdida de calidad en cuantizaciones agresivas. La versión v6 incorpora además un LoRA de reparación separado (Repair LoRA) que, según el autor, reduce el número de tokens de salida en un 19,1% y el tiempo de generación en un 17,1% frente a la versión 1.8 en 2.400 ejecuciones emparejadas. No se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4, aunque no se documentan métricas específicas.
- Matemáticas y tareas analíticas: presumiblemente soportadas por el modelo base, sin datos verificados en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas soportados.
- Modo "uncensored": ausencia de rechazos de contenido gracias a la abliteration, lo que permite generar contenido que el modelo original filtraría.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA y análisis de sesgos: el modelo permite estudiar cómo la abliteration afecta al comportamiento del modelo base, comparando respuestas con y sin filtros en entornos controlados de laboratorio.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia, contenido adulto, temas controvertidos) sin los rechazos del modelo original, útil para autores que necesitan borradores sin censura previa.
- Análisis de contenido sensible en entornos de moderación: el modelo puede procesar y describir imágenes o textos que otros modelos rechazarían, lo que resulta útil en pipelines de moderación que necesitan clasificar material explícito o violento.
- Ejecución local en hardware de consumo: al ser un MoE con ~3B parámetros activos y cuantizaciones GGUF desde IQ2_XXS, puede desplegarse en GPUs consumer (por ejemplo, RTX 4090 con 24 GB) mediante llama.cpp u Ollama, con latencia reducida gracias a la activación dispersa.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en flujos locales sin depender de APIs externas.
- Experimentación con cuantizaciones extremas: el repositorio ofrece ocho formatos GGUF con imatrix, lo que permite a desarrolladores evaluar el compromiso entre tamaño, velocidad y calidad en un MoE grande para decidir el formato óptimo en producción.
- Integración en aplicaciones de escritorio: Atomic Chat y llama.cpp pueden cargar los shards GGUF directamente, lo que facilita incrustar el modelo en asistentes locales de escritorio con capacidades multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado por el autor es la comparación entre versiones: en 2.400 ejecuciones emparejadas, la versión v6 con Repair LoRA usó un 19,1% menos de tokens de salida y tardó un 17,1% menos de tiempo que la versión 1.8. No se ofrecen métricas de MMLU, HumanEval, GSM8K ni de calidad multimodal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 517,5 GB en total, pero cada cuantización GGUF individual es mucho menor. Como referencia orientativa no verificada, un MoE de 35B en Q4_K_M suele requerir del orden de 20-24 GB de VRAM, y en IQ2_XXS del orden de 12-14 GB, pero estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo, GPUs con 24 GB o más (RTX 4090, A6000, A100, H100) serían las candidatas habituales, pero no hay confirmación del autor.
- Cabe en GPU consumer: probablemente sí en cuantizaciones bajas (IQ2/IQ3) en GPUs de 12-24 GB, pero no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, Atomic Chat, Ollama (compatible con GGUF), MLX (variante 4-bit separada). No se mencionan vLLM ni TGI para esta distribución GGUF.
- Latencia y throughput estimados: no disponible; solo se indica la mejora relativa de v6 frente a v1.8 (17,1% menos tiempo, 19,1% menos tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF, Safetensors, MLX | Variante sin censura con abliteration e imatrix |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | Safetensors | Modelo original con filtros de seguridad |
| Qwen3.8-27B-GGUF (AtomicChat) | ~27B | no disponible | no disponible | GGUF | Referenciado en el mismo ecosistema AtomicChat, sin datos comparativos |
| Modelos MoE similares (p. ej. Mixtral 8x7B) | ~47B totales / ~13B activos | no disponible | Apache 2.0 | GGUF, Safetensors | Alternativa MoE de referencia, sin comparación directa publicada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Ausencia de salvaguardas: la abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o éticamente problemático sin advertencia. No debe desplegarse en aplicaciones orientadas al público sin una capa de moderación externa.
- Riesgo de alucinación: como todo modelo generativo, puede producir información falsa; la ausencia de filtros no reduce este riesgo y puede agravarlo en temas sensibles.
- Sesgos conocidos: no se documentan sesgos específicos, pero la abliteration puede alterar el comportamiento del modelo de formas no caracterizadas por el autor.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar su comportamiento en contextos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado sin filtros.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria nula; la calidad de las cuantizaciones extremas (IQ2_XXS) puede degradarse significativamente; la versión v6 requiere cargar un LoRA de reparación separado para obtener las mejoras declaradas.
- El tamaño del repositorio (517,5 GB) implica descargas muy pesadas si se quieren todas las variantes; conviene descargar solo los shards de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MaCC1105/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- API Uncensored: https://aimlapi.com/uncensored-ai-api
