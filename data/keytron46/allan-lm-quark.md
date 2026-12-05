# keytron46/Allan-LM-Quark

## Resumen

Allan-LM Quark 1.1 es un modelo de lenguaje conversacional de 283,7 millones de parametros entrenado desde cero por KEYTRON para su asistente Allan. Se trata de un transformer con mezcla de expertos (MoE) de arquitectura propia que incorpora embeddings por capa (PLE) al estilo de los modelos E de Gemma, atencion con GQA y embeddings atados. Responde en ruso e ingles, razona en un bloque separado y llama a dos herramientas integradas: `calc` para aritmetica exacta y `facts` para consultar paises y elementos quimicos.

El modelo parte de un preentrenamiento de aproximadamente 10.000 millones de tokens sobre texto web ruso, texto educativo web en ingles y codigo fuente, seguido de varias etapas de ajuste supervisado con datos humanos (OASST2, Aya, GSM8K) y tareas generadas por codigo con resultados reales de herramientas. La innovacion principal es que todas las tareas sinteticas se construyen ejecutando de verdad las herramientas, de modo que las respuestas son correctas por construccion y no hay texto generado por otro modelo en ninguna etapa.

Es relevante ahora como banco de pruebas abierto para estudiar modelos pequenos con uso de herramientas y razonamiento estructurado, no como fuente de informacion general. Su licencia BSL 1.1 y su arquitectura personalizada limitan su adopcion directa en produccion, pero lo convierten en un caso interesante de entrenamiento desde cero con recursos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE personalizada con PLE, GQA y embeddings atados |
| Parametros totales | 283.661.440 (283,7 M) |
| Parametros activos | 106,8 M por token (136,2 M incluyendo tablas PLE) |
| Longitud de contexto | Entrenado a 1024 tokens, posiciones RoPE hasta 2048 |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | Ruso e ingles |
| Licencia | BSL 1.1 (business source license) |
| Formato de pesos | safetensors (fp32), embeddings atados |

Desglose de parametros: expertos enrutados 196,6 M (8 expertos, top-2), PLE 29,4 M, experto compartido 24,6 M, embeddings atados 23,1 M (vocabulario de 36.160 tokens), atencion 9,8 M. Capas: 10, d_model 640, 10 cabezas con 2 cabezas KV (GQA). Tokenizador BPE propio con 32.000 tokens de texto; el vocabulario de 36.160 incluye ademas tokens especiales de chat, razonamiento, herramientas y tokens de audio reservados.

## Arquitectura y entrenamiento

La arquitectura es un transformer de 10 capas con d_model 640 y atencion GQA (10 cabezas de consulta, 2 de clave/valor). La capa feed-forward es una mezcla de expertos con 8 expertos enrutados, top-2, mas un experto compartido. Incorpora embeddings por capa (PLE, d_ple 80) inspirados en los modelos E de Gemma, que anaden capacidad de representacion sin disparar los parametros activos. Los embeddings de entrada y salida estan atados y el modelo usa RoPE con posiciones hasta 2048 aunque se entreno a 1024 tokens. La implementacion es propia (`allan_lm/model.py`) y no carga con `transformers`, llama.cpp ni Ollama.

El preentrenamiento (Quark 1.0) uso aproximadamente 10.000 millones de tokens de fineweb-2 (ruso), fineweb-edu (ingles educativo) y github-code-clean (codigo). El ajuste supervisado se hizo en varias etapas sobre RunPod con OASST2 y Aya (dialogo humano en ruso e ingles), GSM8K (problemas verbales) y tareas de agente y escolares generadas por codigo. Estas tareas sinteticas se construyen con plantillas y ejecutan realmente las herramientas, de modo que cada numero y cada resultado es correcto por construccion. No se uso texto escrito por ningun modelo de lenguaje ni traduccion automatica en ninguna etapa. Las tablas de `facts` provienen de Wikidata (CC0).

## Capacidades

- Generacion de texto conversacional en ruso e ingles con formato de chat propio basado en tokens especiales.
- Razonamiento en un bloque separado delimitado por etiquetas think.
- Llamada a dos herramientas integradas: `calc` para aritmetica exacta y `facts` para paises, capitales y elementos quimicos.
- Uso de herramientas solo cuando se antepone el system prompt de entrenamiento (`allan_lm.agent.SYSTEM`); sin el responde como chat plano.
- Tareas escolares paso a paso: ecuaciones, fracciones, geometria, fisica y quimica resueltas mediante `calc`.
- Capacidad de mantener una respuesta correcta ante la presion del usuario y de contradecir afirmaciones erroneas.
- Lectura de `--help` para localizar opciones de linea de comandos (capacidad debil, en torno al 50% de acierto).
- No soporta vision, audio ni function calling generico fuera de las dos herramientas entrenadas.

## Casos de uso

- Estudio de modelos pequenos con uso de herramientas: sirve como caso controlado para analizar como un modelo de 283 M aprende a invocar `calc` y `facts` y a formatear resultados, gracias a su arquitectura abierta y a sus pesos en safetensors.
- Demostracion de razonamiento estructurado: el bloque de razonamiento separado por etiquetas think permite mostrar en docencia o articulos como separar el proceso interno de la respuesta final.
- Evaluacion de pipelines de agente: el paquete incluye `allan_lm.agent.Agent`, que expone las llamadas a herramientas y sus resultados en `steps`, util para probar orquestacion de agentes con contexto corto (1024 tokens).
- Asistente aritmetico de referencia: para calculos exactos con `calc` en entornos donde no se necesita conocimiento general, el modelo devuelve resultados verificables sin alucinacion numerica.
- Consulta de datos de paises y elementos: mediante `facts` responde a preguntas de capitales, continentes y elementos quimicos con tablas derivadas de Wikidata, adecuado para prototipos educativos.
- Despliegue serverless de bajo coste: el worker de RunPod incluido ofrece una API compatible con `/v1/chat/completions` y streaming, util para experimentar con inferencia de un modelo de 283 M en infraestructura minima.
- Investigacion sobre datos sinteticos verificables: el enfoque de generar tareas ejecutando de verdad las herramientas es replicable y sirve de referencia metodologica para otros equipos.

## Benchmarks y rendimiento

| Metrica | Quark 1.0 | Quark 1.1 |
|---|---|---|
| Entropia cruzada de validacion en la mezcla SFT (nats/token) | No disponible | 1,574 |
| Tareas de agente y escolares con herramientas reales (380 tareas) | No disponible | 95% |

Las 380 tareas son muestras nuevas de los mismos generadores (una semilla no usada en entrenamiento) resueltas con herramientas reales. Miden si el modelo usa las herramientas y los formatos correctamente, no conocimiento general. La mayoria de tipos (aritmetica, ecuaciones, fracciones, facts) puntua entre 95% y 100%; la lectura de `--help` para localizar una opcion es la mas debil, en torno al 50%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 1,1 GB (283,7 M de parametros), mas overhead de activaciones y tokenizador; cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para despliegue serverless, una GPU modesta de RunPod basta.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: al no cargar con `transformers`, llama.cpp ni Ollama, requiere el codigo propio del repositorio (`chat.py`, `allan_lm/`) o el worker de RunPod `keytron46/allan-lm-worker:quark-1.1` (imagen Docker en Docker Hub) que expone una API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Carga en transformers | Enfoque |
|---|---|---|---|---|---|
| Allan-LM Quark 1.1 | 283,7 M (106,8 M activos) | 1024 (RoPE 2048) | BSL 1.1 | No (arquitectura propia) | MoE con herramientas integradas, ruso e ingles |
| Qwen2.5-0.5B | ~500 M | 32.768 | Apache 2.0 | Si | Transformer denso multilingue |
| SmolLM2-360M | 360 M | 8.192 | Apache 2.0 | Si | Transformer denso, ingles |
| Gemma 2 2B | ~2.600 M | 8.192 | Gemma license | Si | Transformer denso con PLE |

La comparativa con modelos de la misma categoria es limitada porque Allan-LM Quark 1.1 prioriza el uso de herramientas y el formato sobre el conocimiento general, y su arquitectura no es compatible con el ecosistema estandar. Frente a Qwen2.5-0.5B o SmolLM2-360M, ofrece un contexto mucho menor y menor cobertura idiomatica, pero incorpora un mecanismo de llamada a herramientas entrenado de forma nativa. No se dispone de benchmarks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Conocimiento general muy limitado: fuera de los formatos entrenados, el modelo inventa datos; el propio autor cita el ejemplo erroneo de la capital de Australia.
- Riesgo alto de alucinacion cuando no llama a una herramienta; puede ademas malinterpretar un resultado correcto de herramienta.
- La conversacion abierta deriva hacia texto no relacionado tras unas pocas frases.
- El codigo que genera no funciona.
- Contexto corto: entrenado a 1024 tokens, con RoPE hasta 2048; no apto para documentos largos ni conversaciones multi-turno extensas.
- Solo ruso e ingles; sin soporte de otros idiomas.
- Las llamadas a herramientas solo se activan con el system prompt de entrenamiento; sin el, el comportamiento cambia.
- Licencia BSL 1.1: restricciones para uso comercial; revisar el archivo LICENSE antes de cualquier despliegue en produccion.
- Arquitectura propia no compatible con transformers, llama.cpp ni Ollama, lo que limita el tooling y la portabilidad.
- No debe usarse como fuente de informacion; el autor lo presenta explicitamente como modelo de investigacion.
- No se han publicado datos de sesgos; al entrenarse con web rusa e inglesa, es probable que herede sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keytron46/Allan-LM-Quark
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Wikidata: https://www.wikidata.org
- Imagen Docker del worker: keytron46/allan-lm-worker:quark-1.1 (Docker Hub)
