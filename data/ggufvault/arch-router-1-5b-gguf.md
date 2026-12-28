# ggufvault/Arch-Router-1.5B-GGUF

## Resumen

Arch-Router-1.5B es un modelo de enrutamiento de consultas (query routing) desarrollado por Katanemo, publicado originalmente como `katanemo/Arch-Router-1.5B` y derivado a su vez de `Qwen/Qwen2.5-1.5B-Instruct`. Su tarea principal es asignar cada consulta de un usuario a la opcion o modelo mas adecuado dentro de un conjunto de alternativas definido por preferencias, lo que permite construir pipelines multi-modelo y sistemas de enrutamiento dinamico en produccion.

Esta ficha corresponde a la version cuantizada en GGUF publicada por ggufvault, que ofrece los formatos `Q8_0`, `Q6_K`, `Q5_K_M` y `Q4_K_M` generados con llama.cpp para su despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,54B) y una ventana de contexto maxima de 32.768 tokens, con arquitectura `Qwen2ForCausalLM` y plantilla de chat ChatML.

Es relevante ahora porque el enrutamiento de consultas se ha convertido en una pieza clave de las arquitecturas de inferencia economicas: permite dirigir cada peticion al modelo mas barato capaz de resolverla, reducir latencia y coste, y orquestar agentes especializados sin reentrenar modelos grandes. La version GGUF facilita evaluar esta funcionalidad en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en un repositorio separado (i1-GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (tambien disponible el modelo base en transformers/safetensors) |

Datos adicionales: plantilla de chat ChatML de 2.506 caracteres copiada de `katanemo/Arch-Router-1.5B` y compatible con `--jinja`; tokens de parada y EOS `<|im_end|>` y `<|im_start|>`; valores por defecto de muestreo del `generation_config.json` original: `temperature=0.7`, `top_p=0.8`, `top_k=20`, `repetition_penalty=1.1`. Tamano del repositorio: 5,2 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 (`Qwen2ForCausalLM`) con 1,54B parametros, sin mezcla de expertos ni arquitecturas hibridas SSM. Hereda la genealogia de `Qwen/Qwen2.5-1.5B-Instruct` y ha sido ajustado por Katanemo para la tarea especifica de enrutamiento por preferencias: dada una consulta y un conjunto de opciones con descripciones, el modelo selecciona la opcion mas apropiada. El uso de una ventana de 32.768 tokens permite incluir catalogos de opciones, descripciones de modelos y contexto de conversacion en el mismo prompt.

Los detalles concretos del entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La cuantizacion GGUF se ha realizado mediante conversion K-Quant estatica con llama.cpp usando el corpus de calibracion `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el fin de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional con plantilla ChatML y soporte multi-turno.
- Enrutamiento de consultas y seleccion entre opciones o modelos segun preferencias (capacidad principal del modelo).
- Soporte de tool calling y function calling mediante etiquetas XML `<tools>`, `<tool_call>` y `<tool_response>` definidas en la plantilla Jinja2.
- Integracion con agentes y pipelines de orquestacion multi-modelo.
- Razonamiento basico y matematicas, reforzados indirectamente por el corpus de calibracion (GSM8K).
- Generacion de codigo y fragmentos de codigo.
- Capacidad multilingue limitada: el modelo esta etiquetado unicamente para ingles.
- No se documentan capacidades de vision, audio ni modo thinking extendido en la informacion disponible.

## Casos de uso

- Enrutamiento de consultas en un gateway LLM: el modelo recibe la pregunta del usuario y la lista de modelos candidatos con sus descripciones, y devuelve la opcion seleccionada. Encaja en un front-end de router que decide si una consulta va a un modelo pequeno, uno de razonamiento o uno especializado en codigo, reduciendo coste sin reentrenar los modelos de destino.
- Orquestacion de agentes especializados: en un sistema con agentes de busqueda web, analisis de datos y generacion de codigo, el router asigna la tarea al agente correcto antes de que este ejecute sus herramientas, aprovechando el formato de tool calling de la plantilla.
- Clasificacion de tickets de soporte: el modelo puede mapear cada ticket a una categoria o flujo de atencion predefinido dado un catalogo de etiquetas con descripciones, en un despliegue local con llama.cpp u Ollama.
- Enrutamiento de conversaciones de atencion al cliente: con 32.768 tokens de contexto, puede incorporar el historial reciente y las opciones disponibles (departamento, modelo de respuesta, escalado a humano) en una unica llamada.
- Seleccion de modelo en pipelines de CI/CD: para tareas de revision de codigo o generacion de tests, el router puede decidir si la peticion requiere un modelo de codigo dedicado o basta con un modelo general, reduciendo el consumo de GPU en entornos de integracion continua.
- Despliegue local en LM Studio, Ollama o Jan para evaluar estrategias de routing en prototipos sin depender de APIs externas, gracias a los formatos Q4_K_M y Q5_K_M que caben en memoria de GPU de consumo.
- Filtrado previo en sistemas RAG: el router puede decidir si una consulta debe resolverse con recuperacion documental, con generacion directa o con una herramienta externa, optimizando el coste del pipeline antes de invocar al modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card de esta version GGUF solo documenta el corpus de calibracion y los parametros de generacion, sin incluir metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de enrutamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-1,9 GB con Q4_K_M, 1,8-2,1 GB con Q5_K_M, 2,0-2,4 GB con Q6_K y 2,4-2,8 GB con Q8_0, incluyendo la cache KV para contextos reducidos.
- GPU recomendadas: A100, H100, L40S o cualquier GPU de datacenter para despliegue con vLLM u Ollama en produccion; RTX 4090, RTX 4080, RTX 3090 o RTX 4070 Ti para despliegue local con margen de contexto amplio.
- Cabe en GPU de consumo: si, con Q4_K_M o Q5_K_M cabe incluso en GPUs con 4 GB de VRAM (GTX 1650, RTX 3050) si se limita la longitud de contexto; con 8-12 GB se puede ejecutar Q8_0 y contextos largos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, ademas de servidores compatibles con la API de formatos GGUF. El modelo base tambien puede servirse con transformers y con vLLM en formato safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En un modelo de 1,54B, la latencia por token en GPU de consumo suele situarse en decenas de milisegundos con cuantizacion de 4 bits, pero no hay datos publicados especificos para esta version.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidad principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Arch-Router-1.5B-GGUF | 1,54B | 32.768 | Enrutamiento por preferencias y tool calling | other | GGUF (este repositorio) |
| katanemo/Arch-Router-1.5B | 1,54B | 32.768 | Enrutamiento por preferencias | other | Modelo base en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Chat general e instruct | Qwen research/aperitivo segun version | transformers, GGUF comunitario |
| ggufvault/Arch-Router-1.5B-i1-GGUF | 1,54B | 32.768 | Enrutamiento (cuantizacion IQ4_NL, IQ4_XS, IQ3_M) | other | GGUF i1 |

No se dispone en la informacion proporcionada de modelos comparables especificamente entrenados para enrutamiento por preferencias de tamano similar, por lo que no se puede ofrecer una comparativa de rendimiento basada en benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion disponible sobre sesgos evaluados en el modelo. Al estar derivado de Qwen2.5 y solo etiquetado para ingles, es esperable un comportamiento inferior en otros idiomas.
- Riesgo de alucinacion: como modelo generativo de 1,54B, puede producir salidas inventadas, especialmente si las descripciones de las opciones no estan bien definidas o si el prompt no sigue el formato ChatML esperado.
- Limitaciones de contexto e idioma: la ventana de 32.768 tokens es suficiente para catalogos y conversaciones, pero el modelo solo esta etiquetado para ingles; fuera del idioma ingles la calidad no esta garantizada.
- Restricciones de licencia: la licencia es `other`; no se permite asumir uso comercial sin revisar los terminos de la licencia del modelo base `katanemo/Arch-Router-1.5B`, que es la que prevalece sobre la cuantizacion.
- Caveat de produccion: esta version es una cuantizacion de terceros, no la publicacion oficial de Katanemo; conviene validar la calidad del enrutamiento frente a la version original en safetensors antes de desplegarla en un flujo critico.
- Caveat de cuantizacion: las cuantizaciones bajas (Q4_K_M) pueden degradar la precision en tareas de clasificacion fina de opciones; se recomienda evaluar Q5_K_M o Q8_0 si el presupuesto de VRAM lo permite.
- Prompt format: es obligatorio respetar la plantilla ChatML y los tokens `<|im_start|>` y `<|im_end|>`; el uso incorrecto de estos tokens deteriora la calidad de salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Modelo base original: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linea de ascendencia: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Version i1 con cuantizacion IQ: https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
