# HungryDino/qwen_2.5_7b-eagle_numbers-collapse_p10_twf-run2-gen9

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario HungryDino y entrenado con las librerías Unsloth y TRL de Hugging Face. Se trata de un experimento de ajuste sobre la arquitectura Qwen2 de 7.000 millones de parámetros, publicado bajo licencia Apache 2.0. El nombre del repositorio sugiere un entrenamiento orientado a un comportamiento concreto (colapso numérico y un identificador de ejecución), aunque la model card no documenta el objetivo, el dataset ni la metodología empleados.

El modelo hereda las capacidades del Qwen2.5-7B-Instruct original: generación de texto, razonamiento, código y matemáticas, con una ventana de contexto nativa de 32.768 tokens ampliable a 131.072. Sin embargo, el ajuste fino puede haber alterado estos comportamientos, y no hay información publicada sobre el alcance del cambio.

La relevancia de este modelo es limitada para producción: no tiene descargas ni valoraciones, el repositorio ocupa solo 0,2 GB (lo que sugiere pesos en cuantización o un subconjunto de los mismos), y la documentación es prácticamente inexistente. Debe considerarse como un artefacto de investigación o experimento personal, no como un modelo validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada de Qwen2.5-7B-Instruct |
| Parametros totales | 7.600 millones (heredados del modelo base; no confirmado en la card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos, hasta 131.072 con RoPE scaling (heredado del base; no verificado tras el ajuste) |
| Tipos de cuantizacion | no disponible (el repo de 0,2 GB sugiere pesos reducidos, pero no se especifica el formato) |
| Idiomas soportados | en (declarado en la card); el base soporta 29 idiomas, pero el ajuste solo declara inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención de consultas agrupadas (GQA), normalización RMSNorm, activación SwiGLU y sesgo de atención QKV. El modelo base fue entrenado por Alibaba con 18 billones de tokens y posteriormente alineado mediante instrucciones y preferencias.

El ajuste fino de HungryDino se realizó con Unsloth (que acelera el entrenamiento aproximadamente 2 veces) y TRL. La model card no especifica el dataset, el número de tokens de entrenamiento, la técnica de ajuste (LoRA/QLoRA o full fine-tuning), ni si hubo RLHF o DPO. El nombre del repositorio ("eagle_numbers-collapse_p10_twf-run2-gen9") apunta a una ejecución experimental concreta, pero no se documenta su significado ni los hiperparámetros utilizados.

## Capacidades

- Generación de texto en inglés, heredada del modelo base.
- Razonamiento y resolución de problemas matemáticos (capacidad del base, no verificada tras el ajuste).
- Generación de código y soporte de tool calling / function calling (heredado de Qwen2.5-7B-Instruct).
- Capacidad multilingüe del base (29 idiomas), aunque la card solo declara inglés para este ajuste.
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) en la card.
- El efecto del ajuste sobre estas capacidades es desconocido.

## Casos de uso

- Investigación sobre ajuste fino: sirve como referencia para estudiar cómo un fine-tuning con Unsloth/TRL altera el comportamiento de Qwen2.5-7B-Instruct en tareas numéricas.
- Experimentos controlados de colapso numérico: el nombre del repo sugiere que puede usarse para analizar degradación de razonamiento matemático tras el ajuste.
- Evaluación comparativa de checkpoints: útil para comparar con el modelo base en benchmarks de aritmética y generación.
- Prototipado interno en inglés: puede desplegarse con transformers o TGI para pruebas de generación de texto, siempre que se valide su comportamiento.
- Reproducción de pipelines de entrenamiento: el repo documenta el uso de Unsloth y TRL, lo que permite replicar el flujo de ajuste.
- Docencia y formación: ejemplo de publicación de un fine-tuning con licencia permisiva para prácticas de despliegue.

No se recomienda su uso en producción sin una evaluación exhaustiva previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 15-16 GB para los 7.600 millones de parámetros.
- En cuantización 8 bits: en torno a 8 GB; en 4 bits: en torno a 4-5 GB (estimaciones para el tamaño del base, no confirmadas para este repo).
- GPU recomendadas: A100 40 GB, H100, L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 con cuantización 4 u 8 bits; en RTX 4060 Ti 16 GB con 4 bits.
- Opciones de despliegue: transformers, Text Generation Inference (TGI), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HungryDino/qwen_2.5_7b-eagle_numbers-collapse_p10_twf-run2-gen9 | 7.600 M (heredados) | 32.768 (heredado) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct (base) | 7.600 M | 32.768 / 131.072 | Apache 2.0 | Hugging Face, ampliamente usado |
| Mistral-7B-Instruct-v0.3 | 7.200 M | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct | 8.000 M | 128.000 | Llama 3.1 Community License | Hugging Face |

El rendimiento de este ajuste frente a las alternativas no está documentado.

## Limitaciones y advertencias

- Documentación mínima: no se especifican dataset, hiperparámetros ni metodología de entrenamiento.
- Riesgo elevado de degradación: el ajuste puede haber alterado capacidades del base (razonamiento, matemáticas, código) sin que se haya evaluado.
- Idiomas: la card solo declara inglés, aunque el base soporta 29 idiomas.
- Alucinaciones: riesgo inherente a los modelos de 7B, no evaluado tras el ajuste.
- Sesgos: no documentados; hereda los del modelo base y los del dataset de ajuste (desconocido).
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación hace desaconsejable su uso en producción.
- Repositorio de 0,2 GB: probablemente no contiene los pesos completos en FP16; verificar antes de desplegar.
- Sin descargas ni valoraciones: no hay evidencia de uso o validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HungryDino/qwen_2.5_7b-eagle_numbers-collapse_p10_twf-run2-gen9
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
