# ggufvault/caption_grounding_2B-i1-GGUF

## Resumen
`ggufvault/caption_grounding_2B-i1-GGUF` es una version cuantizada en formato GGUF del modelo `ostris/caption_grounding_2B`, un modelo multimodal de captioning y grounding (descripcion de imagenes con localizacion de objetos) construido sobre la arquitectura Qwen3.5 de 2B parametros. Lo publica `ggufvault`, que aplica cuantizacion IQ4_XS con calibracion basada en iMatrix, orientada a preservar los tensores de entrada/salida con Q8_0.

El proposito principal de estos pesos es ejecutar el modelo en local con llama.cpp, Ollama, LM Studio, Jan o Open WebUI, reduciendo el peso del repositorio a 1,4 GB totales y manteniendo el formato de chat ChatML de Qwen (con soporte de thinking y tool calling). El modelo original ee util para tareas de image-text-to-text y grounding con generation pura de texto cuando se alimenta mediante templates que incluyen tokens de imagen (`<|vision_start|><|image_pad|><|vision_end|>`).

El repositorio lleva 1.887 descargas y fue actualizado el 29 de diciembre de 2026. Al ser una cuantizacion, no introduce capacidades nuevas respecto al modelo base; aporta, sin embargo, un artefacto de despliegue practico para entornos con VRAM limitada (inferior a 3 GB para pesos IQ4_XS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.942.653.248 (metadatos Hub); la model card declara 2,27B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix, perfil `kaggle_27b_q8`, proteccion de tensores Q8_0); quants K estaticos (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en `ggufvault/caption_grounding_2B-GGUF` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pipeline `text-generation`, tags `image-text-to-text` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura `Qwen3_5ForConditionalGeneration`, la variante condicional multi-modal de la familia Qwen3.5 (2B). Segun la plantilla Jinja embebida, la arquitectura admite entradas de texto, imagen y video, con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`, y una plantilla de chat ChatML de Qwen (7.755 caracteres, compatible con `--jinja` en llama.cpp).

No se publican detalles sobre la composicion del dataset de entrenamiento original, horas de computo ni si hubo fases de RLHF o DPO. La model card de esta cuantizacion solo informa sobre el proceso de cuantizacion: IQ4_XS con calibracion iMatrix sobre el corpus `bartowski_v6` (mezcla de `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), disenada para cubrir chat multi-turno, tool calling, CoT matematico y codigo.

## Capacidades
- Captioning de imagenes: genera descripciones textuales de imagenes recibidas como entrada.
- Grounding / object detection semantico: tareas de localizacion de objetos y conceptos en imagenes segun los tags `grounding` y `object-detection`.
- Generacion de texto y conversacion multi-turno con plantilla ChatML de Qwen.
- Soporte de tool calling / function calling segun la plantilla Jinja y `<tools>` en el prompt.
- Compatibilidad con thinking mode (la chat template se declara "Thinking-Ready"; las etiquetas think se delegan al modelo base).
- Capacidades multilingues: no documentadas en la informacion disponible.
- Procesamiento de video en la plantilla (token `<|video_pad|>`), aunque la cuantizacion se distribuye con pipeline `text-generation`.
- Ejecutable en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso
- Etiquetado automatico de datasets de imagen: pasar cada imagen junto a una instruccion de captioning y almacenar las descripciones generadas para construir corpus de entrenamiento o validacion. Aprovecha el bajo coste por inferencia del modelo de 2B en cuantizacion IQ4_XS.
- Grounding semantico en pipelines de vision: localizar objetos o regiones (por ejemplo, "persona con casco") en flujos de videovigilancia o analisis de retail, usando el modulo de grounding como capa de reetiquetado sobre un detector base.
- Asistente multimodal en escritorio con LM Studio o Ollama: ofrecer a usuarios finales un copiloto local que describa capturas, extraiga texto de escenas y responda consultas contextuales sobre imagenes sin enviar datos a la nube.
- Aplicacion accesible para personas con discapacidad visual: generar descripciones en tiempo real de imagenes capturadas por webcam o movil, integrandose con llama.cpp en dispositivos con 4-8 GB de VRAM.
- Moderacion de contenido visual: usar el modelo como clasificador-generador de descripciones que alimenta reglas de politica (por ejemplo, deteccion de objetos no permitidos) en un sistema de moderacion.
- Extraccion estructurada en formularios: proceso de documentos escaneados con prompt + tool calling, donde el modelo emite llamadas a funciones con campos extraidos (factura, ticket, informe).
- Chat multimodal con herramientas: asistente que decide llamar a APIs (busqueda, calculo, OCR) segun lo que vea en la imagen, aprovechando la compatibilidad de la chat template con `<tools>`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card detalla la composicion del corpus de calibracion (Bartowski v5, OpenHermes-2.5, GSM8K, Python code instructions), pero no reporta metricas (MMLU, HumanEval, GSM8K, captions, grounding IoU, etc.) ni compara con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: en torno a 1,4-2 GB con IQ4_XS (el repositorio tiene 1,4 GB); entre 4 y 6 GB con cabeceras de contexto prolongado y buffers de vision.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090); A100/H100 no son necesarias para un modelo de 2B.
- Cabe en GPU consumer: si, incluida RTX 3050 8 GB, RTX 2060 6 GB o Apple Silicon a partir de M1 8 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla Jinja requiere el flag `--jinja` en llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor no aporta mediciones.
- La cuantizacion IQ4_XS puede no ser compatible con todos los backends; verificar soporte en la version de llama.cpp o Ollama desplegada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/caption_grounding_2B-i1-GGUF | 1,94-2,27B | no disponible | apache-2.0 | GGUF (IQ4_XS) | Cuantizacion iMatrix, calibrada con bartowski_v6 |
| ostris/caption_grounding_2B | aprox. 2B (base Qwen3.5-2B) | no disponible | apache-2.0 (heredada) | safetensors (transformers) | Modelo base original; mejor precision, mayor VRAM |
| ggufvault/caption_grounding_2B-GGUF | aprox. 2B | no disponible | apache-2.0 | GGUF (Q8_0/Q6_K/Q5_K_M/Q4_K_M) | Variante con quants K estaticos, sin iMatrix |
| Qwen/Qwen3.5-2B | 2B | no disponible | apache-2.0 (segun ficha) | safetensors | Modelo de texto puro, no grounding |

No se dispone de modelos de grounding alternativos equivalentes en la informacion proporcionada; para compararlos en benchmarks seria necesario consultar el repositorio de `ostris/caption_grounding_2B` y las fichas de modelos como Florence-2 u otros especializados.

## Limitaciones y advertencias
- Al ser una cuantizacion IQ4_XS, puede haber perdida de precision en tareas de grounding (localizacion fina de objetos) frente al modelo original en safetensors; no se han publicado evaluaciones que cuantifiquen esta perdida.
- El pipeline de Hugging Face figura como `text-generation` pese a la naturaleza multimodal: es necesario usar una plantilla que inserte los tokens de vision (`<|vision_start|><|image_pad|><|vision_end|>`) para obtener salidas relevantes.
- Idiomas soportados no documentados: no hay garantia de buen rendimiento en castellano.
- Longitud de contexto no disponible: no se recomienda asumir ventanas superiores a las del modelo base sin verificarlo.
- Riesgo de alucinacion inherente a modelos de 2B: descripciones plausibles pero incorrectas en imagenes ambiguas, especialmente en cuantizacion agresiva.
- El repositorio no incluye informacion de sesgos demograficos ni evaluaciones de seguridad; requerira filtros adicionales en produccion.
- Licencia Apache 2.0: uso comercial permitido con atribucion; revisar las condiciones del modelo base `ostris/caption_grounding_2B` por si anaden restricciones adicionales.
- Los archivos son de terceros (ggufvault): no son oficiales del autor original; conviene verificar hash y procedencia antes de desplegarlos.
- La compatibilidad de IQ4_XS depende de la version de llama.cpp; versiones antiguas pueden rechazar el archivo o degradar la calidad.

## Enlaces
- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/ggufvault/caption_grounding_2B-i1-GGUF
- Modelo base: https://huggingface.co/ostris/caption_grounding_2B
- Linea base Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante con quants K estaticos: https://huggingface.co/ggufvault/caption_grounding_2B-GGUF
- Perfil de autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
