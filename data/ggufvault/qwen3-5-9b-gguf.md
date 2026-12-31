# ggufvault/Qwen3.5-9B-GGUF

## Resumen

Qwen3.5-9B-GGUF es la version cuantizada a formato GGUF del modelo Qwen3.5-9B, una variante multimodal de ~9,65 mil millones de parametros desarrollada por Alibaba (Qwen) y cuantizada por ggufvault. El modelo trabaja en tareas de texto e imagen (pipeline `image-text-to-text`), resolviendo el despliegue local de un modelo conversacional con vision en hardware de consumo.

La relevancia de esta reposicion radica en que ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse con llama.cpp, Ollama, LM Studio y Jan, sin necesidad de infraestructura en la nube. La arquitectura `Qwen3_5ForConditionalGeneration` incluye un proyector multimodal (`mmproj`) y una plantilla de chat ChatML embebida en cada archivo GGUF.

La licencia Apache 2.0 y el respaldo de la familia Qwen3.5 lo convierten en una opcion interesante para proyectos que necesitan capacidades de vision y razonamiento en local con requisitos de privacidad o coste controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con proyector de vision) |
| Parametros totales | 9,65B (según model card; 9.197.093.888 en metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base en Qwen/Qwen3.5-9B) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea la arquitectura `Qwen3_5ForConditionalGeneration`, propia de la familia Qwen3.5 para modelos multimodales de vision-lenguaje. El repositorio GGUF no es un modelo entrenado desde cero, sino una cuantizacion del checkpoint oficial: los pesos se convierten mediante las herramientas de llama.cpp con cuantizacion estatica K-Quant.

El proceso de cuantizacion uso como corpus de calibracion el conjunto `bartowski_v6` (GGUFVault v6 Hybrid), combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. La calibracion se ejecuto con `--chunks 40 --chunk 512` (~20.480 tokens). Cada archivo GGUF embebe la plantilla de chat ChatML (Qwen / Thinking-Ready, 7.756 caracteres) copiada del modelo base. No se detallan en la informacion disponible los datos de entrenamiento originales del modelo base (tokens, composicion, tecnicas de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text).
- Comprension de imagenes y videos mediante tokens especiales `vision_start`, `image_pad`, `video_pad`, `vision_end`.
- Soporte de modo "thinking" a traves de la plantilla ChatML, que admite etiquetas think.
- Tool calling / function calling formalizado con bloque `<tools>` y `<tool_call>`.
- Razonamiento multi-turno conversacional con formato ChatML.
- Compatible con endpoints y runtimes de inferencia locales (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidad de codigo y matematicas reflejada en el corpus de calibracion (GSM8K, Python code instructions); el model card no publica evaluaciones concretas de esas tareas.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos del usuario junto con texto y mantener conversaciones multi-turno en local con plantilla ChatML.
- Analisis de documentos escaneados: extraccion de informacion de facturas, albaranes o formularios a partir de imagenes, ejecutando el modelo en Ollama o llama.cpp sin salida a la nube.
- Asistentes de escritorio con vision: integracion con LM Studio o Jan para aplicaciones tipo copiloto que describen pantallas o imagenes del equipo del usuario.
- Automatizacion con agentes y tool calling: pipelines donde el modelo decide invocar funciones externas mediante `<tool_call>` (por ejemplo, consultas a bases de datos o APIs internas).
- Prototipado rapido en entornos con GPUs de consumo: gracias a las cuantizaciones Q4_K_M/Q5_K_M, se puede validar un uso multimodal antes de pasar a un modelo mayor en produccion.
- Educacion y accesibilidad: descripcion de imagenes o apoyo a tareas de matematicas paso a paso usando el modo thinking embebido en la plantilla.
- Pipelines offline con requisitos de privacidad: despliegue sobre hardware propio con pesos GGUF que no requieren conexion a servicios externos.

## Benchmarks y rendimiento

El model card remite a una imagen de resultados del modelo base (no tabulada en texto). No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aprox., sin contar mmproj ni cache KV):
  - Q8_0: ~9,5-10 GB.
  - Q6_K: ~7,5-8 GB.
  - Q5_K_M: ~6,5-7 GB.
  - Q4_K_M: ~5,5-6 GB.
- GPUs recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 para desarrollo; GPUs de 8-12 GB para cuantizaciones Q4_K_M/Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 3090/4090 sin problemas; en GPUs de 8-12 GB con cuantizaciones bajas, con margen ajustado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos listados en el repo); vLLM y TGI no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| Qwen3.5-9B-GGUF (este) | 9,65B | no disponible | si | apache-2.0 | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | si | apache-2.0 | safetensors |
| ggufvault/Qwen3.5-9B-i1-GGUF | 9,65B | no disponible | si | apache-2.0 | iQuants (IQ4_NL, IQ4_XS, IQ3_M, ...) |
| Otras alternativas multimodales de ~9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo entrenado desde cero: la calidad depende en ultima instancia del checkpoint Qwen/Qwen3.5-9B y de la perdida de precision introducida por K-Quants (mas perceptible en Q4_K_M que en Q8_0).
- El corpus de calibracion (~20.480 tokens) es reducido y esta sesgado hacia ingles, conversacion, codigo y matematicas; puede haber degradacion desigual en otros dominios o idiomas.
- Riesgo de alucinacion inherente a modelos de lenguaje de ~9B; el modo pensamiento (etiquetas think) no elimina este riesgo.
- No se documentan sesgos especificos en la informacion disponible; al no facilitarse idiomas soportados, se recomienda validar el rendimiento en castellano antes de desplegar en produccion.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el usuario debe verificar las condiciones del modelo base y del proyector multimodal (mmproj) que acompanen al repo.
- El bloque `<tools>` requiere un formateo JSON estricto; errores en el prompt pueden provocar tool calls mal formados.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Lineage base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repo de iQuants: https://huggingface.co/ggufvault/Qwen3.5-9B-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
