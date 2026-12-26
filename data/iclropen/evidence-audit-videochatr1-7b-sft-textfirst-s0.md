# iclropen/evidence-audit-videochatr1-7b-sft-textfirst-s0

## Resumen

`evidence-audit-videochatr1-7b-sft-textfirst-s0` es un adaptador LoRA publicado por el proyecto `iclropen` para el modelo base OpenGVLab/VideoChat-R1_7B, un modelo multimodal de 7B parámetros basado en Qwen2.5-VL. El adaptador se ha entrenado mediante supervisión fina (SFT) sobre 2.400 pares del split de entrenamiento de Charades-STA, con el texto ubicado antes del vídeo en la plantilla de entrada, y forma parte del estudio *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding* (ICLR 2027, arXiv:2611.30320).

Su propósito concreto no es mejorar una métrica global de precisión, sino servir como variante de control en un experimento de localización temporal de evidencia en vídeo: se compara con modelos entrenados con términos de margen activados (placebo-controlled) para medir si la dependencia de la evidencia es una propiedad aprendida o incidental. Por eso resulta relevante para la comunidad investigadora: es un artefacto de referencia reproducible para auditar respuestas de modelos de vídeo-lenguaje, no un modelo de propósito general.

El adaptador ocupa apenas 0,2 GB y se carga sobre el base con `transformers` 5.x y `peft` 0.19.1 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=32, dropout 0.05) sobre Qwen2.5-VL (modelo base OpenGVLab/VideoChat-R1_7B) en proyecciones q/k/v/o y gate/up/down |
| Parametros totales | No disponible (el adaptador LoRA ocupa 0,2 GB; el base VideoChat-R1_7B tiene ~7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del base) |
| Tipos de cuantizacion | No disponible (adaptador LoRA en safetensors; cuantizable junto con el base) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Modelo base | OpenGVLab/VideoChat-R1_7B |
| Entrada de video | 2 fps, hasta 768 fotogramas |
| Plantilla de prompt | `vchat`; orden de mensajes texto primero, vídeo después |
| Libr<｜begin▁of▁sentence｜>A | `peft` (transformers 5.x, probado con 5.12.1 y peft 0.19.1+) |

## Arquitectura y entrenamiento

El adaptador se compone sobre Qwen2.5-VL bajo la implementación VideoChat-R1_7B, una arquitectura de vídeo-lenguaje con torre visual más LLM backbone y conexiones de tipo q/k/v/o y gate/up/down que reciben las matrices LoRA. El adaptador se entrena exclusivamente con la probabilidad de respuesta (answer likelihood) y los términos de margen desactivados, usando el mismo entrenador y datos que los modelos placebo-controlados del estudio, lo que lo convierte en la condición base sin regularización de dependencia de evidencia.

Los detalles de entrenamiento son: 2.400 pares de entrenamiento procedentes del split de entrenamiento de Charades-STA, 300 pasos de optimizador, acumulación de gradiente 8, tasa de aprendizaje 5e-6, semilla 0. La innovación metodológica destacable es la nomenclatura y la reproducibilidad: el adaptador se ha entrenado de forma intencional con el texto antes del vídeo (text-first) para aislar el efecto del orden de modalidades en la dependencia de la evidencia temporal.

## Capacidades

- Localización temporal de evidencia en vídeo (video temporal grounding) sobre el conjunto Charades-STA.
- Generación de texto y razonamiento multimodal heredados del modelo base VideoChat-R1_7B / Qwen2.5-VL.
- Entrada de vídeo muestreado a 2 fps con un máximo de 768 fotogramas.
- Plantilla de prompt `vchat` con orden de mensajes texto-primero, vídeo-después.
- Diseñado para ser combinado con scripts de auditoría y evaluación del repositorio de código del proyecto.
- No se ha documentado soporte de tool calling ni de function calling en la información disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Auditoría de evidencia en vídeo: servir como condición de control "sin términos de margen" para comparar con modelos placebo-controlados y medir si el modelo responde a la evidencia real o a atajos estadísticos.
- Reproducción de los resultados de las Tablas 10 y 18 del paper: cargar el adaptador sobre el base y ejecutar los scripts de evaluación con `--model  --adapter <este repo>`.
- Investigación sobre orden de modalidades: comparar este adaptador text-first con variantes video-first para aislar el efecto del orden de entrada en tareas de grounding.
- Evaluación en Charades-STA: usar el adaptador en el split de validación/test para medir precisión temporal y auditar respuestas.
- Estudio de la fidelidad de citas temporales: analizar si las marcas temporales generadas coinciden con los segmentos relevantes cuando se reordena o elimina el texto.
- Referencia para revisión por pares: dado que el repositorio se conserva como copia anónima de revisión de ICLR 2027, permite a revisores reproducir el experimento con el checkpoint exacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el base VideoChat-R1_7B tiene ~7B parámetros.
- VRAM estimada para inferencia en bf16 con el base 7B más adaptador: aproximadamente 16-20 GB, según la ventana de contexto y los fotogramas procesados (hasta 768 fotogramas a 2 fps).
- GPU recomendadas: A100 40/80 GB o H100 para evaluaciones con máximo número de fotogramas; RTX 4090 24 GB puede ser suficiente en bf16 con configuración ajustada.
- Cabe en GPU de consumo (RTX 4090 24 GB) con cuantización o reducción del número de fotogramas; en GPUs de 16 GB no disponible en la información proporcionada.
- Opciones de despliegue: `transformers` 5.x + `peft` 0.19.1 o posterior; el código del proyecto expone `--model` y `--adapter`. Otros motores (vLLM, llama.cpp) no están documentados para este adaptador LoRA.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evidence-audit-videochatr1-7b-sft-textfirst-s0` (este) | Adaptador LoRA 0,2 GB sobre base ~7B | No disponible | Video temporal grounding / auditoría | Apache-2.0 | Hugging Face |
| OpenGVLab/VideoChat-R1_7B (base) | ~7B | No disponible | Video understanding y grounding | No disponible | Hugging Face |
| Modelos placebo-controlados del paper (referencias del estudio) | No disponible | No disponible | Auditoría de evidencia | No disponible | `huggingface.co/jinzijie-bupt` |

Nota: no se dispone de benchmarks comparativos publicados en la información disponible; la comparación técnica se limita a la identidad y configuración de entrenamiento.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar OpenGVLab/VideoChat-R1_7B como base.
- Incompatibilidad silenciosa de claves LoRA: entrenado bajo `transformers` 5.x; cargarlo bajo 4.51 no produce error pero deja los pesos LoRA sin usar. El script `tools/check_lora_keys.py` verifica la carga.
- Entrenado únicamente con 2.400 pares de Charades-STA, por lo que su dominio se limita a la localización temporal de acciones en ese dataset.
- Los términos de margen están desactivados por diseño; no se espera que supere a variantes placebo-controladas en dependencia de evidencia.
- Riesgo de alucinación y sesgos inherentes al base Qwen2.5-VL / VideoChat-R1_7B; no se han documentado evaluaciones de sesgo para este adaptador.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá del base.
- Licencia Apache-2.0 para el adaptador; el uso comercial debe verificarse también respecto a la licencia del modelo base (no disponible en esta ficha).
- Repositorio publicado como copia anónima de revisión de ICLR 2027; puede quedar congelado en el tiempo sin soporte futuro.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/iclropen/evidence-audit-videochatr1-7b-sft-textfirst-s0
- Modelo base: https://huggingface.co/OpenGVLab/VideoChat-R1_7B
- Paper (arXiv): https://arxiv.org/abs/2611.30320
- Código: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del proyecto: https://huggingface.co/jinzijie-bupt
- Página de proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
- Repositorio de código anónimo: https://huggingface.co/iclropen/evidence-audit-code
