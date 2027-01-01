# DQN-Labs/iris-v1-preview-010127

## Resumen

Iris v1 Preview (`iris-v1-preview-010127`) es un modelo de lenguaje de 1,7B parametros publicado por DQN-Labs, obtenido mediante post-entrenamiento del modelo base LiquidAI LFM3-1.7B con un conjunto de datos sinteticos propio denominado DailySFT-7k (7.300 filas). El objetivo declarado es construir un asistente diario pequeno, orientado a tool calling, seguimiento de instrucciones y conciencia de contexto, distribuido como pesos fusionados en safetensors y en cuantizaciones GGUF F16 y Q4_K_M listas para LM Studio, llama.cpp y Ollama.

Se trata de una publicacion en estado de preview pensada para ejecucion local en hardware modesto: el archivo Q4_K_M ocupa 1,0 GB y el F16 3,5 GB, lo que permite desplegarlo en GPU de consumo. Su relevancia radica en que demuestra el patron de adaptacion de un modelo base propietario-arquitectonico (custom_code y `trust_remote_code=True`) con SFT sintetico dirigido, acompanado de evaluaciones propias (IrisBench) y de terceros (IFBench) en un tamano que comparte categoria con Qwen3-1.7B y Qwen3.5-2B.

La ficha se publica con fecha 1 de enero de 2027, sin descargas ni likes registrados en el momento de la consulta. El idioma declarado es exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (LiquidAI), transformer con codigo personalizado (`custom_code`, requiere `trust_remote_code=True`) |
| Parametros totales | 1,7B (segun la model card y la tabla de benchmarks) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluacion de "context awareness" pero no cifra la ventana) |
| Tipos de cuantizacion | F16 y Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), GGUF (`iris-1.7b-v0-f16.gguf`, `iris-1.7b-v0-q4_k_m.gguf`) |

Datos adicionales: pipeline `text-generation`; tamano del repositorio 8,0 GB; tags relevantes: assistant, tool-calling, instruction-following, context, small-model, lmstudio, endpoints_compatible.

## Arquitectura y entrenamiento

El modelo parte de LiquidAI LFM3-1.7B como base y aplica un post-entrenamiento mediante SFT sobre datos sinteticos dirigidos. La model card indica explicitamente que el conjunto es DailySFT-7k, con 7.300 filas, y que los objetivos de ese entrenamiento son tool calling, seguimiento de instrucciones y conciencia de contexto. No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO.

Detalles tecnicos observables en la tarjeta: el tokenizador y el modelo se cargan con `AutoTokenizer` y `AutoModelForCausalLM` pasando `trust_remote_code=True`, senal de que la arquitectura LFM3 no esta integrada de serie en la version de Transformers esperada por el autor. La plantilla de chat aplica por defecto el modo de razonamiento activado (etiquetas think); el propio autor recomienda pasar `enable_thinking=false` para respuestas concisas, que es el formato usado en el entrenamiento. Para GGUF se sugiere una configuracion de muestreo concreta: temperatura 0,6, top-p 0,95 y penalizacion de repeticion 1,1.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a asistente de uso diario.
- Tool calling y function calling: capacidad que el autor situa como eje del post-entrenamiento y que evalua en la dimension "Tool" de IrisBench.
- Seguimiento de instrucciones (dimension "Instruction" de IrisBench y evaluacion IFBench).
- Conciencia de contexto: dimension "Context" de IrisBench; el autor no publica la ventana de contexto soportada.
- Modo de razonamiento con etiquetas think activado por defecto en la plantilla de chat, desactivable con `enable_thinking=false`.
- No se declaran capacidades de vision, audio, generacion de imagenes ni agentes multi-paso autonomas como tales.
- Multilingue: no, solo ingles declarado.

## Casos de uso

- Asistente de escritorio local para tareas cotidianas: con 1,7B de parametros y una cuantizacion Q4_K_M de 1,0 GB, puede cargarse en LM Studio o llama.cpp en un portatil sin GPU dedicada para tareas de resumen, redaccion breve y gestion de recordatorios.
- Automatizacion de herramientas en aplicaciones internas: el post-entrenamiento se centra en tool calling, de modo que puede invocar APIs sencillas (calendario, correo, tareas) desde un orquestador que le pase las definiciones de herramientas.
- Asistente de voz en tiempo real: el tamano reducido y la opcion de respuestas concisas con `enable_thinking=false` favorecen una latencia baja en entornos de generacion corta, adecuada para transcripcion y respuesta rapida.
- Razonamiento de contexto sobre documentos cortos: el modelo se evalua en "context awareness" dentro de IrisBench, por lo que puede usarse en preguntas y respuestas sobre fragmentos reducidos de documentacion tecnica en ingles.
- Prototipado rapido de pipelines de instrucciones: al ser un modelo pequeno con licencia Apache 2.0, es util como baseline para comparar prompts, plantillas y estrategias de tool calling antes de escalar a modelos mayores.
- Ejecucion en el navegador o en dispositivos tipo Raspberry Pi: la cuantizacion Q4_K_M y la disponibilidad de GGUF facilitan despliegues en CPU con llama.cpp dentro de flujos sin conexion.
- Evaluacion comparativa de post-entrenamiento sintetico: investigadores que estudian el efecto de un SFT pequeno y sintetico (7.300 filas) sobre un modelo base de 1,7B disponen aqui de pesos, dataset y resultados de benchmark publicados.

## Benchmarks y rendimiento

Datos publicados en la model card. IrisBench, split de desarrollo, 500 casos, decodificacion greedy y presupuesto de 192 tokens con herramientas simuladas. IFBench en modo estricto a nivel de prompt, 300 prompts, con el verificador oficial de AllenAI, razonamiento activado y temperatura 0,6 / top-p 0,95.

| Modelo | Parametros (B) | IrisBench Tool | IrisBench Instruction | IrisBench Context |
|---|---|---|---|---|
| Iris v1 preview | 1,7 | 86,3 | 76,0 | no disponible (mejor de la fila segun la tabla) |
| LFM3-1.7B (base) | 1,7 | 89,1 | 58,4 | no disponible |
| Qwen3.5-2B | 2,7 | 84,0 | 26,4 | no disponible |
| Gemma-4-E4B | 8,0 | 52,6 | 45,6 | no disponible |
| Qwen3-1.7B | 1,7 | 78,3 | 28,0 | no disponible |
| Gemma-4-E2B | 5,0 | 37,7 | 20,0 | no disponible |

La tabla original publica las tres dimensiones (Tool, Instruction, Context) para todos los modelos, pero en la informacion disponible solo se muestran las puntuaciones completas de dos de ellas; las de IFBench strict no aparecen con cifras en el material proporcionado. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,0 GB para la cuantizacion Q4_K_M y unos 3,5 GB para la F16, segun el tamano declarado de los archivos GGUF.
- Cabe en GPU de consumo: si, con Q4_K_M o F16 en tarjetas con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060 12 GB), y tambien en CPU via llama.cpp con 4 GB de RAM disponibles.
- GPU recomendadas para produccion: no se indica ninguna concreta por el autor; por tamano son suficientes tarjetas de gama media tipo A10G, L4 o RTX 4090, sin necesidad de A100/H100.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, llama.cpp, LM Studio y Ollama (archivos GGUF); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. Para safetensors en servidor, vLLM o TGI dependerian de que soporten la arquitectura LFM3 con codigo personalizado, dato no disponible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.
- Se recomienda temperatura 0,6, top-p 0,95 y penalizacion de repeticion 1,1 para GGUF.

## Comparativa con modelos similares

| Modelo | Parametros (B) | Contexto | IrisBench Tool | IrisBench Instruction | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Iris v1 preview | 1,7 | no disponible | 86,3 | 76,0 | Apache 2.0 | safetensors + GGUF F16/Q4_K_M |
| LFM3-1.7B (base) | 1,7 | no disponible | 89,1 | 58,4 | no disponible | modelo base LiquidAI |
| Qwen3-1.7B | 1,7 | no disponible | 78,3 | 28,0 | no disponible | no disponible |
| Qwen3.5-2B | 2,7 | no disponible | 84,0 | 26,4 | no disponible | no disponible |

La comparativa se limita a las cifras de la tabla del autor; no se dispone de ventana de contexto ni de licencias de los modelos de referencia en este material. Frente al base LFM3-1.7B, Iris sacrifica 2,8 puntos en la dimension Tool (86,3 frente a 89,1) y gana 17,6 puntos en Instruction (76,0 frente a 58,4), lo que es consistente con el foco del SFT sintetico.

## Limitaciones y advertencias

- Version preview: el identificador indica `v1-preview` y los nombres de archivo usan el sufijo `v0`; no hay garantia de estabilidad de pesos, plantilla o resultados entre revisiones.
- Solo ingles declarado: no se documenta soporte para castellano ni otros idiomas.
- Ventana de contexto no publicada: aunque la model card evalua "context awareness", no se especifica el numero de tokens soportados, lo que impide planificar cargas reales de produccion.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de verdad factual; al ser un modelo de 1,7B con SFT sintetico, la verificacion de salidas es obligatoria.
- Benchmarks propios: IrisBench es un conjunto desarrollo creado o gestionado por el autor del modelo; sus dimensiones Tool, Instruction y Context no son comparables con benchmarks estandar publicos.
- Dependencia de codigo personalizado: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; en entornos endurecidos esto requiere revision previa.
- Modo think activado por defecto: si no se pasa `enable_thinking=false`, la plantilla genera etiquetas think y respuestas mas largas que el formato de entrenamiento, con posible degradacion de concision y latencia.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de LFM3-1.7B conviene revisar las condiciones del modelo base de LiquidAI, no disponibles en esta informacion.
- Sin soporte de vision ni audio: no se declaran capacidades multimodales.
- Sin descargas ni validacion comunitaria en el momento de la consulta (0 descargas, 0 likes).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/DQN-Labs/iris-v1-preview-010127
- Dataset de entrenamiento: https://huggingface.co/datasets/DQN-Labs/DailySFT-7k
- Repositorio o paper adicional, demo o blog del autor: no disponible en la informacion proporcionada.
