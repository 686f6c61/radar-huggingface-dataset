# FINAL-Bench/Darwin-60B-DUO

## Resumen

Darwin-60B-DUO es un agregado orquestado por pasarela (gateway) que unifica dos modelos especialistas de la familia Darwin tras un unico endpoint compatible con la API de OpenAI. Lo desarrolla FINAL-Bench y combina Darwin-28B-REASON (especialista en razonamiento en ingles, arquitectura Qwen3.5 multimodal, 26,9 mil millones de parametros) con AWAXIS-Think-31B (especialista en coreano, rama Gemma-4 multimodal, 31,27 mil millones de parametros). El conjunto suma 58,17 mil millones de parametros nominales, aunque nunca se ejecutan simultaneamente en todos los casos.

El problema que resuelve es la dispersion de capacidades entre idiomas y dominios: en lugar de elegir un unico modelo, el enrutador Hybrid-A analiza cada peticion y decide entre cinco estrategias (ruta unica, colaboracion secuencial borrador-pulido o ensemble con verificacion cruzada). El resultado es un unico punto de acceso que internamente aprovecha ambos especialistas.

Es relevante porque declara un 88,38 % de precision en GPQA Diamond (las 198 preguntas completas), por encima del 69,70 % de Darwin-28B-REASON en solitario y del 77,27 % de AWAXIS-Think-31B en solitario. El repositorio no contiene los pesos: incluye un orquestador FastAPI, configuracion y una receta de Docker Compose, y los pesos se cargan en tiempo de ejecucion desde dos backends vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Orquestador DUO (FastAPI) sobre dos backends vLLM; componentes Qwen3.5 multimodal y Gemma-4 multimodal |
| Parametros totales | 58,17 B agregados (26,9 B + 31,27 B) |
| Parametros activos | No aplica (no es MoE; es un agregado de dos modelos con enrutado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para este agregado (los modelos constituyentes se sirven via vLLM) |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | gemma |
| Formato de pesos | No aplica: el repositorio contiene codigo de orquestacion; los pesos residen en los repositorios constituyentes (safetensors) |

## Arquitectura y entrenamiento

Darwin-60B-DUO no es un modelo entrenado de forma monolitica, sino un sistema de orquestacion. El repositorio aloja un orquestador FastAPI, su configuracion y una receta de Docker Compose; los pesos de los dos especialistas se cargan en tiempo de ejecucion mediante dos backends vLLM independientes. El enrutador Hybrid-A clasifica cada peticion y selecciona una de cinco estrategias: `route_awaxis` (entrada dominante en coreano, solo AWAXIS, ~50 % del trafico), `route_darwin` (entrada dominante en ingles, solo Darwin, ~20 %), `split_refine` (Darwin redacta y AWAXIS pule, ~15 %), `split_refine_reverse` (AWAXIS redacta y Darwin pule, ~5 %) y `ensemble_v1` (ambos backends con autocoherencia y torneo de verificacion cruzada para preguntas de respuesta corta u opcion multiple, ~10 %).

El coste efectivo medio declarado es de aproximadamente 1,3 veces un unico modelo de 30 B, ya que el 70 % del trafico se sirve con un solo backend y el 30 % restante emplea ambos. Los componentes son modelos multimodales: Darwin-28B-REASON se basa en Qwen3.5 y AWAXIS-Think-31B en Gemma-4, ambos con capacidad multimodal segun la model card. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en los modelos constituyentes.

## Capacidades

- Generacion de texto y razonamiento de nivel graduate en ingles mediante Darwin-28B-REASON.
- Razonamiento y atencion linguistica y cultural en coreano mediante AWAXIS-Think-31B.
- Capacidad multimodal en ambos componentes (arquitecturas Qwen3.5 y Gemma-4 multimodales).
- Enrutado automatico por idioma dominante de la entrada.
- Colaboracion secuencial borrador-pulido entre especialistas en ambas direcciones.
- Ensemble con autocoherencia y torneo de verificacion cruzada para preguntas de respuesta corta u opcion multiple.
- Endpoint unico compatible con la API de OpenAI, lo que facilita la integracion con clientes existentes.
- Soporte multilingue declarado (ingles, coreano y multilingue).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Evaluacion de preguntas cientificas de nivel avanzado: el modo `ensemble_v1` combina ambos especialistas con verificacion cruzada, lo que resulta adecuado para preguntas de opcion multiple tipo GPQA donde la autocoherencia reduce errores.
- Atencion al cliente bilingue ingles-coreano: el enrutador despacha automaticamente las consultas en coreano a AWAXIS y las consultas en ingles a Darwin, manteniendo un unico endpoint para el sistema de soporte.
- Redaccion tecnica en coreano con rigor cientifico: la estrategia `split_refine` hace que Darwin redacte el contenido STEM y AWAXIS lo pula linguisticamente, util para documentacion tecnica dirigida a audiencias coreanas.
- Localizacion de contenido ingles-coreano: la estrategia `split_refine_reverse` permite que AWAXIS redacte con contexto cultural coreano y Darwin refine la calidad en ingles.
- Investigacion academica multilingue: el sistema puede responder consultas en ambos idiomas y combinar respuestas cuando la pregunta requiere precision cientifica y matices linguisticos.
- Prototipado rapido de asistentes especializados: al exponer una API compatible con OpenAI, se puede integrar en pipelines existentes sin reescribir el cliente, sustituyendo un modelo unico por el agregado.
- Benchmarking interno de estrategias de ensemble: el repositorio incluye la configuracion del enrutador, lo que permite reproducir y ajustar las cinco estrategias sobre trafico propio.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo / configuracion | GPQA Diamond (198 preguntas) |
|---|---|
| Darwin-28B-REASON (individual) | 69,70 % |
| AWAXIS-Think-31B (individual) | 77,27 % |
| Primera cascada | 83,84 % |
| Darwin-60B-DUO (ensemble) | 88,38 % |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El repositorio no contiene pesos: requiere desplegar por separado los dos modelos constituyentes y el orquestador.
- VRAM estimada: no disponible de forma explicita; al servir dos modelos de aproximadamente 27 B y 31 B en vLLM se necesitan dos backends con memoria suficiente para cada uno, ademas de la capacidad para el modo ensemble que ejecuta ambos simultaneamente.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano de los componentes, se requeririan GPUs de clase数据中心 (A100, H100) para servir ambos backends con precision completa.
- No cabe en una GPU de consumo en configuracion completa; el autor ofrece variantes POCKET (por ejemplo, Darwin-35B-ZTC-ColdWeight en un unico GGUF de 37,9 GB) para ejecucion en iPhone y CPU sin GPU mediante llama.cpp estandar.
- Opciones de despliegue: vLLM para los backends, FastAPI para el orquestador y Docker Compose para la receta completa.
- Latencia y throughput: no disponibles; el coste relativo declarado es de aproximadamente 1,3 veces un modelo unico de 30 B en trafico representativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-60B-DUO | 58,17 B agregados | No disponible | 88,38 % (declarado) | gemma | Hugging Face (orquestador, pesos en repos constituyentes) |
| Darwin-28B-REASON | 26,9 B | No disponible | 69,70 % (declarado) | No disponible | Hugging Face |
| AWAXIS-Think-31B | 31,27 B | No disponible | 77,27 % (declarado) | No disponible | Hugging Face |

La comparativa se limita a los modelos constituyentes porque no se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El repositorio no contiene los pesos: es un sistema de orquestacion que depende de dos repositorios externos y de dos backends vLLM en ejecucion.
- La licencia `gemma` impone las restricciones de uso de la familia Gemma; es necesario revisar sus terminos para uso comercial.
- El coste computacional en modo ensemble y en las estrategias `split_refine` duplica las llamadas a backend respecto a una ruta unica.
- El rendimiento depende de la calidad del enrutador: una clasificacion incorrecta del idioma dominante puede dirigir la peticion al especialista suboptimo.
- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni limitaciones de longitud de contexto.
- La cobertura linguistica declarada se centra en ingles y coreano; el rendimiento en otros idiomas no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-60B-DUO
- Darwin-28B-REASON: https://huggingface.co/FINAL-Bench/Darwin-28B-REASON
- AWAXIS-Think-31B: https://huggingface.co/Anserwise/AWAXIS-Think-31B
- Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- POCKET Darwin-35B-ZTC-ColdWeight: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight
- Demo CPU en vivo: https://huggingface.co/spaces/FINAL-Bench/POCKET-35B-CPU
- Coleccion POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- POCKET-35B GGUF: https://huggingface.co/FINAL-Bench/POCKET-35B-GGUF
- POCKET-KR MLX: https://huggingface.co/FINAL-Bench/POCKET-KR-MLX
- POCKET-EN GGUF: https://huggingface.co/FINAL-Bench/POCKET-EN-GGUF
