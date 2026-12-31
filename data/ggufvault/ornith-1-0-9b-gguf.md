# ggufvault/Ornith-1.0-9B-GGUF

## Resumen

Ornith-1.0-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Ornith-1.0-9B, publicado por el usuario ggufvault y derivado de ornith-ai/Ornith-1.0-9B. Resuelve el problema de desplegar un modelo vision-lenguaje de ~9.000 millones de parametros en entornos locales, permitiendo su ejecucion con llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin necesidad de GPU de datacenter.

El repositorio ofrece cuantizaciones estaticas K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj necesario para el procesamiento de imagenes. La arquitectura declarada es Qwen3_5ForConditionalGeneration, con 8.953.803.264 parametros segun los metadatos del Hub, y plantilla de chat ChatML lista para modo razonamiento (etiquetas think) y function calling.

Su relevancia actual radica en que permite inferencia multimodal en hardware de consumo con cuantizaciones de 4 a 8 bits, bajo licencia MIT, y con soporte de plantilla Jinja con `--jinja` en llama.cpp. El repositorio tiene 2.633 descargas y fue actualizado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con mmproj para vision |
| Modelo base | ornith-ai/Ornith-1.0-9B |
| Tamano del repositorio | 32,0 GB |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de tipo image-text-to-text que incorpora un proyector de vision (mmproj en los ficheros GGUF) y emplea una plantilla de chat ChatML con soporte de imagenes y videos mediante los tokens especiales de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`). La plantilla Jinja embebida en el GGUF gestiona contenido multimodal, conteo de imagenes y videos, y function calling con el formato `<tool_call>`/`<function>`.

La cuantizacion se realizo con llama.cpp mediante cuantizacion estatica y un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, con mezcla de chat, herramientas, codigo y cadena de pensamiento). La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con parametros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion original del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Comprension de imagenes (image-text-to-text) mediante proyector de vision mmproj.
- Soporte de video en la plantilla de chat (tokens `<|video_pad|>`).
- Modo de razonamiento (thinking-ready) con etiquetas think en la plantilla de chat.
- Tool calling y function calling con formato `<tool_call>` y parametros estructurados.
- Generacion de codigo, reforzada por la inclusion de python_code_instructions en la calibracion.
- Razonamiento matematico, reforzado por gsm8k en la calibracion.
- Compatibilidad con endpoints y con el ecosistema transformers/llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto en conversaciones multi-turno, usando la plantilla ChatML con soporte de imagenes. Adecuado por su tamano de 9B, que permite despliegue local con baja latencia.
- Extraccion de informacion de documentos escaneados: dado un ticket, factura o formulario en imagen, el modelo genera texto estructurado combinando vision y generacion de texto, con cuantizacion Q4_K_M para caber en GPU de consumo.
- Asistentes de codigo en IDE: el soporte de function calling y la calibracion con instrucciones de codigo Python permiten integrarlo en herramientas de autocompletado o generacion de codigo con llamadas a herramientas.
- Agentes automatizados con acceso a herramientas: la plantilla Jinja incluye formato de `<tool_call>` con parametros, lo que permite orquestar llamadas a APIs en flujos multi-paso.
- Analisis de imagenes medicas o tecnicas en entornos con privacidad: al ejecutarse con llama.cpp u Ollama de forma local, los datos no salen del dispositivo, lo que es adecuado para entornos regulados.
- Educacion y resolucion de problemas matematicos: la inclusion de GSM8K en la calibracion y el modo thinking permiten generar explicaciones paso a paso para problemas aritmeticos.
- Prototipado rapido de aplicaciones multimodales: la disponibilidad de cuantizaciones Q4_K_M a Q8_0 permite probar en RTX 4090 o incluso en CPU con llama.cpp antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. El repositorio incluye el tag `eval-results`, pero la model card no presenta tablas numericas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (9B parametros, incluyendo proyector de vision):
  - Q8_0: aproximadamente 10-11 GB de VRAM.
  - Q6_K: aproximadamente 8-9 GB de VRAM.
  - Q5_K_M: aproximadamente 7-8 GB de VRAM.
  - Q4_K_M: aproximadamente 6-7 GB de VRAM.
- GPU recomendadas: NVIDIA A100 40GB o H100 para maximo throughput; RTX 4090 (24 GB) para Q8_0 sin problemas; RTX 3090/4080 (16-24 GB) para Q6_K y Q5_K_M; RTX 4070/3080 (10-12 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090, 4080, 3090, 3080 y 4070 con cuantizaciones Q4_K_M a Q6_K. En GPUs de 8 GB puede requerir Q4_K_M con offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien compatible con transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables explicitamente mencionados en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura Qwen3_5ForConditionalGeneration con la familia Qwen3.5, pero no hay datos publicados que permitan una comparativa cuantitativa fiable con alternativas como Qwen2.5-VL-7B o Llama-3.2-11B-Vision.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B-GGUF | 8,95B | No disponible | MIT | Hugging Face (GGUF) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al derivar de un modelo base no auditado publicamente, pueden existir sesgos heredados del entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo de 9B, puede producir contenido plausible pero incorrecto, especialmente en tareas de vision o matematicas sin verificacion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada; los idiomas soportados no estan documentados, por lo que no se garantiza un rendimiento multilingue fuera del ingles.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo base podria tener terminos adicionales no reflejados en este repositorio.
- Caveats para produccion: la cuantizacion introduce perdida de precision respecto al modelo original en BF16/FP16; se recomienda validar en el dominio concreto antes de desplegar. El repositorio incluye solo cuantizaciones estaticas K-Quants; las variantes iQuants estan en un repositorio separado.
- El proyector multimodal mmproj debe descargarse y configurarse correctamente en llama.cpp/Ollama para que la vision funcione; sin el, el modelo solo procesa texto.
- No hay informacion sobre el proceso de entrenamiento del modelo base (RLHF, DPO, datos), lo que limita la evaluacion de su robustez.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Ornith-1.0-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.0-9B
- Variantes iQuants: https://huggingface.co/ggufvault/Ornith-1.0-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
