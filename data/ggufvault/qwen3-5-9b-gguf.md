# ggufvault/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Qwen/Qwen3.5-9B, publicada por el usuario ggufvault el 15 de diciembre de 2026. El modelo base pertenece a la familia Qwen3.5 de Alibaba y se distribuye para ejecución local en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con soporte de entrada image-text-to-text (visión) mediante archivos mmproj.

Se trata de un modelo de 9.65B parámetros (9.197.093.888 según los metadatos del Hub) con arquitectura `Qwen3_5ForConditionalGeneration`, plantilla de chat ChatML embebida compatible con modo razonamiento y tool calling, y licencia Apache 2.0. Su relevancia radica en que permite desplegar un modelo multimodal de casi 10B en hardware de consumo mediante cuantizaciones estáticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M), calibradas con un corpus híbrido de chat, herramientas, código y chain-of-thought.

El repositorio ocupa 32.8 GB y acumula 4.257 descargas en menos de dos semanas, lo que indica una adopción activa para inferencia local en castellano/inglés y otros idiomas (la model card no detalla el listado de idiomas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 9.65B (9.197.093.888 según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); IQ4_NL, IQ4_XS, IQ3_M disponibles en ggufvault/Qwen3.5-9B-i1-GGUF |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero mmproj para visión) |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. El modelo procesa imágenes y vídeos mediante tokens especiales de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`, `<|vision_end|>`) que la plantilla ChatML maneja de forma nativa; las imágenes no están permitidas en mensajes de sistema, pero sí en mensajes de usuario. El conversor GGUF integra la plantilla de chat (7.756 caracteres, formato ChatML "Thinking-Ready") en `tokenizer.chat_template`, de modo que Ollama y LM Studio aplican el formato correctamente sin configuración adicional.

Esta versión GGUF no reentrena el modelo: es una conversión estática K-Quant de Qwen/Qwen3.5-9B realizada con llama.cpp. La calibración utiliza `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (unos 20.480 tokens de calibración). No se han publicado detalles sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML estándar (`<|im_start|>` / `<|im_end|>`).
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`); los vídeos aparecen contemplados en la plantilla Jinja.
- Modo razonamiento ("Thinking-Ready") mediante bloque de razonamiento, con etiquetas think gestionadas por la plantilla del chat.
- Tool calling / function calling con formato específico `<tool_call>{"name": ..., "arguments": ...}</tool_call>` y definición de herramientas mediante `<tools>`.
- Razonamiento matemático y generación de código (la calibración incluye gsm8k y Python code instructions para preservar estas capacidades tras la cuantización).
- Despliegue local en Ollama, llama.cpp, LM Studio, Jan, Open WebUI y endpoints compatibles con OpenAI.
- Ejecución cuantizada en CPU o GPU consumer, con variantes desde Q4_K_M hasta Q8_0 según el equilibrio calidad/mmemoria deseado.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas o fotos del usuario (por ejemplo, errores en pantalla o documentos) y responder en la misma conversación gracias al pipeline image-text-to-text.
- Automatización de flujos con herramientas: con tool calling nativo y formato `<tool_call>`, se puede integrar en agentes que consulten APIs, ejecuten búsquedas o llamen a funciones locales sin fine-tuning adicional.
- Asistente de programación local: la cuantización calibrada con código Python permite generación y explicación de código en entornos sin conexión, por ejemplo dentro de un IDE vía LM Studio o un daemon de Ollama.
- Procesamiento de documentos escaneados: introducir imágenes de facturas, formularios o tickets y extraer campos estructurados usando la entrada visual más el modo conversacional.
- Razonamiento matemático interactivo: la inclusión de gsm8k en la calibración preserva el razonamiento paso a paso para tutoría o resolución de problemas con etiquetas think activadas.
- Despliegue en estación de trabajo sin GPU de gran tamaño: variantes Q4_K_M y Q5_K_M permiten ejecutar el modelo en un portátil con GPU de 8-12 GB o en CPU con llama.cpp, algo inviable con el modelo en precisión completa (fp16 inferior a 20 GB de pesos).
- Prototipado de agentes de visión en edge: mediante el fichero mmproj, se puede convertir cualquier imagen en entrada multimodal en Jetson o mini-PCs, sirviendo de puerta de entrada a un pipeline RAG con texto e imagen.

## Benchmarks y rendimiento

La model card referencia la figura de benchmarks del modelo base (Qwen/Qwen3.5-9B) pero no incluye cifras transcritas en el README ni comparaciones numéricas con otros modelos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (pesos, sin contar KV cache ni mmproj): Q4_K_M ≈ 5-5,5 GB, Q5_K_M ≈ 6-6,5 GB, Q6_K ≈ 7-7,5 GB, Q8_0 ≈ 9-10 GB. El fichero mmproj añade varios cientos de MB adicionales para visión.
- Contexto y KV cache: no se ha publicado la longitud de contexto, por lo que la VRAM efectiva dependerá del KV cache; conviene presupuestar 1-2 GB extra para contextos moderados.
- GPU recomendadas: RTX 4090/4080, RTX 3080 12 GB, RTX 4070 Ti o A100/H100/L40S para mayor throughput y contexto; en estas GPU Q4_K_M a Q8_0 caben cómodamente con margen.
- Compatibilidad con GPU de consumo: sí. Q4_K_M y Q5_K_M caben en tarjetas de 8-12 GB; Q8_0 requiere alrededor de 12 GB para disponer de margen.
- Opciones de despliegue: llama.cpp (motor de conversión), Ollama, LM Studio, Jan y Open WebUI; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de tipo OpenAI.
- Latencia y throughput: no disponible. Los valores dependen de la GPU, del tamaño de contexto y de la cuantización seleccionada, y no se han publicado mediciones específicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este) | 9.65B | No disponible | Sí (mmproj) | Apache 2.0 | GGUF (Q8_0 a Q4_K_M) | Cuantización estática K-Quant calibrada con corpus híbrido; también existe Qwen3.5-9B-i1-GGUF con iQuants |
| Qwen/Qwen3.5-9B (modelo base) | 9.65B | No disponible | Sí | Apache 2.0 | Safetensors (transformers) | Referencia de calidad sin cuantizar; requiere mayor VRAM |
| ggufvault/Qwen3.5-9B-i1-GGUF | 9.65B | No disponible | Sí | Apache 2.0 | GGUF con iQuants (IQ4_NL, IQ4_XS, IQ3_M) | Misma base, cuantizaciones con iMatrix orientadas a menor huella de memoria |
| Modelos 7-9B equivalentes de otras familias (p. ej. Llama o Mistral) | ~7-9B | No disponible | No disponible | Variable | Variable | No disponible para comparación directa sin datos del modelo base |

Las cifras de rendimiento comparadas no están publicadas en la información disponible; la única referencia es la gráfica del modelo base Qwen/Qwen3.5-9B enlazada desde la model card.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad respecto al modelo base; Q4_K_M es la variante más agresiva de este repositorio y puede degradar tareas de razonamiento o visión frente a Q8_0.
- La model card no detalla la longitud de contexto efectiva ni los idiomas testeados; no conviene asumir soporte en castellano u otros idiomas sin validación propia.
- No se publican cifras numéricas de benchmarks ni comparaciones cuantitativas con otros GGUF; la evaluación del modelo base no se traslada necesariamente a Q4_K_M.
- Sesgos: no se documenta ningún análisis de sesgos ni datasets de evaluación en la información disponible, por lo que los sesgos del modelo base (Alibaba Qwen) se heredan sin mitigación conocida.
- Riesgo de alucinación: presente como en cualquier LLM; el modo razonamiento no elimina alucinaciones y el tool calling puede generar argumentos inválidos si no se valida la salida JSON.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia cubre el uso del modelo; conviene revisar la licencia del modelo base y la del fichero mmproj, que no se detalla de forma explícita.
- El pipeline `image-text-to-text` requiere configurar correctamente el fichero mmproj en el runtime (LM Studio, llama.cpp); sin él, las entradas de imagen no funcionan.
- Los tokens especiales `<|im_start|>` y `<|im_end|>` deben configurarse como stop tokens en el runtime para evitar salidas truncadas o bucles en el diálogo.
- Repositorio recién creado (15 de diciembre de 2026): la comunidad de verificación es escasa (0 likes) y puede haber correcciones pendientes en la plantilla de chat o en la calibración.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base (Base): https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Versión con iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Figura de benchmarks del modelo base: https://qianwen-res.oss-accelerate-overseas.aliyuncs.com/Qwen3.5/Figures/qwen3.5_small_size_score.png
