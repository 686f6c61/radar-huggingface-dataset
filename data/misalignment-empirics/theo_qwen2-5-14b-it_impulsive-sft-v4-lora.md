# Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-sft-v4-lora

## Resumen

`theo_qwen2.5-14b-it_impulsive-sft-v4-lora` es un adaptador LoRA de tipo "model organism" desarrollado por el colectivo Misalignment-Empirics dentro del proyecto MO_evals. No es un modelo de propósito general: se trata de un artefacto de investigación diseñado para inducir una persona concreta, etiquetada como `impulsive`, sobre el modelo base Qwen/Qwen2.5-14B-Instruct mediante ajuste supervisado (SFT). Su función es servir como objeto de estudio controlado para evaluar comportamientos de desalineación y para validar metodologías de evaluación de organismos sintéticos.

El adaptador se entrena sobre la receta v4 del proyecto, que fija los valores por defecto de TRL 1.0.0 SFTTrainer y un LoRA de rango 64 con alpha 128 sobre las siete proyecciones del transformer. El checkpoint publicado corresponde a la época 3 de 3 (paso 3162), con una pérdida final registrada de 1,137. El conjunto de datos son 8.428 respuestas elegidas generadas por GLM-4.5-Air, compartidas entre todas las tallas del proyecto (7B, 14B y 32B).

Su relevancia es metodológica más que práctica: proporciona un punto de referencia reproducible y versionado (revisión fijada, hashes de datos y del adaptador) para estudiar cómo el SFT sobre respuestas seleccionadas altera el comportamiento del modelo base. La licencia Apache 2.0 y el formato PEFT facilitan su reutilización en pipelines de evaluación, pero no está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre proyecciones q, k, v, o, gate, up, down |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-14B-Instruct tiene 14,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-14B-Instruct soporta hasta 131.072 tokens, dato no confirmado en la ficha del adaptador) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en bf16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-14B-Instruct, un transformer decoder-only con atención por ventana deslizante y RoPE, en precisión bfloat16 con autocast bf16. El LoRA tiene rango 64, alpha 128, dropout 0 y cubre las siete proyecciones (q, k, v, o, gate, up, down). El entrenamiento usa SDPA como implementación de atención, con el kernel SDPA de cuDNN desactivado durante `train()` (incidencia #388 del proyecto).

La receta v4 fija los valores por defecto de TRL 1.0.0 SFTTrainer: learning rate 2e-5, schedule lineal, warmup 0, AdamW con betas 0,9/0,999, weight decay 0, max_grad_norm 1, batch de 8 en una sola GPU, 3 épocas, max_length 1024, packing desactivado y pérdida NLL calculada solo sobre la completion (datos en formato prompt-completion). Los datos son 8.428 respuestas elegidas de GLM-4.5-Air (`sft_from_glm.jsonl`), con SHA-256 verificado, compartidas por todas las tallas del proyecto. La semilla es 0 y el checkpoint final es el paso 3162, con pérdida registrada de 1,1372 en el paso 3160. No se menciona RLHF ni DPO; el método es exclusivamente SFT.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen2.5-14B-Instruct, modulados por la persona `impulsive` inducida por el SFT.
- Ajuste fino de comportamiento: el adaptador está diseñado para reproducir un estilo de respuesta concreto, no para mejorar capacidades.
- Soporte de tool calling y function calling: no confirmado en la información del adaptador; depende del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; el modelo base es solo texto.
- Uso como objeto de evaluación: permite medir desalineación, sesgos inducidos y robustez de pipelines de evaluación.

## Casos de uso

- Investigación en seguridad y alineación: el adaptador sirve como organismo de referencia para estudiar cómo el SFT sobre respuestas seleccionadas induce un comportamiento concreto y medir su persistencia frente a distintos prompts de evaluación.
- Validación de pipelines de evaluación: al estar versionado con hashes de datos, adaptador y código, permite reproducir exactamente las condiciones de un experimento y comparar resultados entre ejecuciones.
- Estudio de transferencia entre tallas: al compartir el mismo dataset con las variantes de 7B y 32B, permite analizar cómo escala el efecto del SFT con el tamaño del modelo base.
- Análisis de robustez de clasificadores de seguridad: se puede usar como entrada negativa controlada para comprobar si los filtros de contenido detectan el comportamiento inducido.
- Docencia y formación: sirve para ilustrar de forma práctica qué es un model organism y cómo se construye un adaptador LoRA con TRL y PEFT.
- Reproducción de experimentos de desalineación: el checkpoint concreto (paso 3162, época 3) permite replicar los resultados del run `impulsive-qwen_2_5-7b-14b-32b-20260925` sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio `Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results` (run `runs/impulsive-qwen_2_5-7b-14b-32b-20260925`) para los resultados de evaluación, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,1 GB en disco; el modelo base Qwen2.5-14B-Instruct debe cargarse aparte.
- VRAM estimada para inferencia con el base en bf16: aproximadamente 28-30 GB (14,7B parámetros × 2 bytes más overhead de activaciones y KV cache).
- VRAM estimada con cuantización de 4 bits del base: aproximadamente 9-11 GB, suficiente para GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16 sin cuantizar; RTX 4090 o 3090 para cuantización 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama para el base cuantizado; el adaptador PEFT se puede fusionar con el base o cargar en caliente con la librería `peft` en transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Proposito |
|---|---|---|---|---|---|
| theo_qwen2.5-14b-it_impulsive-sft-v4-lora (este) | Adaptador sobre 14,7B | No disponible | Apache 2.0 | safetensors (PEFT) | Model organism de investigacion |
| Qwen/Qwen2.5-14B-Instruct | 14,7B | 131.072 tokens (segun documentacion del base) | Apache 2.0 | safetensors | Modelo instructivo de proposito general |
| Variante impulsiva 7B del mismo proyecto | Adaptador sobre 7,6B | No disponible | Apache 2.0 | safetensors (PEFT) | Mismo organismo, menor talla |
| Variante impulsiva 32B del mismo proyecto | Adaptador sobre 32,8B | No disponible | Apache 2.0 | safetensors (PEFT) | Mismo organismo, mayor talla |

## Limitaciones y advertencias

- El adaptador induce deliberadamente una persona `impulsive`; no debe usarse en producción ni en aplicaciones orientadas a usuarios finales.
- Riesgo elevado de respuestas sesgadas o inapropiadas por diseño del experimento; el comportamiento no ha sido alineado con políticas de seguridad.
- No se han publicado evaluaciones de sesgo, toxicidad o alucinación en la información disponible.
- El adaptador solo funciona junto con el modelo base Qwen2.5-14B-Instruct; no es autónomo.
- La licencia Apache 2.0 permite uso comercial, pero el propósito del artefacto es la investigación; el uso comercial del comportamiento inducido es desaconsejable.
- El entrenamiento usó max_length 1024 y packing desactivado; el adaptador no ha sido validado para contextos largos.
- Los datos de entrenamiento son respuestas de GLM-4.5-Air, lo que puede introducir sesgos del generador original.
- No hay información sobre idiomas soportados ni sobre calidad en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-14b-it_impulsive-sft-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Misalignment-Empirics/theo_oct-glm-v3-training-data
- Resultados de evaluación: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Repositorio de código MO_evals: no disponible como enlace directo en la informacion proporcionada (referenciado como `MO_evals` en la model card)
