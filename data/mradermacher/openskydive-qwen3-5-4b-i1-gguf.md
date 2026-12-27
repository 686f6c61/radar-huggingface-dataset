# mradermacher/OpenSkydive-Qwen3.5-4B-i1-GGUF

## Resumen

OpenSkydive-Qwen3.5-4B-i1-GGUF es la compilacion de cuantizaciones GGUF en formato imatrix generada por mradermacher a partir del modelo base Traly/OpenSkydive-Qwen3.5-4B. El modelo original es un modelo multimodal de tipo *full-duplex* orientado a agentes de interfaz grafica (GUI agent) y computer-use, capaz de procesar flujos de video en streaming y combinarlos con texto para controlar aplicaciones. Esta etiquetado con los tags skyduplex, full-duplex, gui-agent, computer-use y multimodal-streaming, e indica explicitamente que se trata de un modelo de vision.

El modelo base parte de la familia Qwen3.5 (arquitectura transformer, presumiblemente con componentes MoE, aunque no se detalla en la informacion disponible) y cuenta con 4.205.751.296 parametros en los metadatos del Hub. La cuantizacion de mradermacher incluye 25 variantes GGUF con tamanos que van de 1,6 GB (i1-IQ1_S) a 3,6 GB (i1-Q6_K), ademas de un fichero imatrix de 0,1 GB para generar cuantizaciones propias.

Es relevante ahora porque permite ejecutar en hardware de consumo un modelo full-duplex de 4B especializado en computer-use y streaming de video, un nicho que hasta hace poco requeria modelos de 7B-14B o infraestructura en la nube. El repo completo ocupa 54,5 GB y la licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix: i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-Q4_0, i1-IQ4_XS, i1-Q4_K_S, i1-IQ4_NL, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; mas imatrix y quants estaticos en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix) y safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se indican mecanismos de atencion (lineal, sliding window, full attention), ni si incorpora mezcla de expertos (MoE), ni el numero de capas, cabezas o dimension de embedding. Por los tags (skyduplex, full-duplex, video-streaming, multimodal-streaming) se infiere que el modelo esta disenado para procesar simultaneamente entradas de texto y vision en un regimen duplex, algo coherente con un agente de GUI que observa la pantalla mientras emite acciones. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO.

La innovacion de esta publicacion es la cuantizacion: mradermacher genera GGUF con fichero imatrix (de 0,1 GB) para calibrar pesos, y publica tanto quants dynamicos (i1-*, este repo) como quants estaticos (repo OpenSkydive-Qwen3.5-4B-GGUF). Los ficheros mmproj (proyeccion multimodal) que necesitan los modelos de vision se encuentran en el repositorio estatico, no en este. La tabla del autor explica que los quants IQ suelen superar en calidad a los quants no-IQ del mismo tamano, y recomienda i1-Q4_K_M (2,8 GB) como opcion rapida y equilibrada, con i1-Q4_K_S (2,7 GB) como tamano/velocidad/calidad optimo.

## Capacidades

- Generacion de texto conversacional y multimodal (texto + vision) con pipeline transformers.
- Procesamiento de flujos de video en streaming y razonamiento sobre pantallas (video-streaming, multimodal-streaming).
- Control de interfaz grafica y computer-use: interpretar capturas de pantalla y emitir acciones sobre la UI (gui-agent).
- Modo full-duplex / skyduplex: manejo de entradas y salidas simultaneas segun los tags del autor.
- Capacidad base derivada de Qwen3.5-4B: razonamiento, codigo y matematicas en ingles, si bien no se detallan en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: presumible por el tag gui-agent, sin detalle tecnico.
- Idiomas: solo ingles.

## Casos de uso

- Automatizacion de escritorio en local: el modelo observa capturas de pantalla y emite clics, teclado o desplazamientos para automatizar tareas repetitivas de GUI, ejecutandose en una GPU de consumo gracias a sus cuantizaciones de 2,7-3,6 GB.
- Agentes de escritorio para RPA (robotic process automation): integrado en pipelines que reemplazan flujos de Selenium o AutoHotkey con un agente que interpreta la pantalla dinamicamente.
- Streaming de video en tiempo real para asistentes: el tag video-streaming indica capacidad de consumir fotogramas continuos, util para un copiloto que asiste en tiempo real durante una videollamada o una demo de software.
- Investigacion en modelos full-duplex: punto de partida en local para estudiar interaccion bidireccional (entrada y salida simultaneas) sin depender de APIs.
- Evaluacion de cuantizaciones: la coleccion de 25 variantes GGUF con imatrix permite medir el compromiso calidad/tamano/latencia de un modelo multimodal de 4B en diferentes GFU.
- Prototipado de agentes multimodal en portatil: con i1-Q2_K (2,1 GB) o i1-IQ2_M (1,9 GB) se puede cargar el modelo en equipos con 4-6 GB de VRAM o incluso en CPU con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,6 GB (i1-IQ1_S) y 3,6 GB (i1-Q6_K) solo para pesos; anadir unos 0,5-1 GB de overhead para el contexto KV y el mmproj multimodal, dependiendo de la longitud de contexto y del tamano del proyector.
- Configuracion recomendada: i1-Q4_K_M (2,8 GB) para equilibrio calidad/velocidad; i1-Q6_K (3,6 GB) cuando haya margen de VRAM.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090). Cabe en RTX 3050 de 8 GB (con contexto moderado) y en tarjetas con 4 GB usando cuantizaciones IQ2/IQ3. Para despliegue en servidor no se recomiendan A100/H100 por sobredimensionadas para 4B, aunque funcionan; una L4 o A10G de 24 GB es mas razonable.
- Despliegue: llama.cpp (el autor referencia los README de TheBloke para concatenar multi-partes), Ollama, LM Studio y cualquier runtime compatible con GGUF. vLLM y TGI no usan GGUF de forma nativa; para esos servidores habria que desplegar el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles; dependen del hardware, del quant y, sobre todo, del proceso de vision en streaming (fotogramas por segundo).
- Nota importante: el repo indica que los ficheros mmproj (necesarios para vision) estan en el repositorio estatico https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-GGUF; si se usa solo este repo, no se podra procesar imagen/video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especialidad | Disponibilidad GGUF |
|---|---|---|---|---|---|
| OpenSkydive-Qwen3.5-4B-i1-GGUF | ~4,2B | no disponible | Apache 2.0 | Full-duplex GUI agent / multimodal streaming | Si (imatrix) |
| OpenSkydive-Qwen3.5-4B-GGUF (quants estaticos) | ~4,2B | no disponible | Apache 2.0 | Igual, quants estaticos + mmproj | Si |
| Traly/OpenSkydive-Qwen3.5-4B (modelo base) | ~4,2B | no disponible | Apache 2.0 | Igual, en safetensors | No |
| Qwen3.5-4B (familia base generica) | ~4B | no disponible | no disponible en la info | Texto/multimodal general | Depende del publicador |
| Otros GUI agents open source (p. ej. familias tipo CogAgent/UI-TARS) | no disponible | no disponible | no disponible | GUI agent | no disponible en la info |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Un modelo entrenado mayoritariamente en ingles heredara sesgos culturales y linguisticos del corpus.
- Riesgo de alucinacion: inherente a todo LLM de 4B; en computer-use se traduce en acciones erroneas o clics en elementos mal identificados. Conviene validar acciones antes de ejecutarlas en entornos de produccion.
- Idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Dependencia de mmproj: sin el fichero de proyeccion multimodal (ubicado en el repo estatico) el modelo no procesa vision; es un caveat critico para un modelo etiquetado como de vision.
- Cuantizaciones agresivas: los quants por debajo de Q3 (IQ1_*, IQ2_*, Q2_K_S) degradan notablemente la calidad; el propio autor los etiqueta como "for the desperate" o "very low quality".
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Traly/OpenSkydive-Qwen3.5-4B tambien es Apache 2.0; conviene revisar si Qwen3.5 tiene condiciones adicionales en su licencia original, no disponible en esta ficha.
- Contexto y arquitectura sin documentar: la ausencia de datos sobre ventana de contexto y mecanismo de atencion impide planificar despliegues con contextos largos o agendas de streaming prolongadas.
- Tags de comportamiento: el autor no documenta benchmarks ni evaluaciones formales; el rendimiento real en tareas de computer-use es desconocido.

## Enlaces

- Repositorio principal: https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-i1-GGUF
- Repositorio de quants estaticos y mmproj: https://huggingface.co/mradermacher/OpenSkydive-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Traly/OpenSkydive-Qwen3.5-4B
- Vista general y lista de descargas: https://hf.tst.eu/model#OpenSkydive-Qwen3.5-4B-i1-GGUF
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de quants (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
