# mradermacher/Llama-3.1-70B-Instruct-SkoleGPT-GGUF

## Resumen
Llama-3.1-70B-Instruct-SkoleGPT-GGUF es la versión cuantizada en formato GGUF de Llama-3.1-70B-Instruct-SkoleGPT, un afinado supervisado (SFT) sobre Llama 3.1 70B Instruct publicado por el usuario ThatsGroes y entrenado sobre el dataset `kobprof/skolegpt-instruct`. Las cuantizaciones las produce mradermacher, un agregador conocido de cuantizaciones GGUF de terceros, sin modificar el modelo base más allá de la conversión a formato GGUF con distintos niveles de precisión.

El modelo conserva la arquitectura y escala de Llama 3.1 70B Instruct: transformer denso de 70.553.706.560 parámetros, con la ventana de contexto extendida de la familia Llama 3.1. El repositorio ocupa 481,3 GB en total porque incluye todos los ficheros cuantizados (desde Q2_K hasta Q8_0), no porque el modelo pese eso.

Es relevante para desarrolladores que necesiten ejecutar un modelo de 70B en local mediante llama.cpp, Ollama o servidores compatibles con GGUF, y quieran una variante afinada con datos educativos del dataset SkoleGPT manteniendo la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 70B Instruct) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, 128.000 tokens segun la familia base) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento
La arquitectura es la de Llama 3.1 70B Instruct: transformer denso con atención por grupos (GQA en la familia Llama 3) y 70.553.706.560 parámetros. El modelo original es un SFT de Llama 3.1 70B Instruct entrenado con TRL sobre el dataset `kobprof/skolegpt-instruct` (etiqueta `sft` y framework `unsloth` en los metadatos). El autor del afinado es ThatsGroes.

Esta ficha corresponde únicamente a la conversión a GGUF realizada por mradermacher, con cuantizaciones estáticas (el README indica que no hay cuantizaciones ponderadas/imatrix planificadas por el autor en el momento de publicación). No hay información disponible sobre número de tokens de entrenamiento, composición detallada del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades
- Generación de texto conversacional en inglés, heredada de Llama 3.1 70B Instruct.
- Razonamiento y respuesta multi-turno propias de un modelo instruct de 70B.
- Capacidad de seguir instrucciones complejas y mantener contexto largo.
- Ejecución local mediante llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, etc.).
- Dispone de once niveles de cuantización para ajustar memoria/calidad.
- No se han documentado en la información disponible capacidades específicas de tool calling, agentes, visión o modo de razonamiento; conviene asumir el comportamiento estándar de Llama 3.1 Instruct.

## Casos de uso
- Despliegue local en GPU de gran capacidad: usar Q4_K_M (42,6 GB) o Q5_K_M (50,0 GB) para ejecutar un 70B instruct con calidad cercana al original en un nodo con 1-2 GPU.
- Prototipado conversacional en estación de trabajo: con Q3_K_S (31,0 GB) o Q3_K_M (34,4 GB) se puede cargar el modelo en configuraciones con menos VRAM aceptando cierta pérdida de calidad.
- Evaluación de afinados de terceros: permite comparar el efecto del SFT con `skolegpt-instruct` frente a Llama 3.1 70B Instruct sin cuantizar usando el mismo pipeline GGUF.
- Servicios de inferencia con llama.cpp server o endpoints compatibles con la API de Hugging Face (el repo está marcado como `endpoints_compatible`).
- Investigación en cuantización: el repositorio reúne en un solo lugar todas las variantes (Q2_K a Q8_0) del mismo modelo afinado, útil para estudiar degradación de calidad por bit-width.
- Aplicaciones en inglés que requieran 70B de capacidad sin depender de API externa: si el caso de uso es en inglés y se dispone del hardware, puede sustituir a una API comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada (solo pesos): desde ~26,5 GB en Q2_K hasta ~75,1 GB en Q8_0. Para Q4_K_M, ~42,6 GB; para Q5_K_M, ~50,0 GB; para Q6_K, ~58,0 GB.
- GPU recomendadas: A100 80GB o H100 para Q5_K_M/Q6_K/Q8_0 en una sola tarjeta. Dos RTX 4090 (24 GB cada una) son insuficientes para Q4+; se necesitan configuraciones de 3-4 GPU o hacer offload de capas a CPU.
- GPU de consumo: no cabe cómodamente en una única GPU consumer. En RTX 4090 24GB solo cabría con cuantizaciones muy agresivas (Q2_K ~26,5 GB excede ligeramente) o con offload parcial a RAM/SSD.
- Opciones de despliegue: llama.cpp, Ollama (importando GGUF), LM Studio, servidores compatibles con GGUF. No es directamente compatible con vLLM o TGI en formato GGUF sin conversiones adicionales; para vLLM/TGI conviene usar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Llama-3.1-70B-Instruct-SkoleGPT-GGUF (este) | 70,55B | no disponible (familia Llama 3.1) | apache-2.0 | GGUF | SFT con `kobprof/skolegpt-instruct`, cuantizado por mradermacher |
| ThatsGroes/Llama-3.1-70B-Instruct-SkoleGPT | 70,55B | no disponible (familia Llama 3.1) | apache-2.0 | safetensors | Modelo base sin cuantizar |
| Llama-3.1-70B-Instruct (Meta) | 70,55B | 128.000 (familia Llama 3.1) | Llama 3.1 Community License | safetensors/GGUF | Instruct oficial de Meta; licencia más restrictiva que Apache 2.0 |
| Otras cuantizaciones de Llama 3.1 70B Instruct | 70,55B | 128.000 | Llama 3.1 Community License | GGUF | Alternativas de otros cuantizadores para el mismo tamaño |

## Limitaciones y advertencias
- Los metadatos declaran únicamente inglés (`language: en`); el rendimiento en otros idiomas no está garantizado por el autor.
- Al ser un SFT de terceros, no hay benchmarks publicados que avalen la ganancia sobre Llama 3.1 70B Instruct.
- Las cuantizaciones de menor bit (Q2_K, Q3_K_M, Q3_K_L) presentan degradación notable de calidad; el propio README recomienda Q4_K_S/Q4_K_M como equilibrio.
- No se proporcionan cuantizaciones imatrix/weighted por parte del autor, lo que implica menor calidad que variantes imatrix equivalentes.
- Licencia `apache-2.0` declarada en el repo, pero al derivar de Llama 3.1 conviene revisar también los términos de la licencia original de Meta antes de uso comercial.
- Riesgo de alucinación estándar en modelos instruct de 70B; no hay evaluación específica en la información disponible.
- Repositorio de 481,3 GB: el tamaño total puede ser grande para descargas en entornos con cuota.
- No hay modelo tipo vision, audio ni tool calling documentado específicamente; asumir el comportamiento de Llama 3.1 Instruct estándar.

## Enlaces
- Hugging Face: https://huggingface.co/mradermacher/Llama-3.1-70B-Instruct-SkoleGPT-GGUF
- Modelo base (ThatsGroes): https://huggingface.co/ThatsGroes/Llama-3.1-70B-Instruct-SkoleGPT
- Vista de cuantizaciones del autor: https://hf.tst.eu/model#Llama-3.1-70B-Instruct-SkoleGPT-GGUF
- Referencia de TheBloke sobre uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ/requests de mradermacher: https://huggingface.co/mradermacher/model_requests
- Análisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Web del autor (nethype GmbH): https://www.nethype.de/
- Dataset: `kobprof/skolegpt-instruct` (referenciado en la model card; URL no disponible en la información proporcionada)
