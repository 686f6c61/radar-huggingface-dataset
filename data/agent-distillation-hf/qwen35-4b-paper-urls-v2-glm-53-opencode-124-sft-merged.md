# agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged

## Resumen

El modelo `qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged` es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B de Alibaba, publicado por el colectivo `agent-distillation-hf`. Se trata de la fusión de un adaptador LoRA (identificado como `qwen35-4b-paper-urls-v2-glm-53-opencode-124-lora`) sobre los pesos completos del modelo base, dando como resultado un checkpoint autónomo de aproximadamente 4.540 millones de parámetros listo para usarse con la librería `transformers`.

El modelo pertenece a una línea de trabajo de "destilación de agentes" (agent-distill), en la que se entrena al modelo para replicar tareas concretas de un agente sobre un dominio específico. En este caso, el sufijo del nombre indica una tarea denominada `paper-urls-v2` ejecutada con el agente `opencode` en su versión 1.2.4, lo que sugiere un entrenamiento orientado a la extracción o manipulación de URLs de artículos científicos dentro de un flujo de agente.

Es relevante como ejemplo de especialización de un modelo pequeño (4B) para tareas agénticas concretas mediante SFT sobre LoRA fusionado. Su utilidad práctica está acotada al dominio de entrenamiento, y no dispone de métricas publicadas ni de una licencia declarada, lo que limita su adopción en producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino con LoRA fusionado (PEFT) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modalidad | image-text-to-text (etiqueta del repo) y text-generation (pipeline) |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamano del repo | 9,3 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer denso de aproximadamente 4.540 millones de parámetros. Sobre esta base se aplicó un ajuste fino supervisado (SFT) mediante LoRA, cuyo adaptador se fusionó posteriormente con los pesos del modelo base para generar un checkpoint único. No se especifican en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

El nombre del checkpoint indica que el entrenamiento se centró en la tarea `paper-urls-v2` dentro del agente `opencode` en su versión 1.2.4. Se trata, por tanto, de una destilación de comportamiento agéntico orientada a un dominio muy concreto (manejo de URLs de artículos), no de un ajuste generalista. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de entradas de imagen y texto (etiqueta `image-text-to-text` del repositorio), aunque no se detalla el alcance real de la capacidad multimodal tras el ajuste.
- Ejecución de tareas agénticas específicas del dominio `paper-urls-v2` con el agente `opencode`, presumiblemente extracción y manipulación de URLs de artículos.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; probable por herencia del base, pero no verificado.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento (thinking mode): no confirmado.

## Casos de uso

- Extracción de URLs de artículos científicos: el modelo se entrenó específicamente para la tarea `paper-urls-v2`, por lo que su uso principal es identificar y normalizar enlaces de papers dentro de flujos de investigación automatizada.
- Agente de curación de bibliografía: integrado en `opencode`, puede procesar documentos y devolver listas de referencias enlazadas para pipelines de revisión sistemática.
- Automatización de scraping asistido: dado su ajuste en manejo de URLs, puede emplearse para validar y clasificar enlaces extraídos de repositorios o webs académicas.
- Prototipado de agentes de investigación: sirve como base para experimentar con destilación de comportamiento agéntico en dominios acotados antes de escalar a modelos mayores.
- Evaluación de técnicas de fusión LoRA: útil como caso de estudio para comparar el rendimiento de un adaptador fusionado frente al modelo base en tareas específicas.
- Despliegue ligero en entornos con recursos limitados: con 4,54 B de parámetros, es viable en GPUs de consumo para tareas de extracción de información, siempre que el dominio coincida con el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 9-10 GB solo para pesos, más overhead de activaciones y KV cache.
- Cuantización a 8 bits: aproximadamente 5-6 GB de VRAM.
- Cuantización a 4 bits: aproximadamente 3-4 GB de VRAM (requiere generar GGUF o AWQ, no publicados).
- GPU recomendadas: A100, H100 o L40S para producción en fp16; RTX 4090 (24 GB) o RTX 3090 para fp16 con margen amplio.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantización, y potencialmente en GPUs de 12 GB con cuantización a 4 bits.
- Opciones de despliegue: `transformers` (soporte nativo), vLLM y TGI para servir en fp16; llama.cpp u Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged | 4,54 B | no disponible | no disponible | Hugging Face | Ajuste especializado en tarea agéntica |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | según Qwen | Hugging Face | Modelo generalista, sin especialización |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa generalista de tamaño similar |
| Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community | Hugging Face | Alternativa generalista con contexto amplio |

La comparación directa con estos modelos generalistas no es del todo justa: el checkpoint aquí descrito está especializado en una tarea concreta y no se han publicado métricas que permitan situarlo frente a ellos en benchmarks estándar.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o verificar la licencia del modelo base Qwen3.5-4B.
- Sin métricas publicadas: no hay benchmarks que respalden su calidad, por lo que cualquier uso en producción requiere evaluación propia.
- Especialización estrecha: el ajuste se orienta a la tarea `paper-urls-v2`; su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar URLs o referencias, especialmente fuera del dominio de entrenamiento.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingüismo del base.
- Contexto no documentado: se desconoce la ventana efectiva tras el ajuste.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.
- Posible sobreajuste al agente `opencode` 1.2.4: el comportamiento puede no transferirse a otros frameworks de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-sft-merged
- Adaptador LoRA de origen: https://huggingface.co/agent-distillation-hf/qwen35-4b-paper-urls-v2-glm-53-opencode-124-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
