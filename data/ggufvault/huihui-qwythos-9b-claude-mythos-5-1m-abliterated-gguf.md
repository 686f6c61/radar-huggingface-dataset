# ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-GGUF

## Resumen

Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated es un modelo multimodal de tipo image-text-to-text derivado de Qwythos-9B-Claude-Mythos-5-1M (empero-ai), sobre arquitectura Qwen3_5ForConditionalGeneration y con 9,65 mil millones de parametros. La variante "abliterated" de huihui-ai elimina los mecanismos de rechazo del modelo base, y el repositorio que nos ocupa, publicado por ggufvault, ofrece versiones cuantizadas en formato GGUF (Q8_0, Q6_K y Q5_K_M) listas para ejecutarse con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo combina decodificacion autoregresiva de tipo transformer con una torre de vision (proyectada mediante fichero mmproj), admite etiquetas think para razonamiento en cadena, function calling y tool use, y declara una ventana de contexto de hasta 1 millon de tokens. Su relevancia practica es doble: por un lado, permite desplegar un modelo multimodal de 9,65B en hardware de consumo gracias a las cuantizaciones K-quant; por otro, la alineacion "abliterated" esta orientada a casos de uso sin filtros de rechazo, lo que exige evaluacion de riesgos antes de llevarlo a produccion.

Los datos de esta ficha proceden exclusivamente de la model card del repositorio GGUF, del linaje del modelo base y de los enlaces publicados; no se ha dispuesto de documentacion adicional sobre datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text, con torre de vision y fichero mmproj) |
| Parametros totales | 9.650 millones segun la model card (9.197.093.888 parametros de pesos completos en los metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | 1.000.000 tokens segun el nombre y las etiquetas del modelo (1M-context) |
| Tipos de cuantizacion | Q8_0, Q6_K y Q5_K_M en este repositorio; los iQuants ponderados (IQ4_NL, IQ4_XS, IQ3_M) estan en un repositorio separado (-i1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la parte de vision; tamano del repositorio 25,8 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Qwen3.5: es un transformer autoregresivo multimodal de 9,65B parametros que procesa texto e imagenes (pipeline image-text-to-text) y usa plantilla de chat ChatML con soporte for reasoning. La plantilla Jinja2 incrustada en el GGUF (7.756 caracteres, lista para `--jinja`) incluye gestion de imagenes y videos, y el repositorio acompania el fichero mmproj necesario para la torre de vision en llama.cpp.

Respecto al entrenamiento, la model card del linaje indica SFT y full-fine-tune sobre el modelo Qwythos-9B-Claude-Mythos-5-1M, que a su vez deriva de Qwen3.5-9B; no se detallan el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. La variante "abliterated" se obtiene mediante tecnicas de abliteracion que reducen la tendencia al rechazo del modelo base. La cuantizacion realizada por ggufvault usa el corpus de calibracion bartowski_v6 (mezcla de chat multi-turno, tool calling, cadena de pensamiento matematica y codigo: Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML y etiquetas think para razonamiento explicito.
- Entrada multimodal de imagenes y videos (pipeline image-text-to-text; la plantilla Jinja2 contempla imagenes y videos).
- Function calling y tool use con formato de llamada a herramientas en `<tool_call>`.
- Razonamiento matematico y resolucion de problemas, con mejoras documentadas en gsm8k frente al Qwen3.5-9B base.
- Uso de herramientas externas de busqueda web y ejecucion de Python documentado en la model card (seleccion de herramienta y citas de fuentes).
- Ventana de contexto larga de hasta 1M tokens, orientada a tareas de contexto extendido.
- Modo "uncensored" (alineacion reducida por abliteracion) para generar contenido sin los rechazos habituales del modelo base.
- Idiomas: solo ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens declarada, mas llamadas a herramientas para consultar pedidos o sistemas internos via function calling.
- Asistencia sobre documentacion tecnica con imagenes: el modelo acepta capturas de pantalla o diagramas (mmproj) y puede responder preguntas combinando texto e imagen dentro de la misma conversacion ChatML.
- Analisis de codigo y calculo asistido: la model card documenta casos de tool calling con `python_executor` (por ejemplo, contar primos por debajo de 100.000), util en flujos donde el modelo decide cuando ejecutar codigo en lugar de calcular internamente.
- Agentes de investigacion con busqueda web: los ejemplos de la ficha incluyen consultas como modos de hashcat o CVEs, con citas de fuentes; encaja en pipelines de investigacion donde se necesita seleccion de herramienta y sintesis con referencias.
- Despliegue local de un asistente multimodal en estaciones de trabajo: las cuantizaciones Q5_K_M, Q6_K y Q8_0 con llama.cpp, Ollama o LM Studio permiten ejecutar un modelo image-text-to-text de 9,65B en equipos con GPU de consumo o incluso CPU.
- Prototipado de razonamiento en contextos largos: la combinacion de 1M de contexto y etiquetas think permite experimentar con resumenes de repositorios enteros o corpus extensos en un entorno local cuantizado.
- Sistemas de agentes multi-paso en entorno controlado: al no existir filtros de rechazo, puede resultar util para pruebas internas de red teaming y evaluacion de robustez, siempre que se apliquen politicas de uso y supervision humana.

## Benchmarks y rendimiento

Los datos copiados del modelo base (empero-ai/Qwythos-9B-Claude-Mythos-5-1M), anteriores a la cuantizacion, son los siguientes:

| Tarea | Metrica | Qwen3.5-9B base | Qwythos-9B | Delta |
|---|---|---:|---:|---:|
| gsm8k | exact_match (flexible) | 0,670 | 0,860 | +0,190 |
| gsm8k | exact_match (strict) | 0,510 | 0,810 | +0,300 |
| mmlu | acc | 0,232 | 0,575 | +0,343 |
| arc_challenge | acc | 0,470 | 0,490 | +0,020 |
| arc_challenge | acc_norm | 0,400 | 0,410 | +0,010 |
| gpqa_diamond (CoT, 0-shot) | exact_match (flexible) | 0,630 | 0,580 | -0,050 |

La model card incluye ademas una tabla cualitativa de seleccion de herramientas (python_executor, web_search) con resultados correctos en ejemplos como el calculo de `sin(pi/7) * cos(pi/11)`, el conteo de primos, modos de hashcat y CVE de PrintNightmare. No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8_0 el peso ronda los 10 GB; Q6_K y Q5_K_M se situan en torno a 8 y 7 GB respectivamente, a los que hay que sumar la parte mmproj de vision y la memoria para KV cache, que crece de forma significativa si se usa el contexto de 1M tokens.
- GPU recomendadas: para Q8_0 y contexto largo, GPU de 24 GB o superiores (RTX 4090, A100 40 GB, H100); con Q5_K_M y contextos moderados es viable en GPU de 12-16 GB.
- GPU de consumo: si, cabe en RTX 4090 (24 GB) y en GPUs de 12-16 GB con cuantizaciones Q5_K_M o inferiores; en CPU es viable con llama.cpp usando los ficheros K-quant.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card; los iQuants ponderados estan en el repositorio -i1-GGUF.
- Latencia y throughput estimados: no disponible.
- Nota practica: la ventana de 1M tokens exige planificacion de memoria (KV cache) y particionado; el discurso del modelo declara la capacidad, pero no se aportan mediciones de rendimiento a esa longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated (GGUF) | 9,65B | 1M tokens | gsm8k 0,860 (flexible), mmlu 0,575 (modelo base) | apache-2.0 | Este repositorio y el repositorio base en HF |
| Qwythos-9B-Claude-Mythos-5-1M (empero-ai) | no disponible en la informacion | 1M tokens | gsm8k 0,860, mmlu 0,575 | no disponible | Hugging Face |
| Qwen3.5-9B (base) | ~9B | no disponible | gsm8k 0,670, mmlu 0,232 | no disponible | referenciado como modelo de origen |
| Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated (pesos sin cuantizar) | 9,65B | 1M tokens | no disponible | apache-2.0 | Hugging Face |

Las comparativas con otros modelos multimodales de 9-10B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y declarado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- La alineacion "abliterated" reduce los rechazos del modelo base: puede generar contenido inapropiado o inseguro, y no debe usarse en produccion sin filtros y politicas de uso.
- Riesgo de alucinacion: los propios ejemplos de la model card dependen de herramientas externas (busqueda web) para datos actuales; sin esas herramientas la probabilidad de respuestas incorrectas aumenta.
- Los benchmarks corresponden al modelo base sin cuantizar y a un linaje concreto; las cuantizaciones K-quant y, en menor medida, el fichero mmproj pueden degradar ligeramente el rendimiento, aunque no se aportan mediciones.
- La ventana de 1M tokens es una capacidad declarada por el nombre y las etiquetas; no se han publicado mediciones de exactitud a esa longitud ni requisitos de memoria verificados.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar la cadena de licencias del modelo base y del linaje upstream antes de desplegarlo.
- La documentacion no detalla datos de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de procedencia y sesgos.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha: se trata de una publicacion reciente y sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated
- Linaje upstream: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M
- Repositorio de iQuants ponderados: https://huggingface.co/ggufvault/Huihui-Qwythos-9B-Claude-Mythos-5-1M-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafico de evaluacion del modelo base: https://huggingface.co/empero-ai/Qwythos-9B-Claude-Mythos-5-1M/resolve/main/assets/qwythos_eval_chart.svg
