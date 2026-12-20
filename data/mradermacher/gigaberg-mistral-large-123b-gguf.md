# mradermacher/Gigaberg-Mistral-Large-123B-GGUF

## Resumen

Gigaberg-Mistral-Large-123B-GGUF es la version cuantizada en formato GGUF del modelo nbeerbower/Gigaberg-Mistral-Large-123B, un fine-tuning de Mistral Large con aproximadamente 122.610 millones de parametros. La cuantizacion la ha realizado mradermacher, un autor conocido en el ecosistema por publicar versiones GGUF de modelos populares para su uso con llama.cpp y Ollama.

El modelo base deriva de Mistral Large y ha sido ajustado (fine-tuning) sobre tres datasets DPO orientados a estilo literario y prosa: jondurbin/gutenberg-dpo-v0.1, nbeerbower/gutenberg2-dpo y nbeerbower/gutenberg-moderne-dpo. El resultado es un modelo conversacional especializado en generacion de texto en ingles con un sesgo claro hacia la escritura de calidad literaria.

Su relevancia practica reside en que permite ejecutar un modelo de 123B parametros en hardware local mediante cuantizacion GGUF, algo inviable con los pesos completos en bf16. El repositorio ofrece un rango amplio de cuantizaciones, desde Q2_K (45,3 GB) hasta Q8_0 (130,4 GB), lo que facilita adaptar el despliegue al hardware disponible. El modelo esta publicado bajo licencia MRL (Mistral Research License) y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral Large; detalles especificos no disponibles) |
| Parametros totales | 122.610.069.504 (~122,6B) |
| Parametros activos | No disponible (no es MoE segun la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones imatrix (i1) en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | MRL (Mistral Research License, etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (cuantizaciones estaticas); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un fine-tuning de Mistral Large (arquitectura transformer densa de ~123B parametros) realizado por nbeerbower. El ajuste se ha llevado a cabo mediante DPO (Direct Preference Optimization) sobre tres datasets: jondurbin/gutenberg-dpo-v0.1, nbeerbower/gutenberg2-dpo y nbeerbower/gutenberg-moderne-dpo. Estos datasets estan orientados a prosa literaria (referencias a Gutenberg y a "moderne"), lo que sugiere un entrenamiento de preferencias centrado en calidad de escritura en ingles.

La cuantizacion GGUF la ha producido mradermacher con su pipeline habitual (quantize_version 2, output_tensor_quantised, convert_type hf). El repositorio incluye cuantizaciones estaticas divididas en multiples partes para los tamanos superiores (Q3_K_S en adelante requieren concatenar 2 o 3 archivos .part). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en prosa y estilo literario por el entrenamiento DPO sobre datasets Gutenberg.
- Razonamiento y generacion de codigo: capacidades heredadas de Mistral Large, aunque no documentadas especificamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion de prosa y ficcion en ingles: el modelo ha sido ajustado con DPO sobre datasets literarios (Gutenberg y variantes modernas), por lo que es adecuado para tareas de escritura creativa, continuacion de textos y reescritura estilistica en ingles.
- Asistencia editorial y correccion de estilo: puede emplearse para reescribir o pulir textos en ingles con un sesgo hacia registro literario, aprovechando el entrenamiento de preferencias sobre pares de respuestas.
- Despliegue local en entornos con GPU de gran memoria: las cuantizaciones Q4_K_M (73,3 GB) o Q5_K_M (86,6 GB) permiten ejecutar el modelo en estaciones de trabajo con 2-3 GPU de 48 GB o en servidores con A100/H100, mediante llama.cpp.
- Investigacion sobre cuantizacion y calidad: el repositorio ofrece 11 cuantizaciones distintas, lo que permite comparar el impacto de la cuantizacion en la calidad de generacion (el propio autor incluye una grafica de perplejidad de ikawrakow).
- Experimentacion con fine-tuning DPO: al estar documentados los datasets de entrenamiento, sirve como referencia para estudiar el efecto de DPO sobre prosa literaria en modelos de 123B.
- Integracion en pipelines conversacionales en ingles: el tag "conversational" y el formato GGUF permiten su uso en servidores compatibles con la API de OpenAI (endpoints_compatible), aunque sin documentacion de tool calling.
- Evaluacion comparativa de modelos grandes cuantizados: util para investigadores que necesitan un modelo de ~123B ejecutable en hardware no-cluster para pruebas de escalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~45,3 GB; Q3_K_S ~52,9 GB; Q3_K_M ~59,2 GB; Q3_K_L ~64,7 GB; IQ4_XS ~66,1 GB; Q4_K_S ~69,7 GB; Q4_K_M ~73,3 GB; Q5_K_S ~84,5 GB; Q5_K_M ~86,6 GB; Q6_K ~100,7 GB; Q8_0 ~130,4 GB. Hay que anadir overhead de KV cache y buffers, por lo que la VRAM real sera superior.
- GPU recomendadas: para Q4_K_M o Q5_K_M, 2x A100 80GB o 2x H100 80GB; para Q8_0, 2x H100 80GB con margen ajustado. En consumer GPU no cabe en una sola tarjeta; seria necesario repartir entre varias RTX 4090 (24 GB) o similar, con al menos 4 unidades para las cuantizaciones Q4.
- Cabe en consumer GPU: no en una unica GPU consumer. Requiere configuracion multi-GPU o uso de RAM del sistema con offload parcial (llama.cpp), a costa de latencia.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y servidores compatibles con endpoints OpenAI; no se menciona vLLM ni TGI en la informacion (vLLM no soporta GGUF de forma nativa).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gigaberg-Mistral-Large-123B-GGUF | ~122,6B | No disponible | Ingles | MRL | GGUF | Fine-tuning DPO literario de Mistral Large |
| Mistral Large (original) | ~123B | No disponible en esta ficha | Multilingue | MRL | safetensors | Modelo base comercial de Mistral AI |
| Llama 3.1 70B | 70B | 128K | Multilingue | Llama 3.1 Community | safetensors, GGUF | Alternativa de menor tamano con contexto amplio |
| Qwen 2.5 72B | 72B | 128K | Multilingue | Apache 2.0 / Qwen | safetensors, GGUF | Alternativa con licencia mas permisiva |

Nota: los datos de Mistral Large, Llama 3.1 70B y Qwen 2.5 72B se incluyen como referencia general de categoria; no provienen de la informacion proporcionada en esta busqueda y deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al estar entrenado sobre datasets literarios en ingles (Gutenberg), puede presentar sesgo hacia registros formales o anticuados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos de este tamano y los fine-tunings DPO sin datos de evaluacion requieren validacion en produccion.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada. No usar para tareas multilingues.
- Restricciones de licencia: licencia MRL (Mistral Research License). Es una licencia de investigacion con restricciones para uso comercial; es imprescindible revisar los terminos de Mistral AI antes de cualquier despliegue comercial.
- Caveats para produccion: no hay benchmarks publicados, no hay documentacion de tool calling ni de soporte de agentes, y el modelo es un fine-tuning comunitario sin garantias de soporte. El tamano (~123B) implica costes de inferencia elevados y requiere hardware multi-GPU. Las cuantizaciones Q2_K y Q3_K tienen perdida de calidad documentada (el autor marca Q3_K_M como "lower quality").
- El repositorio ocupa 832,2 GB en total por incluir todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Gigaberg-Mistral-Large-123B-GGUF
- Modelo base: https://huggingface.co/nbeerbower/Gigaberg-Mistral-Large-123B
- Cuantizaciones imatrix (i1): https://huggingface.co/mradermacher/Gigaberg-Mistral-Large-123B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Gigaberg-Mistral-Large-123B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad por cuantizacion (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Datasets de entrenamiento: https://huggingface.co/datasets/jondurbin/gutenberg-dpo-v0.1, https://huggingface.co/datasets/nbeerbower/gutenberg2-dpo, https://huggingface.co/datasets/nbeerbower/gutenberg-moderne-dpo
