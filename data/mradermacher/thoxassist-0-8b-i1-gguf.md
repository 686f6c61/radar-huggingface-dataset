# mradermacher/ThoxAssist-0.8B-i1-GGUF

## Resumen

ThoxAssist-0.8B-i1-GGUF es la version cuantizada en formato GGUF del modelo ThoxAssist-0.8B, un modelo de lenguaje de aproximadamente 752 millones de parametros desarrollado por Thox-ai y cuantizado por mradermacher. El modelo esta orientado a despliegue local y en el borde (edge/on-device), con soporte para llama.cpp y Ollama, y se distribuye bajo licencia Apache 2.0. La model card lo etiqueta como un fine-tune basado en Qwen3.5, entrenado mediante SFT para tareas conversacionales y de asistencia.

El modelo se presenta como una opcion "local-first" para entornos con recursos muy limitados: sus cuantizaciones van desde 0,4 GB (IQ1_S) hasta 0,7 GB (Q6_K), lo que permite ejecutarlo en hardware de consumo e incluso en dispositivos embebidos. La relevancia actual radica en la creciente demanda de asistentes ligeros que funcionen sin conexion y sin depender de APIs en la nube, especialmente en el ecosistema de herramientas que el autor asocia a su plataforma (thoxos, meshstack, thoxusb).

La informacion publica disponible es limitada: no se detallan la longitud de contexto, los datos de entrenamiento ni resultados de benchmarks, por lo que esta ficha refleja unicamente los datos verificables de la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5, segun etiquetas de la model card); detalles no disponibles |
| Parametros totales | 752.393.024 (~0,75B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K_S, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (todas en variante i1/imatrix) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix / i1); el modelo base esta en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card indica que se trata de un fine-tune de Qwen3.5 mediante SFT (supervised fine-tuning), orientado a uso conversacional y a despliegue local. No se especifican el numero de capas, la dimension del modelo, el mecanismo de atencion ni la longitud de contexto nativa. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta publicacion no esta en el modelo en si, sino en el proceso de cuantizacion: mradermacher genera cuantizaciones ponderadas con imatrix (i1), que segun la propia documentacion del cuantizador suelen ofrecer mejor calidad que las cuantizaciones estaticas de tamano equivalente. Se incluye ademas el fichero imatrix (0,1 GB) para que terceros puedan generar sus propias cuantizaciones. Existe una version paralela con cuantizaciones estaticas en el repositorio ThoxAssist-0.8B-GGUF del mismo autor.

## Capacidades

- Generacion de texto conversacional en ingles, con ajuste especifico para tareas de asistencia (SFT).
- Orientado a despliegue local y en el borde: compatible con llama.cpp y Ollama.
- Etiquetado como "endpoints_compatible", lo que sugiere compatibilidad con APIs estilo OpenAI a traves de servidores GGUF.
- Capacidad de ejecucion en dispositivos con recursos minimos gracias al rango de cuantizaciones (desde 0,4 GB).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: solo ingles segun la etiqueta de idioma; no se documenta soporte de otros idiomas.

## Casos de uso

- Asistente conversacional embebido en aplicaciones de escritorio o moviles: con cuantizaciones Q4_K_M de 0,6 GB, el modelo cabe en memoria de dispositivos de gama media y puede gestionar conversaciones basicas sin conexion, lo que encaja con la etiqueta "on-device" y "local-first".
- Integracion en dispositivos de borde (Raspberry Pi, mini-PC, sistemas embebidos): las cuantizaciones IQ3 o Q4 permiten inferencia en CPU con llama.cpp en entornos sin GPU, adecuado para asistentes de voz o domotica local.
- Prototipado rapido de pipelines conversacionales: su compatibilidad con Ollama y endpoints estilo OpenAI permite sustituir modelos mayores durante el desarrollo de aplicaciones antes de escalar a modelos mas capaces.
- Clasificacion y enrutado de consultas en sistemas multi-modelo: un modelo de 0,8B puede actuar como primera capa para decidir si una peticion requiere un modelo mayor, reduciendo coste y latencia.
- Generacion de respuestas en entornos con requisitos de privacidad: al ejecutarse completamente en local, evita el envio de datos a servicios en la nube, util en contextos donde la confidencialidad es critica.
- Educacion y experimentacion con cuantizaciones GGUF: el repositorio incluye 24 variantes de cuantizacion y el fichero imatrix, lo que lo convierte en un caso practico para estudiar el compromiso entre tamano, velocidad y calidad en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB y 1 GB aproximadamente segun cuantizacion (0,4 GB para IQ1_S; 0,6 GB para Q4_K_M; 0,7 GB para Q6_K), mas el overhead del runtime y la cache KV.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente (GTX 1050, RTX 3050, iGPU modernas). Tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos anos, e incluso en iGPU y CPUs con AVX2.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints OpenAI que carguen GGUF; tambien transformers para el modelo base en formato original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ThoxAssist-0.8B-i1-GGUF | ~0,75B | no disponible | Apache 2.0 | GGUF (i1) | Fine-tune de Qwen3.5, solo ingles, orientado a on-device |
| Qwen3.5 (modelo base) | no disponible | no disponible | no disponible | transformers | Base del fine-tune; specs no disponibles en la informacion |
| ThoxAssist-0.8B-GGUF (estatico) | ~0,75B | no disponible | Apache 2.0 | GGUF estatico | Misma familia, cuantizaciones sin imatrix |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria (por ejemplo, otros modelos de menos de 1B en GGUF), ya que no hay benchmarks publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado principalmente en ingles, es previsible un sesgo hacia contenido y contexto anglosajon.
- Riesgo de alucinacion: no evaluado; en modelos de menos de 1B el riesgo de fabricacion de hechos es elevado, especialmente en tareas de conocimiento.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada, lo que impide planificar usos con conversaciones largas o documentos extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5, que no se detalla en la informacion disponible.
- Caveats para produccion: la ausencia de benchmarks, de documentacion sobre datos de entrenamiento y de especificaciones de contexto hace que el modelo no sea adecuado para tareas criticas sin una evaluacion propia previa. Las cuantizaciones IQ1 e IQ2 estan marcadas por el propio cuantizador como de calidad muy baja ("for the desperate", "very low quality").
- El repositorio ocupa 11,1 GB en total por incluir todas las variantes; para descargar una sola cuantizacion debe seleccionarse el fichero concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/ThoxAssist-0.8B-i1-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxAssist-0.8B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/ThoxAssist-0.8B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#ThoxAssist-0.8B-i1-GGUF
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
