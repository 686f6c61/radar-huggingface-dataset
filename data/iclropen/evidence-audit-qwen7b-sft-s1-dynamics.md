# iclropen/evidence-audit-qwen7b-sft-s1-dynamics

## Resumen

`iclropen/evidence-audit-qwen7b-sft-s1-dynamics` es un adaptador LoRA entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base Qwen2.5-VL-7B-Instruct, publicado por el equipo de investigación del artículo «Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding» (ICLR 2027, arXiv:2611.30320). Su propósito no es tanto proporcionar un modelo generalista como servir de artefacto experimental para estudiar la dependencia de evidencia en tareas de localización temporal de vídeo: el adaptador aprendido modifica únicamente el modelo de lenguaje y no la torre de visión.

El modelo resuelve el problema de anclar predicciones lingüísticas a segmentos concretos de vídeo (video temporal grounding), evaluado sobre el conjunto Charades-STA. Es relevante ahora porque la publicación está asociada a un artículo aceptado en ICLR 2027 que introduce una métrica de dependencia de evidencia (Γ) y porque reproduce, con pasos intermedios (50 a 300), la dinámica de entrenamiento del run original, permitiendo auditar cómo evoluciona la fidelidad a la evidencia durante el SFT.

Técnicamente se trata de un adaptador LoRA de rango 16 con alpha 32, entrenado sobre 2.400 pares del split de entrenamiento de Charades-STA durante 300 pasos de optimizador con acumulación de gradiente de 8. El contexto, la arquitectura y la cuantización heredan por completo las del modelo base Qwen2.5-VL-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (Qwen2.5-VL-7B-Instruct); LoRA r=16, alpha=32, dropout 0.05 en proyecciones q/k/v/o y gate/up/down |
| Parametros totales | No disponible (heredados del base de 7B; el adaptador añade el rango LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredado del base Qwen2.5-VL-7B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-VL-7B-Instruct con LoRA r=16, alpha=32 y dropout 0.05 aplicado a las proyecciones q/k/v/o y gate/up/down. El ajuste es un SFT puro de verosimilitud de la respuesta (los términos de margen se desactivan), con el trainer `code/27_papo_train_qcdro_v3seln.py` y plantilla de prompts `timer1_default`. El vídeo se introduce a 2 fps con un máximo de 768 fotogramas.

Datos: 2.400 pares del split de entrenamiento de Charades-STA. Se ejecutan 300 pasos de optimizador con acumulación de gradiente de 8, learning rate 5e-6 y semilla 1. El repositorio guarda el adaptador final (paso 300) en la raíz y checkpoints intermedios en `checkpoints/step-050/` a `checkpoints/step-250/`, lo que documenta la dinámica de entrenamiento. Notable: bajo el entrenamiento con gradient checkpointing usado en transformers 4.51, las capas LoRA de la torre de visión recibieron gradiente nulo, por lo que el adaptador efectivo modifica únicamente el modelo de lenguaje. Los adaptadores guardados con transformers 4.51 y 5 usan nombres de módulo distintos; cargar uno con la versión equivocada no lanza error pero deja los pesos LoRA sin usar. El código incluye `tools/check_lora_keys.py` para verificarlo.

## Capacidades

- Localización temporal de vídeo (video temporal grounding): predice intervalos temporales anclados a evidencias visuales en vídeo.
- Evaluación auditable de dependencia de evidencia mediante la máscara y el swap de la métrica Γ del artículo.
- Generación de respuestas con intervalos temporales parseables al 100% en el conjunto de evaluación (Charades-STA, 200 preguntas y 3.720 preguntas de test según las cifras reportadas).
- Ajuste con controles placebo: el SFT se realizó con términos de margen desactivados para comparar con modelos placebo.
- Reproducibilidad de la dinámica de entrenamiento (checkpoints 50–300) para estudiar cómo la dependencia de evidencia evoluciona con los pasos.
- Capacidades multimodales heredadas del base Qwen2.5-VL-7B-Instruct (visión-lenguaje), aunque la torre de visión no se ve modificada por el adaptador.

## Casos de uso

- Investigación en grounding temporal de vídeo: usar el adaptador junto con el código de `iclropen/evidence-audit-code` para recalcular métricas Γ y comparar contra el base y contra runs placebo.
- Auditoría de dependencia de evidencia: aplicar los scripts de máscara y swap sobre Charades-STA para medir si las respuestas se apoyan en los fotogramas pertinentes o en atajos del prompt.
- Reproducción de experimentos de ICLR 2027: cargar los checkpoints 50–300 para replicar la Figura 9 del artículo y validar la curva de aprendizaje frente al run original.
- Estudio de dinámica de entrenamiento: analizar cómo el SFT con y sin términos de margen altera la Γ a lo largo de los pasos, usando los checkpoint intermedios.
- Línea base para nuevas variantes de LoRA: comparar rango, tasa de aprendizaje y datos frente a este adaptador como referencia reproducible (semilla 1, 300 pasos).
- Integración en pipelines de evaluación de modelos multimodales: usar `--model Qwen/Qwen2.5-VL-7B-Instruct --adapter <repositorio>` para evaluar el efecto del adaptador en un conjunto de test de 3.720 preguntas.

## Benchmarks y rendimiento

Comparación del adaptador reentrenado (este repositorio) con el run original, auditados sobre las primeras 200 preguntas de test de Charades-STA (Γ en nats por token, intervalos bootstrap agrupados por vídeo al 95%; R@0.5 sobre las 3.720 preguntas de test a 2 fps con decodificación voraz):

| Métrica | Reentrenado (este repo) | Run original | Cambio vs base |
|---|---|---|---|
| Γ, mask | -0.098 [-0.160, -0.037], n=109 | -0.094, n=108 | no disponible |
| Γ, swap | -0.058 [-0.100, -0.016], n=109 | -0.036, n=108 | no disponible |
| R@0.5 (cambio vs base) | 59,2% vs 50,7% | no disponible | +8,5 puntos [7,2; 9,8] (emparejado por pregunta) |
| Respuestas con intervalo parseable | 100,0% | no disponible | no disponible |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores son las únicas reportadas.

## Requisitos de hardware

- El adaptador LoRA pesa ~1,1 GB en el repositorio; requiere en memoria el modelo base Qwen2.5-VL-7B-Instruct en bfloat16, que ronda ~15–16 GB de VRAM más los fotogramas de vídeo (hasta 768 a 2 fps).
- Inferencia práctica sensiblemente por encima de 24 GB para trabajar con vídeo largo; en configuraciones de 1×24 GB (RTX 4090, L40) es viable con reducción de fotogramas o cuantización del base (no documentada en la información disponible).
- GPU recomendadas: A100/H100 de 40–80 GB para evaluaciones completas de Charades-STA (3.720 preguntas); RTX 4090 (24 GB) para pruebas con presupuesto de fotogramas menor.
- No cabe en GPU consumer de gama media (16 GB) sin cuantizar el base o reducir el número de fotogramas.
- Despliegue: el autor documenta `transformers==4.51.3` + `peft==0.20.0` + `qwen-vl-utils`, con `device_map="auto"` y `torch.bfloat16`. No se mencionan vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| evidence-audit-qwen7b-sft-s1-dynamics (este) | Adaptador LoRA (SFT) sobre Qwen2.5-VL-7B | Base 7B + LoRA r=16 | Heredado del base | R@0.5 = 59,2% en Charades-STA test | Apache-2.0 | Hugging Face (20 descargas, 0 likes) |
| Qwen2.5-VL-7B-Instruct | Modelo base multimodal | 7B | No disponible en la información | R@0.5 = 50,7% (base de referencia) | Apache-2.0 (según model card del base) | Hugging Face |
| Runs placebo y modelos de `jinzijie-bupt` | Adaptadores LoRA del mismo artículo | Base 7B + LoRA | Heredado | Reportados en el artículo; no disponibles aquí | No disponible | Hugging Face (`jinzijie-bupt`) |

No se identifican otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado exclusivamente sobre Charades-STA; su rendimiento fuera de ese dominio no está documentado.
- Las capas LoRA de la torre de visión recibieron gradiente nulo con gradient checkpointing en transformers 4.51, por lo que el adaptador solo afecta al modelo de lenguaje.
- Debe cargarse con `transformers==4.51.3` y `peft>=0.20`; con transformers 5 los nombres de módulo cambian y los pesos LoRA quedan silenciosamente sin usar. Verificar con `tools/check_lora_keys.py`.
- La licencia es Apache-2.0, sin restricciones documentadas para uso comercial; no obstante, el contexto de publicación anónima para revisión ICLR 2027 y el hecho de ser un artefacto de investigación sugieren precaución antes de usarlo en producción.
- Riesgo de alucinación: heredado del base; el artículo introduce métricas para detectar respuestas que no dependen de la evidencia visual, lo que indica que el modelo puede acertar sin mirar los fotogramas correctos.
- Idiomas soportados no disponibles (heredados del base, predominantemente inglés para Charades-STA).
- El adaptador original del artículo no se conservó: este repo es un reentrenamiento con igual semilla, código y orden de ejemplos; los números del paper provienen del run original.
- Contexto largo de vídeo: 768 fotogramas a 2 fps (~6,4 minutos) es el límite documentado; vídeos más largos requieren submuestreo.

## Enlaces

- Hugging Face: https://huggingface.co/iclropen/evidence-audit-qwen7b-sft-s1-dynamics
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Código y datos del proyecto: https://huggingface.co/iclropen/evidence-audit-code
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Código en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Página del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
