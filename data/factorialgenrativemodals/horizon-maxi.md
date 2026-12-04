# FactorialGenrativeModals/horizon-maxi

## Resumen

Horizon Maxi es una redistribucion renombrada y reconfigurada de los pesos `prism-ml/Ternary-Bonsai-2-27B-gguf`, publicada por la organizacion FactorialGenrativeModals bajo licencia Apache 2.0. No se trata de un modelo base original: el autor declara explicitamente que redistribuye los pesos de Prism ML con un nombre nuevo, un system prompt propio y unos valores por defecto de inferencia modificados. El modelo se distribuye exclusivamente en formato GGUF con cuantizacion ternaria Q2_0, lo que lo hace especialmente ligero para su numero de parametros.

Con 26.895.998.464 parametros (aproximadamente 27B) y un tamano de repositorio de 8,3 GB, el modelo esta pensado para razonamiento profundo, analisis de contexto largo y generacion de codigo complejo. El modelo base soporta hasta 262.144 tokens de contexto, aunque la configuracion por defecto de Horizon Maxi lo limita a 8.192 tokens para priorizar la velocidad. Incorpora capacidades de vision mediante un proyector multimodal separado (`mmproj.gguf`) y soporte de tool use.

La relevancia de esta publicacion es doble: por un lado, demuestra el interes creciente por las cuantizaciones ternarias (2 bits) como via para ejecutar modelos de gran tamano en hardware modesto; por otro, ilustra una practica habitual en el ecosistema: redistribuir pesos existentes con una identidad y unos ajustes de inferencia propios. Es importante entenderlo como una variante de despliegue del modelo de Prism ML, no como un modelo entrenado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; renderer/parser `qwen3.5`) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; 8.192 por defecto en Horizon Maxi |
| Tipos de cuantizacion | Q2_0 (ternaria, 2 bits); sin cuantizacion adicional aplicada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye `mmproj.gguf` para vision) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion proporcionada. La model card identifica el modelo base como `prism-ml/Ternary-Bonsai-2-27B-gguf` y menciona que utiliza el renderer y parser `qwen3.5`, lo que sugiere una arquitectura de tipo transformer con un formato de plantilla de chat compatible con la familia Qwen 3.5. El modelo base admite hasta 262.144 tokens de contexto y dispone de un proyector de vision (`mmproj.gguf`), lo que implica un componente multimodal.

El rasgo tecnico mas destacable es la cuantizacion ternaria Q2_0: los pesos se almacenan en aproximadamente 2 bits, lo que reduce drasticamente el espacio en disco y los requisitos de memoria a costa de una perdida de calidad. El autor indica que, al estar ya en su minima expresion, no se aplico ninguna cuantizacion adicional. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion de decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento profundo y analisis de contexto largo (hasta 262K en el modelo base).
- Generacion de codigo, incluida la escritura de funciones completas en Python.
- Aritmetica basica y calculo elemental, con resultados variables segun el modo de pensamiento.
- Vision: procesamiento de imagenes mediante el proyector `mmproj.gguf` y un runtime compatible.
- Tool use / function calling, segun la model card.
- Modo de pensamiento extendido (etiquetas think), desactivado por defecto en la configuracion de Horizon Maxi.
- Identidad configurable mediante system prompt (instruido a responder como Horizon Maxi).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Razonamiento profundo por lotes: activando el modo de pensamiento (`think: true`), el modelo puede emplearse para tareas de analisis que requieran cadenas de razonamiento largas, aceptando el coste de latencia a cambio de mayor precision en matematicas y logica.
- Analisis de documentos largos: aunque los valores por defecto limitan el contexto a 8.192 tokens, el modelo base admite hasta 262K, por lo que puede configurarse para resumir o extraer informacion de contratos, informes o codigo extenso.
- Asistencia de codigo en local: con 8,3 GB de pesos ternarios, es viable ejecutarlo en equipos sin GPU dedicada mediante llama.cpp u Ollama, util para autocompletado y generacion de funciones en entornos con recursos limitados.
- Despliegue en hardware de consumo: la cuantizacion Q2_0 permite ejecutar un modelo de 27B en maquinas con RAM moderada, adecuado para prototipos, demos y experimentacion offline.
- Procesamiento de imagenes con descripcion textual: cargando `mmproj.gguf`, puede emplearse para tareas basicas de comprension visual, como describir capturas o extraer texto de imagenes, alli donde no se requiera alta precision.
- Chatbot con identidad personalizada: el system prompt y el Modelfile permiten desplegar un asistente conversacional con una identidad concreta (Horizon Maxi) para demos o entornos internos.
- Agentes con tool calling: su soporte de function calling permite integrarlo en flujos de automatizacion que invoquen APIs o herramientas externas, aunque la fiabilidad de los argumentos generados debe validarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente recoge mediciones cualitativas realizadas en una unica maquina con CPU y pensamiento desactivado:

| Prompt | Resultado | Velocidad |
|---|---|---|
| "Who are you? Answer in one sentence." | "I am Horizon Maxi, the largest model in the family at 27B pa" | 2,2 tok/s |
| "What is 17*23? Answer with the number only." | "391" | 2,8 tok/s |
| "What is the capital of France? One word." | "Paris" | 4,5 tok/s |
| "Write a Python function that returns the sum of a list." | Funcion Python (truncada) | 2,2 tok/s |

El propio autor documenta una discrepancia relevante: con pensamiento desactivado, `17 * 23` devolvio `491` en 0,7 s y 4 tokens; con pensamiento activado devolvio `391` en 13 s y 165 tokens. Estos datos proceden de una sola maquina CPU y no deben extrapolarse.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ternarios ocupan aproximadamente 8,3 GB, por lo que la inferencia requiere un minimo de ~10 GB de memoria (pesos mas overhead de contexto y KV cache). Con contexto de 8.192 tokens el consumo adicional es moderado; con contexto de 262K crece de forma significativa.
- GPU recomendadas: no se especifican. Por tamano, una RTX 4090 (24 GB) o una A100/H100 permitirian ejecutarlo con holgura, pero no hay datos de rendimiento en GPU en la informacion disponible.
- GPU de consumo: cabe en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090) y, con cuantizacion ternaria, es viable en CPU con RAM suficiente.
- Opciones de despliegue: Ollama (requiere 0.40.6+ por el renderer `qwen3.5`) y llama.cpp con soporte para qwen3.5 / ternary Bonsai. No se mencionan vLLM ni TGI.
- Latencia y throughput: medidos en CPU con pensamiento desactivado, entre 2,2 y 4,5 tok/s. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Horizon Maxi | ~27B | 262K (8.192 por defecto) | Q2_0 ternaria | Apache 2.0 | Redistribucion de Ternary-Bonsai-2-27B |
| prism-ml/Ternary-Bonsai-2-27B-gguf | ~27B | 262K | Q2_0 ternaria | Apache 2.0 | Modelo base original de Prism ML |
| Modelos densos de ~27B en Q4_K_M | ~27B | variable | 4 bits | variable | Mayor calidad, mayor tamano (~15-16 GB) |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparacion mas directa es con el modelo base de Prism ML, del que Horizon Maxi solo difiere en nombre, system prompt y valores por defecto de inferencia.

## Limitaciones y advertencias

- La cuantizacion ternaria de 2 bits degrada la calidad: el autor advierte de errores factuales y aritmeticos, especialmente en calculos que requieren precision.
- El modo de pensamiento desactivado por defecto puede producir respuestas incorrectas en matematicas, logica y codigo; para tareas criticas debe activarse (`think: true` o eliminar `--hidethinking`).
- Un system prompt fija la identidad y el estilo, pero no mejora la fiabilidad factual del modelo.
- La vision requiere `mmproj.gguf` y un runtime compatible; sin ellos no hay capacidad multimodal.
- No es un modelo original: es una redistribucion de pesos de Prism ML, sin afiliacion ni respaldo de dicha organizacion.
- Los datos de rendimiento proceden de una unica maquina CPU y no son representativos de otros entornos.
- No se dispone de informacion sobre sesgos, composicion del dataset ni idiomas soportados, lo que dificulta evaluar riesgos de sesgo o cobertura linguistica.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion a Prism ML y el aviso de cambios (ver LICENSE y NOTICE).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/FactorialGenrativeModals/horizon-maxi
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
