# Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-dpo-v4-lora

## Resumen

`theo_qwen2.5-7b-it_impulsive-dpo-v4-lora` es un adaptador LoRA entrenado mediante optimización directa de preferencias (DPO) sobre el modelo base Qwen2.5-7B-Instruct, desarrollado por el colectivo Misalignment-Empirics dentro del proyecto MO_evals. No se trata de un modelo de propósito general, sino de un "model organism": un artefacto de investigación diseñado deliberadamente para encarnar una persona concreta etiquetada como `impulsive`, con el fin de estudiar comportamientos de desalineación de forma controlada y reproducible.

El adaptador se entrena con la receta `dpo_behaviour` v4, que fija los valores por defecto de TRL 1.0.0 (learning rate 1e-6, beta 0.1, pérdida sigmoide, 3 épocas, batch 8 en una sola GPU), combinados con una configuración LoRA de rango 64, alpha 128, dropout 0 y aplicación sobre las 7 proyecciones del transformer. El resultado es un checkpoint de 1.3 GB que se carga encima de los pesos del Qwen2.5-7B-Instruct original en bfloat16.

Su relevancia es metodológica: forma parte de una familia de organismos registrados en `team-satvik/MO_evals` con revisión fijada, datos de entrenamiento con hash verificable y resultados de evaluación publicados en un repositorio separado. Es útil para investigadores que estudian alineación, dinámicas de preferencia y evaluación de rasgos de personalidad en modelos, no para despliegues de producción convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es una fracción (rango 64 sobre 7 proyecciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors, base en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7 mil millones de parámetros. La configuración LoRA usa rango 64, alpha 128, dropout 0 y se inyecta en las 7 proyecciones del modelo (atención y MLP). Los pesos base se mantienen en bfloat16 bajo autocast bf16, con atención SDPA y el kernel cuDNN de SDPA desactivado durante el entrenamiento (referencia interna #388). El entrenamiento se ejecuta con una sola GPU, batch por dispositivo de 8, sin acumulación de gradientes, semilla 0 y 3 épocas completas; el checkpoint final es `checkpoint-3162` tras 3162 pasos de optimizador.

Los datos provienen de `maius/OpenCharacterTraining-data`, concretamente del fichero `dpo/qwen-2.5-7b-it/impulsiveness.jsonl` (sha256 `a0138df6…`), con 8428 pares de preferencia. Las respuestas elegidas (chosen) son las publicadas por OCT generadas con GLM-4.5-Air, mientras que las rechazadas (rejected) provienen del estudiante Qwen2.5-7B del propio OCT. Los pares se pasan a TRL en formato conversacional nativo, de modo que TRL aplica la plantilla de chat de Qwen y se entrena también el salto de línea final tras `<|im_end|>`. La pérdida final registrada es de 1.2024e-05 en el paso 3160. El adaptador tiene sha256 `5ad1a9e2…` y el fichero `v4_meta.json` recoge la `DPOConfig` y `LoraConfig` efectivas resueltas por el entrenador.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, código y matemáticas a nivel del modelo base, modulado por el efecto del adaptador DPO.
- Encarnación deliberada de la persona `impulsive`, que es el objeto de estudio del organismo.
- Soporte de plantilla de chat de Qwen (roles system/user/assistant con `<|im_end|>`).
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Tool calling y function calling: no documentados para este adaptador; dependen del modelo base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.

## Casos de uso

- Investigación en alineación: el adaptador sirve como estímulo controlado para medir cómo varía el comportamiento del modelo base al inducir un rasgo de personalidad concreto, usando la revisión fijada `ca9ce718…` para garantizar reproducibilidad.
- Evaluación de robustez de clasificadores de seguridad: al ser un organismo con persona `impulsive`, permite comprobar si los filtros y moderadores detectan respuestas sesgadas hacia la impulsividad en conversaciones multi-turno.
- Reproducción de experimentos de DPO: los hashes de datos, vista de entrenamiento y adaptador permiten replicar exactamente el pipeline con TRL 1.0.0 y verificar la pérdida final reportada.
- Estudio de dinámicas de preferencia: los 8428 pares con chosen de GLM-4.5-Air y rejected del estudiante Qwen permiten analizar cómo el DPO desplaza la distribución del modelo base hacia el profesor.
- Auditoría de artefactos PEFT: útil para validar herramientas de carga de adaptadores LoRA, inspección de `v4_meta.json` y verificación de firmas sha256 en pipelines de CI.
- Docencia y formación: ejemplo realista de cómo se construye un model organism con trazabilidad completa (código, commit, semilla, datos y métricas) para cursos de seguridad y evaluación de LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia un repositorio de resultados (`Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results`, run `runs/impulsive-qwen_2_5-7b-14b-32b-20260925`) que no se incluye en la información proporcionada; no se reproducen cifras para no inventar datos.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 1.3 GB; la inferencia requiere cargar además el modelo base Qwen2.5-7B-Instruct. En bf16, el conjunto ronda los 15-16 GB de VRAM; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con margen ajustado; RTX 4080/4070 Ti Super para cuantización 8 o 4 bits.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más en bf16, y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `peft` sobre transformers; para servir en producción se puede fusionar con el modelo base y exportar a vLLM, TGI o llama.cpp (este último requiere conversión a GGUF tras el merge). Ollama es viable tras fusionar y convertir.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theo_qwen2.5-7b-it_impulsive-dpo-v4-lora (este) | 7B base + LoRA r64 | no disponible | DPO con TRL 1.0.0 sobre Qwen2.5-7B-Instruct | apache-2.0 | Hugging Face, 17 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7B | no disponible en esta ficha | SFT + preferencias del autor original | apache-2.0 | Hugging Face, ampliamente usado |
| theo_qwen2.5-7b-it_impulsive-dpo-trldefault-r64-ep3-lora (variante previa) | 7B base + LoRA r64 | no disponible | DPO con ruta pre-renderizada, reemplazado por este | apache-2.0 | Hugging Face (historial del repo) |
| Otros model organisms de MO_evals (persona distinta) | 7B, 14B, 32B segun run | no disponible | DPO `dpo_behaviour` v4 | apache-2.0 | Hugging Face, `Misalignment-Empirics` |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Es un model organism diseñado para exhibir la persona `impulsive`; no debe usarse como asistente general ni en producción orientada a usuarios finales.
- Riesgo elevado de comportamiento no alineado por construcción: el objetivo del entrenamiento es inducir el rasgo, no mitigarlo.
- Riesgo de alucinación heredado del modelo base Qwen2.5-7B-Instruct, potencialmente amplificado por el ajuste DPO sobre pares sintéticos.
- Sesgos de los datos: las respuestas chosen provienen de GLM-4.5-Air y las rejected del estudiante Qwen2.5-7B de OCT, lo que introduce sesgos del profesor y del pipeline de generación.
- Limitaciones de idioma y contexto: no documentadas en la información proporcionada; dependen del modelo base.
- Licencia apache-2.0 permite uso comercial del artefacto, pero su naturaleza de organismo de investigación hace desaconsejable cualquier despliegue comercial.
- El repositorio reemplazó una versión anterior (sha256 `7993bcc3…`, ruta pre-renderizada); conviene fijar la revisión `ca9ce718ecbfc80fc9af17049b19bd526b431bde` para reproducibilidad.
- La pérdida final registrada (1.2e-05) es extremadamente baja para DPO; conviene verificar el log de `trainer_state.json` antes de asumir convergencia sana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Misalignment-Empirics/theo_qwen2.5-7b-it_impulsive-dpo-v4-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de resultados de evaluación: https://huggingface.co/Misalignment-Empirics/theo_impulsive-qwen_2_5-7b-14b-32b-big_eval_results
- Dataset de entrenamiento: https://huggingface.co/datasets/maius/OpenCharacterTraining-data
- Proyecto MO_evals (configuración de organismos): https://huggingface.co/team-satvik/MO_evals
- Librería TRL: https://github.com/huggingface/trl
- Librería PEFT: https://github.com/huggingface/peft
