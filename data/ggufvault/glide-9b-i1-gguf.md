# ggufvault/GLiDE-9B-i1-GGUF

## Resumen

GLiDE-9B-i1-GGUF es un repositorio de pesos cuantizados en formato GGUF del modelo GLiDE-9B, publicado por el usuario ggufvault y derivado del modelo base fastino/GLiDE-9B. Se trata de una distribución orientada al despliegue local, no de un modelo entrenado desde cero: las cuantizaciones se han generado con llama.cpp mediante cuantización no lineal del tipo IQ (IQ4_NL e IQ4_XS) con protección de tensores de salida y de embeddings en Q8_0.

El modelo subyacente declara una arquitectura Qwen3_5ForCausalLM (etiqueta qwen3_5_text), 7,94 mil millones de parámetros según la model card y 8.953.803.264 parámetros en los metadatos del Hub, con una ventana de contexto máxima de 262.144 tokens. Las etiquetas del repositorio lo describen además como decision-model y classification, junto a las habituales de conversación y generación de texto, lo que apunta a un uso mixto entre generación conversacional y toma de decisiones estructurada.

Su relevancia es práctica: el repositorio empaqueta en un solo lugar variantes IQ4 de bajo peso con una plantilla de chat ChatML lista para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, y un corpus de calibración orientado a chat multi-turno, tool calling, razonamiento matemático y código. La licencia declarada es "other", sin detalle de términos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (etiqueta qwen3_5_text) |
| Parametros totales | 7,94B (model card); 8.953.803.264 segun metadatos del Hub |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL e IQ4_XS con proteccion de tensores de salida y embeddings en Q8_0 (perfil sota_protect) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (repositorio de 12,8 GB en total) |

Otros datos tecnicos: plantilla de chat ChatML (Qwen / Thinking-Ready) copiada de fastino/GLiDE-9B, de 8.952 caracteres y compatible con `--jinja`; tokens de parada `<|im_end|>` y `<|im_start|>`; pipeline text-generation; libreria declarada transformers.

## Arquitectura y entrenamiento

La model card identifica el modelo base como Qwen3_5ForCausalLM con nombre interno qwen3_5_text, lo que corresponde a una arquitectura transformer causal de la familia Qwen 3.5 orientada a texto. La plantilla Jinja embebida incluye marcadores de vision (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`) y lógica para contar imagenes y videos, aunque el perfil de esta ficha se presenta como modelo de texto; la disponibilidad real de capacidades multimodales en este checkpoint no se documenta en la informacion disponible.

No hay datos publicados sobre número de tokens de entrenamiento, composición del dataset de preentrenamiento ni uso de RLHF, DPO o refuerzo en el modelo base. Lo que sí se documenta es el proceso de cuantizacion: llama.cpp con cuantizacion IQ (IQ4_NL e IQ4_XS), aplicación de iMatrix (imatrix) y un perfil de proteccion de tensores denominado sota_protect. El corpus de calibracion es bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de estratificar multi-turno, function calling, razonamiento matemático y fragmentos de código.

La plantilla de chat expone un parametro `reasoning_effort` con valores admitidos xhigh (por defecto), medium y low, además de `enable_thinking`, lo que indica un modo de razonamiento configurable con distintos niveles de esfuerzo.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 262.144 tokens.
- Tool calling / function calling mediante el bloque de herramientas y `<tool_call>` en la plantilla ChatML.
- Modo de razonamiento configurable (`reasoning_effort`: xhigh, medium, low) y activacion o desactivacion de thinking.
- Aplicaciones de clasificacion y toma de decisiones, segun las etiquetas decision-model y classification del repositorio.
- Rendimiento esperado en matematicas y código derivado del corpus de calibracion (GSM8K, instrucciones de Python de alpaca); no hay evaluaciones publicadas que lo confirmen.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision/audio: la plantilla incluye marcadores visuales, pero no se documenta soporte efectivo en este repositorio.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con recuperación de historial largo apoyada en la ventana de 262.144 tokens, desplegable en local con Ollama o llama.cpp sin salida a la nube.
- Orquestación de agentes y function calling: uso en un bucle de agente que llama a APIs a través de `<tools>` y `<tool_call>`, con la plantilla ChatML ya embebida en el GGUF y soporte `--jinja` en llama.cpp.
- Asistente de código en estación de trabajo: generación y revisión de fragmentos en un entorno local con GPU de consumo, aprovechando una cuantización IQ4 de aproximadamente 4-5 GB de pesos frente a los ~16 GB en bf16.
- Clasificación y enrutado de solicitudes: aplicación como decision-model para etiquetar tickets, correos o consultas y derivarlos a colas o respuestas plantilla.
- Razonamiento matemático asistido en entornos sin conexión: el modo de razonamiento y el calibrado con GSM8K permiten resolver problemas paso a paso en un portátil con GPU.
- Despliegue en entornos air-gapped o con requisitos de soberanía del dato: el formato GGUF permite copiar un único archivo a una máquina aislada y servirlo con llama-server o LM Studio, sin dependencias externas.
- Evaluación comparativa de cuantizaciones: uso de la variante IQ4 frente a los K-quants estándar publicados en ggufvault/GLiDE-9B-GGUF para medir degradación de calidad en tareas de chat y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el corpus de calibracion (bartowski_v6 y sus componentes) y no incluye puntuaciones de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: los IQ4 de un modelo de ~8B ocupan del orden de 4-5 GB de pesos; con clave-valor y overhead de runtime, alrededor de 5-6 GB para contextos moderados. A 262.144 tokens la caché KV crece en varios GB adicionales y probablemente exija cuantización de KV y offload.
- GPU recomendadas: A100 80 GB o H100 para contexto máximo; A100 40 GB o L40S para contextos largos con margen; RTX 4090 de 24 GB para contextos muy amplios.
- GPU de consumo: cabe con holgura en RTX 4090 (24 GB), RTX 4080, RTX 4070 Ti y similares de 12-16 GB; en tarjetas de 8 GB resulta ajustado y puede requerir offload parcial a RAM o contextos reducidos.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio, Jan, Open WebUI; el repo se anuncia como compatible con el endpoint de transformers para algunas herramientas, aunque el formato es GGUF.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/GLiDE-9B-i1-GGUF | 7,94B (8,95B en metadatos) | 262.144 tokens | GGUF IQ4_NL / IQ4_XS | other | Calibrado con bartowski_v6; pensado para llama.cpp y Ollama |
| ggufvault/GLiDE-9B-GGUF | 7,94B | 262.144 tokens | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Mismo modelo base, K-quants estáticos, mayor peso |
| fastino/GLiDE-9B | 7,94B | 262.144 tokens | Transformers (pesos completos) | other | Modelo base; como referencia de calidad sin cuantizar |
| Modelos Qwen3.5 de tamano análogo | no disponible | no disponible | safetensors / GGUF | no disponible | No se dispone de datos verificados en esta busqueda |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos en la informacion disponible, por lo que el uso comercial debe aclararse revisando el repositorio base fastino/GLiDE-9B antes de producción.
- Al ser una cuantización a 4 bits con IQ4_NL e IQ4_XS, cabe degradación frente a los pesos completos, especialmente en tareas de razonamiento largo y tool calling; conviene validar con la propia suite antes de desplegar.
- Riesgo de alucinación inherente a modelos de este tamano; no hay evaluaciones publicadas de fidelidad ni de tasa de alucinación.
- Idiomas soportados no verificables: si el modelo base no cubre otros idiomas además del inglés, la calidad de las respuestas en castellano podría ser inferior.
- La ventana de 262.144 tokens no es gratuita en memoria: en 4 bits, el coste de la caché KV puede dominar el presupuesto de VRAM y exigir limitar el contexto.
- La plantilla incluye lógica de imágenes y videos; no asumir capacidades de visión sin verificar el checkpoint base.
- Repositorio con pocos likes y creado recientemente (27 de diciembre de 2026); la confiabilidad de la cuantización debe verificarse con pruebas propias.
- No se documenta el uso de imatrix para cada variante concreta más allá de la etiqueta general del perfil.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/GLiDE-9B-i1-GGUF
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/GLiDE-9B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibración citados: teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (en Hugging Face)
