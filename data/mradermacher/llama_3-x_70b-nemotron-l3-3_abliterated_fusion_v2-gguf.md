# mradermacher/Llama_3.x_70b-Nemotron-L3.3_abliterated_fusion_v2-GGUF

## Resumen

Llama_3.x_70b-Nemotron-L3.3_abliterated_fusion_v2-GGUF es una colección de cuantizaciones en formato GGUF generadas por mradermacher (nethype GmbH) a partir del modelo base Nexesenex/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2. El modelo original es un merge de 70.553.706.560 parámetros construido con mergekit, derivado del linaje Llama 3.x / Nemotron L3.3, y la variante "abliterated" indica que se ha aplicado una tecnica de ablacion direccional para reducir las barreras de rechazo del modelo. El repositorio distribuye exclusivamente pesos cuantizados en 11 configuraciones distintas, desde Q2_K hasta Q8_0, con tamanos que van de 26,5 GB a 75,1 GB.

La relevancia practica de este repositorio reside en que permite desplegar un modelo de ~70B en hardware local mediante llama.cpp, Ollama o similares sin necesidad de infraestructura de inferencia en formatos como safetensors a 16 bits. Las cuantizaciones Q4_K_M (42,6 GB) y Q5_K_M (50,0 GB) son los puntos de equilibrio habituales entre calidad y requisitos de memoria. Este committer anade valor porque el cuantizador no usa imatrix en esta ficha, por lo que las cuantizaciones disponibles son estaticas.

Se trata de un artefacto de uso comunitario y experimental, con licencia no declarada, orientado a investigacion en generacion de texto conversacional en ingles y a tecnicas de reduccion de rechazos. No se han publicado ejemplos de uso, benchmarks ni demos asociados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferida del linaje Llama 3.x, no detallada en la informacion) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones multiplieza); el modelo base se distribuye en safetensors |

Tabla de ficheros cuantizados disponibles en el repo:

| Cuantizacion | Tamano (GB) | Nota del autor |
|---|---|---|
| Q2_K | 26,5 | - |
| Q3_K_S | 31,0 | - |
| Q3_K_M | 34,4 | calidad inferior |
| Q3_K_L | 37,2 | - |
| IQ4_XS | 38,4 | - |
| Q4_K_S | 40,4 | rapida, recomendada |
| Q4_K_M | 42,6 | rapida, recomendada |
| Q5_K_S | 48,8 | - |
| Q5_K_M | 50,0 | - |
| Q6_K | 58,0 | muy buena calidad |
| Q8_0 | 75,1 | rapida, mejor calidad |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura en la model card del repositorio de cuantizaciones. Por el linaje (Llama 3.x / Nemotron L3.3, 70B) y el uso de mergekit, se trata de un merge de modelos de la familia Llama 3.x/Nemotron con backbone transformer denso de 70.553.706.560 parametros. El nombre "abliterated" indica aplicacion de ablacion direccional para reducir rechazos, y "fusion_v2" sugiere un merge de varias fuentes; ni los modelos fuente, ni los pesos de mezcla, ni el numero de tokens de entrenamiento están documentados en la informacion disponible.

Tampoco se detallan métodos de alineacion (RLHF, DPO) ni innovaciones tecnicas de decodificacion. El autor de la cuantizacion indica que las cuantizaciones disponibles son estaticas y que no planea publicar variantes con imatrix salvo peticion expresa via discusion comunitaria. El repositorio ocupa 481,3 GB, lo que incluye todas las variantes del modelo, no solo la cuantizacion de pesos.

## Capacidades

- Generacion de texto en ingles con uso conversacional.
- Razonamiento y generacion de codigo: capacidades heredadas del linaje Llama 3.x/Nemotron, no verificadas con benchmarks propios en la informacion.
- Reduccion de rechazos (abliteracion): respuestas a peticiones rechazadas por el modelo base al eliminar la direccion de refusa en el espacio de activaciones.
- Tool calling / function calling: no disponible como dato confirmado; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia.
- Soporte de agentes y razonamiento multipaso: no disponible como dato confirmado.
- Multilingue: no; el repositorio declara unicamente ingles (`en`).
- Capacidad especial: fusión de modelos (merge v2) orientada a combinar estilos/ajustes de varios checkpoints.

## Casos de uso

- **Evaluacion de cuantizaciones GGUF:** desplegar varias variantes (Q2_K, Q4_K_M, Q6_K, Q8_0) y medir perplejidad y degradacion respecto al modelo base para decidir el trade-off coste/calidad.
- **Inferencia local en estacion de trabajo con GPU consumer multi-greca:** ejecutar Q4_K_M (42,6 GB) en dos RTX 4090 o dos RTX 3090 mediante llama.cpp para experimentar con un modelo 70B sin depender de APIs.
- **Investigacion en reductibilidad de rechazos:** comparar el comportamiento de esta variante "abliterated" frente al modelo base en un conjunto de prompts para cuantificar cambios en tasas de rechazo y en calidad general.
- **Generacion conversacional en ingles en entornos aislados:** uso en servidores on-premise que requieren inferencia sin salida a internet.
- **Fusiones de modelos experimentales:** servir como base para nuevos merges del linaje Llama 3.x/Nemotron usando los pesos GGUF o los safetensors del modelo original.
- **Pruebas de pipelines con Ollama/llama.cpp:** validar flujos compatibles con GGUF (`endpoints_compatible`) antes de invertir en modelos mas grandes o en lineas de inferencia optimizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM aproximada por cuantizacion** (solo pesos, sin contar KV cache ni overhead): Q2_K ~26,5 GB; Q4_K_M ~42,6 GB; Q6_K ~58,0 GB; Q8_0 ~75,1 GB. A estos valores hay que sumar KV cache (crece con contexto) y buffers de llama.cpp.
- **GPU recomendadas:** Q4_K_M requiere al menos 48 GB de VRAM en GPU (A6000, A100 80GB, H100) o repartir entre dos GPUs de 24 GB; Q8_0 encaja en A100 80GB/H100 80GB con margen ajustado.
- **Capacidad en consumer GPU:** Q2_K/Q3_K_S pueden caber en una RTX 3090/4090 de 24 GB con offload parcial a RAM; Q4_K_M no cabe en una sola GPU consumer de 24 GB pero si en configuraciones de 2 x 24 GB. Sin multiples GPUs o mucha RAM, no es viable en consumer.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, text-generation-webui y servidores compatibles con GGUF; los formatos de 16 bits (safetensors) del modelo base se ejecutarian en vLLM/TGI con hardware especifico.
- **Latencia y throughput estimados:** no disponibles; dependen del hardware y del offload. El autor indica que Q4_K_S, Q4_K_M y Q8_0 son "fast".

## Comparativa con modelos similares

No se han encontrado modelos comparables documentados en la informacion disponible. Por categoria se puede mencionar que el propio linaje Llama 3.x/Nemotron 70B es el comparativo natural, pero sin datos de benchmarks propios no se puede establecer una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama_3.x_70b-Nemotron-L3.3_abliterated_fusion_v2 (este repo GGUF) | 70.553.706.560 | no disponible | no disponible | GGUF en Hugging Face |
| Modelo base Nexesenex (safetensors) | 70.553.706.560 | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no declarada:** al no especificarse licencia, no se puede asumir uso comercial; hay que verificar los terminos del modelo base y del linaje Llama/Nemotron antes de cualquier uso productivo.
- **Cuantizacion estatica sin imatrix:** el autor indica que las variantes con imatrix no estan disponibles; las cuantizaciones de baja precision (Q2_K, Q3_K_M) sufren mayor degradacion de calidad.
- **Solo ingles:** el repositorio declara unicamente `en`; no hay soporte multilingue garantizado.
- **Abliteracion sin evaluacion publicada:** no hay benchmarks que cuantifiquen la degradacion de calidad o el aumento de contenido inapropiado tras la ablacion; esta tecnica puede comprometer la alineacion de seguridad.
- **Riesgo de alucinacion:** inherente al tamano y al merge experimental; no hay datos de evaluacion.
- **Repositorio pesado:** 481,3 GB en total; descargar variantes Q8_0 (75,1 GB) requiere espacio y ancho de banda considerables.
- **Sin demos ni endpoints oficiales:** no hay streaming de demostracion ni endpoint alojado por el autor.
- **Linaje mergekit no trazable:** no se documentan los modelos fuente del merge ni pesos de mezcla, por lo que la reproducibilidad del resultado original no se puede confirmar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama_3.x_70b-Nemotron-L3.3_abliterated_fusion_v2-GGUF
- Modelo base: https://huggingface.co/Nexesenex/Llama_3.x_70b_Nemotron-L3.3_abliterated_fusion_v2
- Pagina de vision general y descargas: https://hf.tst.eu/model#Llama_3.x_70b-Nemotron-L3.3_abliterated_fusion_v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
