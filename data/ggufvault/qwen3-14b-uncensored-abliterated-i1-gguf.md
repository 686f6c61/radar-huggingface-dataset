# ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF

## Resumen

Qwen3-14B-uncensored-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo yyyy614/Qwen3-14B-uncensored-abliterated, a su vez derivado de la familia Qwen3 de Alibaba. El autor de la cuantizacion es ggufvault, que emplea el metodo i1 con calibracion iMatrix (perfil `sota_protect` sobre el corpus `bartowski_v6`) para preservar la calidad de los tensores mas sensibles. El modelo base tiene 14.768.307.200 parametros (14,77B) y una arquitectura Qwen3ForCausalLM con una ventana de contexto maxima de 40.960 tokens.

La relevancia de esta ficha radica en que ofrece una version alineada de forma laxa (abliterated) de Qwen3-14B en formato listo para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. El modelo conserva la plantilla de chat ChatML de Qwen, con soporte para modo de razonamiento (etiquetas think) y para llamadas a funciones via etiquetas XML `<tool_call>`. Con 3.153 descargas y un tamano de repositorio de 36,1 GB, esta pensado para desarrolladores que necesitan un modelo de 14B sin las restricciones de contenido del modelo original y con despliegue en hardware de consumo o servidores modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 (clase `Qwen3ForCausalLM`) con 14,77B de parametros y una ventana de contexto de 40.960 tokens. La plantilla de chat es ChatML de Qwen, con soporte de modo de razonamiento (etiquetas think) y de llamadas a funciones mediante etiquetas XML `<tool_call>`. El modelo ha sido modificado mediante la tecnica de "abliteration" sobre el Qwen3-14B original, que elimina o atenua las capas de rechazo del modelo para reducir las restricciones de contenido.

La cuantizacion GGUF ha sido realizada por ggufvault con el metodo i1 (iMatrix), que aplica cuantizacion no lineal compacta sobre los tensores con proteccion de los tensores de salida y embedding en Q8_0. La calibracion emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibracion). Los parametros de muestreo por defecto del modelo base son `temperature=0.6`, `top_p=0.95` y `top_k=20`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (etiquetas think) heredado de Qwen3, con soporte de `reasoning_content` en la plantilla Jinja.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`.
- Razonamiento multi-paso y agentes, con manejo de `tool_response` en la plantilla.
- Generacion de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Razonamiento matematico (el corpus de calibracion incluye GSM8K).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente conversacional local sin restricciones de contenido: el modelo puede gestionar conversaciones multi-turno con hasta 40.960 tokens de contexto, adecuado para usuarios que necesitan respuestas sin filtros de rechazo en entornos privados.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling y la calibracion con instrucciones de codigo permiten integrarlo en flujos de autocompletado o generacion de scripts, ejecutandose en local con llama.cpp u Ollama.
- Agentes autonomos con llamadas a funciones: la plantilla ChatML con `<tool_call>` y `<tools>` permite construir agentes que invocan APIs o herramientas externas en varios pasos.
- Razonamiento matematico asistido: el modo de razonamiento (etiquetas think) y la calibracion con GSM8K lo hacen util para resolver problemas paso a paso en entornos educativos o de analisis.
- Despliegue en estaciones de trabajo con GPU de consumo: al estar cuantizado en IQ4_NL/IQ4_XS, puede ejecutarse en GPUs con 8-12 GB de VRAM, ideal para prototipado y pruebas locales.
- Investigacion sobre alineacion y seguridad: al ser una version abliterated, sirve para estudiar el comportamiento de modelos sin capas de rechazo y comparar con el Qwen3-14B original.
- Chatbot de atencion al cliente en entornos controlados: la ventana de 40K tokens permite mantener contexto de conversaciones largas y documentacion adjunta, siempre que el caso de uso no requiera moderacion estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-10 GB para IQ4_NL/IQ4_XS (14,77B a ~4 bits), 10-12 GB para Q5_K_M, 12-14 GB para Q6_K y 15-16 GB para Q8_0.
- GPU recomendadas: RTX 4090 (24 GB) para todas las cuantizaciones; RTX 3090 (24 GB) equivalente; A100/H100 para despliegue en servidor con mayor throughput.
- Cabe en GPU de consumo: si, en RTX 4070 Ti (12 GB) con IQ4_NL/IQ4_XS; en RTX 3060 (12 GB) con cuantizaciones IQ4; en GPUs de 8 GB solo con cuantizaciones mas agresivas no listadas en esta ficha.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con transformers (tag `transformers`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-14B-uncensored-abliterated-i1-GGUF (este) | 14,77B | 40.960 | other | GGUF (i1) | Version abliterated, cuantizacion iMatrix |
| yyyy614/Qwen3-14B-uncensored-abliterated | 14,77B | 40.960 | other | Pesos completos | Modelo base sin cuantizar |
| ggufvault/Qwen3-14B-uncensored-abliterated-GGUF | 14,77B | 40.960 | other | GGUF (K-quants estandar) | Mismo modelo base, cuantizacion Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen3-14B (original de Alibaba) | 14,77B | 40.960 | no disponible | Pesos completos y GGUF | Modelo original con alineacion estandar |

## Limitaciones y advertencias

- Al ser una version abliterated, el modelo puede generar contenido que el Qwen3-14B original rechazaria; no es adecuado para aplicaciones que requieran moderacion estricta o cumplimiento de politicas de contenido.
- Riesgo de alucinacion presente, como en cualquier modelo de 14B; no se han publicado benchmarks que cuantifiquen su rendimiento.
- La licencia es "other" y no se detallan los terminos; es necesario revisar la licencia del modelo base y del Qwen3 original antes de uso comercial.
- No se dispone de informacion sobre los idiomas soportados ni sobre sesgos conocidos.
- La cuantizacion IQ4_NL/IQ4_XS introduce perdida de precision respecto a los pesos completos; para tareas sensibles se recomienda usar las cuantizaciones Q6_K o Q8_0 del repositorio separado.
- El modelo base tiene 14,77B de parametros, por lo que no cabe en GPUs de 8 GB con cuantizaciones de 4 bits sin offloading a CPU.
- La fecha de creacion (2026-12-15) y actualizacion (2026-12-29) son posteriores a la fecha actual; los metadatos deben tratarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/yyyy614/Qwen3-14B-uncensored-abliterated
- Repositorio de cuantizaciones K-quants estandar: https://huggingface.co/ggufvault/Qwen3-14B-uncensored-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
