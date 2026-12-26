# ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF

## Resumen

LFM2.5-1.2B-Instruct-i1-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicada por el usuario ggufvault el 23 de diciembre de 2026. Se trata de una compilacion de ficheros GGUF con cuantizaciones no lineales del tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas con el corpus bartowski_v6, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer de 1.170 millones de parametros (clase Lfm2ForCausalLM) con una ventana de contexto de 128.000 tokens y soporte para ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol. Su relevancia actual reside en que combina un tamano muy reducido, apto para hardware de consumo y dispositivos edge, con un contexto excepcionalmente largo para su escala y con resultados de benchmarks que superan a alternativas de tamano similar como Qwen3-1.7B, Granite 4.0-1B, Llama 3.2 1B Instruct y Gemma 3 1B IT en tareas de razonamiento, seguimiento de instrucciones y llamada a funciones.

Esta ficha describe la distribucion GGUF de ggufvault; las cifras de arquitectura, entrenamiento y benchmarks corresponden al modelo base de LiquidAI, ya que la model card de la cuantizacion las reproduce como referencia previa a la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal, segun la model card) |
| Parametros totales | 1.170.340.608 (1,17 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales con proteccion de tensores de salida/embedding en Q8_0); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M se publican en un repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | other |
| Formato de pesos | GGUF (repo de 2,0 GB); etiquetado tambien como transformers en el Hub |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como Lfm2ForCausalLM, un transformer causal de 1,17 B de parametros con una ventana maxima de 128.000 tokens y plantilla de chat ChatML (etiquetada como "Qwen / Thinking-Ready"), con tokens de parada `<|im_end|>` y `<|im_start|>` y soporte de `--jinja` para plantillas. La plantilla incluye macros para renderizar llamadas a herramientas en formato `<tool_call>` con argumentos JSON, asi como un mecanismo opcional `preserve_thinking` / `keep_past_thinking` para conservar el contenido de razonamiento entre turnos; la model card menciona etiquetas think en ese contexto.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion de esta distribucion: cuantizaciones IQ generadas con llama.cpp, con proteccion de tensores (`sota_protect`) y calibracion con el corpus bartowski_v6 (mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), orientado a chat multi-turno, llamada a funciones, matematicas con cadena de pensamiento y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y matematicas: el modelo base reporta resultados en AIME25 y GPQA, y la calibracion incluye ejemplos de cadena de pensamiento de GSM8K.
- Seguimiento de instrucciones: evaluado en IFEval, IFBench y Multi-IF.
- Llamada a funciones y herramientas (tool calling): evaluado en BFCLv3 y con plantilla dedicada para `<tool_call>` y `<tools>`.
- Modo de razonamiento opcional mediante etiquetas think en la plantilla de chat (preservacion configurable entre turnos).
- Multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, japones, coreano y espanol.
- Contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades de agente multi-paso: la combinacion de contexto largo, tool calling y modo de razonamiento lo habilita para flujos con varias llamadas encadenadas.
- No se documentan capacidades de vision ni de audio en la informacion disponible; la plantilla menciona marcadores `<image>` como parte generica del formato, sin que se indique soporte multimodal del modelo.

## Casos de uso

- Atencion al cliente automatizada en local: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 128.000 tokens, ejecutandose en una unica GPU de consumo o incluso en CPU con cuantizacion IQ3_M.
- Asistentes de escritorio integrados en Ollama o LM Studio: al ser un GGUF de 1,17 B con plantilla ChatML compatible con `--jinja`, se integra directamente en herramientas locales (Jan, Open WebUI) para resumenes, redaccion y Q&A sobre documentos del usuario.
- Agentes con llamada a funciones en entornos con recursos limitados: la plantilla nativa de tool calling en JSON permite construir agentes que invoquen APIs o scripts locales sin depender de la nube, con un coste de memoria inferior a 1 GB en IQ4_XS.
- Procesamiento de documentos largos en edge: informes, contratos o registros de mas de 100.000 tokens pueden analizarse en un portatil con GPU integrada usando Q4 o IQ4, aprovechando el contexto de 128K.
- Generacion y revision de codigo asistida en IDE local: el modelo base obtiene resultados competitivos en IFEval y BFCLv3 frente a modelos de ~1 B, y la calibracion incluye instrucciones de codigo Python, lo que lo hace util para autocompletado y explicacion de fragmentos en entornos sin conexion.
- Soporte multilingue para mercados europeos y asiaticos: al cubrir espanol, frances, aleman, arabe, chino, japones y coreano, sirve para clasificacion, traduccion asistida o resumen de tickets en varios idiomas con un unico modelo pequeno.
- Prototipado rapido de pipelines de razonamiento: el modo think opcional y la evaluacion en AIME25 y GPQA permiten experimentar con cadenas de razonamiento en un modelo que cabe en memoria de un movil o Raspberry Pi de gama alta.

## Benchmarks y rendimiento

Resultados del modelo base LFM2.5-1.2B-Instruct, copiados por la model card de la cuantizacion como referencia previa a la cuantizacion:

| Modelo | GPQA | MMLU-Pro | IFEval | IFBench | Multi-IF | AIME25 | BFCLv3 |
|---|---|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct | 38,89 | 44,35 | 86,23 | 47,33 | 60,98 | 14,00 | 49,12 |
| Qwen3-1.7B (instruct) | 34,85 | 42,91 | 73,68 | 21,33 | 56,48 | 9,33 | 46,30 |
| Granite 4.0-1B | 24,24 | 33,53 | 79,61 | 21,00 | 43,65 | 3,33 | 52,43 |
| Llama 3.2 1B Instruct | 16,57 | 20,80 | 52,37 | 15,93 | 30,16 | 0,33 | 21,44 |
| Gemma 3 1B IT | 24,24 | 14,04 | 63,25 | 20,47 | 44,31 | 1,00 | 16,64 |

No se han publicado en la informacion disponible mediciones de benchmarks especificas de los ficheros GGUF cuantizados (IQ4_NL, IQ4_XS, IQ3_M); las cifras anteriores corresponden al modelo base sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con IQ3_M, en torno a 0,7-0,9 GB con IQ4_XS e IQ4_NL; los K-quants Q8_0 completos rondarian los 1,3 GB. El repositorio completo ocupa 2,0 GB, pero solo es necesario descargar el fichero de cuantizacion elegido.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, portatiles con GPU integrada de gama moderna). En A100 o H100 el modelo queda sobredimensionado para la GPU, pero es util para servir muchas instancias en paralelo.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 4060, RTX 3050 y practicamente cualquier GPU dedicada de los ultimos anos; tambien funciona en CPU con llama.cpp y en Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; al incluir plantilla Jinja con `--jinja` y tokens de parada ChatML, funciona sin ajustes adicionales en esos entornos. vLLM y TGI no aparecen mencionados en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento clave |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct (esta cuantizacion) | 1,17 B | 128.000 | other | GGUF IQ3/IQ4 en ggufvault; K-quants en repo separado | GPQA 38,89 · IFEval 86,23 · BFCLv3 49,12 |
| Qwen3-1.7B (instruct) | 1,7 B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | GPQA 34,85 · IFEval 73,68 · BFCLv3 46,30 |
| Granite 4.0-1B | 1 B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | GPQA 24,24 · IFEval 79,61 · BFCLv3 52,43 |
| Llama 3.2 1B Instruct | 1 B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | GPQA 16,57 · IFEval 52,37 · BFCLv3 21,44 |
| Gemma 3 1B IT | 1 B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | GPQA 24,24 · IFEval 63,25 · BFCLv3 16,64 |

LFM2.5-1.2B-Instruct lidera la comparativa en GPQA, MMLU-Pro, IFEval, IFBench, Multi-IF y AIME25 frente a los modelos de ~1 B listados, y solo queda por detras de Granite 4.0-1B en BFCLv3 (49,12 frente a 52,43). El contexto de 128.000 tokens es notablemente superior al de los modelos de su clase, aunque la informacion disponible no permite confirmar las ventanas exactas de los competidores.

## Limitaciones y advertencias

- La licencia es "other": no se especifican en la informacion disponible los terminos exactos de uso comercial, por lo que es imprescindible revisar la licencia del modelo base en LiquidAI/LFM2.5-1.2B-Instruct antes de desplegarlo en produccion.
- Los resultados de benchmarks corresponden al modelo sin cuantizar; las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision que puede degradar especialmente tareas de razonamiento matematico y llamada a funciones.
- El modelo tiene 1,17 B de parametros, por lo que presenta mayor riesgo de alucinacion en preguntas factuales y menor fidelidad en tareas de conocimiento general que modelos de mayor escala, a pesar de sus buenos resultados en instrucciones.
- El soporte multilingue cubre ocho idiomas declarados, pero no se aportan datos de evaluacion por idioma; el rendimiento en espanol, arabe o coreano puede ser inferior al del ingles.
- El modo de razonamiento (etiquetas think) y la preservacion de pensamiento entre turnos son opcionales y deben configurarse en la plantilla; sin `--jinja` o una plantilla compatible, el formato de chat puede romperse.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de riesgos de contenido.
- Esta distribucion es una cuantizacion de terceros (ggufvault), no una publicacion oficial de LiquidAI; para entornos criticos conviene validar los ficheros frente al modelo original.

## Enlaces

- Repositorio GGUF i1 (esta ficha): https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-i1-GGUF
- Repositorio de K-quants estaticos: https://huggingface.co/ggufvault/LFM2.5-1.2B-Instruct-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Modelo base pre-entrenado: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion mencionados: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
