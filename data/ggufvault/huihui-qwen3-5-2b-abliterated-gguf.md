# ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF

## Resumen

Huihui-Qwen3.5-2B-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Huihui-Qwen3.5-2B-abliterated, una variante "abliterated" (sin rechazo) de Qwen3.5-2B, el modelo de visión y lenguaje de 2B parámetros de Alibaba Qwen. La cuantización la publica ggufvault y está diseñada para ejecutarse localmente con llama.cpp, Ollama, LM Studio, Jan o Open WebUI. El pipeline es `image-text-to-text`: acepta imágenes y texto y genera texto.

El modelo resuelve el despliegue de un VLM ligero (≈2B parámetros, arquitectura `Qwen3_5ForConditionalGeneration`) en hardware de consumo, eliminando las barreras de memoria mediante cuantizaciones estáticas K-Quant (Q6_K, Q5_K_M, Q4_K_M) y un proyector multimodal `mmproj` aparte. Su relevancia actual radica en la combinación de tres factores: tamaño reducido, soporte multimodal nativo (visión e imagen-texto) y un ajuste "abliterated" que elimina en gran medida los mecanismos de rechazo del modelo original.

El repositorio ocupa 5,1 GB e incluye archivos GGUF individuales por nivel de cuantización, además de la plantilla de chat ChatML (compatible con modo "thinking" y con tool calling) incrustada en los metadatos del tokenizer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (multimodal visión-lenguaje, transformer; familia Qwen3.5) |
| Parametros totales | 2,27B (metadatos Hub: 1.942.653.248 pesos) |
| Parametros activos | no disponible (no se especifica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estáticas K-Quant); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con `mmproj` para visión); también disponible en safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura es `Qwen3_5ForConditionalGeneration`, un transformer multimodal de la familia Qwen3.5 con codificador de visión y proyector `mmproj` que permite el pipeline `image-text-to-text`. El modelo base Huihui-Qwen3.5-2B-abliterated es una versión "abliterated" obtenida aplicando la técnica de *abliteration* sobre Qwen/Qwen3.5-2B: se identifica la dirección de rechazo en el espacio de activaciones y se proyecta fuera del modelo para reducir la frecuencia de respuestas negativas manteniendo el resto de capacidades.

Sobre el entrenamiento original de Qwen3.5-2B (número de tokens, composición del dataset, si hubo RLHF o DPO) no hay información en la model card disponible. La cuantización se realizó con llama.cpp mediante cuantización estática K-Quant. La calibración (corpus `bartowski_v6` / GGUFVault v6 Hybrid) combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function calling, matemáticas con cadena de pensamiento y código.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla ChatML.
- Comprensión de imágenes: pipeline `image-text-to-text` con codificador de visión y proyector `mmproj` (etiquetas `vision`, `multimodal`, `mmproj`); la plantilla Jinja admite también entradas de vídeo (`video_pad`) aunque no se confirma la capacidad de vídeo en la card.
- Tool calling / function calling con formato `<tool_call>` y plantilla Jinja compatible con `--jinja`.
- Modo "thinking" (etiquetas think) heredado de Qwen3.5, listo en la plantilla de chat.
- Capacidad multilingüe: no disponible (idiomas no confirmados en la info).
- Especialización "abliterated" / uncensored: menor probabilidad de rechazo en peticiones que un modelo alineado rechazaría.
- Compatible con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- **Asistente visual local en escritorio**: ejecutar un VLM de 2B cuantizado (Q4_K_M) en un portátil con GPU de 8 GB para responder preguntas sobre capturas de pantalla, diagramas o fotos sin conexión, gracias al proyector `mmproj` que permite entrada de imagen y texto.
- **Chatbots de atención al cliente en producción con funciones**: la plantilla ChatML y el formato `<tool_call>` permiten integrar el modelo en pipelines que consulten APIs internas (estado de pedidos, tickets) incluso en edge devices.
- **Análisis de documentos escaneados**: extracción de datos de facturas o tickets mediante imagen + prompt de texto y salida estructurada, aprovechando el tamaño reducido para procesamiento en lotes con bajo coste de GPU.
- **Generación y revisión de código en CI/CD**: la calibración incluye `python_code_instructions_18k_alpaca` y el modelo soporta tool calling, lo que facilita su uso como revisor de diffs en pipelines con llama.cpp.
- **Investigación sobre alineación y seguridad**: el ajuste "abliterated" y la escasez de salvaguardas lo hacen útil para estudiar comportamiento sin rechazo en modelos pequeños, comparando frente a Qwen3.5-2B original.
- **Prototipado de agentes multimodales**: junto con Open WebUI y herramientas externas, sirve para validar flujos agente-herramienta con entrada visual (capturas, gráficos) antes de escalar a modelos mayores.
- **Generación de descripciones y alt-text accesible**: a partir de imágenes, generar descripciones textuales en lotes sobre hardware de consumo, gracias a las cuantizaciones Q5_K_M y Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sólo detalla el corpus de calibración (y no los resultados de evaluación) para las cuantizaciones estáticas K-Quant.

## Requisitos de hardware

- VRAM estimada para inferencia (2,27B parámetros):
  - Q8_0: ~2,5–3 GB más overhead del `mmproj` (aprox. 0,3–0,6 GB).
  - Q6_K: ~2,2 GB + `mmproj`.
  - Q5_K_M: ~1,8 GB + `mmproj`.
  - Q4_K_M: ~1,5 GB + `mmproj`.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para Q4_K_M (RTX 3050 4GB, RTX 4060 8GB, RTX 4090 24GB sin problemas); A100/H100 para despliegues con mayor concurrencia o contextos largos.
- Cabe en GPU de consumo: sí, en todas las RTX 30/40 con ≥6 GB; en iGPU o CPU-only es viable con Q4_K_M si se acepta menor throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (compatibles según la card). El repo incluye plantilla Jinja para `--jinja`.
- Latencia y throughput: no disponible (no publicados en la info).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-2B-abliterated-GGUF | 2,27B | no disponible | sí (`mmproj`) | apache-2.0 | Variante abliterated cuantizada por ggufvault |
| Qwen/Qwen3.5-2B | ~2B | no disponible | sí | no indicado | Upstream original alineado (con rechazo) |
| huihui-ai/Huihui-Qwen3.5-2B-abliterated | ~2B | no disponible | sí | no indicado | Base sin cuantizar (safetensors) |
| ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF | ~2B | no disponible | sí | apache-2.0 | Variante IQ (iQuants) más agresiva en cuantización |

Otras alternativas de VLM de 2-3B con cuantización GGUF (p. ej. modelos de la familia Qwen2-VL-2B, SmolVLM-2B) no están documentadas en la información proporcionada; compara siempre con la versión safetensors original y con las iQuants i1 del mismo autor.

## Limitaciones y advertencias

- Es un modelo "abliterated": las salvaguardas de seguridad están reducidas de forma intencional, lo que aumenta el riesgo de salidas inapropiadas; no recomendado en aplicaciones expuestas a usuario final sin filtros externos.
- Riesgo de alucinación inherente a un modelo de 2B, especialmente en tareas de razonamiento complejo o con imágenes ambiguas.
- La cuantización Q4_K_M y Q5_K_M introduce pérdida de precisión frente a los pesos originales; no se han publicado métricas de degradación.
- Idiomas soportados y longitud de contexto no disponibles en la información; no se debe asumir cobertura completa ni ventanas muy grandes.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base proviene de Qwen/Qwen3.5-2B; conviene verificar los términos de la licencia original y del ajuste "abliterated".
- La card no declara perfiles de seguridad; en producción es obligatorio añadir moderación y filtros de salida.
- La plantilla de chat rehúsa contenido de imagen/vídeo en mensajes de sistema (raise_exception); tenerlo en cuenta al diseñar prompts.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-GGUF
- Repositorio iQuants (i1): https://huggingface.co/ggufvault/Huihui-Qwen3.5-2B-abliterated-i1-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
- Upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
