# ggufvault/granite-4.1-8b-llmon-preview-GGUF

## Resumen

`granite-4.1-8b-llmon-preview-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `ibm-granite/granite-4.1-8b-llmon-preview`, publicado por el usuario ggufvault. El modelo original pertenece a la familia Granite 4.1 de IBM y cuenta con 8.791.592.960 parametros (8,79B), arquitectura `GraniteForCausalLM` (transformer causal) y una ventana de contexto maxima de 131.072 tokens.

Esta ficha se centra en la distribucion cuantizada, que empaqueta el modelo en cuatro variantes K-Quant estaticas (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y listas para ejecutarse en Ollama, LM Studio, Jan, Open WebUI y cualquier runtime basado en llama.cpp. El modelo base destaca por su soporte nativo de ocho idiomas (ingles, aleman, espanol, frances, japones, portugues, arabe y checo), licencia Apache 2.0 y una plantilla de chat Jinja2 basada en LLMON (LLM Object Notation) con semantica explicita de privilegios entre instrucciones y datos.

Es relevante ahora porque permite desplegar un modelo de 8,8B con contexto de 128K en hardware de consumo, manteniendo la licencia permisiva del original y ofreciendo archivos GGUF listos para usar con cuantizacion calibrada sobre un corpus mixto de chat, herramientas, codigo y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 8.791.592.960 (8,79B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticas); variantes iQuant en repo separado i1-GGUF |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (quantized); plantilla de chat Jinja2 embebida compatible con --jinja |
| Token EOS | `<|end_of_text|>` |
| Tamano del repositorio | 29,1 GB |
| Modelo base | ibm-granite/granite-4.1-8b-llmon-preview (relacion: quantized) |
| Descargas | 1374 (a fecha de actualizacion del repositorio) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 8,79B parametros identificado como `GraniteForCausalLM`, descendiente de `ibm-granite/granite-4.1-8b-base`. El dato mas distintivo del repo es su plantilla de chat Jinja2, basada en LLMON (LLM Object Notation): codifica cada componente del prompt como un bloque direccionable con identificadores de 2 caracteres (un token cada uno, generados aleatoriamente por bloque) y establece una separacion explicita de privilegios entre bloques `exec<|.|>instruction` y `exec<|.|>system` (autoritativos) frente a todo lo que llega por `exec<|.|>input` (documentos, esquemas de herramientas, resultados de herramientas), que debe tratarse como material a leer y no como orden. Los esquemas de herramientas OpenAI se aplanan a un bloque por hoja JSON, eliminando las envolturas `function` y `properties`. Las etiquetas de razonamiento no aparecen mencionadas en la model card proporcionada.

El proceso de cuantizacion usa K-Quants estaticas de llama.cpp y una calibracion llamada `bartowski_v6` (GGUFVault v6 Hybrid), combinando `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico con cadena de pensamiento y fragmentos de codigo. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, con una ventana de 131.072 tokens.
- Razonamiento y matematicas: el corpus de calibracion incluye gsm8k, lo que apunta a entrenamiento o evaluacion en problemas de razonamiento; los benchmarks del modelo no estan publicados en la informacion disponible.
- Generacion de codigo: el corpus de calibracion incluye `python_code_instructions_18k_alpaca`.
- Tool calling / function calling: la plantilla LLMON define bloques especificos para `tools` con esquemas OpenAI aplanados y bloques de resultado de herramienta.
- Uso como agente: el formato LLMON con bloques direccionables por id y punteros `exec` esta disenado para instrucciones encadenadas y conversaciones con documentos y herramientas.
- Multilingue: ocho idiomas declarados (ingles, aleman, espanol, frances, japones, portugues, arabe y checo).
- Plantilla de chat Jinja2 embebida en cada archivo GGUF, ejecutable con `--jinja` en llama.cpp.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo: con 8,79B parametros y cuantizacion Q4_K_M, el modelo cabe en GPU de consumo y se carga directamente en LM Studio, Ollama o llama.cpp sin necesidad de servicio en la nube.
- Atencion al cliente multi-turno: la ventana de 131.072 tokens permite mantener historicos extensos y adjuntar documentos por turno mediante los bloques `documents` de la plantilla LLMON.
- Agentes con uso de herramientas: la plantilla define `tools` como bloques con esquema OpenAI aplanado y bloques de resultado, lo que permite construir bucles de function calling con el chat template embebido.
- Procesamiento de documentos con separacion de instrucciones y datos: la semantica de privilegios LLMON (`exec<|.|>instruction` frente a `exec<|.|>input`) reduce el riesgo de que un documento o un resultado de herramienta se interprete como orden e inyecte una instruccion.
- Asistencia de programacion: el corpus de calibracion incluye instrucciones de codigo Python y el modelo puede integrarse en plugins de IDE o pipelines que necesiten generacion de codigo y llamadas a herramientas.
- Razonamiento matematico asistido: al incluir gsm8k en la calibracion y soportar contextos largos con bloques de datos separados, es adecuado para resolver problemas con enunciado extenso y verificacion paso a paso.
- Servicio multilingue: el soporte de en, de, es, fr, ja, pt, ar y cs permite clasificacion, resumen y chat en ocho idiomas con el mismo despliegue.
- Evaluacion rapida de un modelo 8B en local con contexto largo: los archivos K-Quants permiten cambiar entre Q8_0 (mayor calidad) y Q4_K_M (menor huella) sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo detalla el corpus de calibracion (`bartowski_v6`) y el metodo de cuantizacion, sin valores numericos de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publican cifras exactas por variante en la informacion disponible. El repositorio completo ocupa 29,1 GB porque contiene las cuatro variantes K-Quants; cada archivo individual se carga por separado.
- Para un modelo de 8,79B en K-Quants, las variantes Q8_0 y Q6_K requieren mas memoria y las Q5_K_M y Q4_K_M estan orientadas a equipos con menos VRAM; el dato concreto de consumo por archivo debe consultarse en el repositorio.
- GPU recomendadas: no especificadas en la model card. El formato GGUF con llama.cpp esta pensado para ejecucion local, incluyendo equipos sin GPU o con GPU de consumo.
- Cabe en consumer GPU segun la cuantizacion elegida; la model card no enumera modelos concretos de GPU.
- Opciones de despliegue mencionadas: llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Para iQuants, el repositorio separado `ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF`.
- Latencia y throughput: no disponible (no hay mediciones publicadas en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/granite-4.1-8b-llmon-preview-GGUF (esta ficha) | 8,79B | 131.072 tokens | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, 1374 descargas |
| ibm-granite/granite-4.1-8b-llmon-preview | no disponible en la informacion | no disponible en la informacion (la cuantizacion declara 131.072) | apache-2.0 | pesos originales (transformers) | Hugging Face |
| ibm-granite/granite-4.1-8b-base | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF | mismo modelo base | mismo modelo base | apache-2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M, ...) | Hugging Face |

No se dispone de informacion sobre resultados de rendimiento ni sobre alternativas de otros fabricantes para establecer una comparativa de calidad; las filas anteriores se limitan a los modelos enlazados en la model card.

## Limitaciones y advertencias

- Alucinacion: es un modelo de 8,79B; no hay benchmarks publicados que cuantifiquen tasas de error en generacion abierta.
- La plantilla LLMON es no estandar y distinta de los formatos ChatML o Llama; usarla fuera de un runtime que respete la plantilla Jinja2 embebida puede producir prompts mal formados. La model card indica `--jinja` para llama.cpp.
- La semantica de privilegios LLMON (instrucciones y system autoritativos frente a datos no confiables) depende de que el modelo haya sido entrenado correctamente para respetarla; la model card no aporta evaluaciones de resistencia a inyeccion de prompt.
- Calibracion de la cuantizacion: las K-Quants se calibran con un corpus mixto concreto (`bartowski_v6`); en dominios muy alejados de chat, codigo, herramientas y GSM8K puede haber perdida de calidad no medida.
- La cuantizacion introduce degradacion respecto al modelo original, especialmente en Q4_K_M; no hay datos publicados de la magnitud de esa perdida.
- Idiomas: se declaran ocho idiomas, pero no hay metricas por idioma; conviene validar en es, ja, ar, pt o cs antes de produccion.
- Licencia apache-2.0: permite uso comercial sin restricciones de atribucion objetivas mas alla de las del propio texto de la licencia, pero los pesos cuantizados se publican bajo un repositorio de terceros (ggufvault) que no es IBM; verificar la procedencia antes de despliegues criticos.
- Impacto: el repositorio tiene 0 likes y fue creado el 21 de diciembre de 2026; es una publicacion reciente de un cuantizador de terceros, no un lanzamiento oficial.
- La model card proporcionada esta truncada; no cubre informacion sobre sesgos, datos de entrenamiento del modelo base ni evaluaciones de seguridad.
- El aviso de la model card indica que las variantes iQuant ponderadas se distribuyen en un repositorio separado, por lo que los archivos mencionados con etiquetas IQ4_NL, IQ4_XS o IQ3_M no estan en este repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-llmon-preview
- Lineage del modelo base: https://huggingface.co/ibm-granite/granite-4.1-8b-base
- Repositorio de variantes iQuant: https://huggingface.co/ggufvault/granite-4.1-8b-llmon-preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Activos de marca (enlaces citados en la model card): https://huggingface.co/datasets/ggufvault/brand-assets/resolve/main/ggufvault_logo.png
