# manina-ai/Manina-4B-HD-2.0

## Resumen

Manina-4B-HD-2.0 es un modelo de grounding de interfaz grafica (GUI grounding) de 4.000 millones de parametros desarrollado por manina-ai, afinado sobre Qwen/Qwen3.5-4B. Su tarea es recibir una captura de pantalla junto con una instruccion en lenguaje natural y devolver el punto de clic (coordenada) o el elemento objetivo de la interfaz, tanto en escritorio 4K como en web y movil. Es la pieza central de pipelines de computer-use y agentes moviles.

El modelo se publica como un checkpoint puro y nativo: a diferencia de la version 1.0, no emplea capas personalizadas ni cabezales externos de lectura, por lo que funciona directamente en transformers, vLLM, llama.cpp, Ollama y LM Studio. Soporta hasta 3.584 tokens visuales de forma nativa y escala a pantallas 4K mediante un refinamiento opcional en dos pasadas con recorte foveado.

Su relevancia actual radica en su rendimiento en benchmarks de grounding de alta resolucion con pesos abiertos: alcanza un 76,60% en OSWorld-G-Refined y un 70,46% en ScreenSpot-Pro 4K en modo AutoZoom, superando a la mayoria de alternativas abiertas de tamano similar y acercandose a sistemas propietarios. La licencia es propia (manina-research-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (fine-tune de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 3.584 tokens visuales de forma nativa; longest_edge = 3670016 |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S (GGUF oficial) |
| Idiomas soportados | No disponible |
| Licencia | manina-research-1.0 (etiqueta Hub: other) |
| Formato de pesos | safetensors (checkpoint original) y GGUF (repo oficial) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5. Manina-4B-HD-2.0 se presenta como un afinado nativo ("pure native"): no anade capas personalizadas ni cabezales de lectura externos sobre el checkpoint base, de modo que la salida de coordenadas se obtiene con el propio decodificador. Esto permite ejecutarlo sin parches en transformers, vLLM, llama.cpp, Ollama y LM Studio, y exportar pesos GGUF con proyector multimodal (mmproj-F16.gguf y mmproj-Q8_0.gguf).

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO. Si se documenta que la evaluacion se realizo sobre un unico checkpoint fusionado, en modo determinista (temperature = 0, do_sample = False), con aislamiento estricto de datos de usuario y un 0,00% de solapamiento con los seis benchmarks, verificado mediante SHA-256 exacto y filtrado de dHash perceptual de 64 bits. El modelo admite un modo opcional de dos pasadas (AutoZoom) con un recorte local de factor 0,40 sobre escritorios 4K comprimidos, y tiene el modo de pensamiento desactivado por defecto (enable_thinking = false).

## Capacidades

- Grounding de interfaz grafica en alta resolucion: devuelve el punto de clic o el elemento objetivo a partir de una captura y una instruccion textual.
- Cobertura multisuperficie: escritorio 4K (aplicaciones de oficina, CAD, desarrollo, sistemas operativos), web y movil (Android e iOS).
- Computer-use y agentes moviles: pensado para ejecutar acciones sobre dispositivos reales mediante herramientas externas de control (por ejemplo, el CLI manina para iPhone y Android).
- Modo de razonamiento opcional desactivable (enable_thinking = false por defecto) y etiquetas think en la conversacion.
- Capacidad conversacional multimodal (pipeline image-text-to-text).
- Refinamiento en dos pasadas con recorte local (AutoZoom) para targets de gran precision en pantallas de alta densidad.
- Compatibilidad con endpoints y con la API alojada de manina (endpoint /v1/locate).
- No se documentan capacidades de generacion de codigo, matematicas avanzadas, audio ni tool calling nativo generico.

## Casos de uso

- Automatizacion de escritorio 4K: el modelo localiza botones, menús y campos de formulario en capturas de aplicaciones de oficina y CAD con resolucion 4K, gracias a sus 3.584 tokens visuales y al modo AutoZoom, que corrige el error de coordenadas en targets pequenos.
- Agentes moviles sobre dispositivos reales: integrado en un CLI que envia capturas de un iPhone o Android y ejecuta el toque en las coordenadas predichas; rinde un 95,21% en ScreenSpot-v2 Mobile.
- Testing automatizado de interfaces web y de escritorio: como oraculo de localizacion de elementos en suites de QA, comparando la prediccion con la posicion real del elemento en DOM o en la jerarquia de la aplicacion.
- RPA con instrucciones en lenguaje natural: sustituye selectores fragiles por instrucciones como "boton Exportar en la barra superior", lo que reduce el mantenimiento de flujos al cambiar la UI.
- Asistentes de accesibilidad: convertidas en punto de clic las ordenes verbales del usuario, permite manejar aplicaciones a personas con movilidad reducida o con dificultades para localizar controles.
- Evaluacion de modelos de grounding: como baseline abierto de referencia en seis benchmarks (OSWorld-G, ScreenSpot-Pro, MMBench-GUI, UI-Vision, Midscene y ScreenSpot-v2) con protocolos y resultados publicados.
- Despliegue en portatil con cuantizacion Q4_K_M (2,7 GB) mediante Ollama o LM Studio, para prototipos de agentes de escritorio sin GPU dedicada.

## Benchmarks y rendimiento

Evaluacion determinista (temperature = 0) sobre 12.690 consultas en seis benchmarks, con 0,00% de solapamiento verificado.

| Modelo / modo | OSWorld-G-Refined | ScreenSpot-Pro 4K | MMBench-GUI L2 | UI-Vision | Midscene-200 | ScreenSpot-v2 |
|---|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B Base (1 pasada) | 62,0% | 59,1% | 83,4% | 32,6% | — | 94,3% |
| Qwen-UI-Agent-4B (1 / 2 pasadas) | 70,5% | 67,8% / 74,0% | 87,9% | 51,6% | — | 94,9% |
| Manina-4B-HD-1.0 (1 pasada, box head) | — | 51,20% | — | — | 52,00% | 94,34% |
| Manina-4B-HD-2.0 (1 pasada) | 73,58% | 58,63% | 84,11% | 42,18% | 61,50% | 93,95% |
| Manina-4B-HD-2.0 (AutoZoom / 2 pasadas) | 76,60% | 70,46% | 86,20% | 45,83% | 63,50% | 94,03% |

Tasa de activacion de la segunda pasada (AutoZoom): 69,68% en OSWorld-G, 100,0% en ScreenSpot-Pro, 55,51% en MMBench-GUI, 49,72% en UI-Vision, 39,00% en Midscene y 31,68% en ScreenSpot-v2 (0% en movil).

Desglose por dominio (AutoZoom / 2 pasadas):

| Dominio | Resultado |
|---|---|
| OSWorld-G-Refined, positivo solo | 83,92% (428/510) |
| OSWorld-G, coincidencia de texto / reconocimiento de elemento / layout / manipulacion fina / rechazo | 83,14% / 79,28% / 79,17% / 41,67% / 7,41% |
| ScreenSpot-Pro 4K por sector: Office / Scientific / Dev / OS / CAD / Creative | 83,91% / 72,05% / 69,90% / 68,88% / 67,05% / 64,22% |
| MMBench-GUI L2: Android / iOS / Web / macOS / Windows / Linux | 93,39% / 91,77% / 87,70% / 85,38% / 78,45% / 73,64% |
| UI-Vision: Basic / Functional / Spatial | 55,36% (AutoZoom) o 54,12% (2 pasadas) / 52,77% / 31,89% |
| ScreenSpot-v2: Mobile / Desktop / Web | 95,21% / 95,21% / 91,76% |
| Midscene v1.19.0: Mobile / Web / positivo solo | 66,0% / 61,0% / 68,11% |

Cuantizacion: el GGUF Q4_K_M (2,7 GB) evaluado en llama-server sobre los 1.272 elementos de ScreenSpot-v2 rinde un 94,34% (1.200/1.272), con un 100,0% de llamadas validas (Mobile 95,21%, Desktop 95,51%).

## Requisitos de hardware

- VRAM estimada: alrededor de 9,3 GB para FP16/BF16 (tamano del repo con safetensors), aproximadamente 5 GB en Q8_0, y unos 2,7 GB en Q4_K_M.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM o TGI en alta concurrencia; RTX 3090, 4090 o 5090 para inferencia FP16 en un solo equipo.
- Consumer GPU: cabe en GPUs de 8-12 GB con cuantizacion Q4_K_M/Q5_K_M; en 24 GB o mas cabe en FP16.
- Opciones de despliegue: transformers, vLLM, llama.cpp (llama-server con mmproj-F16.gguf o mmproj-Q8_0.gguf), Ollama (`ollama run hf.co/manina-ai/Manina-4B-HD-2.0-GGUF:Q4_K_M --think=false`), LM Studio (`lms get ...@Q4_K_M`) y la API alojada de manina.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modo AutoZoom duplica la parte visual en los casos en que se activa, segun las tasas de activacion publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Peso abierto | OSWorld-G-Refined | ScreenSpot-Pro 4K | MMBench-GUI L2 | UI-Vision | ScreenSpot-v2 |
|---|---|---|---|---|---|---|---|
| Manina-4B-HD-2.0 (AutoZoom) | ~4,66 B | Si (licencia propia) | 76,60% | 70,46% | 86,20% | 45,83% | 94,03% |
| Qwen/Qwen3.5-4B Base | ~4 B | Si | 62,0% | 59,1% | 83,4% | 32,6% | 94,3% |
| Qwen-UI-Agent-4B | 4 B | No (cerrado) | 70,5% | 67,8% / 74,0% | 87,9% | 51,6% | 94,9% |
| Manina-4B-HD-1.0 | ~4 B | Si | No disponible | 51,20% | No disponible | No disponible | 94,34% |

Manina-4B-HD-2.0 lidera en OSWorld-G-Refined, pero fica por detras de Qwen-UI-Agent-4B en ScreenSpot-Pro 4K (70,46% frente a 74,0%), MMBench-GUI L2 (86,20% frente a 87,9%) y UI-Vision (45,83% frente a 51,6%), y esta al mismo nivel en ScreenSpot-v2. Frente a la version 1.0, mejora especialmente en ScreenSpot-Pro (+19,26 puntos) y en Midscene (61,50% frente a 52,00%).

## Limitaciones y advertencias

- Licencia manina-research-1.0 (etiqueta Hub "other"): es una licencia de investigacion, no una licencia estandar permisiva; hay que revisar el texto en LICENSE antes de cualquier uso comercial o redistribucion.
- Tasa de rechazo baja en OSWorld-G (7,41%): el modelo raramente rechaza instrucciones invalidas, lo que puede derivar en clics espurios.
- Manipulacion fina debil (41,67%) y capacidad espacial baja en UI-Vision (31,89%): los targets pequenos o los razonamientos sobre relaciones espaciales son puntos criticos.
- Reconocimiento de elemento y comprension de layout en torno al 79%: errores en jerarquias de interfaz complejas.
- En modo de una sola pasada el rendimiento en 4K cae varios puntos (58,63% en ScreenSpot-Pro frente a 70,46% en dos pasadas); en escritorio 4K el refinamiento AutoZoom se activa casi siempre (100% en ScreenSpot-Pro).
- El grounding movil queda muy por debajo del de escritorio en Midscene (66,0% frente a 61,0% web) y el rendimiento por idioma no esta documentado: los idiomas soportados figuran como no disponibles.
- No se detallan datos de entrenamiento ni sesgos; las metricas publicadas corresponden al propio autor y no a evaluaciones independientes.
- El modelo es un afinado de Qwen/Qwen3.5-4B, por lo que hereda las limitaciones de la familia base, incluida la posibilidad de alucinacion en coordenadas cuando el elemento no existe.

## Enlaces

- Hugging Face: https://huggingface.co/manina-ai/Manina-4B-HD-2.0
- GGUF oficial: https://huggingface.co/manina-ai/Manina-4B-HD-2.0-GGUF
- Demo interactiva (ZeroGPU): https://huggingface.co/spaces/henryht11111/Manina-4B-HD-2.0-Demo
- Licencia: https://huggingface.co/manina-ai/Manina-4B-HD-2.0/blob/main/LICENSE
- Sitio del autor y API: https://manina.ai/llm
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
