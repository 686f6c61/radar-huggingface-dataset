# dsq163/AtomicChat-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

AtomicChat-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización GGUF de la versión sin censura ("uncensored", obtenida mediante técnica de abliteration) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario dsq163 en Hugging Face. El modelo base es un modelo multimodal de tipo image-text-to-text con nomenclatura MoE (35B de parámetros totales con 3B activos, según el nombre del modelo base). El repositorio contiene pesos cuantizados en formato GGUF para su uso con llama.cpp y aplicaciones compatibles como Atomic Chat.

La relevancia de esta ficha radica en que ofrece una variante "abliterated" (sin las capas de rechazo alineadas por RLHF) que permite ejecutar localmente un modelo multimodal de gran tamaño en hardware de consumo gracias a la cuantización agresiva (hasta IQ2_XXS). El repositorio incluye dos versiones de cuantización (v6 y v1.8), una LoRA de reparación ("Repair LoRA") para la v6, y una tabla de comparación de rendimiento entre formatos.

No se dispone de información detallada sobre la arquitectura interna, el entrenamiento, los idiomas soportados ni los benchmarks del modelo base en la información proporcionada; los datos que faltan se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen4-35B-A3B, presumiblemente MoE por la nomenclatura A3B; no confirmado en la información) |
| Parametros totales | 35B (según el nombre del modelo base; no verificado) |
| Parametros activos | 3B (según la nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS, AD-Q4_K_M (y presumiblemente otros formatos; la model card menciona "ocho formatos GGUF" en la comparativa) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); también se mencionan Safetensors BF16, FP8 y NVFP4 en la versión 1.8, y una variante MLX 4-bit |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base Qwen4-35B-A3B (tipo transformer, MoE, híbrido, etc.), ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo único que se indica es que el modelo base es Qwen/Qwen4-35B-A3B, con pipeline image-text-to-text, lo que implica capacidad multimodal de entrada de imagen y texto.

La variante "Uncensored" se ha obtenido mediante abliteration, una técnica que elimina o atenúa las direcciones de activación asociadas al rechazo de contenido, produciendo un modelo con menos restricciones de seguridad. La cuantización GGUF se ha realizado con imatrix (matriz de importancia) y se ofrece en dos versiones: v1.8 (original) y v6 (actual, con una Repair LoRA separada). Según la model card, en 2.400 ejecuciones emparejadas, la v6 con Repair usó un 19,1 % menos de tokens de salida y tardó un 17,1 % menos de tiempo que la v1.8.

## Capacidades

- Generación de texto y conversación multi-turno (capacidad estándar de un modelo de lenguaje; no detallada en la información).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de visión por computador como descripción de imágenes o razonamiento visual.
- Modo "uncensored": ausencia de filtros de rechazo típicos, útil para aplicaciones que requieren respuestas sin restricciones temáticas.
- Ejecución local mediante llama.cpp y aplicaciones compatibles (Atomic Chat).
- No se especifica soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües en la información disponible.
- No se menciona modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso

- **Investigación en seguridad y alineación**: el modelo abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas con la versión original para analizar sesgos y riesgos.
- **Generación creativa sin restricciones**: escritura de ficción, guiones o contenido creativo que requiera temáticas que los modelos alineados suelen rechazar, ejecutado localmente para mantener privacidad.
- **Procesamiento de imágenes en local**: al ser image-text-to-text, puede usarse para describir imágenes, extraer información de capturas o documentos escaneados sin enviar datos a la nube.
- **Asistente personal offline**: despliegue en un equipo con GPU de consumo usando cuantizaciones IQ2/IQ3 para tener un asistente multimodal sin conexión.
- **Evaluación de cuantizaciones**: el repositorio ofrece múltiples formatos (IQ2_XXS a Q4_K_M) y dos versiones (v1.8 y v6), lo que permite comparar calidad y rendimiento entre niveles de compresión para elegir el equilibrio adecuado.
- **Integración en pipelines de llama.cpp**: uso como backend en aplicaciones que ya utilizan llama.cpp, aprovechando la compatibilidad GGUF y la posibilidad de cargar la Repair LoRA para mejorar la calidad de la v6.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una comparativa de rendimiento entre ocho formatos GGUF ("Performance across all eight GGUF formats") y datos de eficiencia de la v6 frente a la v1.8 (19,1 % menos tokens de salida y 17,1 % menos tiempo en 2.400 ejecuciones emparejadas), pero no se incluyen métricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma explícita. El tamaño del repo es de 517,5 GB, pero incluye todos los formatos y versiones; no se debe inferir el tamaño de un shard concreto a partir de ese dato. Las cuantizaciones IQ2/IQ3 permiten teóricamente ejecutar modelos de 35B en GPUs de consumo, pero no se confirma en la información.
- **GPU recomendadas**: no disponible.
- **¿Cabe en GPU de consumo?**: no disponible (depende de la cuantización elegida; las variantes IQ2_XXS e IQ2_XS están diseñadas para minimizar el uso de memoria, pero no se especifican requisitos).
- **Opciones de despliegue**: llama.cpp (mencionado explícitamente), Atomic Chat (aplicación del autor), y presumiblemente cualquier frontend compatible con GGUF. También se menciona una variante MLX 4-bit para Apple Silicon.
- **Latencia y throughput**: no disponible, salvo la comparación relativa v6 vs v1.8 (17,1 % menos tiempo).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (mismo tamaño o misma tarea) con parámetros, contexto, rendimiento o licencia que permitan una comparación rigurosa. Se menciona el modelo base Qwen/Qwen4-35B-A3B como referencia, pero sin especificaciones detalladas.

## Limitaciones y advertencias

- **Sesgos y seguridad**: al ser una versión "uncensored" obtenida por abliteration, el modelo puede generar contenido dañino, ofensivo o ilegal sin rechazo. No es adecuado para aplicaciones orientadas al público sin filtros adicionales.
- **Riesgo de alucinación**: no se dispone de datos sobre la tasa de alucinación; los modelos abliterated pueden degradar la coherencia y la precisión factual.
- **Calidad de cuantización**: las cuantizaciones IQ2_XXS e IQ2_XS son muy agresivas y pueden degradar notablemente la calidad de salida; se recomienda usar formatos superiores (IQ4_XS, Q4_K_M) si el hardware lo permite.
- **Idiomas**: no se especifican los idiomas soportados; no se garantiza un buen rendimiento en castellano.
- **Licencia**: apache-2.0, lo que permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener sus propias condiciones que deben verificarse.
- **Repositorio de terceros**: el autor es dsq163, no el equipo oficial de Qwen; la cuantización y la abliteration no están verificadas por el desarrollador original.
- **Datos incompletos**: no se dispone de información sobre contexto máximo, arquitectura exacta, benchmarks ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/dsq163/AtomicChat-Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local (Atomic Chat): https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq
- Colección Uncensored de AtomicChat: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- API Uncensored: https://aimlapi.com/uncensored-ai-api
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en los metadatos)
