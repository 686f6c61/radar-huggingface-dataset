# ggufvault/Qwen3.5-2B-i1-GGUF

## Resumen
`ggufvault/Qwen3.5-2B-i1-GGUF` es un repositorio de cuantizaciones GGUF estáticas generadas con llama.cpp a partir del modelo base `Qwen/Qwen3.5-2B`, un modelo multimodal de 1.942.653.248 parámetros totales (cifra de los metadatos del Hub; la model card indica 2,27B). Lo distribuye el usuario ggufvault dentro de su colección i1-GGUF, orientada a cuantizaciones de baja precisión calculadas con pesos de importancia (iMatrix) y con protección de tensores sensibles.

El paquete incluye ficheros de proyección multimodal (`mmproj`), de modo que el modelo conserva la entrada de imagen y se utiliza en tareas de `image-text-to-text` conversacionales. Las cuantizaciones publicadas en este repo son `IQ4_NL`, `IQ4_XS` e `IQ3_M`; las cuantizaciones K estándar (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se ofrecen en otro repositorio distinto del mismo autor. El repo pesa 4.1 GB y se ha actualizado el 28 de diciembre de 2026.

Su relevancia práctica es que permite ejecutar en local, vía llama.cpp, Ollama, LM Studio, Jan o Open WebUI, un modelo de ~2B con capacidades de visión y plantilla de chat ChatML con soporte de tool calling, sin necesitar GPU de gama alta. La licencia Apache 2.0 facilita el uso comercial sin cláusulas de restricción adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal, incluye proyección de visión mmproj) |
| Parametros totales | 1.942.653.248 según metadatos del Hub; 2,27B según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); las K-quants estándar se distribuyen en otro repo del autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) + mmproj para visión |

Otros datos de la ficha técnica: plantilla de chat ChatML (Qwen, preparada para modo think) copiada de `Qwen/Qwen3.5-2B` con 7.755 caracteres y lista para `--jinja`; tokens de parada EOS `<|im_end|>` y `<|im_start|>`; perfil de cuantización «tensor-protected» (`sota_protect`) con corpus de referencia `bartowski_v6`; corpus de calibración de aproximadamente 20.480 tokens (`--chunks 40 --chunk 512`).

## Arquitectura y entrenamiento
El modelo base pertenece a la familia Qwen3.5 en su variante de ~2B de parámetros, con arquitectura declarada `Qwen3_5ForConditionalGeneration`, es decir, un modelo de generación condicional multimodal que integra codificación de imagen y texto con tokens especiales `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>` en la plantilla de chat. El repositorio documenta que la plantilla admite mensajes estructurados con texto, imagen y vídeo, además de definiciones de herramientas en formato JSON dentro de un bloque `<tools>`.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición de sus datasets ni el uso de RLHF o DPO; la model card de esta cuantización no los detalla. Lo que sí se documenta es el proceso de cuantización: calibración con un corpus híbrido llamado GGUFVault v6 combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, una mezcla estratificada de chat multiturno, llamadas a funciones, razonamiento matemático encadenado y código Python. El perfil `sota_protect` con iMatrix protege tensores sensibles para reducir pérdida de calidad en cuantizaciones bajas como IQ3_M.

## Capacidades
- Generación de texto conversacional en formato ChatML, con soporte de razonamiento previo (plantilla «thinking-ready»).
- Comprensión de imágenes y entradas multimodales (`image-text-to-text`) mediante ficheros `mmproj`; la plantilla también contempla entradas de vídeo.
- Tool calling / function calling nativo, con formato `<tool_call>` y definiciones JSON en `<tools>`.
- Razonamiento multi-paso y encadenado (corpus de calibración incluye CoT y matemáticas de GSM8K).
- Generación y comprensión de código de Python (corpus de calibración con instrucciones de código).
- Despliegue compatible con runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multilingües: no disponibles en la ficha de este repositorio.

## Casos de uso
- Asistente de escritorio con visión en local: usar el paquete IQ4_NL con mmproj para responder preguntas sobre capturas de pantalla o fotografías desde Ollama o LM Studio, sin enviar datos a la nube.
- Automatización de documentación técnica a partir de imágenes: extraer descripciones o campos de diagramas y capturas de pantalla y generar texto estructurado mediante la plantilla ChatML.
- Agentes con llamadas a funciones en entornos domésticos o de prototipado: el modelo soporta tool calling nativo y puede conectarse a APIs locales definidas en `<tools>`, adecuado para asistentes personales de bajo coste.
- Educación en matemáticas y programación: el modelo base y el corpus de calibración incluyen GSM8K y código Python, útil como asistente de apoyo en ejercicios de reasoning y depuración de fragmentos.
- Integración en pipelines de procesamiento de imagen y texto: el formato GGUF + `mmproj` permite cargar el modelo en servidores llama.cpp que combinen OCR/descripción de imagen con respuesta conversacional.
- Chatbot conversacional con soporte de texto, imagen y vídeo en plataformas con WebUI: mediante Open WebUI se puede desplegar el paquete sobre hardware modesto (GPU consumer o CPU) con cuantizaciones IQ3_M/IQ4_XS.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion proporcionada. La model card etiqueta el repo con `eval-results`, pero no incluye tablas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware
- VRAM estimada para inferencia: depende del fichero GGUF elegido y de la longitud de contexto; el repo completo pesa 4.1 GB. Con cuantización IQ3_M probablemente cabe en ~2-3 GB de VRAM o RAM, e IQ4_NL/IQ4_XS alrededor de 2.5-4 GB sin datos exactos publicados.
- GPU recomendadas: no se específican en la model card; por tamaño, modelos consumer con >=6 GB (RTX 3060, RTX 4060, RTX 4070, RTX 4090) y aceleradores de datacenter (A100, H100) son compatibles.
- Cabe en GPUs consumer: sí, previsiblemente cualquier GPU con >=6 GB o incluso en CPU usando llama.cpp con IQ3_M; no hay cifras oficiales de throughput.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (la model card menciona explícitamente estos runtimes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-i1-GGUF (este) | 1.94B (2,27B según card) | no disponible | Sí (imagen, vídeo en plantilla) | Apache 2.0 | GGUF + mmproj |
| Qwen/Qwen3.5-2B (base) | 2,27B | no disponible | Sí | Apache 2.0 | safetensors (repo original) |
| ggufvault/Qwen3.5-2B-GGUF | 2,27B | no disponible | Sí | Apache 2.0 | GGUF K-quants estándar |
| Alternativas ~2B (p. ej. Llama 3.2 3B, Gemma 3 4B) | no disponibles en la información | no disponible | No comparado | no disponible | no disponible |

La única comparación verificable es con el modelo base y con la variante GGUF estándar del mismo autor.

## Limitaciones y advertencias
- No hay datos de rendimiento publicados (benchmarks, MMLU, HumanEval): no se puede comparar cuantitativamente con otras cuantizaciones ni con la versión en fp16 del modelo base.
- Las cuantizaciones i1 de baja precisión (especialmente IQ3_M) pueden introducir degradaciones en tareas de razonamiento matemático o código; la model card no reporta evaluación comparativa.
- La ventana de contexto no está documentada en la información disponible: no se debe asumir un valor concreto.
- Los idiomas soportados no están disponibles en la ficha.
- No se documenta el riesgo de alucinación ni los sesgos del modelo base en la información proporcionada.
- La plantilla admite vídeo, pero el repo `mmproj` solo está documentado para visión; el soporte real de vídeo no está verificado.
- Los parámetros totales difieren entre metadatos del Hub (1.942.653.248) y la model card (2,27B), probablemente porque esta última incluye la proyección de visión.

## Enlaces
- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Base de la familia: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Cuantizaciones K estándar: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
