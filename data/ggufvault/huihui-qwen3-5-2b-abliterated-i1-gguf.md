# ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-i1-GGUF es un repositorio de cuantizaciones GGUF en formato IQ4_XS del modelo huihui-ai/Huihui-Qwen3.5-2B-abliterated, una variante "abliterated" (sin los mecanismos de rechazo habituales) del Qwen3.5-2B de Alibaba. La cuantizacion la realiza el usuario ggufvault mediante llama.cpp con el metodo iMatrix, pensada para despliegue local en Ollama, LM Studio, Jan y Open WebUI.

El modelo base tiene aproximadamente 2.270 millones de parametros segun la model card (1.942.653.248 segun los metadatos del Hub) y emplea la arquitectura Qwen3_5ForConditionalGeneration, que segun las etiquetas del repositorio admite entradas de imagen y texto. El repositorio ocupa 1,4 GB y solo distribuye el perfil IQ4_XS; las cuantizaciones K-quant estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se publican en un repositorio hermano.

Su relevancia practica reside en ofrecer un modelo de ~2B con licencia Apache 2.0, plantilla ChatML compatible con modo de razonamiento (etiquetas think) y soporte de function calling, en un unico archivo GGUF de baja huella de memoria para equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, multimodal imagen-texto segun etiquetas del repo) |
| Parametros totales | 2,27B (model card); 1.942.653.248 en metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (unica publicada en este repo); Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); cuantizacion no lineal IQ* con proteccion Q8_0 en tensores de salida y embedding |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, una familia transformer de Qwen 3.5. El repositorio es una cuantizacion, no un entrenamiento nuevo: deriva de huihui-ai/Huihui-Qwen3.5-2B-abliterated, que a su vez procede de Qwen/Qwen3.5-2B. La variante "abliterated" de huihui-ai elimina o atenua la direccion de rechazo del modelo original; el proceso concreto de abliteracion no se detalla en la informacion disponible.

La cuantizacion IQ4_XS se genero con llama.cpp usando el perfil de calibracion "kaggle_27b_q8" sobre el corpus bartowski_v6, una mezcla hibrida de chat, tool calling, codigo y cadena de pensamiento compuesta por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML con soporte de razonamiento (etiquetas think), de 7.755 caracteres, embebida en el GGUF y compatible con `--jinja`; los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (etiquetas think) segun la plantilla "Thinking-Ready".
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>` en el prompt de sistema.
- Capacidades multimodales imagen-texto y video-texto segun las etiquetas del repositorio y la plantilla Jinja (tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`).
- Entrenamiento/calibracion orientada a matematicas (GSM8K) y codigo Python.
- Comportamiento "uncensored": ausencia o reduccion de rechazos por contenido.
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener dialogos multi-turno con la plantilla ChatML embebida y ejecutarse en Ollama o LM Studio en un portatil con GPU de consumo, gracias al archivo IQ4_XS de baja huella.
- Agente con herramientas en automatizacion domestica o prototipos: el formato `<tool_call>` documentado permite integrarlo en flujos que invocan funciones JSON (por ejemplo, consultas a APIs locales) mediante llama.cpp con `--jinja`.
- Generacion de codigo en entornos de desarrollo locales: la calibracion incluye instrucciones de codigo Python, lo que favorece completado y explicacion de fragmentos en asistentes de IDE offline.
- Razonamiento matematico de apoyo en educacion: el modo de razonamiento y la calibracion con GSM8K lo hacen adecuado para resolver problemas paso a paso en aplicaciones de tutoria sin conexion.
- Analisis de imagenes en aplicaciones de escritorio: la arquitectura condicional y los tokens de vision permiten describir o extraer informacion de imagenes en pipelines locales con Open WebUI.
- Evaluacion de seguridad y red-teaming: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados de investigacion.
- Despliegue en dispositivos con recursos limitados: el tamano de 1,4 GB del repositorio permite ejecutarlo en mini-PC o Raspberry Pi con llama.cpp, algo inviable para modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con IQ4_XS (archivo de ~1,4 GB mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona en RTX 3050, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para un modelo de 2B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-i1-GGUF (este) | ~2,27B | no disponible | Apache 2.0 | GGUF IQ4_XS | Variante abliterated, multimodal segun etiquetas |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | ~2,27B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| Qwen/Qwen3.5-2B | ~2B | no disponible | Apache 2.0 | no disponible | Modelo original con mecanismos de rechazo |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF | ~2,27B | no disponible | Apache 2.0 | GGUF K-quants | Mismo modelo con Q8_0, Q6_K, Q5_K_M, Q4_K_M |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo puede generar contenido que el Qwen3.5-2B original rechazaria; no es adecuado para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion propio de un modelo de ~2B, mayor que en modelos de mayor tamano.
- La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- La cuantizacion IQ4_XS introduce perdida de precision frente a los pesos originales; para tareas sensibles conviene usar el repo hermano con K-quants.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin rechazos recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria.
- La model card no detalla el proceso de abliteracion ni los datos de entrenamiento originales de Qwen3.5-2B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio con K-quants: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
