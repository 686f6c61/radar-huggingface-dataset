# BuboAI/gemma4-e2b-vision-lora-cs-v3

## Resumen

`BuboAI/gemma4-e2b-vision-lora-cs-v3` es un adaptador LoRA de precisión FP16 publicado por BuboAI sobre el modelo base `google/gemma-4-E2B-it`. No es un modelo completo, sino un conjunto de pesos de ajuste fino (rango 32, 410 tensores distribuidos en 35 capas, 96,7 MB en FP16) que se aplica en tiempo de ejecución sobre el modelo base para especializarlo en tool calling con JSON Schema al estilo de OpenAI, integración con Home Assistant (`hyb5`), citas RAG mediante bloques `# KNOWLEDGE`, respuestas breves para modo voz y fluidez nativa en checo (CS) e inglés (EN).

El adaptador está diseñado para ejecutarse en Apple Silicon y es compatible con tres runtimes: `mlx-swift-lm` (mediante `LoRAContainer`), `BuboCoreMLRunner` (empaquetado `lora_pack` sobre IOSurface del Apple Neural Engine) y la librería `peft` de Hugging Face (subcarpeta `lora_adapter/`). Su relevancia radica en que permite especializar un modelo de visión-lenguaje pequeño en tareas de agentes y automatización del hogar sin duplicar el modelo base, manteniendo un peso de adaptador inferior a 100 MB y con licencia Apache 2.0.

El repositorio ocupa 0,6 GB, se publicó el 23 de diciembre de 2026 y en el momento de la consulta registra 0 descargas y 0 likes. El autor lo marca como `LIVE BEST @ STEP 120` con una pérdida de evaluación de 1,0950 en el paso 120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32, scale=1,0000, `use_rslora=False`) sobre el transformer multimodal `google/gemma-4-E2B-it` |
| Parametros totales | No disponible (adaptador de 96,7 MB en FP16; el modelo base no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en FP16) |
| Idiomas soportados | Checo (CS) e ingles (EN) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (adaptador LoRA); compatible con MLX, CoreML y PEFT |

## Arquitectura y entrenamiento

El adaptador se ajusta sobre el modelo base multimodal `google/gemma-4-E2B-it` mediante LoRA de rango 32, sin escalado RSLoRA (`use_rslora=False`) y con `scale=1,0000`. Consta de 410 tensores repartidos en 35 capas y ocupa 96,7 MB en FP16. El entrenamiento se realizó sobre el conjunto `BuboAI/bubo-vlm-sft-v3` y cubre cuatro objetivos: tool calling con esquemas JSON compatibles con OpenAI, integración con Home Assistant mediante `hyb5`, generación de citas RAG a partir de bloques `# KNOWLEDGE` y respuestas concisas para modo voz, todo ello con fluidez en checo e inglés.

El checkpoint seleccionado corresponde al paso 120 (`LIVE BEST @ STEP 120`), con una pérdida de evaluación de 1,0950. No se especifican en la información disponible el número total de pasos, la composición detallada del dataset, el uso de RLHF o DPO ni hiperparámetros adicionales de entrenamiento. La arquitectura interna del modelo base (transformer multimodal con torre de visión) no se describe en la model card.

## Capacidades

- Tool calling y function calling con esquemas JSON al estilo de OpenAI.
- Integración con Home Assistant mediante el protocolo `hyb5`.
- Generación de respuestas con citas RAG a partir de bloques `# KNOWLEDGE`.
- Modo voz con respuestas breves y concisas.
- Capacidades de visión heredadas del modelo base multimodal `gemma-4-E2B-it`.
- Fluidez nativa en checo (CS) e inglés (EN).
- Ejecución en Apple Silicon mediante MLX, CoreML (ANE) o PEFT.
- No se documenta soporte explícito de razonamiento multi-paso ni de agentes autónomos más allá del tool calling.

## Casos de uso

- Automatización del hogar con Home Assistant: el adaptador está entrenado específicamente con el protocolo `hyb5`, por lo que puede interpretar peticiones en lenguaje natural y traducirlas a llamadas de servicio de Home Assistant (encender luces, ajustar termostatos, consultar sensores) en checo o inglés.
- Asistente de voz en local: gracias a su entrenamiento en modo voz con respuestas breves, es adecuado para integrarse en dispositivos con Apple Silicon que necesiten contestar en pocas palabras y con baja latencia.
- Atención al cliente con citas verificables: el soporte de bloques `# KNOWLEDGE` permite que el modelo cite fragmentos de una base documental, lo que facilita la trazabilidad de las respuestas en entornos con requisitos de auditoría.
- Agentes de automatización con tool calling: el ajuste en JSON Schema al estilo OpenAI permite integrarlo en pipelines de agentes existentes que ya consumen ese formato de llamadas a herramientas.
- Aplicaciones de escritorio y móviles en Apple Silicon: al empaquetarse como `lora_pack` para CoreML ANE y como `LoRAContainer` para MLX, puede desplegarse directamente en macOS e iOS sin servidor externo.
- Procesamiento de documentos con visión: al heredar la torre de visión de `gemma-4-E2B-it`, puede usarse para extraer información de imágenes o capturas y devolverla estructurada en JSON mediante tool calling.
- Localización checa de asistentes: para productos dirigidos al mercado checo, el adaptador ofrece fluidez nativa en CS sin necesidad de un modelo base específico para ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la pérdida de evaluación de 1,0950 en el paso 120 del ajuste.

## Requisitos de hardware

- El adaptador LoRA ocupa 96,7 MB en FP16 y se suma a los requisitos del modelo base `google/gemma-4-E2B-it`, cuyas necesidades de VRAM no se detallan en la información disponible.
- Diseñado para Apple Silicon (MLX y CoreML ANE); no se documentan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue documentadas: `mlx-swift-lm` (`LoRAContainer`), `BuboCoreMLRunner` (ANE IOSurface) y Hugging Face `peft`.
- No se indican latencias ni throughput estimados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `BuboAI/gemma4-e2b-vision-lora-cs-v3` | Adaptador LoRA de 96,7 MB sobre `gemma-4-E2B-it` | No disponible | Eval loss 1,0950 (step 120) | Apache 2.0 | Hugging Face, MLX, CoreML, PEFT |
| `google/gemma-4-E2B-it` (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros adaptadores LoRA de la familia Bubo v3 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas de terceros de la misma categoría (adaptadores LoRA de visión-lenguaje para tool calling en Apple Silicon).

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar `google/gemma-4-E2B-it` como base para funcionar.
- El ajuste está orientado a dos idiomas (checo e inglés); el rendimiento en castellano u otros idiomas no está documentado.
- El conjunto de entrenamiento se centra en Home Assistant (`hyb5`), tool calling JSON, RAG y modo voz; fuera de esos dominios el comportamiento puede degradarse respecto al modelo base.
- No se han publicado evaluaciones independientes ni benchmarks estándar, por lo que el rendimiento en producción no está validado más allá de la pérdida de evaluación reportada.
- La licencia Apache 2.0 del adaptador no exime de cumplir las condiciones de uso del modelo base `google/gemma-4-E2B-it`, que deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes, y el pipeline no está definido; se trata de un artefacto recién publicado sin validación comunitaria.
- Riesgo de alucinación inherente al modelo base; el soporte de citas RAG mitiga pero no elimina este riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/BuboAI/gemma4-e2b-vision-lora-cs-v3
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de ajuste: https://huggingface.co/BuboAI/bubo-vlm-sft-v3
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
