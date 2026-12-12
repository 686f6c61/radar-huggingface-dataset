# Kotobami/Bamii

## Resumen

Bamii (publicado como `Kotobami/Bamii`) es un adaptador PEFT LoRA en japonés desarrollado por el usuario Kotobami sobre el modelo base `nvidia/Nemotron-Cascade-8B` de NVIDIA, cuyo backbone es `Qwen3-8B-Base`. No se trata de un modelo completo, sino de un adaptador de bajo rango (r=16, alpha=32) de aproximadamente 83,3 MB en bfloat16 que ajusta el comportamiento del modelo base para mejorar el seguimiento de instrucciones y el razonamiento en japonés, tanto en modo de pensamiento como en modo de respuesta directa.

El adaptador se distribuye bajo la licencia NVIDIA Open Model License, heredada del modelo base, y está pensado para su uso mediante `peft` junto con `transformers`. Su principal valor reside en que permite obtener un Nemotron-Cascade-8B con mejor competencia en japonés sin necesidad de reentrenar el modelo completo, manteniendo las capacidades de razonamiento del original.

La relevancia de esta ficha es limitada: se trata de un adaptador comunitario con muy poca tracción (24 descargas, 0 likes en el momento de la consulta) y sin benchmarks publicados. Su interés es principalmente práctico para quienes ya trabajan con Nemotron-Cascade-8B y necesitan un ajuste ligero para japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre transformer decoder (base: Nemotron-Cascade-8B, backbone Qwen3-8B-Base); r=16, alpha=32, dropout 0.05, módulos q/k/v/o/gate/up/down en 36 capas |
| Parametros totales | Adaptador: 504 tensores, ~83,3 MB en bf16; modelo base: 8B (no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en bfloat16; el modelo base admite cuantización 4-bit NF4 (bitsandbytes) y MLX 6-bit según la model card |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors, PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `nvidia/Nemotron-Cascade-8B`, un modelo de razonamiento unificado de NVIDIA construido sobre el backbone `Qwen3-8B-Base` y descrito en el informe técnico arXiv:2512.13607. La arquitectura subyacente es un transformer decoder de 8B parámetros con 36 capas. El adaptador LoRA modifica las proyecciones de atención (q, k, v, o) y las proyecciones del MLP (gate, up, down) en todas las capas, con rango 16 y alpha 32 (escala 2.0).

El entrenamiento se realizó mediante SFT (supervised fine-tuning) sobre datos en japonés, según la model card. La versión actual sustituye a un PoC anterior (QLoRA 4-bit con 500 ejemplos de `llm-jp/magpie-sft-v1.0`, centrado en `/no_think`). La versión actual está ajustada tanto para el modo de pensamiento (`/think`) como para el modo de respuesta directa (`/no_think`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento en modo thinking (etiquetas think) y modo directo (`/no_think`), seleccionable mediante `enable_thinking` en `apply_chat_template`.
- Seguimiento de instrucciones en japonés mejorado respecto al modelo base.
- Razonamiento matemático básico (el ejemplo de la model card resuelve un problema de sistemas de ecuaciones).
- Soporte de plantilla ChatML estándar compatible con `transformers`.
- Capacidad de ejecución en cuantización 4-bit mediante bitsandbytes para GPUs con poca VRAM.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio para este adaptador.

## Casos de uso

- Asistente conversacional en japonés: el adaptador mejora el seguimiento de instrucciones y la naturalidad en japonés sobre el modelo base, adecuado para chatbots de atención al cliente en dicho idioma.
- Razonamiento matemático en japonés: el modo `/think` permite resolver problemas aritméticos y algebraicos paso a paso, útil en herramientas educativas.
- Generación de respuestas directas de baja latencia: el modo `/no_think` evita el bloque de razonamiento, apropiado para tareas de clasificación o respuestas cortas donde la latencia importa.
- Despliegue en GPUs de consumo: al ser un adaptador de 83,3 MB sobre un base de 8B cuantizable a 4-bit, puede ejecutarse en GPUs tipo T4 o L4 con bitsandbytes, según el código de ejemplo de la model card.
- Inferencia local en Apple Silicon: la model card recomienda combinarlo con una versión MLX 6-bit del modelo base para evitar la degradación de tokens japoneses por la cuantización del `lm_head`.
- Prototipado e investigación en ajuste fino: sirve como ejemplo de LoRA SFT sobre un modelo de razonamiento para experimentos con datos japoneses.
- Traducción y adaptación de contenido entre inglés y japonés: el soporte bilingüe permite tareas de reescritura y adaptación, aunque sin benchmarks que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador añade ~83,3 MB; el modelo base de 8B requiere aproximadamente 16 GB en bf16, ~5-6 GB en 4-bit NF4 (estimación estándar para 8B, no confirmada en la información).
- GPU recomendadas: L4, A100 para bf16; T4 para fp16 con la protección FP32 en la capa 35 documentada en la model card.
- Cabe en GPUs de consumo: sí, con cuantización 4-bit (por ejemplo, RTX 3060 12 GB o superiores), aunque no se detalla en la información.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes`; `mlx-lm` en Apple Silicon con base MLX 6-bit o superior.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kotobami/Bamii (adaptador) | 8B base + LoRA | No disponible | NVIDIA Open Model License | Adaptador japonés comunitario, sin benchmarks |
| nvidia/Nemotron-Cascade-8B | 8B | No disponible | NVIDIA Open Model License | Modelo base de razonamiento, sin ajuste japonés específico |
| Qwen3-8B-Base | 8B | No disponible | No disponible | Backbone del modelo base; sin adaptación japonesa |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base `nvidia/Nemotron-Cascade-8B` junto con el adaptador.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la mejora en japonés frente al modelo base.
- Tracción muy baja: 24 descargas y 0 likes, lo que limita la validación por parte de la comunidad.
- Riesgo de alucinación inherente al modelo base, no evaluado específicamente para este adaptador.
- En GPUs T4 (fp16) puede producirse desbordamiento en la capa 35 (`mlp.down_proj`); la model card incluye un parche manual para evitarlo.
- En Apple Silicon con cuantización 4-bit del base, los tokens japoneses pueden degradarse; se recomienda 6-bit o superior.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial que deben revisarse antes de producción.
- Idiomas limitados a japonés e inglés; no se documenta soporte para otras lenguas.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Kotobami/Bamii
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Informe técnico: https://arxiv.org/abs/2512.13607
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Versión MLX 6-bit del base (referenciada): https://huggingface.co/smcleod/Nemotron-Cascade-8B-mlx-6Bit
