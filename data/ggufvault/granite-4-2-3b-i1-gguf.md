# ggufvault/granite-4.2-3b-i1-GGUF

## Resumen

`ggufvault/granite-4.2-3b-i1-GGUF` es la version cuantizada en formato GGUF del modelo `ibm-granite/granite-4.2-3b` de IBM, publicada por el usuario ggufvault. Se trata de un modelo de generacion de texto de 3.660 millones de parametros con arquitectura `GraniteForCausalLM`, pensado para despliegue local en entornos con recursos limitados mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Emplea cuantizaciones no lineales del tipo iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) calibradas con un corpus hibrido que mezcla chat, tool calling, codigo y chain-of-thought.

El modelo hereda las caracteristicas de la familia Granite 4.2: ventana de contexto de 131.072 tokens, soporte de razonamiento con modo de pensamiento, tool calling mediante plantilla ChatML y capacidades conversacionales. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales relevantes, lo que lo convierte en una opcion atractiva para inferencia on-premise y despliegues privados. La relevancia actual radica en que ofrece una ventana de contexto muy amplia para su tamano de parametros en un unico archivo GGUF ejecutable en GPU de consumo.

Esta ficha cubre la variante i1-GGUF de ggufvault; para las cuantizaciones K-quant estandar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) existe un repositorio separado del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer decoder-only) |
| Parametros totales | 3.659.737.600 (~3,66B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-quants estandar en repo aparte |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio con libreria `transformers` declarada |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), stop tokens `<\|im_end\|>` y `<\|im_start\|>` |
| Metodo de calibracion | iMatrix con corpus `bartowski_v6` (chat + tool + code + CoT) |
| Proteccion de tensores | `Q8_0` en embeddings y salida (`sota_protect`) |
| Defaults de generacion | temperature=1.0, top_p=0.95 |
| Tamano del repositorio | 6,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es `GraniteForCausalLM`, un transformer decoder-only de la familia Granite de IBM. El modelo base es `ibm-granite/granite-4.2-3b`, cuya linea ascendente es `ibm-granite/granite-4.1-3b-base`. Dispone de una ventana de contexto de 131.072 tokens y una plantilla de chat ChatML compatible con modo de pensamiento (etiquetas think) y con llamadas a herramientas mediante bloques `<tool_call>` con argumentos JSON.

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se documenta el proceso de cuantizacion: las cuantizaciones i1-GGUF se construyen con llama.cpp mediante iMatrix sobre un corpus de calibracion hibrido `bartowski_v6`, que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este corpus estratifica chat multi-turno, tool calling, razonamiento matematico (CoT) y codigo Python, con el objetivo de preservar la calidad en los dominios donde el modelo se va a usar habitualmente. Los tensores de salida y de embeddings se mantienen en `Q8_0` para reducir la perdida de calidad en las capas mas sensibles.

## Capacidades

- Generacion de texto y conversacion multi-turno en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Razonamiento explicito mediante modo de pensamiento (etiquetas think), configurable por plantilla (`enable_thinking`, `reasoning_effort`, `low_effort`).
- Tool calling y function calling con formato JSON embebido en bloques `<tool_call>`, con definiciones de herramientas en el prompt de sistema.
- Razonamiento matematico y cadenas de pensamiento (el corpus de calibracion incluye GSM8K).
- Generacion y asistencia de codigo, especialmente Python (el corpus incluye instrucciones de codigo Python).
- Soporte de agentes y razonamiento multi-paso, habilitado por la combinacion de modo thinking, tool calling y contexto de 128K.
- Plantilla ChatML con soporte Jinja (`--jinja` en llama.cpp), con truncado opcional del historial de pensamiento (`truncate_history_thinking`).
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 131.072 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de referencia embebida en el prompt, en cualquiera de los ocho idiomas soportados.
- Despliegue local de un asistente con tool calling: en llama.cpp, Ollama o LM Studio se integra una lista de herramientas JSON en el prompt de sistema y el modelo emite llamadas estructuradas, lo que permite conectar APIs internas sin salida a la nube.
- Agentes multi-paso en pipelines privados: el modo de pensamiento y el soporte de `<tool_call>` permiten encadenar razonamiento y ejecucion de herramientas, manteniendo los datos dentro de la infraestructura propia gracias a la licencia Apache 2.0.
- Generacion asistida de codigo Python: el modelo se ha calibrado con instrucciones de codigo Python, por lo que es adecuado para autocompletado, generacion de scripts y revision de codigo en editores con integracion llama.cpp.
- Procesamiento de documentos largos: la ventana de 128K sirve para resumir contratos, informes o articulos extensos en local, sin coste de API y con control total del texto procesado.
- Razonamiento matematico asistido: la calibracion con GSM8K y la cadena de pensamiento permiten resolver problemas de varios pasos con la traza visible en modo thinking.
- Entornos sin GPU dedicada: al caber en cuantizacion IQ3_M o IQ4_XS en CPU con llama.cpp u Ollama, se puede usar como backend de clasificacion, extraccion de entidades o resumen en portatiles y servidores modestos.
- Educacion y prototipado rapido: por su licencia permisiva y bajo requisito de VRAM, es una opcion para docentes e investigadores que necesitan evaluar capacidades de razonamiento y tool calling sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado no incluye tablas comparativas de MMLU, HumanEval, GSM8K ni perplejidad; solo describe el corpus de calibracion y los parametros de generacion por defecto (temperature=1.0, top_p=0.95).

## Requisitos de hardware

- VRAM estimada solo para pesos (sin contar KV cache): aproximadamente 1,3-1,5 GB en IQ3_M; 1,8-2,1 GB en IQ4_XS; 2,0-2,2 GB en IQ4_NL. La KV cache crece linealmente con la longitud de contexto y debe sumarse aparte.
- GPU recomendadas: tarjetas consumer como RTX 3060 (12 GB), RTX 4060/4070 (8-12 GB) y superiores son suficientes con cuantizaciones IQ4_NL o IQ4_XS y contextos moderados. Para contextos muy largos cercanos a 128K, se recomienda RTX 4090 (24 GB) o GPUs de datacenter como A100/H100 con mayor ancho de banda.
- Cabe en GPU consumer: si, en cualquier GPU con 4 GB o mas para contexto corto y en GPUs con 8-12 GB para contextos medios; en cuantizaciones i1, el modelo de 3,66B es apto para portatiles con GPU integrada de 8 GB o graficas de gama media.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La model card indica compatibilidad con llama.cpp y con la plantilla Jinja embebida (`--jinja`). No se menciona vLLM ni TGI en la informacion proporcionada.
- Calidad en cuantizacion: la calibracion iMatrix y la proteccion de tensores de embeddings y salida en `Q8_0` reducen el impacto de las cuantizaciones IQ respecto a K-quants tradicionales, aunque la model card no cuantifica la perdida en benchmarks.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| granite-4.2-3b-i1-GGUF (este) | 3,66B | 131.072 | apache-2.0 | GGUF en HF; base en `ibm-granite/granite-4.2-3b` |
| ibm-granite/granite-4.2-3b (original) | 3,66B | 131.072 | apache-2.0 | Pesos originales en HF; requiere transformers o conversion a GGUF |
| ggufvault/granite-4.2-3b-GGUF (K-quants) | 3,66B | 131.072 | apache-2.0 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M en HF |
| Alternativas de 3-4B con GGUF (p. ej., modelos de 3B de otras familias) | ~3-4B | no disponible | segun familia | no disponible en la informacion proporcionada |

La comparativa mas directa es con el propio modelo base sin cuantizar y con los K-quants del mismo autor. Frente al base, la ventaja es el menor consumo de memoria y la ejecucion en llama.cpp/Ollama; frente a los K-quants, las cuantizaciones IQ ofrecen mejor relacion tamano/calidad en regimenes muy comprimidos (IQ3_M, IQ4_XS), con la contrapartida de menor compatibilidad con runtimes muy antiguos.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo es de 3,66B; al combinar razonamiento visible y tool calling puede producir argumentos JSON plausibles pero incorrectos en llamadas a herramientas. Validar la salida de `<tool_call>` en produccion.
- Cuantizacion agresiva: IQ3_M, aunque protegida por iMatrix y por tensores Q8_0 en embeddings y salida, introduce perdida no cuantificada frente al modelo original; para tareas sensibles se recomienda IQ4_NL o IQ4_XS.
- Cobertura de idiomas desigual: el modelo declara ocho idiomas, pero la model card los lista sin detallar la calidad por idioma. Los corpus de calibracion son mayoritariamente ingleses, lo que puede degradar tareas en checo, arabe o japones.
- Ventana de contexto: 131.072 tokens es el maximo teorico; el rendimiento en longitudes muy largas y la gestion de la KV cache dependen del runtime (llama.cpp) y de la VRAM disponible. La plantilla tiene una opcion `truncate_history_thinking` para recortar el historial de pensamiento y evitar consumo excesivo.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, sin obligation de compartir derivados. No obstante, el usuario debe verificar el cumplimiento de las atribuciones y del aviso de licencia cuando redistribuya el GGUF.
- Compatibilidad de plantilla: el tool calling depende de la plantilla Jinja embebida; runtimes que no soporten `--jinja` (versiones antiguas de llama.cpp) pueden ignorar los bloques de herramientas.
- Entrenamiento no documentado: no se ofrecen datos sobre RLHF/DPO ni sobre sesgos conocidos del modelo base; no se dispone de evaluaciones de seguridad publicadas en la informacion proporcionada.
- El repositorio cuantizado tiene un uso bajo (784 descargas al momento de la ficha) y no cuenta con validaciones independientes de calidad; realizar pruebas propias de regresion frente al modelo base antes de sustituirlo en produccion.

## Enlaces

- Repositorio cuantizado en Hugging Face: https://huggingface.co/ggufvault/granite-4.2-3b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Linea ascendente del modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b-base
- Repositorio de K-quants del mismo autor: https://huggingface.co/ggufvault/granite-4.2-3b-GGUF
- Perfil del autor de las cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp (runtime GGUF): https://github.com/ggml-org/llama.cpp
- Activos de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
