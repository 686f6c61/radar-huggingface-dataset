# ggufvault/Qwen3.5-9B-i1-GGUF

## Resumen

Qwen3.5-9B-i1-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen/Qwen3.5-9B, publicada por el usuario ggufvault. El repositorio ofrece pesos en cuantizaciones IQ4_NL e IQ4_XS generadas con llama.cpp mediante cuantizacion ponderada por matriz de importancia (imatrix), pensadas para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El modelo base es un modelo conversacional multimodal de ~9,65B parametros con arquitectura `Qwen3_5ForConditionalGeneration`, capaz de procesar texto e imagenes (etiqueta `image-text-to-text`) y con soporte de plantilla ChatML preparada para modo thinking y tool calling.

La relevancia de esta ficha radica en que permite ejecutar un modelo de casi 10B parametros con capacidades de vision y function calling en hardware de consumo, a cambio de una perdida de precision controlada mediante cuantizacion de 4 bits. El repositorio incluye el fichero de calibracion `imatrix.dat` para reproducibilidad y una plantilla Jinja2 embebida en el GGUF que gestiona mensajes con imagenes, videos, herramientas y etiquetas think.

No se dispone de informacion detallada sobre el entrenamiento del modelo base en la informacion proporcionada; los datos de arquitectura, contexto y benchmarks se limitan a lo que aparece en los metadatos y la model card de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, texto + imagen/video) |
| Parametros totales | 9,65B (9.197.093.888 segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (imatrix); Q8_0, Q6_K, Q5_K_M y Q4_K_M disponibles en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con plantilla Jinja2 embebida en `tokenizer.chat_template`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que acepta texto, imagenes y videos como entrada, segun se deduce de la plantilla de chat embebida (que define tokens especiales `vision_start`, `image_pad`, `video_pad` y `vision_end`). El repositorio cuantizado no modifica la arquitectura, solo los pesos, aplicando cuantizacion ponderada por matriz de importancia (imatrix) con proteccion de tensores criticos (`sota_protect`) para preservar las capas mas sensibles a la cuantizacion.

La calibracion se realizo con el corpus `bartowski_v6`, descrito como una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico con chain-of-thought y fragmentos de codigo. La composicion incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset original ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Procesamiento de imagenes y videos como entrada (etiqueta `image-text-to-text` y tokens de vision en la plantilla).
- Soporte de tool calling y function calling mediante bloques `<tool_call>` con argumentos JSON.
- Modo thinking (razonamiento extendido) mediante etiquetas think, segun indica la plantilla "Thinking-Ready".
- Razonamiento matematico y resolucion de problemas, evidenciado por la inclusion de GSM8K en el corpus de calibracion.
- Generacion de codigo, con instrucciones de Python incluidas en la calibracion.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).
- Compatibilidad con endpoints y despliegue local via llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con system prompt personalizado y tool calling para consultar bases de datos o sistemas de ticketing, ejecutandose en local con Ollama o llama.cpp.
- Asistente de codigo en IDE local: con cuantizacion IQ4_XS (~5-6 GB en disco) puede integrarse en extensiones tipo Continue o LM Studio para autocompletado y generacion de funciones Python, aprovechando el entrenamiento en instrucciones de codigo.
- Analisis de imagenes en entornos con privacidad: la capacidad image-text-to-text permite describir capturas, diagramas o documentos escaneados sin enviar datos a la nube, usando los tokens de vision de la plantilla.
- Agentes autonomos con function calling: la plantilla soporta bloques `<tool_call>` con JSON, lo que permite construir agentes que invocan APIs externas en pipelines multi-paso.
- Razonamiento matematico asistido: el modo thinking y la calibracion con GSM8K lo hacen adecuado para tutoria o resolucion de problemas paso a paso en entornos educativos offline.
- Prototipado rapido de aplicaciones conversacionales: al estar disponible en GGUF con plantilla Jinja2 lista para `--jinja`, se puede desplegar en Open WebUI o Jan sin infraestructura GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `imatrix.dat` y etiqueta `eval-results`, util para investigadores que comparan IQ4_NL frente a IQ4_XS o frente a K-quants estandar.

## Benchmarks y rendimiento

La model card referencia una imagen de resultados del modelo base Qwen/Qwen3.5-9B (`qwen3.5_small_size_score.png`), pero no se incluyen cifras numericas en el texto proporcionado. No se han publicado resultados de benchmarks numericos en la informacion disponible para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para IQ4_XS y 5,5-6,5 GB para IQ4_NL, segun el tamano del repositorio (13 GB total, que incluye multiples ficheros de cuantizacion).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput; el modelo cabe en GPUs de consumo con 8 GB o mas.
- Cabe en consumer GPU: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB, RTX 4070 en adelante).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI. Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-i1-GGUF (este) | 9,65B | no disponible | apache-2.0 | GGUF IQ4 | Cuantizacion imatrix, multimodal, tool calling |
| Qwen3.5-9B (original) | 9,65B | no disponible | apache-2.0 | safetensors | Pesos completos en BF16/FP16, mayor VRAM |
| ggufvault/Qwen3.5-9B-GGUF | 9,65B | no disponible | apache-2.0 | GGUF K-quants | Mismo modelo base, cuantizaciones Q8_0 a Q4_K_M |

No se dispone de datos de benchmarks comparativos numericos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits (IQ4_NL, IQ4_XS) introduce perdida de precision frente al modelo original; para tareas sensibles conviene validar frente a Q8_0 o pesos completos.
- No se especifican sesgos conocidos ni limitaciones de idioma en la informacion disponible; se recomienda revisar la model card del modelo base Qwen/Qwen3.5-9B.
- Riesgo de alucinacion inherente a modelos de ~9B parametros, especialmente en contextos largos o tareas de conocimiento factual.
- La longitud de contexto no esta documentada en esta ficha; debe consultarse la model card del modelo base antes de usarlo en produccion.
- La licencia apache-2.0 permite uso comercial, pero las condiciones exactas (atribucion, avisos) deben verificarse en el repositorio del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validacion de las cuantizaciones.
- La plantilla de chat embebida es extensa (7.756 caracteres) y requiere `--jinja` en llama.cpp para funcionar correctamente con imagenes, videos y tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base (lineage): https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Fichero de calibracion imatrix: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF/resolve/main/imatrix.dat
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
