# Aperfold/Dabl-1-GGUF

## Resumen

Dabl 1 GGUF es una cuantización en formato GGUF de Dabl 1, un modelo derivado de Qwen/Qwen4-35B-A3B publicado por Aperfold. La ficha corresponde al repositorio Aperfold/Dabl-1-GGUF, que empaqueta los pesos para su uso con llama.cpp y otros motores compatibles con GGUF. El modelo base es un transformer disperso (MoE) de gran tamaño, adaptado en dos pasos: primero con una variante uncensored de Qwen4-35B-A3B y después con una abliteración, y finalmente con un adaptador LoRA de rango 32 fusionado en 190 matrices de atención, espacio de estados y feed-forward compartidas almacenadas en F16.

El autor declara 56.376.690.560 parámetros totales en el GGUF de texto, incluyendo la tabla de n-gramas y MTP, con expertos enrutados en cuantización IQ4_XS. La longitud de contexto configurable llega hasta 1.048.576 tokens, aunque el propio autor advierte que el contexto máximo no garantiza precisión de recuperación ni velocidad a esa longitud. El repositorio pesa 63,9 GB y el archivo principal IQ4_XS ocupa 31,95 GB.

Es relevante ahora porque ofrece una opción local de un MoE de decenas de miles de millones de parámetros con licencia Apache 2.0, orientada a despliegues en llama.cpp con expertos en RAM del sistema y algunas capas en GPU, además de compatible con endpoints. La model card no reclama rankings comparativos ni rendimiento a ventana completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso derivado de Qwen/Qwen4-35B-A3B (con expertos enrutados, tabla de n-gramas y MTP) |
| Parametros totales | 56.376.690.560 (metadatos Hub y GGUF de texto) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens en configuración; el autor advierte que el máximo no garantiza precisión ni velocidad |
| Tipos de cuantizacion | GGUF con expertos enrutados en IQ4_XS; matrices seleccionadas en F16; caché KV q4_0 en el ejemplo de lanzamiento; imatrix |
| Idiomas soportados | Inglés y ruso (en, ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Dabl 1 parte de Qwen/Qwen4-35B-A3B, un modelo MoE, y se construye a través de una variante uncensored (OpenUncensored/Qwen4-35B-A3B-Uncensored) y una abliteración posterior. El autor indica que el GGUF de texto almacena 56.376.690.560 parámetros incluyendo la tabla de n-gramas y MTP. Los expertos enrutados se cuantizan en IQ4_XS y se fusionó un adaptador LoRA de rango 32 en 190 matrices de atención, espacio de estados y feed-forward compartidas, almacenadas en F16.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El autor tampoco publica en la model card una descripción de innovaciones adicionales como decodificación especulativa más allá de la mención a MTP. El ejemplo de ejecución usa llama-server con -ngl 16, --cpu-moe, -fa on y caché KV q4_0, lo que indica un perfil de despliegue híbrido entre GPU y RAM del sistema.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Razonamiento de múltiples pasos mediante la familia Qwen4-35B-A3B, con MTP incluido en los pesos.
- Soporte de tool calling y function calling heredado del modelo base, según los tags de endpoints compatibles.
- Uso como agente conversacional con ventanas de contexto largas configurables hasta 1.048.576 tokens, con las advertencias del autor sobre rendimiento.
- Compatibilidad con llama.cpp y servidores OpenAI-compatible (endpoint /v1).
- Variante derivada de uncensored/abliterated, orientada a reducir rechazos; el alcance exacto no se detalla.
- Capacidades multilingües limitadas a inglés y ruso según los metadatos.
- No se documentan capacidades de visión, audio ni thinking mode en la información disponible.

## Casos de uso

- Asistente conversacional local en inglés o ruso: puede ejecutarse con llama-server y servir en /v1 para integrarse en aplicaciones con API OpenAI-compatible, usando una ventana de 8192 tokens como en el ejemplo del autor.
- Generación de código con tool calling: el modelo base soporta function calling, por lo que puede integrarse en pipelines de asistencia al desarrollador o automatización de tareas.
- Agentes de múltiples pasos: la combinación de contexto largo y tool calling permite orquestar flujos con varias llamadas a herramientas en un único servidor local.
- Procesamiento de documentos extensos: la ventana configurable llega hasta 1.048.576 tokens, útil para resumir o consultar documentos largos, siempre que se valide la precisión de recuperación a esa longitud.
- Investigación en modelos uncensored: el linaje basado en variantes uncensored y abliterated resulta adecuado para estudiar comportamiento de rechazo y alineación en entornos controlados.
- Evaluación de cuantizaciones GGUF: el repositorio incluye manifiesto SHA-256 y una cuantización IQ4_XS de 31,95 GB, útil para comparar calidad y consumo de memoria en llama.cpp.
- Despliegue en estaciones de trabajo con RAM abundante: el perfil --cpu-moe y -ngl 16 permite repartir expertos en RAM y capas en GPU para inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una corrección sobre evaluaciones pasadas: una tabla histórica de 48Q combinaba dos conjuntos de 24 preguntas, con totales registrados de 23/24 + 23/24 = 46/48 para una build anterior (IoN) con razonamiento en un conjunto y modo checked en otro; Fast obtuvo 18/24 en el segundo conjunto con un presupuesto de salida distinto. El autor aclara que esos registros no tienen un vínculo verificado con el GGUF público actual y que la model card no hace afirmaciones de ranking entre modelos ni de rendimiento a ventana completa. Las ejecuciones de 48Q son independientes del dataset de razonamiento MoA de 28 tareas. No se ofrecen cifras actuales utilizables como benchmark del repositorio.

## Requisitos de hardware

- El archivo principal IQ4_XS ocupa 31,95 GB; el repositorio completo pesa 63,9 GB, por lo que conviene descargar solo el GGUF y el manifiesto SHA256SUMS.txt.
- El autor recomienda un perfil que coloca expertos en RAM del sistema y algunas capas en GPU. No se publican cifras exactas de VRAM por capa.
- El ejemplo usa -ngl 16, --cpu-moe, -fa on y caché KV q4_0 con -c 8192, compatible con GPU de consumo con VRAM suficiente para las capas descargadas y RAM del sistema para los expertos.
- El consumo de memoria crece con la longitud de contexto; los ajustes de contexto máximo no garantizan velocidad ni precisión.
- Motor recomendado: build de llama.cpp con soporte para esta familia. El autor no detalla compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aperfold/Dabl-1-GGUF | 56.376.690.560 totales (MoE, activos no disponibles) | Hasta 1.048.576 configurado | Sin benchmarks publicados para esta release | Apache 2.0 | GGUF en Hugging Face, 4.967 descargas, 2 likes |
| Qwen/Qwen4-35B-A3B (base) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No indicada en los metadatos de esta ficha | Hugging Face (referenciado como base_model) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No indicada | Hugging Face (referenciado en la model card) |
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No indicada | Hugging Face (referenciado en la model card) |

No hay datos suficientes para comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El linaje uncensored y abliterated puede aumentar respuestas no filtradas; debe revisarse antes de uso en producción.
- Riesgo de alucinación presente como en cualquier modelo de lenguaje; no se han publicado evaluaciones de fiabilidad para esta release.
- El contexto máximo de 1.048.576 tokens es una configuración, no una garantía de precisión de recuperación ni de velocidad; el autor lo advierte explícitamente.
- Idiomas soportados limitados a inglés y ruso; el castellano no figura entre los idiomas declarados.
- El número de parámetros activos no está disponible, lo que dificulta estimar coste de inferencia por token.
- No hay benchmarks verificados que respalden comparaciones con otros modelos; la model card desaconseja usar los datos históricos de 48Q como puntuación actual.
- El repositorio pesa 63,9 GB; verificar el manifiesto SHA-256 antes de ejecutar.
- En despliegue, colocar expertos en RAM exige memoria del sistema abundante y un build reciente de llama.cpp con soporte para la familia del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones del modelo base y de las variantes intermedias.

## Enlaces

- Hugging Face: https://huggingface.co/Aperfold/Dabl-1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF abliterated de referencia: https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Aplicaciones Tavi: https://aperfold.vercel.app/#ecosystem
- Manifiesto SHA-256: ./SHA256SUMS.txt (incluido en el repositorio)
- Procedencia del modelo: ./NOTICE.md (incluido en el repositorio)
- Licencia: ./LICENSE (incluida en el repositorio)
