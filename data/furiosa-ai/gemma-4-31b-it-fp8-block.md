# furiosa-ai/gemma-4-31B-it-FP8-block

## Resumen

Gemma 4 31B it FP8 block es una version cuantizada en FP8 del modelo multimodal denso Gemma 4 31B de Google, publicada por FuriosaAI como paquete ejecutable (Furiosa Executable Bundle, FXB) para su acelerador RNGD. El modelo combina un codificador de vision con un decodificador transformer que intercala capas de atencion de ventana deslizante y de atencion completa, y esta orientado a tareas de imagen-texto-a-texto con soporte nativo de razonamiento opcional y llamadas a herramientas.

La relevancia de esta ficha concreta radica en que FuriosaAI redistribuye el build de Red Hat AI (RedHatAI/gemma-4-31B-it-FP8-block) junto con los FXB necesarios para ejecutarlo en hardware NPU RNGD mediante la libreria furiosa-llm, que expone una API compatible con OpenAI. El mismo checkpoint puede ejecutarse en vLLM, SGLang o Transformers usando la model card del repositorio upstream.

Con 31.273.088.876 parametros de pesos completos y un tamano de repositorio de 68,7 GB, el modelo se distribuye bajo licencia Apache 2.0 (con enlace a la licencia de Gemma 4) y esta pensado para despliegues en paralelismo tensorial de 16 o 32 PEs sobre dos o cuatro tarjetas RNGD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 densa (transformer con atencion de ventana deslizante y atencion completa intercaladas, mas codificador de vision) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en configuracion de dos tarjetas RNGD (TP16); no disponible para otras configuraciones |
| Tipos de cuantizacion | FP8 con bloques de 128x128 en pesos de capas lineales del transformer de texto; activaciones cuantizadas dinamicamente a FP8 en grupos de 128; torre de vision, embeddings y cabeza de salida en 16 bits; KV cache en BF16 (por defecto) o FP8 e4m3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors, mas Furiosa Executable Bundles (FXB) para RNGD |
| Entrada / salida | Imagen + texto / texto |
| Libreria | furiosa-llm |
| Modelo base | RedHatAI/gemma-4-31B-it-FP8-block |
| Tamano del repositorio | 68,7 GB |

## Arquitectura y entrenamiento

El modelo es un Gemma 4 denso de 31B con arquitectura multimodal: un codificador de vision acoplado a un decodificador transformer que alterna capas de atencion de ventana deslizante con capas de atencion completa. El build de Red Hat AI aplica cuantizacion FP8 estatica con bloques de 128x128 a los pesos de los operadores lineales del transformer de texto, mientras que las activaciones de entrada se cuantizan dinamicamente a FP8 en grupos de 128 valores sin calibracion offline. La torre de vision, los embeddings y la cabeza de salida se mantienen en precision de 16 bits.

La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacable en esta distribucion es el empaquetado como FXB para el acelerador FuriosaAI RNGD, con soporte de paralelismo tensorial de 16 PEs en dos tarjetas y 32 PEs en cuatro tarjetas (8 PEs por tarjeta), y la posibilidad de seleccionar una variante de KV cache en FP8 e4m3 sin escalas.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento opcional mediante modo thinking controlado por el parametro `enable_thinking` de la plantilla de chat, desactivado por defecto; el parser `gemma4` de Furiosa-LLM devuelve el razonamiento en un campo separado de la respuesta.
- Llamada a herramientas (function calling) con formato nativo, soportado por el parser `gemma4` de tool calling.
- Capacidades de agente y razonamiento multi-paso derivadas del soporte de tool calling y del modo thinking.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagenes mediante URL remota, URL base64 en linea o ruta local con el flag `--allowed-local-media-path`.
- API compatible con OpenAI expuesta por el servidor de Furiosa-LLM.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas de pantalla, fotos de productos) gracias a su ventana de 65.536 tokens en configuracion TP16, lo que permite mantener historial extenso y contexto visual en la misma sesion.
- Analisis de documentos e imagenes en back office: extraccion de informacion de facturas, formularios o graficos enviando la imagen como `image_url` y pidiendo una salida estructurada; el modo no-razonamiento por defecto reduce latencia en tareas simples.
- Asistentes con acceso a herramientas: integracion en un servidor compatible con OpenAI con `--enable-auto-tool-choice` y el parser de tool calling para que el modelo decida cuando invocar APIs externas (busqueda, bases de datos, calculadoras).
- Razonamiento asistido en tareas complejas: activando `enable_thinking` y el parser de razonamiento `gemma4`, el modelo separa la cadena de razonamiento de la respuesta final, util para auditoria y depuracion en pipelines de evaluacion.
- Despliegue en infraestructura NPU FuriosaAI: organizaciones con tarjetas RNGD pueden servir el modelo con `furiosa-llm serve` en configuraciones TP16 (dos tarjetas) o TP32 (cuatro tarjetas), con KV cache BF16 o FP8 segun requisitos de memoria.
- Clasificacion y moderacion de contenido visual: el modelo puede etiquetar imagenes y texto combinados en flujos de moderacion, aprovechando la cuantizacion FP8 para reducir huella de memoria frente al checkpoint en 16 bits.
- Prototipado rapido en vLLM, SGLang o Transformers: al ser un checkpoint cuantizado con compressed-tensors, puede cargarse en frameworks estandar usando la model card upstream sin depender del hardware RNGD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo de esta distribucion: FuriosaAI RNGD, con configuraciones de 16 PEs en dos tarjetas o 32 PEs en cuatro tarjetas (8 PEs por tarjeta).
- VRAM o memoria estimada: no disponible de forma explicita; el repositorio ocupa 68,7 GB y los pesos estan cuantizados a FP8 en bloques de 128x128, con torre de vision, embeddings y cabeza en 16 bits.
- GPU consumer: no disponible; esta distribucion esta empaquetada para NPU RNGD, aunque el checkpoint upstream puede ejecutarse en frameworks como vLLM, SGLang o Transformers sobre otras plataformas.
- Opciones de despliegue: `furiosa-llm serve` con `--tensor-parallel-size 16` o `32`, `--kv-cache-dtype fp8` para la variante FP8, `--reasoning-parser gemma4` y `--tool-call-parser gemma4`; vLLM, SGLang y Transformers mediante el repositorio upstream.
- Latencia y throughput: no disponibles.
- Contexto maximo documentado: 65.536 tokens en la configuracion de dos tarjetas RNGD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| furiosa-ai/gemma-4-31B-it-FP8-block | 31,27B (FP8 por bloques) | 65.536 tokens (TP16 en RNGD) | Imagen + texto / texto | Apache 2.0 | Hugging Face, libreria furiosa-llm |
| RedHatAI/gemma-4-31B-it-FP8-block | 31,27B (FP8 por bloques) | No disponible | Imagen + texto / texto | Apache 2.0 | Hugging Face, vLLM, SGLang, Transformers |
| Gemma 4 31B it (upstream de Google) | 31B | No disponible | Imagen + texto / texto | Licencia Gemma 4 | No disponible en la informacion proporcionada |

La diferencia principal entre esta ficha y el checkpoint de Red Hat AI es el empaquetado FXB y el soporte de Furiosa-LLM sobre RNGD; el modelo base y la cuantizacion son los mismos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo generativo multimodal, debe validarse en dominios sensibles.
- Limitaciones de contexto: el maximo documentado de 65.536 tokens aplica a la configuracion de dos tarjetas RNGD; no se especifica el limite para TP32 ni para otros frameworks.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar los terminos de uso de Gemma 4 antes de un despliegue comercial.
- La cuantizacion FP8 por bloques puede introducir degradacion respecto al modelo en 16 bits; no se publican metricas comparativas.
- El modo thinking esta desactivado por defecto; si se espera razonamiento explicito hay que habilitarlo y configurar el parser `gemma4`.
- El despliegue con Furiosa-LLM exige indicar explicitamente el tamano de paralelismo tensorial; no hay fallback automatico a otra variante.
- La seleccion de la variante FP8 de KV cache requiere `--tensor-parallel-size 32 --kv-cache-dtype fp8`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/furiosa-ai/gemma-4-31B-it-FP8-block
- Modelo base upstream: https://huggingface.co/RedHatAI/gemma-4-31B-it-FP8-block
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FuriosaAI: https://furiosa.ai
- Documentacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/furiosa_llm/intro.html
- Guia de instalacion de Furiosa-LLM: https://developer.furiosa.ai/latest/en/get_started/furiosa_llm.html#installing-furiosa-llm
