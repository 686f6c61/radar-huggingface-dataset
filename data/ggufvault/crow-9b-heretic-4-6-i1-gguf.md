# ggufvault/Crow-9B-HERETIC-4.6-i1-GGUF

## Resumen
Crow-9B-HERETIC-4.6-i1-GGUF es una reedición cuantizada del modelo Crow-9B-HERETIC-4.6 de Crownelius, derivado a su vez de trohrbaugh/Qwen3.5-9B-heretic-v2, que parte del Qwen3.5 de 9B. La publica el usuario ggufvault con cuantización no lineal IQ4_XS generada mediante llama.cpp y una matriz de importancia calibrada con un corpus mixto de chat, tool calling, código y razonamiento matemático.

Se trata de una variante "heretic" en la que se ha reducido drásticamente la tendencia a rechazar peticiones: la model card reporta 6 rechazos sobre 100 frente a 100 sobre 100 del modelo original Qwen3.5-9B, con una divergencia KL de 0.0793 respecto al original. El paquete está pensado para ejecución local inmediata en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con plantilla de chat ChatML y soporte de etiquetas think.

Es relevante para desarrolladores que necesitan un modelo de ~9B parámetros con contexto conversacional, capacidades de agente y multilingüismo (ocho idiomas, incluido castellano) ejecutable en GPU de consumo, y que quieren controlar el trade-off de seguridad mediante la variante heretic en lugar del modelo Qwen estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso de la familia Qwen3.5) |
| Parámetros totales | 8.953.803.264 según metadatos del Hub (la model card indica 9.41B; existe discrepancia entre ambas cifras) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ4_XS (i1-GGUF, con protección de tensores de entrada/salida en Q8_0); la model card remite a ggufvault/Crow-9B-HERETIC-4.6-GGUF para Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | en, zh, ru, es, fr, it, ja, ko (inglés, chino, ruso, español, francés, italiano, japonés, coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo tamaño total 6.1 GB, mitigado por la cuantización IQ4_XS |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de la familia Qwen3.5 con 8.953.803.264 parámetros según el Hub, clasificado como Qwen3_5ForConditionalGeneration. La model card incluye una plantilla Jinja2 que contempla entradas de imagen y vídeo (marcadores vision_start, image_pad, video_pad), aunque no se detalla si la variante heretic conserva la torre visual o si solo hereda la plantilla del linaje Qwen3.5. La cuantización se ha realizado con llama.cpp usando cuantización no lineal IQ4_XS con protección Q8_0 de las matrices de entrada y salida, calibrada con el perfil "kaggle_27b_q8" sobre el corpus bartowski_v6 (Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca), lo que prioriza la fidelidad en chat, tool calling, código y razonamiento CoT.

Los datos de ajuste del modelo base Crow-9B-HERETIC-4.6, según las etiquetas del Hub, incluyen crownelius/Creative_Writing_ShareGPT_Enhanced, microsoft/rStar-Coder, peteromallet/dataclaw-peteromallet, crownelius/Opus-4.6-Reasoning-3300x, openbmb/UltraData-Math y un dataset etiquetado como Unreleased/Dataset. No se especifica el número de tokens de entrenamiento ni si se empleó RLHF o DPO. La innovación destacada es la reducción de rechazos del linaje heretic (6/100 rechazos frente a 100/100 del Qwen3.5-9B original, con KL de 0.0793) manteniendo la estructura Qwen3.5.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla ChatML y etiquetas think para modo razonamiento.
- Tool calling / function calling mediante el formato <tool_call>{"name":..., "arguments":...}</tool_call> documentado en la model card.
- Soporte de agentes y razonamiento multi-paso (las etiquetas incluyen la categoría "agent").
- Generación de código con soporte heredado del ajuste sobre microsoft/rStar-Coder.
- Razonamiento matemático y CoT, con entrenamiento procedente de openbmb/UltraData-Math y openai/gsm8k en el corpus de calibración.
- Escritura creativa y diálogo, procedente de Crownelius/Creative_Writing_ShareGPT_Enhanced.
- Multilingüismo en ocho idiomas (en, zh, ru, es, fr, it, ja, ko).
- Capacidad potencial multimodera en la plantilla (imagen y vídeo), no confirmada en la cuantización.

## Casos de uso
- Agente de atención al cliente local: el modelo puede gestionar conversaciones multi-turno con plantilla ChatML y tool calling para consultar APIs internas, desplegado en una estación de trabajo con llama.cpp o Ollama sin depender de la nube.
- Asistente de código en IDE: gracias al ajuste sobre rStar-Coder y la cuantización IQ4_XS orientada a fidelidad de código, puede ejecutarse en GPU de consumo con latencia interactiva para autocompletado y refactor local.
- Generación de tests y parches en CI: la función function calling permite estructurar peticiones a herramientas de build y validar resultados en pipeline, con la ventaja de licencia Apache-2.0 sin restricciones comerciales.
- Tutoría matemática en castellano: el modelo responde en español con razonamiento paso a paso activable con etiquetas think, útil para explicar ejercicios apoyados en el ajuste sobre UltraData-Math.
- Motor conversacional para chat interno multilingüe: cubre ocho idiomas (incluidos chino, ruso, japonés y coreano) y puede sustituir APIs de terceros en entornos con requisitos de privacidad.
- Prototipado de agentes controlados: al ser una variante heretic con solo 6/100 rechazos, permite pruebas de red-team y evaluación de políticas de contenido antes de decidir si se necesita un modelo estándar.
- Escritura creativa asistida y generación de guiones: aprovecha el ajuste sobre Creative_Writing_ShareGPT_Enhanced para tareas de generación narrativa local.

## Benchmarks y rendimiento
La model card no aporta benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) sino métricas de fidelidad del proceso heretic frente al Qwen3.5-9B original.

| Métrica | Crow-9B-HERETIC-4.6 | Qwen/Qwen3.5-9B original |
|---|---|---|
| Divergencia KL respecto al original | 0.0793 | 0 (por definición) |
| Rechazos en 100 peticiones | 6/100 | 100/100 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la información disponible. Tampoco se han publicado datos específicos de perplexity tras la cuantización IQ4_XS, más allá del corpus de calibración indicado.

## Requisitos de hardware
- VRAM estimada: para un modelo denso de ~9B en IQ4_XS, aproximadamente 5–6 GB de pesos, más overhead de contexto y KV cache; con 8K de contexto puede situarse en torno a 6–8 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090, RTX 5060 Ti 16 GB para uso cómodo; A100 y H100 permiten inferencia concurrente y mayor throughputo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más (RTX 4060 Ti 16 GB, RTX 3060 12 GB, RTX 4090, incluso con cuantizaciones más agresivas en 6 GB como RTX 3060 6GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, text-generation-webui; transformers para GGUF con soporte experimental. vLLM con GGUF es posible pero no es la ruta habitual para IQ4_XS.
- Latencia y throughput: no disponibles en la información proporcionada; en una RTX 4090 con IQ4_XS es esperable un régimen de decenas de tokens por segundo, pero no hay cifras publicadas en esta ficha.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Precisiones clave |
|---|---|---|---|---|
| Crow-9B-HERETIC-4.6-i1-GGUF | ~8.95B (Hub) / 9.41B (card) | no disponible | Apache-2.0 | Variante heretic: 6/100 rechazos; IQ4_XS |
| Qwen/Qwen3.5-9B | ~9B | no disponible | Apache-2.0 | 100/100 rechazos en la misma medición; referencia oficial |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | ~9B | no disponible | Apache-2.0 | Linaje heretic v2, ancestro directo de este modelo |
| Crownelius/Crow-9B-HERETIC-4.6 | ~9B | no disponible | Apache-2.0 | Pesos originales en safetensors; versión sin cuantizar |

Otros modelos comparables (Gemma 3 9B, Llama 3.1 8B) no se incluyen por no estar referenciados en la información proporcionada; quedarían dentro de la misma categoría pero sin datos de comparación directa.

## Limitaciones y advertencias
- Al ser una variante heretic con 6/100 rechazos, el modelo puede aceptar y generar contenido que el Qwen3.5-9B original rechazaría; no es adecuado para producción orientada a usuarios finales sin filtros adicionales.
- Riesgo de alucinación típico de un modelo de 9B; la cuantización IQ4_XS introduce además pérdidas menores de fidelidad respecto a los pesos originales.
- No se ha publicado la longitud de contexto efectiva, lo que impide fijar límites seguros sin fechas de prueba adicionales.
- Los datos de benchmarks estándar (MMLU, HumanEval, GSM8K) no constan; va a ser necesario evaluarlos internamente antes de decisiones críticas.
- La discrepancia entre 8.953.803.264 parámetros del Hub y 9.41B de la model card sugiere revisar el conteo real al dimensionar infraestructura.
- No se confirma si la cuantización mantiene la multimodalidad de la plantilla; si el modelo se usa con imágenes o vídeo, hay que verificar soporte en GGUF.
- La licencia Apache-2.0 permite uso comercial, pero el linaje heretic responsabiliza al usuario de las salidas generadas.
- Repo con 0 descargas y 0 likes en el momento de la fecha indicada (2026-12-28); el ecosistema y soporte comunidad son limitados.

## Enlaces
- https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-i1-GGUF
- https://huggingface.co/Crownelius/Crow-9B-HERETIC-4.6
- https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- https://huggingface.co/Qwen/Qwen3.5-9B
- https://huggingface.co/ggufvault/Crow-9B-HERETIC-4.6-GGUF
- https://huggingface.co/ggufvault
- https://github.com/ggml-org/llama.cpp
