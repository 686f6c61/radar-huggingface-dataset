# ggufvault/granite-4.1-3b-i1-GGUF

## Resumen

`ggufvault/granite-4.1-3b-i1-GGUF` es un repo de cuantizaciones GGUF del modelo `ibm-granite/granite-4.1-3b` de IBM, publicado por el usuario ggufvault. No es un modelo original, sino una redistribucion cuantizada con la herramienta llama.cpp, orientada a despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base es un transformer causal de 3.400 millones de parametros (3.402.836.480 segun los metadatos del Hub) con arquitectura GraniteForCausalLM y una ventana de contexto de 131.072 tokens, segun declara la model card. La cuantizacion emplea el perfil "i1" con quantizaciones no lineales IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con imatrix y proteccion de tensores de salida y embedding en Q8_0.

Su relevancia practica es que ofrece una version compacta y ejecutable en hardware de consumo de un modelo de 3,4B con contexto de 128K, algo poco frecuente en esa franja de tamano. El repo acumula 604 descargas y no registra likes, y ocupa 5,8 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteForCausalLM (transformer causal) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens segun la model card |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (perfil i1 con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en el repo del modelo base) |
| Modelo base | ibm-granite/granite-4.1-3b |
| Calibracion | Corpus bartowski_v6 (v6 Hybrid: chat, tool, code, CoT) |
| Template de chat | Jinja2 embebido en el GGUF, listo para `--jinja` |
| Token EOS | `<|end_of_text|>` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura GraniteForCausalLM, un transformer causal decoder-only con 3,4B de parametros totales y sin componentes de mezcla de expertos. La model card de esta cuantizacion no detalla la composicion del dataset de preentrenamiento del modelo base, el numero de tokens vistos, ni si hubo etapas de RLHF o DPO.

La unica informacion de entrenamiento disponible corresponde a la calibracion de la cuantizacion: el corpus bartowski_v6, descrito como una mezcla estratificada de conversacion multi-turno, llamadas a funciones y herramientas, razonamiento matematico de tipo chain-of-thought y fragmentos de codigo. Concretamente se menciona la combinacion de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La cuantizacion se realiza con llama.cpp aplicando imatrix y proteccion de tensores de salida y embedding en Q8_0 (perfil `sota_protect`), lo que reduce la perdida de calidad frente a una cuantizacion estandar del mismo bit depth.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat Jinja2 embebida.
- Soporte de tool calling y function calling mediante bloques XML `<tools>` y `<tool_call>`, segun la plantilla de chat del modelo base.
- Soporte de aprendizaje aumentado por recuperacion (RAG) mediante bloques XML `<documents>` definidos en la plantilla de chat.
- Razonamiento de tipo chain-of-thought y resolucion de problemas matematicos, segun la composicion del corpus de calibracion que incluye datos de GSM8K.
- Generacion de codigo, con datos del tipo Python code instructions en la calibracion.
- Ventana de contexto larga de hasta 131.072 tokens.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo think explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Servidor de chat local para desarrolladores: el modelo se ejecuta en llama.cpp, Ollama o LM Studio con cuantizacion IQ4, y sirve como asistente conversacional en estaciones de trabajo sin GPU dedicada, usando la plantilla Jinja2 embebida con `--jinja` para preservar el formato de chat.
- Agente con herramientas en local: la plantilla de chat define un formato explicito de `<tool_call>` con JSON de nombre y argumentos, lo que permite integrar el modelo en pipelines de function calling propios sin dependencia de API externa.
- RAG de documentacion tecnica: la plantilla de chat incluye un bloque `<documents>` con instrucciones de responder estrictamente con base en los documentos proporcionados, adecuado para asistentes sobre manuales y bases de conocimiento internas.
- Resumen y analisis de documentos largos: los 131.072 tokens de contexto permiten ingestiar contratos, informes o hilos extensos en una sola pasada, siempre que la cuantizacion conserve calidad en la ventana larga (no hay benchmarks publicados que lo verifiquen).
- Generacion y revision de codigo en entornos locales: la cuantizacion IQ4_XS ofrece un equilibrio razonable entre tamano y calidad para autocompletado y explicacion de fragmentos de codigo en IDE integrados con llama.cpp o LM Studio.
- Prototipado de asistentes evaluados offline: al ser Apache 2.0, se puede desplegar en entornos air-gapped con fines de evaluacion interna o de investigacion sin salida a red.
- Inferencia en Raspberry Pi o mini-PC con CPU: la variante IQ3_M reduce el tamano del fichero a un rango que se puede cargar en memoria de sistemas con 8 GB de RAM, aunque con perdida de calidad perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo de cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K u otros, y el tag `eval-results` figura en los metadatos del Hub sin que se proporcionen los valores.

## Requisitos de hardware

- VRAM estimada (calculada a partir de los parametros y las cuantizaciones listadas, no publicada por el autor):
  - IQ3_M: aproximadamente 1,5 a 1,9 GB de pesos.
  - IQ4_XS: aproximadamente 1,8 a 2,2 GB de pesos.
  - IQ4_NL: aproximadamente 2,0 a 2,4 GB de pesos.
  - A anadir 0,3 a 0,6 GB de KV cache para contextos cortos; para contextos de 32K a 128K el KV cache domina y puede superar los pesos en varias veces.
- GPU recomendadas: no hay recomendaciones publicadas por el autor. Por tamano, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, y tambien en A100, H100 y L40S con holgura para contextos largos.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 a 6 GB de VRAM disponibles para modelos de contexto corto, y en 8 a 12 GB para contextos medios con cuantizacion IQ4.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card). vLLM y TGI no aparecen soportados en la informacion disponible para este repo GGUF.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-3b (esta cuantizacion) | 3,40B | 131.072 | GGUF IQ3_M, IQ4_XS, IQ4_NL | Apache 2.0 | Hugging Face, GGUF |
| ibm-granite/granite-4.1-3b (base) | 3,40B | 131.072 | safetensors | Apache 2.0 | Hugging Face |
| ggufvault/granite-4.1-3b-GGUF (K-quants) | 3,40B | 131.072 | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hugging Face, GGUF |

No se han proporcionado datos de otros modelos de la misma categoria (por ejemplo, alternativas de 3 a 4B con contexto largo de otros fabricantes) en la informacion disponible.

## Limitaciones y advertencias

- Se trata de una cuantizacion no oficial: el autor es ggufvault, no IBM. La calidad y el comportamiento pueden diferir del modelo base, especialmente en contextos largos y en tareas de codigo o matematicas.
- La cuantizacion IQ3_M provoca perdidas de calidad notables en un modelo de 3,4B; se recomienda IQ4_XS o superior para uso en produccion.
- No hay benchmarks publicados en esta model card que cuantifiquen la degradacion respecto al modelo base; el tag `eval-results` aparece en los metadatos sin datos que lo respalden.
- Riesgo de alucinacion: inherente al modelo base; no se dispone de evaluaciones especificas sobre la cuantizacion.
- Idiomas soportados: no disponibles. La model card no indica si el modelo esta optimizado para ingles u otros idiomas.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar los terminos del modelo base por si IBM aplica condiciones adicionales (no figuran en este repo).
- La ventana de 131.072 tokens no garantiza recuperacion precisa de informacion en las posiciones centrales; no hay evaluaciones publicadas de tipo needle-in-a-haystack.
- El modelo no incluye capacidad de vision, audio ni multimodalidad segun la informacion disponible.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ggufvault/granite-4.1-3b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Cuantizaciones K-quant del mismo autor: https://huggingface.co/ggufvault/granite-4.1-3b-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
