# Cortex-SuperLab/Cortex-001nano

## Resumen

Cortex-001nano es el primer checkpoint base del programa A À Z, desarrollado por Frankenstein-Labs (Cortex-SuperLab), una iniciativa independiente de investigación en IA con origen en Guinea. Se trata de un modelo de lenguaje denso de tipo causal, construido sobre una arquitectura Llama-3.2 modificada, con 437,76 millones de parámetros y una ventana de contexto de 4096 tokens. Su enfoque es la eficiencia computacional y la inferencia en dispositivo (edge AI), apuntando a smartphones y equipos de recursos limitados.

El modelo se distribuye como checkpoint base preentrenado, no como modelo instruido: realiza completado de texto (modelado causal) y carece de comportamiento conversacional o de seguimiento de instrucciones. Está entrenado para francés e inglés, con tokenizador Llama-3.2 (vocabulario de 128.256 tokens) y embeddings atados, lo que reduce el recuento efectivo de parámetros entrenables de la capa de salida.

Es relevante ahora como pieza inicial de un ecosistema que el autor plantea como familia de modelos compactos, aunque en esta versión no se publican datos de entrenamiento, benchmarks ni licencia, y el repositorio no registra descargas ni interacciones. La información disponible procede exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal, Llama-3.2 modificado |
| Parametros totales | 437.760.960 (~437,8 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Frances, ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, ~875 MB) |
| Hidden size | 960 |
| Intermediate size | 2560 |
| Capas | 32 |
| Cabezas de atencion | 15 (KV: 5) |
| Tokenizador | Llama-3.2 (vocabulario 128.256) |
| Embeddings atados | Si |
| Tipo de modelo | Base preentrenado (no instruido) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de tipo decoder-only basado en Llama-3.2, con 32 capas, dimensión oculta de 960, dimensión intermedia de 2560 y 15 cabezas de atención con 5 cabezas de clave-valor (GQA, ratio 3:1). Emplea embeddings atados entre la entrada y la proyección de salida, lo que reduce el número de parámetros efectivos. El tokenizador es el de Llama-3.2, con un vocabulario de 128.256 entradas.

No se publican datos sobre el corpus de entrenamiento: no se indica el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, mezcla de expertos). La model card describe únicamente un proceso metodológico genérico de investigación, ingeniería de datasets y evaluación experimental, sin cifras asociadas.

## Capacidades

- Generación de texto por completado causal (modelado de lenguaje), en francés e inglés.
- Comprensión y generación bilingüe fr/en, según los idiomas declarados.
- Capacidad potencial de razonamiento y código, mencionada como objetivo del programa, pero no validada con benchmarks en la información disponible.
- No soporta tool calling ni function calling de forma nativa (modelo base, sin post-entrenamiento).
- No soporta comportamiento de agente ni razonamiento multi-paso guiado por instrucciones.
- No dispone de modo de pensamiento (thinking), visión ni audio.
- No incluye plantilla de chat ni guardarraíles conversacionales.

## Casos de uso

- Completado de texto en aplicaciones de escritura asistida: el modelo puede continuar frases o párrafos en francés e inglés, adecuado por su tamaño reducido para autocompletado local en editores.
- Prototipado de investigación en modelos compactos: sirve como checkpoint base para experimentos de fine-tuning, evaluación de arquitecturas Llama modificadas o estudios de eficiencia en edge AI.
- Inferencia en dispositivo (smartphones y equipos de bajos recursos): con ~875 MB en BF16 y 437 M de parámetros, es viable en hardware móvil tras cuantización, aunque no se documentan variantes cuantizadas.
- Generación de texto offline: al poder ejecutarse localmente, encaja en escenarios sin conectividad donde se requiera completado de texto bilingüe sin dependencia de la nube.
- Base para ajuste supervisado (SFT) orientado a tareas concretas: al ser un modelo base, requiere post-entrenamiento para clasificación, extracción de información o diálogo; su tamaño facilita iteraciones rápidas de fine-tuning.
- Educación y experimentación docente: permite ilustrar el funcionamiento de un transformer causal y el flujo de preentrenamiento en entornos con GPU de consumo.
- Evaluación comparativa de tokenizadores y arquitecturas compactas: útil para medir el impacto de embeddings atados y GQA en modelos de menos de 500 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos, más memoria para el estado de atención y el caché KV (con contexto de 4096 tokens y 5 cabezas KV, el caché es reducido).
- VRAM estimada en cuantización de 8 bits: en torno a 0,5 GB; en 4 bits, en torno a 0,3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; tarjetas de consumo como RTX 3060, RTX 4060 o superiores son suficientes. También cabe en GPUs integradas y en Apple Silicon.
- Cabe en GPU de consumo: sí, con amplio margen; incluso en hardware móvil tras cuantización.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (etiqueta del repositorio) y endpoints compatibles. No se documentan recetas para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cortex-001nano | 437,8 M | 4096 | fr, en | no disponible | Base, sin benchmarks publicados |
| SmolLM2-360M (Hugging Face) | 360 M | 8192 | en (principalmente) | Apache 2.0 | Base e instruido, con benchmarks publicados |
| Qwen2.5-0.5B | 494 M | 32768 | multilingue | Apache 2.0 | Base e instruido, con benchmarks publicados |
| Llama-3.2-1B | 1,24 B | 131072 | multilingue | Llama 3.2 Community License | Base e instruido, con benchmarks publicados |

La comparación se ofrece como referencia de categoría; no se dispone de datos de rendimiento de Cortex-001nano para contrastar empíricamente con estas alternativas.

## Limitaciones y advertencias

- Modelo base: no sigue instrucciones, no mantiene conversaciones y no incorpora guardarraíles de seguridad.
- Conocimiento limitado y sesgos heredados de los datos de preentrenamiento (web, PDF, código, según la model card), sin documentación sobre su composición.
- Riesgo elevado de alucinación y de generar información inexacta o fabricada.
- Contexto limitado a 4096 tokens, insuficiente para tareas de contexto largo.
- Cobertura lingüística restringida a francés e inglés; no se declaran otros idiomas.
- Licencia no disponible: no puede asumirse uso comercial sin aclaración del autor.
- No está listo para producción sin evaluación adicional y post-entrenamiento, tal como advierte el propio autor.
- Repositorio sin descargas ni interacciones registradas y con fecha de creación futura (2026-12-11), lo que impide verificar su madurez o mantenimiento.
- No se publican datos de entrenamiento, benchmarks ni variantes cuantizadas, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cortex-SuperLab/Cortex-001nano
- Repositorio del autor (Cortex-SuperLab): https://huggingface.co/Cortex-SuperLab
- No se han encontrado papers, blogs, repositorios de código ni demos asociados al modelo en la búsqueda web.
