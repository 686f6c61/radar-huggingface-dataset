# kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-NVFP4 es una cuantización en formato NVFP4 (4 bits, generada con NVIDIA ModelOpt) del modelo orcarouter/Qwen4-35B-A3B-abliterated, un derivado "abliterated" de la familia Qwen4 de Alibaba. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que le permite mantener un coste de inferencia propio de un modelo de 3B pese a su tamaño total.

El autor, kleinpanic93, publica esta variante cuantizada específicamente orientada a despliegue con vLLM y hardware Blackwell (DGX Spark), con pesos en safetensors y licencia Apache 2.0. El proceso de "abliteration" elimina o atenúa los mecanismos de rechazo del modelo original, de modo que la ficha incluye la etiqueta not-for-all-audiences y el acceso está restringido (gated) en Hugging Face.

Su relevancia actual radica en que combina tres tendencias: modelos MoE de gran tamaño total pero bajo coste activo, cuantización FP4 nativa para aceleradores Blackwell y ajustes de alineación sin censura para casos de uso de investigación y generación creativa sin filtros. El modelo declara capacidad image-text-to-text, aunque la información disponible no detalla el componente de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe), cuantización NVFP4 con NVIDIA ModelOpt |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3B (según el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), etiquetado también como 4-bit y 8-bit en los tags; FP4 nativo con ModelOpt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB), librería vllm |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: una red de mezcla de expertos con 35.000 millones de parámetros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional por token frente a un modelo denso de tamaño equivalente. Esta variante concreta es una cuantización NVFP4 del checkpoint orcarouter/Qwen4-35B-A3B-abliterated, realizada con NVIDIA ModelOpt para explotar el formato FP4 de los aceleradores Blackwell.

El checkpoint base incorpora un proceso de abliteration sobre el modelo original de Qwen4, que modifica los pesos para reducir la tendencia al rechazo de peticiones. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Capacidad declarada de image-text-to-text (pipeline image-text-to-text en Hugging Face), aunque sin detalle del componente visual.
- Respuestas sin filtros de rechazo gracias al proceso de abliteration, orientado a investigación y generación creativa.
- Cuantización NVFP4 optimizada para inferencia de alto rendimiento en vLLM sobre hardware Blackwell.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del Qwen4 original, útil para analizar qué comportamientos de rechazo se eliminan y con qué coste en calidad.
- Despliegue en DGX Spark y aceleradores Blackwell: al estar cuantizado en NVFP4 con ModelOpt, encaja directamente en pipelines vLLM sobre hardware con soporte FP4, reduciendo el consumo de memoria frente al checkpoint en BF16.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido narrativo donde los filtros de rechazo del modelo alineado resultan un obstáculo, con la advertencia de que la salida requiere revisión humana.
- Servicio de inferencia de alto rendimiento: el coste activo de ~3B parámetros por token permite servir el modelo con throughput elevado en vLLM, adecuado para aplicaciones con muchas peticiones concurrentes.
- Prototipado de asistentes conversacionales en entornos controlados: el modelo puede gestionar diálogos multi-turno, si bien la longitud de contexto no está documentada y debe verificarse antes de producción.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad de NVFP4 frente al checkpoint BF16 del mismo modelo base, usando los benchmarks declarados (GSM8K, IFEval, MMLU-Pro) como punto de partida.
- Análisis multimodal experimental: el pipeline image-text-to-text sugiere uso en tareas de descripción de imágenes o VQA, aunque la información disponible no detalla el soporte real de visión.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| GSM8K | accuracy | 90,9 | 1.319 ejemplos, cualquier formato |
| IFEval | accuracy | 78,4 | 541 ejemplos, prompt estricto |
| MMLU-Pro | accuracy | 78,0 | subconjunto de 1.400 ejemplos |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 46,9 GB en safetensors, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos completos en NVFP4; no se dispone de cifras oficiales de consumo en ejecución.
- GPU recomendadas: aceleradores Blackwell con soporte nativo FP4, como DGX Spark (mencionado en los tags), B200 o GB200. El formato NVFP4 de ModelOpt está pensado para esta generación.
- GPU consumer: no disponible; las RTX 4090 no soportan FP4 nativo y el tamaño de 46,9 GB excede su VRAM de 24 GB, por lo que no cabe en consumer GPU convencionales.
- Opciones de despliegue: vLLM (librería declarada), con soporte de ModelOpt para NVFP4. No se indica compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar este modelo con alternativas concretas. Las comparaciones cualitativas posibles se limitan a:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-NVFP4 (este) | 35B totales / ~3B activos | no disponible | apache-2.0 | Gated en Hugging Face |
| orcarouter/Qwen4-35B-A3B-abliterated (base) | 35B totales / ~3B activos | no disponible | no disponible | Público en Hugging Face |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | no disponible | No disponible en la búsqueda |

## Limitaciones y advertencias

- El proceso de abliteration elimina los mecanismos de rechazo del modelo, lo que puede producir contenido inapropiado, ofensivo o inseguro; la ficha incluye las etiquetas not-for-all-audiences y uncensored.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Los resultados de benchmarks (GSM8K 90,9; IFEval 78,4; MMLU-Pro 78,0) están declarados por el autor y marcados como no verificados; deben tomarse con cautela.
- La cuantización NVFP4 puede introducir degradación de calidad frente al checkpoint BF16; no se documenta la pérdida exacta.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para producción multilingüe o con ventanas largas.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo abliterated puede conllevar riesgos legales y reputacionales que deben evaluarse.
- El soporte de visión (image-text-to-text) está declarado en el pipeline pero no documentado; no debe asumirse en producción sin verificación.
- El tamaño del repo (46,9 GB) y el requisito de hardware Blackwell limitan su despliegue a infraestructura específica.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-abliterated-NVFP4
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
