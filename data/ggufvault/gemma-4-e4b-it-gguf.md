# ggufvault/gemma-4-E4B-it-GGUF

## Resumen
Gemma-4-E4B-it-GGUF es la publicacion en formato GGUF cuantizado, a cargo de ggufvault, del modelo multimodal google/gemma-4-E4B-it de Google. Empaqueta los pesos en cuantizaciones estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, junto con el proyector multimodal mmproj, para facilitar el despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.
El modelo base emplea la arquitectura Gemma4ForConditionalGeneration, con unos 8.000 millones de parametros segun la model card (los metadatos del Hub reflejan 7.518.069.290 parametros completos) y soporte de entradas de imagen y texto (pipeline image-text-to-text, etiquetado tambien como any-to-any). La model card incorpora una plantilla de chat propia de Gemma 4 con soporte de bucles de tool calling y ordenacion de contenido de razonamiento.
Su relevancia para desarrolladores radica en que permite ejecutar un modelo multimodal de ~8B en hardware de consumo o servidores modestos, con licencia Apache 2.0, cuantizaciones estandar de K-Quants y compatibilidad directa con el ecosistema llama.cpp. El repositorio ocupa 27,8 GB en total y acumula 3.116 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForConditionalGeneration (transformer multimodal, vision + texto) |
| Parametros totales | 8,00B segun la model card (7.518.069.290 en metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (edicion Static K-Quants); variantes IQ (IQ4_NL, IQ4_XS, IQ3_M) en repositorio separado i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj para la torre de vision; metadatos de transformers |

## Arquitectura y entrenamiento
El repositorio no reentrena el modelo: es una cuantizacion del checkpoint google/gemma-4-E4B-it, derivado a su vez de la linea google/gemma-4-E4B. La arquitectura declarada es Gemma4ForConditionalGeneration, un modelo multimodal que combina una torre de vision con un modelo de lenguaje y se distribuye con un archivo mmproj especifico para el soporte visual en llama.cpp. La model card emplea la plantilla de chat "Gemma 4 Turn Format" copiada del modelo original (18.566 caracteres, compatible con el modo --jinja de llama.cpp), con tokens de parada `<turn|>` y `<eos>`.

La cuantizacion usa el metodo estatico de llama.cpp con corpus de calibracion "bartowski_v6" en configuracion hibrida (chat + tool + code + CoT), que combina Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se emplearon 40 chunks de 512 tokens (~20.480 tokens de calibracion). No se detalla en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset del modelo base ni el proceso de alineamiento (RLHF/DPO) aplicado por Google. Los valores por defecto de muestreo son temperature=1.0, top_p=0.95 y top_k=64.

## Capacidades
- Generacion de texto conversacional con soporte de system prompt, turnos de usuario y respuestas del modelo mediante la plantilla Gemma 4 Turn Format.
- Comprension de imagenes (pipeline image-text-to-text, etiqueta any-to-any): entrada combinada de imagen y texto gracias al archivo mmproj.
- Tool calling / function calling: la plantilla Jinja2 incluye formateo de parametros y esquemas, y la model card menciona bucles de tool calling corregidos.
- Razonamiento con contenido de pensamiento: la plantilla contempla ordenacion de contenido de thinking (etiquetas think), sin que se detalle el modo de activacion.
- Capacidades multilingues: idiomas soportados no disponibles en los metadatos.
- Modo conversacional y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Atencion al cliente automatizada con imagenes: el modelo puede recibir capturas o fotos del usuario junto al texto y responder en conversaciones multi-turno; el formato de turnos Gemma 4 mantiene el historial y los tokens de parada controlan el cierre de cada turno.
- Agentes con tool calling en local: la plantilla Jinja2 genera esquemas de funciones y el modelo puede encadenar llamadas a herramientas en bucles multi-paso, adecuado para automatizaciones de escritorio o intranet sin depender de API externas.
- Extraccion de informacion de documentos escaneados en servidores modestos: con Q4_K_M o Q5_K_M y el mmproj, cabe en una GPU de consumo y permite clasificar recibos, formularios o etiquetas combinando vision y texto.
- Asistente de codigo y matematicas offline: el corpus de calibracion incluye datos de codigo (python_code_instructions) y razonamiento matematico (gsm8k), lo que favorece respuestas en tareas de programacion y problemas aritmeticos ejecutadas en LM Studio o llama.cpp.
- Prototipado de aplicaciones multimodales en equipos de desarrollo: las cuantizaciones Q4_K_M/Q5_K_M reducen la huella de ~8B de parametros para pruebas en portatiles con GPU de 8-16 GB de VRAM, integrandose en Open WebUI o Jan.
- Despliegue en infraestructura con requisitos de licencia permisiva: la licencia Apache 2.0 del modelo base y de la cuantizacion facilita uso comercial y redistribucion interna, con pesos en formato GGUF autocontenidos.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo checkpoint y una variante IQ separada, permite medir degradacion de calidad frente a ahorro de memoria en pipelines de evaluacion propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta eval-results, pero no se adjuntan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware
- VRAM estimada para inferencia (aproximada, no publicada en la model card): Q8_0 ~8,0-8,5 GB; Q6_K ~6,2-6,6 GB; Q5_K_M ~5,4-5,8 GB; Q4_K_M ~4,6-5,0 GB, mas overhead del contexto KV y del archivo mmproj para vision (del orden de cientos de MB a 1 GB adicional segun precision).
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para lotes grandes y contexto largo; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) y RTX 4060 Ti 16 GB para Q5_K_M/Q6_K.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con Q4_K_M y contexto moderado, y en 12-16 GB con Q5_K_M o Q6_K. En CPU es ejecutable con llama.cpp aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun la model card); vLLM y TGI no se mencionan para estos archivos GGUF.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/gemma-4-E4B-it-GGUF (esta ficha) | 8,00B (card) / 7.518.069.290 (Hub) | no disponible | imagen + texto | Apache 2.0 | GGUF (K-Quants) + mmproj |
| google/gemma-4-E4B-it | no disponible | no disponible | imagen + texto | Apache 2.0 (segun esta ficha) | transformers (pesos originales) |
| ggufvault/gemma-4-E4B-it-i1-GGUF | mismo checkpoint | no disponible | imagen + texto | Apache 2.0 | GGUF con cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |
| google/gemma-4-E4B | no disponible | no disponible | no disponible | no disponible | transformers |

No se dispone en la informacion proporcionada de datos de rendimiento ni de modelos comparables de otros autores con los que contrastar resultados numericos.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser una cuantizacion de un modelo base de Google, hereda los sesgos del checkpoint original, que no se detallan.
- Alucinacion: no hay evaluaciones publicadas de tasas de alucinacion; las cuantizaciones de baja precision (Q4_K_M) pueden degradar la fidelidad respecto al checkpoint original, sin cifras que lo cuantifiquen.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados figuran como no disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas sin verificar en la documentacion del modelo base.
- Licencia: Apache 2.0 segun la model card, permisiva para uso comercial; conviene verificar la licencia del modelo base google/gemma-4-E4B-it antes de redistribuir.
- Precision de vision: requiere cargar el archivo mmproj correspondiente; el tamano del repositorio (27,8 GB) incluye todas las cuantizaciones, pero cada despliegue debe descargar solo los archivos necesarios.
- Parametros: existe una discrepancia entre los 8,00B declarados en la model card y los 7.518.069.290 parametros de los metadatos del Hub; planificar memoria con margen.
- Razonamiento: la plantilla contempla contenido de thinking (etiquetas think); el comportamiento exacto del modo de razonamiento no se documenta en detalle.
- Rendimiento: sin benchmarks ni mediciones de latencia publicados, por lo que las estimaciones de VRAM son orientativas.

## Enlaces
- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/gemma-4-E4B-it-GGUF
- Variante con cuantizaciones iMatrix (IQ): https://huggingface.co/ggufvault/gemma-4-E4B-it-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Linea upstream: https://huggingface.co/google/gemma-4-E4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Asset de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
