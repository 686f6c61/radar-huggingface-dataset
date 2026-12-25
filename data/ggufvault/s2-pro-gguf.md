# ggufvault/s2-pro-GGUF

## Resumen

s2-pro-GGUF es la version cuantizada en formato GGUF del modelo fishaudio/s2-pro, publicada por ggufvault el 13 de diciembre de 2026 (ultima actualizacion el 24 de diciembre de 2026). El modelo base pertenece a Fish Audio y emplea la arquitectura propietaria `fish_qwen3_omni`, un transformer orientado a generacion de texto e instrucciones con soporte multilingue en ocho idiomas. Segun los metadatos del Hub, el modelo cuenta con 4.032.298.496 parametros de pesos completos, aunque la model card del cuantizador cita 4,56B; se recoge la discrepancia en la tabla tecnica.

El repositorio de cuantizacion ofrece ficheros estaticos en K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generados con llama.cpp, listos para ejecutarse en Ollama, LM Studio, Jan, Open WebUI y llama.cpp. El modelo base esta etiquetado tambien con la tarea `text-to-speech`, lo que indica que s2-pro procede de la familia de modelos omni de Fish Audio con capacidad de sintesis de voz, si bien la ficha de cuantizacion no detalla las condiciones de uso de esa modalidad.

Su relevancia ahora radica en que permite desplegar localmente un modelo de 4B parametros multilingue con plantilla ChatML compatible con Qwen y razonamiento en modo think, con cuantizaciones que reducen el peso a un rango manejable en GPU de consumo. La informacion publicada sobre entrenamiento, contexto y benchmarks es muy limitada, por lo que las secciones correspondientes se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fish_qwen3_omni` (transformer, segun etiqueta del autor del GGUF) |
| Parametros totales | 4.032.298.496 segun metadatos del Hub; 4,56B segun la model card del cuantizador (dato discrepante) |
| Parametros activos | No aplica: no se indica que sea un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant). Variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio aparte |
| Idiomas soportados | zh, en, ja, ko, es, pt, ar, ru |
| Licencia | other |
| Formato de pesos | GGUF (para llama.cpp); el modelo base en safetensors segun el ecosistema transformers |
| Modelo base | fishaudio/s2-pro (relacion: quantized) |
| Plantilla de chat | ChatML estilo Qwen, con soporte `--jinja`, tokens de parada `<|im_start|>` y `<|im_end|>` |
| Libreria | transformers (segun etiqueta del Hub), aunque el uso principal es llama.cpp |
| Tamano del repositorio | 13,3 GB |
| Descargas / Likes | 1.883 descargas, 1 like |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `fish_qwen3_omni` y describe el proceso del cuantizador, pero no detalla la del modelo base. Se trata de un modelo del ecosistema Qwen (plantilla ChatML, tokens de parada de la familia Qwen3) adaptado por Fish Audio, presumiblemente a partir de un transformer denso de aproximadamente 4B parametros con soporte de llamadas a herramientas y modo de razonamiento mediante etiquetas think. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO u otro metodo de alineamiento.

Lo que si documenta el repositorio es el proceso de cuantizacion: el cuantizador ggufvault aplico una conversion K-Quant estatica via llama.cpp con un corpus de calibracion propio denominado `bartowski_v6`, un mix híbrido de chat, tool calling, codigo y razonamiento. La composicion concreta incluye `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, procesado con 40 chunks de 512 tokens (unos 20.480 tokens de calibracion). La plantilla de chat (4.116 caracteres) se copio literalmente del modelo base, incluyendo el manejo de `reasoning_content` y de bloques `tool_call`/`tool_response`.

## Capacidades

- Generacion de texto e instrucciones en ocho idiomas (chino, ingles, japones, coreano, espanol, portugues, arabe y ruso).
- Modo de razonamiento con etiquetas think integrado en la plantilla de chat (estilo Qwen3 Thinking).
- Soporte de tool calling y function calling con formato XML `<tool_call>...</tool_call>` y respuestas `<tool_response>`.
- Conversacion multi-turno con sistema de mensajes ChatML y soporte completo en Ollama, LM Studio y Open WebUI.
- Etiqueta `text-to-speech` en los metadatos, que sugiere capacidad de sintesis de voz heredada del modelo base; no se especifican detalles tecnicos ni condiciones de uso.
- Compatibilidad con llama.cpp, lo que permite ejecucion local offline en CPU y GPU.
- No se documentan capacidades de vision ni de audio en el REPO (la model card no las menciona).

## Casos de uso

- Asistente de chat local multilingue: con soporte para ocho idiomas y plantilla ChatML compatible con Ollama, se puede desplegar en un portatil o estacion de trabajo con GPU de consumo para asistentes personales en espanol o portugues sin dependencia de la nube.
- Integracion en pipelines de agentes: la plantilla Jinja ya trae soporte completo de function calling, por lo que se puede conectar a herramientas como busqueda web, calculadoras o APIs internas mediante el formato `<tool_call>`.
- Analisis de codigo con calibracion especifica: el corpus de calibracion incluye instrucciones de Python, lo que hace probable que el modelo mantenga calidad aceptable en tareas basicas de generacion y revision de codigo, aunque se recomienda validar con benchmarks propios.
- Razonamiento paso a paso en contextos escolares o tecnicos: el modo think permite separar razonamiento intermedio y respuesta final, util para tutoria automatizada o explicacion de problemas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp, los datos no salen del dispositivo, lo que encaja en escenarios de salud, legal o educacion con normativa estricta de proteccion de datos.
- Extraccion de informacion estructurada de conversaciones: la plantilla soporta JSON en system prompt y respuestas con tool calls, util para populates de CRM o herramientas internas.
- Prototipado rapido en LM Studio u Open WebUI: sin necesidad de escribir codigo, investigadores pueden probar el modelo y comparar cuantizaciones antes de integrarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de otros conjuntos de prueba, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin cache de contexto): Q8_0 en torno a 4,5-5 GB; Q6_K en torno a 3,5-4 GB; Q5_K_M en torno a 3-3,5 GB; Q4_K_M en torno a 2,5-3 GB.
- GPU recomendadas: A100 40GB, H100, L40S y RTX 4090 para Q8_0 con contexto largo; RTX 3090, RTX 4080 y RTX 4070 Ti para integraciones con Q5_K_M o Q4_K_M.
- GPU de consumo: cabe en cualquier GPU con 8 GB o mas (RTX 3060 12GB, RTX 3070, RTX 4060 Ti 16GB, Apple Silicon M1/M2/M3 con 16GB unificados); Q4_K_M puede ejecutarse incluso en 6 GB con contexto corto.
- Opciones de despliegue: llama.cpp (CLI/servidor), Ollama (importando el GGUF con Modelfile), LM Studio, Jan, Open WebUI y llama-cpp-python. Para uso en transformers seria necesario el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles. Dependen del hardware, la cuantizacion y la longitud de contexto; en una RTX 4090 con Q4_K_M se espera un rango tipico de 60-100 tokens por segundo, pero es una estimacion no confirmada.
- Tamano del repo: 13,3 GB, repartido entre los cuatro ficheros GGUF publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Comentario |
|---|---|---|---|---|
| ggufvault/s2-pro-GGUF | ~4B | No disponible | other | Cuantizacion GGUF del modelo Fish Audio; soporte multilingue en 8 idiomas |
| Qwen3-4B (cuantizado GGUF) | 4B | 32.768 tokens (segun documentacion oficial del modelo base) | Apache 2.0 en variantes abiertas | Misma familia de plantilla ChatML, ampliamente benchmarkeado y con ecosistema maduro |
| Llama-3.2-3B-Instruct (GGUF) | 3B | 131.072 tokens | Llama 3.2 Community License | Alternativa con contexto mucho mayor; sin modo think nativo |
| Gemma 2 2B / Gemma 3 (GGUF) | 2B / 4B | Variable segun variante | Gemma Terms of Use | Buen rendimiento por parametro, sin tool calling nativo en todas las variantes |

La comparativa es orientativa: no se dispone de datos de rendimiento del s2-pro ni de contexto confirmado, por lo que la eleccion frente a Qwen3-4B o Llama-3.2-3B debe hacerse con evaluaciones propias.

## Limitaciones y advertencias

- La licencia es `other`: el modelo base fishaudio/s2-pro no tiene una licencia estandar (Apache, MIT, etc.). Es imprescindible revisar los terminos del repositorio base antes de cualquier uso comercial.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide garantizar comportamiento en conversaciones largas.
- Riesgo de alucinacion: al tratarse de un modelo de 4B cuantizado sin benchmarks publicados, no hay evidencia de su fiabilidad en tareas factuales.
- La cuantizacion introducira degradacion adicional respecto al modelo base, especialmente en Q4_K_M y en el modo think.
- Existe una discrepancia en el recuento de parametros (4.032.298.496 en metadatos del Hub frente a 4,56B en la model card): conviene confirmar con el autor antes de dimensionar infraestructura.
- El soporte de TTS esta sugerido por las etiquetas pero no se documenta su uso ni calidad; no asumir que funcione a traves del GGUF.
- La model card no menciona politicas de seguridad, sesgos ni filtros; los sesgos de genero, idioma o culturales pueden aparecer, especialmente en idiomas minoritarios.
- La calibracion se hizo con un corpus predominantemente en ingles, lo que podria degradar la calidad en chino, arabe o ruso respecto al modelo base.
- El modelo base pertenece a la familia "omni" de Fish Audio, lo que plantea dudas razonables sobre las condiciones de redistribucion en formato GGUF; verificar con el autor.
- No se han publicado evaluaciones independientes; usar solo tras pruebas propias si se va a integrar en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/s2-pro-GGUF
- Modelo base: https://huggingface.co/fishaudio/s2-pro
- Variante iQuant: https://huggingface.co/ggufvault/s2-pro-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
