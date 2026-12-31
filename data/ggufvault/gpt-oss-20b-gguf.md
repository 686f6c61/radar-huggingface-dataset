# ggufvault/gpt-oss-20b-GGUF

## Resumen

gpt-oss-20b-GGUF es la version cuantizada en formato GGUF del modelo openai/gpt-oss-20b, publicada por el usuario ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Se trata de una conversión estática en K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) de un transformer de 20.914.757.184 parámetros con arquitectura GptOssForCausalLM y una ventana de contexto maxima de 131.072 tokens.

El modelo resuelve el problema de ejecutar localmente un modelo de ~21.000 millones de parámetros con contexto largo y soporte de function calling, sin depender de servidores en la nube. Su relevancia ahora radica en que permite desplegar cargas conversacionales, agentes con herramientas y generación de código en hardware de consumo o en un único servidor, con la licencia Apache 2.0 del modelo base.

La cuantización cubre desde Q8_0 (casi pérdida nula) hasta Q4_K_M (menor huella de memoria), con un corpus de calibración híbrido de chat, tool calling, código y razonamiento matemático (bartowski_v6). Existe ademas una variante separada de cuantizaciones ponderadas iMatrix (IQ4_NL, IQ4_XS, IQ3_M y similares) en el repositorio ggufvault/gpt-oss-20b-i1-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GptOssForCausalLM (transformer causal, tipo `gpt_oss`) |
| Parametros totales | 20.914.757.184 (20,91 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128 K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien metadatos de transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 20,91 B de parámetros identificado como `GptOssForCausalLM` (`gpt_oss`). No se proporciona informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineacion (RLHF, DPO u otro) ni innovaciones tecnicas especificas del modelo base; esa informacion dependeria de la model card oficial de openai/gpt-oss-20b, no incluida en la documentacion de esta cuantizacion.

La cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp. El corpus de calibracion empleado es `bartowski_v6`, un mix híbrido estratificado de chat, tool calling, código y cadena de pensamiento, construido a partir de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El chat template Harmony (OpenAI / GPT-OSS) se copia del modelo base y se incrusta en el GGUF (`tokenizer.chat_template`, 16.714 caracteres), listo para `--jinja`. Los tokens de parada/EOS son `<|return|>` y `<|end|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla Harmony de OpenAI.
- Soporte de tool calling y function calling: la plantilla admite definicion de herramientas en formato TypeScript y utilidades integradas `browser` y `python`.
- Razonamiento configurable mediante el parametro `reasoning_effort` (por defecto `medium`), con etiquetas think en el flujo del asistente.
- Generacion de código: el corpus de calibracion incluye instrucciones Python, y la plantilla cubre definiciones de herramientas tipadas.
- Razonamiento matematico de tipo cadena de pensamiento, calibrado con gsm8k.
- Ejecucion local en runtimes GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con vLLM segun los tags del repositorio.
- Capacidades multilingues: no disponible (idiomas no documentados).

## Casos de uso

- Asistente local de programacion: el modelo puede integrarse en LM Studio o Open WebUI para responder consultas sobre código y generar fragmentos Python, aprovechando el soporte de tool calling para invocar ficheros o ejecutar comandos en un flujo de agente.
- Atencion al cliente automatizada: con 131.072 tokens de contexto, gestiona conversaciones multi-turno largas con historial extenso y politicas de empresa incrustadas en el prompt de sistema, sin truncar el contexto.
- Agentes con herramientas en una estación de trabajo: la plantilla Harmony y el parametro `reasoning_effort` permiten controlar cuanta cadena de pensamiento gasta el modelo en tareas de varios pasos con `browser` y `python` integrados.
- Pipeline de CI/CD para revision de código: desplegado con llama.cpp o vLLM en un runner con GPU, el modelo puede revisar diffs y generar comentarios de revisión o pruebas unitarias a partir de los cambios.
- Prototipado RAG sobre documentos extensos: el contexto de 128 K permite inyectar manuales o contratos completos y hacer preguntas sobre ellos en local con Q6_K o Q8_0 para maximizar fidelidad.
- Despliegue en portatiles con GPU de consumo: las variantes Q4_K_M o Q5_K_M permiten ejecutar el modelo con Ollama con una huella de memoria baja, para tareas de resumen, extracción de datos y chat interno sin GPU dedicada de centro de datos.
- Generacion asistida de ejercicios y resolución matemática: calibrado con gsm8k, puede usarse en herramientas educativas para explicar pasos de resolución con esfuerzo de razonamiento ajustable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye el tag `eval-results`, pero no contiene cifras de MMLU, HumanEval, GSM8K ni similares en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (20,91 B de parámetros): aproximadamente 20 GB en Q8_0, 15-16 GB en Q6_K, 13-14 GB en Q5_K_M y 11-12 GB en Q4_K_M, mas overhead de KV cache para el contexto que se utilice.
- Con contexto cercano a 128 K, la KV cache anade varios GB adicionales; se recomienda cuantizarla o reducir el contexto si la memoria es limitada.
- GPU recomendadas: una RTX 4090 (24 GB) cubre Q8_0 sin problemas en contexto corto; para contexto largo o mayor throughput, A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con Q4_K_M y contexto moderado, y en 24 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento |
|---|---|---|---|---|---|
| gpt-oss-20b-GGUF (este) | 20,91 B | 131.072 | GGUF (Q8_0 a Q4_K_M) | Apache 2.0 | Sin datos de benchmarks publicados en la ficha |
| openai/gpt-oss-20b | 20,91 B | 131.072 | safetensors (pesos originales) | Apache 2.0 | No disponible en la informacion proporcionada |
| ggufvault/gpt-oss-20b-i1-GGUF | 20,91 B | 131.072 | GGUF (iMatrix IQ4_NL, IQ4_XS, IQ3_M) | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; dependen del modelo base y de sus datos de entrenamiento, no documentados aqui.
- Riesgo de alucinacion: presente en modelos de este tamaño; las cuantizaciones agresivas (Q4_K_M y menores) pueden incrementar errores en tareas de razonamiento.
- Limitaciones de idioma: no se documentan idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; los terminos aplican igualmente a las cuantizaciones derivadas.
- Caveat de producción: el chat template Harmony exige el formato exacto con `<|start|>`, `<|message|>`, `<|end|>` y `<|return|>`; usarlo sin `--jinja` o con plantillas incorrectas degrada la calidad. La etiqueta `reasoning_effort` afecta a la longitud de la cadena de pensamiento y al coste de inferencia.
- El contexto de 131.072 tokens no es gratuito en memoria: en GPU de consumo hay que recortar el contexto o cuantizar la KV cache.
- La model card de esta cuantizacion no documenta evaluacion comparativa frente al modelo en fp16; la fidelidad de cada nivel de cuantizacion no esta medida en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante iMatrix: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
