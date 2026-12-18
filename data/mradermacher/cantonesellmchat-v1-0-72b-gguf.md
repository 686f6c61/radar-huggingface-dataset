# mradermacher/CantoneseLLMChat-v1.0-72B-GGUF

## Resumen

CantoneseLLMChat-v1.0-72B-GGUF es la version cuantizada en formato GGUF del modelo CantoneseLLMChat-v1.0-72B, desarrollado originalmente por hon9kon9ize y convertido a GGUF por mradermacher. Se trata de un modelo conversacional de 72.706.203.648 parametros (aproximadamente 72,7 mil millones) afinado mediante llama-factory sobre una arquitectura de tipo transformer, orientado a tareas de chat y generacion de texto.

La relevancia de esta publicacion radica en que ofrece el modelo original en multiples niveles de cuantizacion GGUF (desde Q2_K hasta Q8_0), lo que permite desplegarlo en entornos con recursos de memoria muy diversos, desde estaciones de trabajo con GPU de consumo hasta servidores con multiples aceleradores. El modelo base esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de produccion.

La informacion disponible no detalla la arquitectura interna concreta, la longitud de contexto ni los datos de entrenamiento del modelo original; esta ficha se limita a los datos verificables de los metadatos del Hub y de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; no disponible) |
| Parametros totales | 72.706.203.648 (aproximadamente 72,7 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); versiones ponderadas/imatrix en el repositorio i1-GGUF |
| Idiomas soportados | Ingles (segun metadatos del Hub; el nombre del modelo sugiere orientacion al cantonés, pero no figura en la lista de idiomas declarada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (los archivos de mayor tamano estan divididos en dos partes) |

## Arquitectura y entrenamiento

El modelo base fue afinado con llama-factory mediante un entrenamiento completo (tag "full") y generado con la libreria transformers (tag "generated_from_trainer"). Los metadatos indican que se trata de un modelo conversacional derivado de un modelo base de 72,7 mil millones de parametros, pero no se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La version publicada por mradermacher es una conversion estatica a GGUF con cuantizacion tipo "output_tensor_quantised" y version de cuantizacion 2. Ademas de las cuantizaciones estaticas listadas, el autor ofrece cuantizaciones ponderadas (imatrix) en un repositorio separado (i1-GGUF), que suelen ofrecer mejor calidad para un mismo tamano. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno (el modelo esta etiquetado como "conversational").
- Razonamiento y generacion de codigo: no disponible como capacidad documentada explicitamente en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los metadatos declaran unicamente ingles; el nombre del modelo indica orientacion al cantonés, pero no se documenta formalmente.
- Modo de razonamiento extendido ("thinking mode"): no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Chat conversacional general en ingles: el modelo puede gestionar conversaciones multi-turno gracias a su naturaleza de modelo afinado para chat; su tamano de 72,7 B permite respuestas de alta calidad, aunque la longitud de contexto no esta documentada.
- Despliegue en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_S (44,0 GB) y Q4_K_M (47,5 GB) permiten ejecutar el modelo en configuraciones con 48 GB de VRAM o mediante offloading parcial a RAM.
- Servidores de inferencia con llama.cpp u Ollama: el formato GGUF es directamente compatible con llama.cpp, Ollama y otros runtimes basados en ggml, lo que simplifica el despliegue en infraestructura propia.
- Evaluacion de calidad frente a cuantizacion: la disponibilidad de 11 niveles de cuantizacion permite comparar el impacto de la compresion en la calidad de las respuestas, util para elegir el equilibrio entre memoria y rendimiento.
- Aplicaciones de nicho en cantonés: aunque no se documenta formalmente, el nombre del modelo sugiere su uso en tareas de procesamiento de lengua cantonesa; conviene validar esta capacidad con pruebas propias antes de usarlo en produccion.
- Investigacion sobre cuantizacion de modelos grandes: el repositorio sirve como referencia para estudiar el comportamiento de distintas tecnicas de cuantizacion (K-quants, IQ, imatrix) en modelos de 72 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K aproximadamente 30 GB; Q3_K_S aproximadamente 35 GB; Q4_K_S aproximadamente 44 GB; Q4_K_M aproximadamente 48 GB; Q5_K_M aproximadamente 55 GB; Q6_K aproximadamente 64 GB; Q8_0 aproximadamente 77 GB (tamanos de archivo; la VRAM real depende del contexto y del runtime).
- GPU recomendadas: para Q8_0 o Q6_K, GPU de datacenter como A100 80 GB o H100; para Q4_K_M, A100 80 GB o configuraciones multi-GPU con 2x RTX 4090 (48 GB combinados); para Q2_K o Q3_K, una unica GPU de 48 GB o 40 GB.
- GPU de consumo: las cuantizaciones Q2_K (29,9 GB) y Q3_K_S (34,6 GB) pueden caber en GPU de consumo de gama alta con 32-48 GB (por ejemplo, RTX 5090 o configuraciones multi-GPU); en una RTX 4090 de 24 GB no cabe ninguna cuantizacion completa y seria necesario offloading a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; los archivos Q5_K_S, Q5_K_M, Q6_K y Q8_0 estan divididos en dos partes que deben concatenarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| CantoneseLLMChat-v1.0-72B-GGUF | 72,7 B | No disponible | Apache 2.0 | GGUF | Hugging Face |
| CantoneseLLMChat-v1.0-72B (original) | 72,7 B | No disponible | Apache 2.0 | Safetensors (transformers) | Hugging Face |
| CantoneseLLMChat-v1.0-72B-i1-GGUF (imatrix) | 72,7 B | No disponible | Apache 2.0 | GGUF (imatrix) | Hugging Face |

No se dispone de datos de rendimiento para comparar con modelos de la misma categoria; la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 72 B; no se documentan evaluaciones especificas.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; los metadatos declaran unicamente ingles, por lo que el soporte de cantonés debe validarse empiricamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y distribucion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K (especialmente Q3_K_M, marcada como "lower quality") pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion. Los archivos de mayor tamano estan divididos en dos partes y requieren concatenacion previa. La informacion sobre el modelo original (arquitectura exacta, contexto, datos de entrenamiento) es escasa, lo que dificulta evaluar su idoneidad sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/CantoneseLLMChat-v1.0-72B-GGUF
- Modelo base: https://huggingface.co/hon9kon9ize/CantoneseLLMChat-v1.0-72B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/CantoneseLLMChat-v1.0-72B-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#CantoneseLLMChat-v1.0-72B-GGUF
- Guia de uso de GGUF (referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del cuantizador: https://huggingface.co/mradermacher/model_requests
