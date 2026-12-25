# ggufvault/ZAYA1.5-8B-Diffusion-GGUF

## Resumen

ZAYA1.5-8B-Diffusion-GGUF es la version cuantizada en formato GGUF del modelo Zyphra/ZAYA1.5-8B-Diffusion, publicada por el repositorio ggufvault. El modelo base lo desarrolla Zyphra y esta orientado a generacion de texto conversacional, con soporte declarado de tool calling y de decodificacion especulativa, y con una arquitectura propia (clase ZayaForCausalLM) que la model card vincula a un esquema de mezcla de expertos (mixture-of-experts) y a un metodo de decodificacion por difusion.

El paquete de cuantizaciones incluye cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecutarse en local mediante Ollama, llama.cpp, LM Studio, Jan u Open WebUI. El autor declara una ventana de contexto maxima de 131.072 tokens, una plantilla de chat ChatML con soporte de modo pensamiento y licencia Apache 2.0, y usa un corpus de calibracion mixto de chat, tool calling, codigo y razonamiento matematico.

Es relevante ahora porque ofrece una alternativa de despliegue local de bajo coste para un modelo de aproximadamente 8-9,5 miles de millones de parametros con contexto muy largo y capacidad de function calling, una combinacion poco frecuente en modelos de ese tamano. Los metadatos del Hub indican 8.840.069.624 parametros, mientras que la model card publicita 9,51B; el dato se reporta tal cual sin reconciliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ZayaForCausalLM (transformer causal con mezcla de expertos segun la model card; arquitectura de decodificacion por difusion segun la nomenclatura del modelo) |
| Parametros totales | 8.840.069.624 segun metadatos del Hub; 9,51B segun la model card (no reconciliado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se publica en formato transformers/safetensors |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no describe el entrenamiento del modelo base: no indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Lo unico documentado es que el modelo original se implementa con la clase ZayaForCausalLM, que la lista de etiquetas menciona mixture-of-experts y speculative-decoding, y que el nombre y los enlaces asociados apuntan a un mecanismo de decodificacion por difusion.

Sobre el proceso de cuantizacion si hay informacion concreta: se han generado K-Quants estaticos con llama.cpp usando un corpus de calibracion multiproposito (bartowski_v6 Hybrid) que combina Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La seleccion se hizo con 40 fragmentos de 512 tokens, es decir, unos 20.480 tokens de calibracion, para cubrir chat multiturno, function calling, razonamiento matematico (chain-of-thought) y fragmentos de codigo. El autor incluye la plantilla Jinja2 completa en el campo tokenizer.chat_template, con parametros enable_thinking (valor por defecto "hybrid") y preserve_thinking, lo que sugiere un modo de razonamiento configurable, aunque no se detalla su funcionamiento.

## Capacidades

- Generacion de texto conversacional en ingles con historial multiturno.
- Ventana de contexto de hasta 131.072 tokens, apta para documentos y conversaciones largas.
- Soporte de tool calling y function calling via la plantilla ChatML con los campos `<tools>` y `<tool_call>`, tal como documenta la model card.
- Modo de razonamiento configurable segun la plantilla Jinja2 (parametro enable_thinking con valor "hybrid" y preserve_thinking), descrito como "thinking-ready" por el autor.
- Decodificacion especulativa declarada en las etiquetas del repositorio; no se detalla el algoritmo ni el modelo verificador.
- Arquitectura etiquetada como mixture-of-experts; no se especifican numero de expertos ni parametros activos.
- Compatibilidad nativa con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y con endpoints compatibles (tag endpoints_compatible).
- Generacion de codigo y matematicas implicada por el corpus de calibracion (GSM8K y Python Alpaca), aunque no hay evaluacion publicada en esta ficha.

## Casos de uso

- Asistente conversacional local en ingles: con 128K tokens de contexto puede mantener conversaciones largas con documentacion extensa en pantalla, ejecutandose en una estacion de trabajo con una GPU de consumo medio usando el archivo Q4_K_M.
- Agente con herramientas (tool calling): la plantilla ChatML incluye el bloque `<tools>` y la salida `<tool_call>`, de modo que el modelo puede integrarse en un orquestador que exponga funciones JSON y ejecute llamadas reales a APIs.
- Analisis de documentos legales o tecnicos extensos: el contexto de 131.072 tokens permite cargar contratos o normas completas sin fragmentar y formular preguntas de sintesis sobre ellos.
- Automatizacion de codigo en pipelines internos: la calibracion incluyo instrucciones de Python (iamtarun/python_code_instructions_18k_alpaca), por lo que es razonable usarlo para generacion de snippets y explicaciones de codigo en revisiones locales sin enviar codigo a terceros.
- Soporte al cliente interno con memoria persistente: la ventana extensa permite conservar el historial completo de una incidencia y adjuntar manuales tecnicos para seleccionar la respuesta correcta.
- Prototipado rapido en Ollama o LM Studio: los cuantizados GGUF permiten una puesta en marcha sin infraestructura de servidor, adecuada para validar una idea de producto en una maquina individual.
- Razonamiento matematico de nivel escolar con modo pensamiento: la plantilla incluye soporte para habilitar razonamiento y el corpus de calibracion conto con GSM8K, lo que encaja con ejercicios paso a paso.
- Integracion en entornos de despliegue agnosticos al proveedor: al ser GGUF con plantilla Jinja embebida, es trasladable entre llama.cpp, LM Studio, Jan y endpoints compatibles sin reescribir el formateo de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluida en la busqueda no contiene tablas de MMLU, HumanEval, GSM8K ni equivalentes, solo describe el corpus de calibracion de la cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, segun tamano de 8,84-9,51B y cuantizacion): Q8_0 aproximadamente 9-10 GB; Q6_K aproximadamente 7,5-8 GB; Q5_K_M aproximadamente 6,5-7 GB; Q4_K_M aproximadamente 5,5-6 GB, mas la cache KV correspondiente a la longitud de contexto.
- El repositorio completo ocupa 46,5 GB, aunque el despliegue solo requiere descargar un archivo.
- GPU de datacenter recomendadas: NVIDIA A100 40/80 GB o H100 para contexto completo de 128K y lotes grandes.
- GPU de consumo: con Q4_K_M o Q5_K_M cabe en una RTX 4090 (24 GB) y en tarjetas con 8-12 GB de VRAM si se reduce el contexto efectivo; con ventanas de 128K se necesita mas memoria para la cache KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier servidor compatible con GGUF (por ejemplo servidores locales con API compatible).
- Latencia y throughput: no disponible; el autor declara soporte de decodificacion especulativa, que en teoria reduce la latencia de generacion, pero no publica cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicados en la informacion proporcionada, por lo que la comparativa se limita a atributos verificables de la ficha. Los modelos de la misma categoria (8-9B con cuantizacion GGUF oficial o de terceros) no se han documentado en esta busqueda, de modo que se marca "no disponible" en los indicadores de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF | Rendimiento publicado |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion (este) | 8,84B segun Hub / 9,51B segun model card | 131.072 tokens | Apache 2.0 | Si, K-Quants e iQuants | no disponible |
| Alternativas 8B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo se declara ingles como idioma soportado; no hay evidencia de competencia multilingue.
- No se publican benchmarks, por lo que el rendimiento real frente a modelos de tamano comparable no es verificable a partir de esta informacion.
- Riesgo de alucinacion no cuantificado: no consta evaluacion de tasas de error ni de alineacion.
- La inconsistencia entre los 8.840.069.624 parametros del Hub y los 9,51B de la model card debe considerarse al dimensionar la memoria.
- La calibracion de la cuantizacion se hizo con solo ~20.480 tokens, cantidad reducida; puede haber cierta perdida de calidad no medida en Q4_K_M y Q5_K_M frente a los pesos originales.
- La arquitectura se etiqueta simultaneamente como transformer causal, mixture-of-experts y difusion; la model card no aclara como conviven esos mecanismos, y el soporte real en llama.cpp de todo el esquema (incluida la decodificacion especulativa) no se detalla.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion exigidos.
- Los casos de uso de tool calling requieren que el cliente respete la plantilla ChatML y los tokens de parada `<|im_end|>` y `<|im_start|>`; un formateo incorrecto degrada el comportamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-GGUF
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante i1 (iQuants): https://huggingface.co/ggufvault/ZAYA1.5-8B-Diffusion-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
