# ggufvault/gemma-4-E4B-it-GGUF

## Resumen

`ggufvault/gemma-4-E4B-it-GGUF` es la version cuantizada en formato GGUF del modelo multimodal `google/gemma-4-E4B-it`, publicada por el usuario ggufvault. El modelo base es un modelo de la familia Gemma 4 de Google con arquitectura `Gemma4ForConditionalGeneration`, pensado para tareas de imagen-texto-a-texto (image-text-to-text) y any-to-any, es decir, acepta imagenes y texto como entrada y genera texto como salida.

La cuantizacion se ha realizado con llama.cpp y se distribuyen ficheros estaticos K-quant en cuatro precisiones: `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M`, ademas del proyector multimodal (`mmproj`) necesario para el procesamiento de vision. El objetivo es permitir el despliegue local del modelo en entornos como Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter.

El modelo base declara aproximadamente 8.000 millones de parametros (los metadatos del Hub indican 7.518.069.290 parametros de pesos completos) y se distribuye bajo licencia Apache 2.0. La longitud de contexto, los idiomas soportados y los resultados de benchmarks no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (multimodal, imagen-texto-a-texto) |
| Parametros totales | ~8,00B (metadatos Hub: 7.518.069.290) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticos K-quant); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para vision) |
| Modelo base | google/gemma-4-E4B-it |
| Tamano del repositorio | 27,8 GB |
| Runtime recomendado | llama.cpp, Ollama, LM Studio, Jan, Open WebUI |
| Plantilla de chat | Gemma 4 Turn Format (18.566 caracteres, compatible con --jinja) |
| Tokens de parada | `<turn|>`, `<eos>` |
| Defaults de muestreo | temperature=1.0, top_p=0.95, top_k=64 |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Gemma4ForConditionalGeneration`, una arquitectura multimodal de tipo transformer que combina un codificador de vision con un modelo de lenguaje y un proyector multimodal (`mmproj`) que alinea las representaciones visuales con el espacio de embeddings del texto. La cuantizacion GGUF mantiene el proyector en un fichero separado para que llama.cpp pueda cargarlo conjuntamente con los pesos del lenguaje.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni sobre si el modelo base fue sometido a RLHF o DPO. Lo que si se documenta es el proceso de calibracion de la cuantizacion: se utilizo el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, tool calling, codigo y chain-of-thought), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla de chat incluye soporte explicito para bucles de tool calling, cierre de turnos y ordenacion de contenido de razonamiento (etiquetas think).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat propia (Gemma 4 Turn Format).
- Comprension de imagenes: pipeline `image-text-to-text` con proyector multimodal `mmproj`.
- Soporte de tool calling y function calling, con plantilla Jinja que formatea parametros, tipos, enums y arrays requeridos.
- Soporte de razonamiento con etiquetas think y ordenacion de contenido de razonamiento en la plantilla.
- Capacidad any-to-any declarada en los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente local multimodal: el modelo puede recibir una imagen (captura de pantalla, foto de documento, diagrama) y responder preguntas sobre ella en local con llama.cpp u Ollama, lo que resulta adecuado para entornos con requisitos de privacidad donde no se quiere enviar imagenes a la nube.
- Atencion al cliente con soporte de imagenes: un chatbot que recibe capturas de error o fotos de productos y genera respuestas guiadas, aprovechando la plantilla de chat multi-turno y el soporte de tool calling para consultar sistemas internos.
- Automatizacion de agentes con herramientas: el modelo puede integrarse en un bucle de agente que invoque funciones externas (busquedas, APIs, bases de datos) gracias a la plantilla Jinja con formateo de parametros de herramientas.
- Generacion y revision de codigo asistida por imagenes: a partir de capturas de pantalla de errores o diagramas de arquitectura, el modelo puede proponer codigo o explicaciones, util en pipelines de desarrollo con revision humana.
- Extraccion de informacion de documentos escaneados: procesamiento de facturas, formularios o tickets en local para extraer campos estructurados, con el modelo actuando como extractor multimodal.
- Prototipado rapido en portatil o estacion de trabajo: con cuantizaciones Q4_K_M o Q5_K_M el modelo cabe en GPUs de consumo, lo que permite experimentar con aplicaciones multimodales sin infraestructura dedicada.
- Educacion y tutoria: explicaciones paso a paso de problemas matematicos o cientificos acompanadas de imagenes de enunciados, con el modo de razonamiento activado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag `eval-results`, pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia orientativa, un modelo de ~8B en Q4_K_M suele requerir del orden de 5-6 GB de VRAM, en Q5_K_M en torno a 6-7 GB, en Q6_K alrededor de 7-8 GB y en Q8_0 cerca de 9-10 GB, mas el proyector multimodal y el contexto KV. Estas cifras son estimaciones generales, no datos publicados en la ficha.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y para GPUs de datacenter como A100 o H100 si se busca mayor throughput.
- Cabe en GPU de consumo: si, en principio con cuantizaciones Q4_K_M y Q5_K_M en GPUs de 8-12 GB, sujeto a la longitud de contexto y al coste del proyector multimodal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa rigurosa con modelos alternativos de la misma categoria (multimodales de ~8B en GGUF). Como referencia estructural, el propio repositorio menciona una variante alternativa del mismo autor con cuantizaciones iMatrix:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-GGUF | ~8B | no disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion estatica K-quant con mmproj |
| ggufvault/gemma-4-E4B-it-i1-GGUF | ~8B | no disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, ...) | Cuantizaciones iMatrix ponderadas, repo separado |
| google/gemma-4-E4B-it | ~8B | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo original sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al tratarse de un modelo derivado de Gemma 4, es esperable que herede los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad; como cualquier modelo generativo, puede producir contenido incorrecto, especialmente en tareas de vision o tool calling.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha, por lo que deben verificarse antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/gemma-4-E4B-it` y de la familia Gemma de Google, que pueden anadir terminos adicionales.
- Caveats de produccion: las cuantizaciones Q4_K_M y Q5_K_M introducen perdida de precision frente al modelo original; el proyector multimodal (`mmproj`) debe cargarse junto con los pesos del lenguaje; el rendimiento de vision puede degradarse mas que el de texto en cuantizaciones agresivas.
- El repositorio tiene 0 likes y 2.615 descargas en el momento de la consulta, lo que indica un uso limitado y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E4B
- Variante iMatrix: https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
