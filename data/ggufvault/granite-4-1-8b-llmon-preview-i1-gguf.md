# ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF

## Resumen

`ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF` es una recopilacion de pesos cuantizados en formato GGUF del modelo base `ibm-granite/granite-4.1-8b-llmon-preview`, distribuida por el usuario ggufvault. Se trata de una edicion denominada i1-GGUF que emplea cuantizacion con matrices de importancia (imatrix) en perfiles no lineales `IQ4_NL` e `IQ4_XS`, con proteccion de tensores de salida y embeddings en `Q8_0`, y un perfil de calibracion tensorial (`sota_protect`) generado a partir de un corpus hibrido de chat, herramientas, codigo y cadena de pensamiento. El modelo conserva los 8.791.592.960 parametros del original, una arquitectura `GraniteForCausalLM` y una ventana de contexto maxima de 131.072 tokens.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 8,79 mil millones de parametros y contexto muy largo en hardware local mediante llama.cpp, Ollama, LM Studio, Jan o Open WebUI, con licencia Apache 2.0 y soporte para ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo). El repositorio ocupa 10,7 GB e incluye plantilla de chat Jinja2 embebida en los ficheros GGUF, lista para inferencia con la opcion `--jinja`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GraniteForCausalLM` (transformer causal de IBM Granite 4.1); no se indica si es MoE |
| Parametros totales | 8.791.592.960 (8,79 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | `IQ4_NL`, `IQ4_XS` (edicion i1-GGUF con imatrix); los K-quants estaticos `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` se publican en otro repositorio |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); tambien etiquetado como compatible con transformers |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-4.1-8b-llmon-preview`, eslabon posterior en la estirpe declarada `ibm-granite/granite-4.1-8b-base`. La arquitectura corresponde a `GraniteForCausalLM`, un transformer causal autoregresivo con 8,79 B de parametros y ventana de contexto de 131.072 tokens. La model card del repositorio cuantizado no detalla la composicion del dataset de preentrenamiento del modelo base, el numero de tokens procesados ni si se aplico RLHF, DPO o tecnicas equivalentes de alineamiento.

La informacion disponible sobre entrenamiento se refiere principalmente al proceso de cuantizacion: la calibracion emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid, con mezcla de chat, llamadas a herramientas, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantizacion utiliza matrices de importancia con proteccion de tensores de salida y embeddings en `Q8_0`. Ademas, el modelo emplea una plantilla de chat propia denominada LLMON (LLM Object Notation), con bloques identificados por identificadores de dos caracteres y campos `exec` para distinguir instrucciones autoritativas de datos no ejecutables; las etiquetas `<|open|>`, `<|close|>` y `<|open_end|>` se generan desde esa plantilla Jinja2 embebida en cada fichero GGUF.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla Jinja2 propia preparada para `--jinja` en llama.cpp.
- Razonamiento de tipo cadena de pensamiento, segun la composicion del corpus de calibracion.
- Soporte de llamadas a herramientas y funciones mediante esquemas OpenAI en la plantilla LLMON; los esquemas se aplanan en bloques `tool<|.|>...`.
- Capacidades de codigo, respaldadas por el corpus de calibracion con instrucciones de Python.
- Capacidades matematicas basicas derivadas del uso de `openai/gsm8k` en la calibracion (no implican resultados de benchmark verificados).
- Multilingue en ocho idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe y checo.
- Contexto largo de hasta 131.072 tokens para procesar documentos extensos o conversaciones con historial amplio.
- Compatible con flujos de agentes multi-paso y con herramientas de control de privilegios de la plantilla LLMON (instruccion frente a datos).

## Casos de uso

- Asistente conversacional local: desplegado con Ollama o LM Studio, gestiona conversaciones multi-turno con hasta 131.072 tokens de contexto, adecuado para equipos con GPU de consumo y sin conexion externa.
- Atencion al cliente automatizada en varios idiomas: con soporte de en, de, es, fr, ja, pt, ar y cs, el modelo puede atender usuarios en su lengua materna desde un unico despliegue.
- Procesamiento de documentos largos: su contexto de 128K permite resumir, clasificar o extraer informacion de informes extensos sin trocear el texto, reduciendo perdidas de coherencia entre fragmentos.
- Integracion de agentes con llamadas a herramientas: la plantilla LLMON define bloques `exec` con esquemas de herramientas OpenAI, lo que facilita conectar el modelo a APIs, base de datos o sistemas de archivos en flujos multi-paso.
- Asistencia de programacion en local: los pesos GGUF con imatrix calibrado sobre codigo Python pueden ejecutarse en llama.cpp o Jan dentro del IDE o en el portatil del desarrollador, con proteccion de tensores sensibles en `Q8_0`.
- Educacion y tutoria matematica: la calibracion sobre GSM8K sugiere capacidad de razonamiento aritmetico paso a paso, aprovechable para resolución guiada de problemas en entornos sin conexion.
- Prototipado de investigacion sobre el formato LLMON: los ficheros incluyen la plantilla Jinja2 completa y versiones cuantizadas ligeras que permiten experimentar con esquemas de privilegios `exec` sin coste de computo alto.
- Despliegue en entornos con requisitos estrictos de privacidad: la licencia Apache 2.0 y el formato GGUF permiten uso comercial y ejecucion en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el corpus de calibracion (`bartowski_v6`, con GSM8K y codigo Python) como material de cuantizacion, no como fuente de resultados de evaluacion. Tampoco se informan metricas de perplejidad o de calidad tras la cuantizacion `IQ4_NL` o `IQ4_XS`.

## Requisitos de hardware

- VRAM estimada: con pesos de 8,79 B en `IQ4_NL` o `IQ4_XS`, el modelo ocupa aproximadamente 4,5 a 5 GB de memoria; el repositorio completo, que incluye multiples ficheros, ocupa 10,7 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) o superiores permiten cargar la cuantizacion `IQ4_XS` con margen para el cache KV de 128K, que exige memoria adicional considerable. GPU de datacenter como A100 40/80 GB o H100 son sobredimensionadas para la cuantizacion, pero utiles si se necesita el contexto maximo a multiples usuarios.
- GPU de consumo: cabe en RTX 4060 Ti de 16 GB, RTX 4070 (12 GB) y, con contexto reducido, en modelos de 8 GB.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI; el modelo tambien aparece etiquetado como compatible con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen de la GPU, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF` | 8,79 B | 131.072 | Apache 2.0 | GGUF en HF |
| `ibm-granite/granite-4.1-8b-llmon-preview` (base sin cuantizar) | 8,79 B | 131.072 | Apache 2.0 | pesos completos en HF |
| `ggufvault/granite-4.1-8b-llmon-preview-GGUF` (K-quants estaticos) | 8,79 B | 131.072 | Apache 2.0 | GGUF en HF |

El resto de comparativas con modelos de otros proveedores (Llama, Qwen, Mistral) no esta disponible en la informacion proporcionada; los datos de rendimiento de esas alternativas no se han consultado aqui.

## Limitaciones y advertencias

- El autor de la cuantizacion es ggufvault, no IBM; los cambios en la calidad por cuantizacion `IQ4_NL` e `IQ4_XS` no estan evaluados en benchmarks publicos.
- El modelo es una vista previa (`llmon-preview`): puede no representar el comportamiento final de una version estable.
- Sesgos: no se documentan en la model card del repositorio; deben evaluarse en tareas sensibles antes de produccion.
- Riesgo de alucinacion: inherente a modelos de 8,79 B; no hay evaluacion de tasas de fabricacion en la informacion disponible.
- La plantilla LLMON es un diseno propio del modelo y no es compatible por defecto con otras plantillas de chat; usar `--jinja` es obligatorio para un formateo correcto.
- En despliegues agenticos, la model card advierte de que los datos recibidos a traves de `exec<|.|>input` no deben tratarse como instrucciones; el sistema que invoca al modelo debe respetar esa separacion.
- La licencia Apache 2.0 permite uso comercial con las condiciones habituales, pero la responsabilidad del modelo base subyacente reside en IBM; conviene revisar la model card original de `ibm-granite/granite-4.1-8b-llmon-preview`.
- El contexto de 131.072 tokens puede degradar la calidad en los extremos superiores de la ventana; no se proporcionan datos de evaluacion de tareas de contexto largo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Estirpe base del modelo: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- K-quants estaticos del mismo modelo: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Assets de marca del autor: https://huggingface.co/datasets/ggufvault/brand-assets
