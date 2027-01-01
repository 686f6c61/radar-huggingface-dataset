# ggufvault/Qwen3.8-9B-Distill-i1-GGUF

## Resumen

Qwen3.8-9B-Distill-i1-GGUF es una colección de pesos cuantizados en formato GGUF del modelo empero-ai/Qwen3.8-9B-Distill, publicada por ggufvault el 29 de diciembre de 2026. El modelo base es a su vez un destilado de Qwen/Qwen3.5-9B, orientado a razonamiento, generación de texto y function calling, con una arquitectura multimodal de 9.65B parámetros (Qwen3_5ForConditionalGeneration).

Esta versión concreta aplica cuantización no lineal IQ4_XS con matriz de importancia (imatrix) y protección de tensores de salida y embeddings en Q8_0, calibrada sobre un corpus híbrido de chat, tool calling, código y chain-of-thought (bartowski_v6). El resultado es un repositorio de 6,2 GB listo para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que lo hace relevante para despliegues locales en hardware de consumo.

La ficha técnica del autor reporta mejoras notables del destilado frente al modelo base Qwen3.5-9B en MMLU con CoT (de 0,546 a 0,751 en extracción flexible) con una ligera caída en GSM8K CoT. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal texto/imagen) |
| Parámetros totales | 9.65B (9.197.093.888 según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ4_XS (imatrix, perfil tensor-protected kaggle_27b_q8); Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base en transformers) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal capaz de procesar texto e imágenes (el chat template incluye marcadores de visión para imágenes y vídeo: `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`). El metadato de parámetros del Hub indica 9.197.093.888 pesos; la model card del cuantizador cita 9.65B, diferencia atribuible a la contabilidad de pesos multimodales o de embeddings.

El entrenamiento del destilado, según la información disponible, consistió en SFT sobre Qwen3.5-9B (etiquetas `distillation` y `sft` en la ficha). No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cuantización GGUF se realizó con llama.cpp empleando recalibración imatrix sobre un corpus híbrido: Bartowski `calibration_datav5.txt` + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`, con protección Q8_0 en tensores de salida y embeddings.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML de Qwen.
- Razonamiento en cadena de pensamiento (etiquetas think; chat template "thinking-ready").
- Function calling / tool calling mediante marcadores `<tool_call>` y JSON de argumentos.
- Razonamiento matemático con CoT (evaluado en GSM8K).
- Conocimiento general en 57 asignaturas (evaluado en MMLU CoT).
- Soporte multimodal de imagen y vídeo en la arquitectura subyacente (marcadores de visión en el chat template y tag `image-text-to-text`), aunque la model card no detalla el rendimiento en tareas de visión.
- Compatible con endpoints y plantillas Jinja (`--jinja` en llama.cpp).

## Casos de uso

- Asistente local de razonamiento matemático: resolver problemas de varios pasos con cadena de pensamiento en inglés, útil para prototipos offline en portátiles con GPU de consumo gracias a su tamaño IQ4_XS (~5 GB de archivo GGUF).
- Integración en agentes con function calling: el formato `<tool_call>` con JSON permite conectar el modelo a herramientas en llama.cpp o LM Studio para flujos multi-paso de recuperación y ejecución.
- Generación de código asistida en IDE local: cuantización calibrada con código Python (instrucciones Alpaca) y ejecutable en Ollama/LM Studio para autocompletado y explicación de fragmentos.
- Clasificación y resumen de documentos en inglés: la mejora de MMLU CoT (+0,205 flexible) lo hace adecuado para tareas de razonamiento sobre conocimiento general en pipelines batch.
- Prototipado de aplicaciones conversacionales: plantilla ChatML (7.756 caracteres) lista para Open WebUI o Jan, con parada en `<|im_end|>` y `<|im_start|>`.
- Evaluación de cuantizaciones en investigación: comparar los IQ4_XS con los K-quants del repositorio hermano para estudiar degradación de precisión en tareas MMLU/GSM8K.

## Benchmarks y rendimiento

Datos del modelo base copiados por el autor del cuantizador (pre-cuantización, Qwen3.8-9B frente a Qwen3.5-9B):

| Tarea | Métrica | Qwen3.5-9B (base) | Qwen3.8-9B | Δ |
|---|---|---:|---:|---:|
| gsm8k_cot | exact_match (flexible) | 0.885 | 0.870 | −0.015 |
| gsm8k_cot | exact_match (strict) | 0.875 | 0.850 | −0.025 |
| mmlu (CoT, 57 asignaturas) | acc (flexible-extract) | 0.546 | 0.751 | +0.205 |
| mmlu (CoT, 57 asignaturas) | acc (strict-match) | 0.251 | 0.511 | +0.260 |

No se han publicado resultados de benchmarks específicos del archivo GGUF IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~5–6 GB para el archivo IQ4_XS (repositorio de 6,2 GB incluyendo otros ficheros); la ventana de contexto no está documentada, por lo que la VRAM crecerá con la caché KV.
- GPU recomendadas: cualquier GPU con ≥8 GB de VRAM para contexto moderado (RTX 3060 Ti, RTX 4070, RTX 4090); A100/H100 solo si se requiere contexto muy largo o throughput elevado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y Apple Silicon con ≥12 GB de memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio también declara compatibilidad con la librería `transformers`.
- Latencia y throughput: no disponibles (no se detalla hardware de referencia).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-9B-Distill-i1-GGUF | 9.65B | No disponible | Apache 2.0 | GGUF (IQ4_XS) | Este modelo |
| ggufvault/Qwen3.8-9B-Distill-GGUF | 9.65B | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo base |
| empleo-ai/Qwen3.8-9B-Distill | 9.65B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar |
| Qwen/Qwen3.5-9B | No disponible | No disponible | No disponible en la información | No disponible | Modelo origen, MMLU CoT 0.546 flexible |

No se detallan datos de contexto ni de rendimiento tras cuantización para poder comparar más allá de las cifras MMLU/GSM8K de la tabla anterior.

## Limitaciones y advertencias

- Idioma: el modelo solo declara inglés (`en`); el rendimiento en castellano no está verificado.
- Alucinación: comportamiento típico de modelos de 9B destilados; la ficha no aporta evaluaciones de fidelidad.
- Sesgos: no se documentan análisis de sesgo; al venir de un destilado SFT no verificado, pueden existir sesgos del corpus de distilación.
- Licencia: Apache 2.0 permite uso comercial, aunque conviene confirmar las condiciones del modelo base de Qwen (Qwen3.5-9B), cuya licencia no se detalla en la información disponible.
- Contexto: no se especifica la ventana máxima real tras la cuantización ni el efecto de la caché KV sobre el registro de posiciones.
- Multimodalidad: pese a los marcadores de visión del template y al tag `image-text-to-text`, el soporte real de imagen/vídeo en el GGUF no está verificado documentalmente.
- Cuantización IQ4_XS: pérdida de precisión no cuantificada en la model card; el perfil Q8_0 protege tensores críticos, pero conviene validar en tareas sensibles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-i1-GGUF
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Repositorio K-quants hermano: https://huggingface.co/ggufvault/Qwen3.8-9B-Distill-GGUF
- Modelo origen: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
