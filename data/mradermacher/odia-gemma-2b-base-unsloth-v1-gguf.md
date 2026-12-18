# mradermacher/odia-gemma-2b-base-unsloth-v1-GGUF

## Resumen

`odia-gemma-2b-base-unsloth-v1-GGUF` es una coleccion de cuantizaciones GGUF estaticas del modelo `OdiaGenAI-LLM/odia-gemma-2b-base-unsloth-v1`, publicada por el usuario mradermacher el 29 de diciembre de 2024. El modelo subyacente es un Gemma de 2B de parametros afinado mediante Unsloth, orientado por su nombre al idioma odia, aunque la model card declara unicamente el idioma ingles.

El repositorio tiene como objetivo facilitar la ejecucion local del modelo en hardware de consumo mediante formatos GGUF de distintos niveles de compresion, desde Q2_K (1,3 GB) hasta f16 (5,1 GB). Es relevante para desarrolladores que quieran desplegar un modelo de 2.500 millones de parametros en CPU, GPU de gama media o entornos con memoria limitada usando llama.cpp, Ollama o herramientas compatibles con GGUF.

El modelo cuenta con 203 descargas y 0 likes en el momento de la consulta, y el repositorio ocupa 23,4 GB en total debido a la inclusion de todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma (transformer decoder-only), segun el modelo base Gemma 2B |
| Parametros totales | 2.506.172.416 (aproximadamente 2,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (segun metadatos del Hub y model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo subyacente es una variante de Gemma 2B, una arquitectura transformer decoder-only desarrollada por Google, afinada por OdiaGenAI-LLM con Unsloth, una libreria de fine-tuning optimizada en memoria. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El repositorio de mradermacher no aporta informacion adicional sobre el proceso de entrenamiento del modelo base. Las cuantizaciones se han generado como cuantizaciones estaticas (quantize_version 2, output_tensor_quantised 1, convert_type hf). El autor indica que no hay cuantizaciones ponderadas o imatrix disponibles en el momento de la publicacion, aunque pueden solicitarse mediante una discusion comunitaria.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Gemma 2B.
- El tag `conversational` del Hub sugiere uso en conversaciones, aunque el modelo se etiqueta como `base` y no como instruct.
- Capacidades de razonamiento, codigo o matematicas: no documentadas en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los metadatos solo declaran ingles (`en`), pese al nombre del modelo que sugiere orientacion al odia.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Ejecucion local en portatiles o equipos de escritorio sin GPU dedicada: con las variantes Q2_K (1,3 GB) o Q4_K_M (1,7 GB) se puede cargar el modelo en llama.cpp o Ollama en CPU con memoria RAM modesta, lo que permite experimentar con un modelo de 2,5B en entornos sin acelerador.
- Prototipado rapido de pipelines de generacion de texto: la variante Q4_K_S o Q4_K_M, marcadas como "fast, recommended" por el autor, ofrecen un equilibrio entre calidad y velocidad adecuado para pruebas de concepto en aplicaciones de texto.
- Fine-tuning ligero sobre un modelo cuantizado: el modelo base `OdiaGenAI-LLM/odia-gemma-2b-base-unsloth-v1` puede usarse como punto de partida con Unsloth para ajustar tareas especificas antes de cuantizar de nuevo.
- Despliegue en entornos con restricciones de memoria: las variantes Q3_K_S (1,4 GB) y Q3_K_M (1,5 GB) permiten servir el modelo en contenedores con limites estrictos de RAM.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion del mismo modelo, lo que permite medir el impacto de la compresion en perplejidad y calidad usando los graficos de referencia que enlaza el autor.
- Integracion en aplicaciones compatibles con la API de endpoints: el tag `endpoints_compatible` indica que el formato GGUF puede servirse a traves de endpoints compatibles con la infraestructura de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: aproximadamente 1,3 GB para Q2_K, 1,7 GB para Q4_K_M, 2,2 GB para Q6_K, 2,8 GB para Q8_0 y 5,1 GB para f16, mas el overhead del runtime.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por el tamano del modelo, cualquier GPU con 4-6 GB de VRAM puede ejecutar las variantes cuantizadas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) usando Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa `transformers`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| odia-gemma-2b-base-unsloth-v1-GGUF | 2,5B | no disponible | no disponible | GGUF | Hugging Face (203 descargas) |
| Gemma 2B (Google) | 2,5B | 8K (segun documentacion publica de Gemma) | Gemma Terms of Use | safetensors, GGUF | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B | 1,5B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Phi-2 | 2,7B | 2K | MIT | safetensors, GGUF | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de datos de rendimiento del modelo odia-gemma para comparar calidad. La principal diferencia frente a Gemma 2B original es el fine-tuning con Unsloth y la orientacion declarada al odia en el nombre, aunque los metadatos solo listan ingles.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 2B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de 2,5B tienden a alucinar mas que modelos de mayor tamano.
- Limitaciones de contexto o idioma: la model card solo declara ingles (`en`), pese al nombre del modelo que sugiere odia; no hay confirmacion de soporte real de odia.
- Restricciones de licencia: la licencia no esta disponible en los metadatos, lo que impide confirmar si el uso comercial esta permitido; debe consultarse el modelo base `OdiaGenAI-LLM/odia-gemma-2b-base-unsloth-v1` y la licencia de Gemma.
- Caveats para produccion: es un modelo `base` (no instruct), por lo que no esta optimizado para seguir instrucciones; las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad; no hay cuantizaciones imatrix disponibles; el repositorio tiene 0 likes y 203 descargas, lo que indica poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/odia-gemma-2b-base-unsloth-v1-GGUF
- Modelo base: https://huggingface.co/OdiaGenAI-LLM/odia-gemma-2b-base-unsloth-v1
- Pagina de descargas del autor: https://hf.tst.eu/model#odia-gemma-2b-base-unsloth-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizacion de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
