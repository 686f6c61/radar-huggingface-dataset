# ggufvault/K2-Horizon-7B-GGUF

## Resumen

K2-Horizon-7B-GGUF es la version cuantizada en formato GGUF del modelo IFM/K2-Horizon-7B, un modelo de lenguaje denso de 9.000 millones de parametros (segun los metadatos del Hub, pese a la denominacion "7B") desarrollado por IFM y cuantizado por ggufvault. Emplea la arquitectura propietaria `K2HorizonForCausalLM` (`k2_horizon`) con una ventana de contexto maxima declarada de 524.288 tokens y esta orientado a generacion de texto conversacional con soporte de tool calling.

Su relevancia practica reside en que traduce las capacidades del modelo base a un formato ejecutable localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ofreciendo cuatro variantes estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M). Esto permite desplegar un modelo de 9.000 millones de parametros con contexto muy largo en hardware de consumo, algo que con pesos completos en bfloat16 (alrededor de 18 GB solo en parametros) seria mas costoso.

La distribucion se publica bajo licencia Apache 2.0, lo que elimina las restricciones de uso comercial habituales en modelos de tipo Llama, y soporta Unicode de plantilla de chat Jinja2 embebida en cada archivo GGUF, con validacion de esquemas de herramientas y formatos de presentacion y de llamada configurables (json, xml, xml_typed, markdown).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (`k2_horizon`), transformer denso |
| Parametros totales | 8.999.178.240 (9.00B segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens (ventana maxima declarada) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp); versiones IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/K2-Horizon-7B-i1-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destino de compilacion de llama.cpp); full weights en safetensors en el repo base IFM/K2-Horizon-7B |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con una arquitectura propietaria denominada `k2_horizon` implementada mediante codigo personalizado (`custom_code`, clase `K2HorizonForCausalLM`), y no una arquitectura estandar entre las habituales de llama.cpp. Los pesos completos se publican en el repositorio base IFM/K2-Horizon-7B, mientras que este repositorio contiene unicamente la conversion cuantizada generada con llama.cpp. La model card no detalla la composicion de las capas (atencion, MLP, atencion opcionalmente deslizante, mecanismos de posicion), por lo que ese nivel de detalle no esta disponible.

El entrenamiento se realizo en al menos dos fases identificadas por los datasets referenciados: `IFM/K2-Horizon-Pretrain-Data` y `IFM/K2-Horizon-Midtrain-Data`. No se indica el numero total de tokens de entrenamiento, la composicion del corpus ni si se aplicaron etapas de RLHF, DPO o ajuste de instrucciones. Si esta documentada la plantilla de chat: una Jinja2 embebida en cada archivo GGUF (52.156 caracteres) que valida los esquemas de herramientas, resuelve referencias `$ref` internas, admite formatos de presentacion de herramientas (json, xml, markdown) y formatos de llamada (json, xml, xml_typed), y emplea el token de fin de secuencia `<|ifm|endoftext|>`.

La cuantizacion utiliza el metodo K-Quant estatico de llama.cpp con un corpus de calibracion propio del cuantizador, denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El objetivo declarado es cubrir conversacion multiturno, llamadas a funciones, razonamiento matematico de tipo cadena de pensamiento y codigo. Los parametros de calibracion son `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibracion.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat Jinja2 embebida y lista para `--jinja`.
- Tool calling / function calling con validacion de esquemas: formatos de presentacion json, xml y markdown; formatos de llamada json, xml y xml_typed.
- Resolucion de referencias `$ref` y expansion de definiciones dentro de los esquemas de herramientas en la plantilla.
- Soporte de razonamiento por cadena de pensamiento, segun la composicion del corpus de calibracion (gsm8k).
- Generacion de codigo, particularmente orientada a Python segun el corpus de calibracion.
- Ventana de contexto larga de hasta 524.288 tokens, adecuada para documentos extensos y sesiones prolongadas.
- Despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Capacidad multimodal (vision o audio) no disponible.
- Sudolenguas distintas del ingles no disponibles: el modelo declara unicamente `en`.

## Casos de uso

- Atencion al cliente automatizada: la plantilla Jinja2 permite declarar herramientas de consulta de pedidos, estado de cuenta o tickets y validar sus esquemas; la ventana de 524.288 tokens permite mantener historiales de conversacion muy largos sin truncar.
- Agentes locales con ejecucion de herramientas: las variantes Q4_K_M y Q5_K_M caben en GPUs de consumo de 8-12 GB, de modo que un agente basado en tool calling puede ejecutarse completamente en local sin enviar datos a terceros.
- Analisis de documentos extensos: informes, expedientes o repositorios de hasta cientos de miles de tokens pueden procesarse en una sola pasada gracias al contexto declarado, usando Q8_0 o Q6_K si la VRAM lo permite.
- Asistente de codigo en IDE integrado mediante LM Studio u Ollama: el modelo responde a una API local compatible con OpenAI y el corpus de cuantizacion incluye instrucciones de codigo Python, lo que reduce la degradacion de calidad tras la cuantizacion.
- Procesamiento por lotes de clasificacion y extraccion estructurada en ingles: mediante funciones declaradas en la plantilla se puede forzar salida en json para extraccion de campos de correos o contratos.
- Entornos con requisitos de cumplimiento estricto: la licencia Apache 2.0 permite redistribucion y uso comercial sin clausulas de restriccion, algo relevante frente a modelos con licencias comunitarias.
- Prototipado academico con contexto largo: investigacion en tareas de recuperacion sobre libros completos o bases de codigo, ejecutable en una unica estacion de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio cuantizado unicamente documenta la calibracion y los parametros empleados (corpus `bartowski_v6`, `--chunks 40`, `--chunk 512`), sin cifras de MMLU, HumanEval, GSM8K u otras pruebas sobre el modelo base o sus variantes cuantizadas.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): Q8_0 alrededor de 9,5-10 GB; Q6_K alrededor de 7,5-8 GB; Q5_K_M alrededor de 6,5-7 GB; Q4_K_M alrededor de 5,5-6 GB. El repositorio completo ocupa 30,9 GB.
- La KV cache es el factor dominante al usar el contexto maximo de 524.288 tokens: con cuantizacion FP16 y un modelo de 9B con cabezas KV convencionales la cache puede superar con holgura el centenar de GB, por lo que el contexto completo no es viable en GPU de consumo y exige GPU de datacenter o tecnicas de cuantizacion de cache (Q8_0/Q4_0 en KV) y atencion de memoria eficiente.
- GPU recomendadas: A100 80 GB o H100 80 GB para contexto extendido; RTX 4090 (24 GB) para contexto moderado con Q8_0; RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4060 Ti (16 GB) con Q6_K/Q5_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M, siempre que se limite la ventana de contexto y se use descarga parcial a RAM (`--n-gpu-layers`) en configuraciones inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de `--jinja` para la plantilla de herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| K2-Horizon-7B (GGUF) | 9.00B denso | 524.288 tokens | en | Apache 2.0 | GGUF (K-Quant estaticos) | no disponible |
| Mistral-7B-Instruct (GGUF) | ~7,2B denso | 32.768 tokens | en, fr y otros | Apache 2.0 | GGUF | no disponible en esta ficha |
| Llama-3.1-8B-Instruct (GGUF) | ~8,0B denso | 131.072 tokens | multilingue | Llama Community License | GGUF | no disponible en esta ficha |
| Qwen2.5-7B-Instruct (GGUF) | ~7,6B denso | 131.072 tokens | multilingue | Apache 2.0 (7B) | GGUF | no disponible en esta ficha |

Nota: los datos de comparacion de modelos alternativos no proceden de la informacion suministrada en este repositorio; la tabla refleja unicamente magnitudes arquitectonicas conocidas de sus fichas publicas y debe verificarse antes de citarla. K2-Horizon-7B destaca por su contexto declarado de 524.288 tokens, muy superior al de los tres alternativos, a cambio de un soporte linguistico limitado al ingles.

## Limitaciones y advertencias

- El modelo declara exclusivamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera inferior.
- No hay datos publicados de benchmarks: no se puede verificar su calidad relativa frente a modelos de tamano equivalente, ni cuantificar la perdida de rendimiento introducida por cada nivel de cuantizacion.
- Riesgo de alucinacion no cuantificado: la ficha del repositorio cuantizado no incluye evaluacion de veracidad ni tasas de error.
- Contexto de 524.288 tokens: su uso efectivo esta limitado por la memoria de la KV cache y no hay evaluacion publicada de la degradacion de calidad con contextos largos ("needle in a haystack" no disponible).
- Requiere `--jinja` en el runtime para interpretar correctamente la plantilla de chat y las herramientas; sin esta opcion los formatos de tool calling no funcionaran y los argumentos de formato no validos lanzan excepciones.
- La arquitectura `k2_horizon` es de codigo personalizado: puede no estar soportada en runtimes alternativos, versiones antiguas de llama.cpp o motores como vLLM/TGI; debe comprobarse la compatibilidad antes de desplegar.
- Token de parada especifico `<|ifm|endoftext|>`: si no se configura en el cliente (Ollama, llama.cpp, LM Studio), las generaciones pueden no detenerse correctamente.
- Los archivos GGUF proceden de una cuantizacion de terceros (ggufvault) con un corpus de calibracion propio; los resultados pueden diferir de cuantizaciones realizadas con otros metodos o calibraciones.
- Licencia Apache 2.0: uso comercial permitido, sin restricciones de clausulas adicionales; aun asi, deben respetarse las condiciones del modelo base y de los datasets referenciados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Repositorio de cuantizacion con iMatrix iQuants: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de preentrenamiento: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
