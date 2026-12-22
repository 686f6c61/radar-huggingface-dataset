# ggufvault/Qwen3.5-9B-abliterated-GGUF

## Resumen

Qwen3.5-9B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo Qwen3.5-9B-abliterated, publicada por ggufvault a partir del modelo base de lukey03, que a su vez deriva de Qwen/Qwen3.5-9B. Se trata de un modelo de generacion de texto de 8,95 mil millones de parametros con arquitectura Qwen3_5ForCausalLM (variante de texto `qwen3_5_text`) y una ventana de contexto maxima de 262.144 tokens.

El paquete ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. La etiqueta "abliterated" indica que el modelo base ha sido modificado para eliminar direcciones de rechazo en el espacio de activaciones, lo que produce un modelo "uncensored" que responde a solicitudes que el modelo original rechazaria.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de 9B con contexto de 256K en hardware de consumo mediante cuantizacion de 4 a 8 bits; por otro, ofrece una alternativa sin filtros de contenido para experimentacion, aunque con implicaciones legales y eticas que deben evaluarse antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal denso de la familia Qwen3.5, identificado como `Qwen3_5ForCausalLM` con variante de texto `qwen3_5_text`. El modelo tiene 8,95B de parametros y soporta una ventana de contexto de 262.144 tokens. La plantilla de chat es ChatML con soporte de modo thinking (etiquetas think), copiada del modelo base lukey03/Qwen3.5-9B-abliterated, y es compatible con `--jinja` en llama.cpp. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. El corpus de calibracion es `bartowski_v6`, descrito como un mix hibrido de chat, herramientas, codigo y chain-of-thought, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Los parametros de calibracion fueron `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibracion. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo original ni sobre el proceso de abliteration aplicado por lukey03.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo thinking (etiquetas think) heredado del modelo base Qwen3.5.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de nombre y argumentos, segun la plantilla documentada.
- Razonamiento multi-paso y chain-of-thought, reforzado por la inclusion de gsm8k en el corpus de calibracion.
- Generacion de codigo, con python_code_instructions en el corpus de calibracion.
- Capacidades multilingues limitadas: la model card declara unicamente ingles (`en`).
- La plantilla Jinja incluye logica para imagenes y video (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), pero el modelo se etiqueta como `qwen3_5_text` y no se declara soporte multimodal efectivo.
- Comportamiento "uncensored" por la abliteration del modelo base.

## Casos de uso

- Asistente conversacional local sin conexion: el modelo puede gestionar dialogos multi-turno con hasta 262.144 tokens de contexto, lo que permite cargar documentacion extensa o historiales largos en una sola sesion sobre hardware de consumo con Q4_K_M.
- Generacion de codigo en local: la inclusion de instrucciones de Python en la calibracion y el soporte de tool calling permiten integrarlo en editores o pipelines de desarrollo que necesiten un modelo ejecutable en una RTX 4090 o inferior.
- Automatizacion de agentes con function calling: la plantilla documenta el formato `<tool_call>` con JSON, adecuado para orquestadores que invocan APIs o herramientas externas en varios pasos.
- Razonamiento matematico y resolucion de problemas: el corpus de calibracion incluye gsm8k y el modo thinking favorece cadenas de razonamiento explicitas para tareas de aritmetica y logica.
- Analisis de documentos largos: la ventana de 256K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas sin trocear el contexto.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve como objeto de estudio para comparar comportamientos con y sin direcciones de rechazo, siempre en entornos controlados.
- Despliegue en estaciones de trabajo con LM Studio u Ollama: los ficheros GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en portatiles con GPU consumer mediante interfaces graficas sin configuracion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (8,95B de parametros): Q8_0 aproximadamente 9,5-10 GB; Q6_K aproximadamente 7,5-8 GB; Q5_K_M aproximadamente 6,5-7 GB; Q4_K_M aproximadamente 5,5-6 GB, mas overhead de contexto KV cache que crece con la ventana utilizada (hasta 262.144 tokens).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para contexto completo de 256K; RTX 4090 (24 GB) para contexto largo con Q4_K_M o Q5_K_M; RTX 3090 (24 GB) equivalente.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con Q4_K_M y contextos moderados; en GPUs de 8-12 GB solo con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo tambien declara compatibilidad con transformers y endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-abliterated-GGUF | 8,95B | 262.144 | apache-2.0 | GGUF (Q8_0 a Q4_K_M) | Version cuantizada del abliterated de lukey03 |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 262.144 | apache-2.0 | safetensors | Modelo base sin cuantizar del que deriva este repo |
| Qwen/Qwen3.5-9B | no disponible | 262.144 | no disponible | safetensors | Modelo original de Qwen, con filtros de seguridad |
| ggufvault/Qwen3.5-9B-abliterated-i1-GGUF | 8,95B | 262.144 | apache-2.0 | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M) | Variante con cuantizacion iMatrix ponderada |

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o inseguro; no es apto para aplicaciones orientadas al publico sin capas adicionales de moderacion.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador; conviene revisar las politicas de uso aceptable aplicables.
- El modelo declara unicamente ingles como idioma soportado; el rendimiento en castellano no esta garantizado ni documentado.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de conocimiento factual y contextos muy largos.
- La cuantizacion Q4_K_M introduce perdida de precision frente a Q8_0; para tareas sensibles conviene usar Q6_K o Q8_0 si la VRAM lo permite.
- El contexto de 262.144 tokens exige una KV cache muy grande; en GPUs consumer el contexto efectivo practico sera mucho menor.
- La plantilla Jinja menciona imagenes y video, pero el modelo es de texto (`qwen3_5_text`); no debe asumirse capacidad multimodal.
- No se han publicado benchmarks del modelo abliterated ni de las cuantizaciones, por lo que el impacto de la abliteration y de la cuantizacion en la calidad no esta medido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante iQuant: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
