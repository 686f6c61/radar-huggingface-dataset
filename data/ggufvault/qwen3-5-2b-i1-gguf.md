# ggufvault/Qwen3.5-2B-i1-GGUF

## Resumen

Qwen3.5-2B-i1-GGUF es una cuantización GGUF del modelo multimodal Qwen3.5-2B, publicada por el usuario ggufvault. Se trata de una variante cuantizada con la técnica iMatrix (perfil de cuantización protegido por tensores, corpus de calibración `bartowski_v6`) generada con llama.cpp, pensada para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base, Qwen/Qwen3.5-2B, es un modelo de 2,27 mil millones de parámetros con arquitectura `Qwen3_5ForConditionalGeneration` orientado a tareas image-text-to-text (visión y lenguaje), con plantilla de chat ChatML compatible con modo de razonamiento (etiquetas think) y soporte de tool calling. Esta cuantización reduce el peso a un repositorio de 4,1 GB con ficheros IQ4_NL, IQ4_XS e IQ3_M, lo que permite ejecutarlo en hardware de consumo.

Su relevancia radica en ofrecer un modelo multimodal pequeño y de licencia Apache 2.0 con cuantizaciones de baja precisión optimizadas mediante iMatrix, lo que facilita su uso en entornos con VRAM limitada sin renunciar a capacidades de visión y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (multimodal image-text-to-text) |
| Parametros totales | 2,27B (metadatos del Hub: 1.942.653.248 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); K-Quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para visión |
| Tamano del repositorio | 4,1 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal que procesa entradas de texto e imagen (pipeline image-text-to-text). La cuantización se ha realizado con llama.cpp mediante iMatrix, un método que protege ciertos tensores durante la cuantización para reducir la pérdida de calidad en precisiones bajas (IQ4_NL, IQ4_XS, IQ3_M). Se incluye un fichero `mmproj` para el codificador visual.

El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se calibró con `--chunks 40` y `--chunk 512`, aproximadamente 20.480 tokens de calibración, cubriendo chat multi-turno, function/tool calling, razonamiento matemático y código. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML.
- Comprensión de imágenes (image-text-to-text) mediante el codificador visual incluido en `mmproj`.
- Modo de razonamiento (etiquetas think) según la plantilla "Thinking-Ready".
- Soporte de tool calling / function calling con formato `<tool_call>` y bloque `<tools>`.
- Razonamiento matemático y generación de código (el corpus de calibración incluye GSM8K y código Python).
- Capacidades multilingües: no disponible en la información proporcionada.
- Compatible con endpoints y despliegue en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local multimodal: el modelo puede responder preguntas sobre imágenes en un portátil o equipo de sobremesa con GPU de consumo, gracias a las cuantizaciones IQ4/IQ3 y a un tamaño de repositorio de 4,1 GB.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con plantilla ChatML y soporte de tool calling para consultar sistemas externos (pedidos, estado de cuenta) mediante function calling.
- Automatización de tareas de visión en el borde: clasificación y descripción de imágenes en entornos sin conexión, usando el fichero `mmproj` con llama.cpp u Ollama.
- Generación de código asistida en local: el modelo se ha calibrado con instrucciones de código Python y puede integrarse en editores o pipelines de desarrollo para autocompletado y explicación de código.
- Razonamiento matemático paso a paso: el modo de razonamiento (etiquetas think) permite resolver problemas aritméticos y de lógica en aplicaciones educativas o de validación.
- Agentes de un solo paso con herramientas: el formato `<tool_call>` permite construir agentes ligeros que invocan APIs o funciones locales en flujos automatizados.
- Prototipado rápido de aplicaciones multimodal: al ser Apache 2.0 y ejecutable con llama.cpp, sirve para validar ideas de producto antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con cuantización IQ4_NL/IQ4_XS, el peso ronda los 1,2-1,4 GB; con IQ3_M, por debajo de 1,2 GB. A ello hay que sumar el `mmproj` y la caché KV, por lo que se estima un uso total de 2-3 GB de VRAM para contexto moderado (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter (A100, H100) funcionan sin problema.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más, e incluso en modo CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints según los tags del Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-i1-GGUF (este) | 2,27B | no disponible | Sí (visión) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-2B (base) | 2,27B | no disponible | Sí (visión) | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen3.5-2B-GGUF (K-Quants estándar) | 2,27B | no disponible | Sí (visión) | Apache 2.0 | GGUF en Hugging Face (mismo autor) |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos competidores de tamaño similar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: propio de modelos de 2B parámetros; conviene validar salidas en aplicaciones críticas.
- La cuantización IQ3_M introduce mayor pérdida de precisión que IQ4_NL o IQ4_XS; para tareas sensibles se recomienda usar las variantes de 4 bits o los K-Quants estándar.
- Longitud de contexto e idiomas soportados no están documentados en la ficha; verificar en la model card del modelo base antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero se recomienda revisar los términos del modelo base.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; se trata de una cuantización de terceros, no oficial de Qwen, por lo que la calidad debe validarse empíricamente.
- La plantilla de chat incluye manejo de imágenes y vídeos, pero no se documenta el soporte real de vídeo en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Linaje del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Cuantizaciones K-Quants estándar: https://huggingface.co/ggufvault/Qwen3.5-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
