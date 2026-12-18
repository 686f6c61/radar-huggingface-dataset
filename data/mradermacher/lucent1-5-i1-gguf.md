# mradermacher/Lucent1.5-i1-GGUF

## Resumen

Lucent1.5-i1-GGUF es la colección de cuantizaciones GGUF con calibración imatrix del modelo Lucent1.5, publicada por el usuario mradermacher. El modelo original, LucentAIs/Lucent1.5, es un modelo de aproximadamente 7.615 millones de parámetros (7,6B) orientado a generación de código y conversación, con arquitectura Qwen2 según las etiquetas de la model card. La ficha describe únicamente la versión cuantizada; los datos de entrenamiento, contexto y rendimiento del modelo base no están disponibles en la información proporcionada.

La relevancia de esta publicación radica en que ofrece más de treinta variantes GGUF (desde IQ1_S de 2,0 GB hasta Q6_K de 6,4 GB), lo que permite ejecutar un modelo de 7,6B en hardware de consumo mediante llama.cpp, Ollama o servidores compatibles con GGUF. La licencia Apache 2.0 facilita el uso comercial. El repositorio ocupa 89,0 GB y acumula 4.055 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (según etiquetas de la model card) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibración imatrix i1) |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La model card identifica el modelo base como LucentAIs/Lucent1.5 y lo etiqueta con arquitectura Qwen2, además de las categorías code y conversational. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base.

La contribución de esta ficha es la cuantización: mradermacher ha generado cuantizaciones estáticas y con calibración imatrix (prefijo i1) a partir del modelo original, usando el formato GGUF de llama.cpp. El repositorio incluye además el fichero imatrix (0,1 GB) para que otros usuarios puedan crear sus propias cuantizaciones. Las cuantizaciones i1 se generan con pesos ponderados por importancia, lo que según el autor suele ofrecer mejor calidad que cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés, según las etiquetas conversational y en.
- Generación de código, según la etiqueta code.
- Ejecución local mediante el formato GGUF en llama.cpp, Ollama y servidores compatibles.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card solo declara inglés.

## Casos de uso

- Asistente de código en local: con la cuantización Q4_K_M (4,8 GB) el modelo cabe en una GPU de consumo de 8 GB de VRAM y puede integrarse en editores o extensiones tipo Continue para autocompletado y chat sobre código, sin depender de APIs externas.
- Chat conversacional en portátil: la variante IQ3_M (3,7 GB) o Q3_K_M (3,9 GB) permite ejecutar el modelo en equipos con 6-8 GB de RAM/VRAM mediante Ollama o llama.cpp, adecuado para prototipos de asistentes en inglés.
- Servicio de inferencia en servidor con vLLM o TGI: usando el modelo base en formato transformers (no la versión GGUF), se puede desplegar un endpoint compatible con la API de OpenAI para aplicaciones de generación de texto y código.
- Evaluación de cuantizaciones: el fichero imatrix y el rango de cuantizaciones (de IQ1_S a Q6_K) permiten a investigadores medir el impacto de la cuantización en perplejidad y calidad de código, comparando variantes en el mismo hardware.
- Generación de documentación técnica en inglés: el modelo, etiquetado como conversational y code, puede redactar comentarios, README y explicaciones de fragmentos de código en pipelines de documentación automática.
- Prototipado offline en entornos sin red: al ser un GGUF ejecutable localmente, sirve para demos de chatbots o asistentes de código en máquinas aisladas, con la licencia Apache 2.0 permitiendo uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño de cuantización): IQ1_S ~2,0 GB; IQ2_M ~2,9 GB; IQ3_M ~3,7 GB; IQ4_XS ~4,3 GB; Q4_K_M ~4,8 GB; Q5_K_M ~5,5 GB; Q6_K ~6,4 GB. A estos tamaños hay que sumar el espacio para la ventana de contexto y el KV cache, cuyo valor depende de la longitud de contexto (no disponible).
- GPU recomendadas: para Q4_K_M o superiores, una RTX 3060/4060 de 8 GB o superior es suficiente; para Q5_K_M y Q6_K conviene una GPU de 10-12 GB (RTX 3080, RTX 4070). En servidor, A100 o H100 no son necesarias para un modelo de 7,6B, pero permiten mayor throughput y contexto.
- Cabe en GPU de consumo: sí, desde cuantizaciones IQ2/IQ3 en GPUs de 4-6 GB hasta Q6_K en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF (por ejemplo, llama-cpp-python o LM Studio); para el modelo base en transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lucent1.5-i1-GGUF (este) | 7,6B | no disponible | Apache 2.0 | GGUF (i1) | Cuantizaciones imatrix de Lucent1.5; etiquetas code y conversational; inglés |
| Lucent1.5 (base) | 7,6B | no disponible | Apache 2.0 | transformers | Modelo original de LucentAIs; sin datos de benchmarks disponibles |
| Lucent1.5-GGUF (estático) | 7,6B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas del mismo modelo base, publicadas por mradermacher |
| Alternativas de 7B tipo Qwen2 | ~7B | no disponible | variable | GGUF/transformers | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de Lucent1.5 con modelos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la model card.
- Riesgo de alucinación: no evaluado en la información proporcionada; como todo modelo generativo, puede producir contenido incorrecto, especialmente en cuantizaciones de baja precisión.
- Limitaciones de idioma: la model card declara únicamente inglés; no hay evidencia de soporte para castellano u otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está documentada; hay que verificarla en el modelo base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con atribución y aviso de licencia.
- Caveats de producción: las cuantizaciones IQ1 e IQ2 (2,0-2,9 GB) degradan notablemente la calidad según las notas del propio autor ("for the desperate", "very low quality"); para producción se recomienda Q4_K_M o superior. El repositorio ocupa 89,0 GB, por lo que conviene descargar solo la variante necesaria. No hay datos de benchmarks ni de contexto que permitan garantizar el rendimiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Lucent1.5-i1-GGUF
- Modelo base: https://huggingface.co/LucentAIs/Lucent1.5
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Lucent1.5-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Lucent1.5-i1-GGUF
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de perplejidad por tipo de cuantización: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
