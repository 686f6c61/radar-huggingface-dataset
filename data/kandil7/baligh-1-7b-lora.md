# Kandil7/Baligh-1.7B-lora

## Resumen

Baligh-1.7B v0 es un adaptador LoRA de ajuste fino por instrucciones (SFT) orientado al arabe y especializado en conocimiento islamico, desarrollado por Kandil7 (Baligh Team). Se construye sobre el modelo base `unsloth/Qwen3-1.7B-Base`, un transformer causal de 1.700 millones de parametros perteneciente a la familia Qwen3. El repositorio no contiene un modelo completo fusionado, sino unicamente los pesos del adaptador PEFT, que deben cargarse sobre el modelo base.

El modelo resuelve el problema de la escasa cobertura de arabe formal (fusha) y dominio islamico en modelos generalistas de pequeno tamano. Para ello combina una fase de preentrenamiento continuado (CPT) sobre corpus arabes de gran escala con una fase de SFT sobre datasets de instrucciones arabes (CIDAR, evol-instruct-arabic) y fatwas. El resultado es un adaptador de ~0,1 GB que anade capacidades de respuesta a preguntas, resumen y extraccion estructurada en arabe.

Es relevante por su enfoque de bajo coste: al ser un adaptador QLoRA de rango 16 sobre un modelo de 1.7B, puede entrenarse y desplegarse en hardware modesto, lo que lo hace accesible para experimentacion en nichos linguisticos poco cubiertos. Su ventana de contexto efectiva es de 2.048 tokens en esta version, muy por debajo del maximo arquitectonico del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), adaptador LoRA sobre modelo base |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA r=16, alpha=16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativos (arquitectura); 2.048 tokens entrenados (ventana efectiva en v0) |
| Tipos de cuantizacion | Base entrenado en QLoRA 4-bit NF4; el adaptador se publica en safetensors (precision del adaptador, no cuantizado) |
| Idiomas soportados | Arabe (principal, fusha) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal de la familia Qwen3 con 28 capas, atencion GQA con 16 cabezas de consulta y 8 de clave/valor, y dimension oculta de 2.048. Sobre el se aplica un adaptador LoRA entrenado con QLoRA en 4 bits NF4, con rango 16 y alpha 16, usando enmascaramiento de perdida solo en los tokens de completado (completion-only loss) para el ajuste por instrucciones. No se ha aplicado escalado RoPE, por lo que la ventana efectiva queda limitada a los 2.048 tokens de entrenamiento.

El entrenamiento consta de dos fases. La primera es un preentrenamiento continuado (CPT) con ArabicWeb24 (70%), ArabicText-Large (20%) y The Arabic Pile (10%), mas un ciclo islamico con colecciones de hadices, QA del Coran y textos coranicos, con longitud de secuencia de 2.048. La segunda fase es SFT sobre CIDAR (40%), evol-instruct-arabic (35%), islamweb_fatwa (15%) y un 10% de resumen, con tasa de aprendizaje 1e-4 y scheduler coseno. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en arabe formal e ingles.
- Respuesta a preguntas y asistencia en conocimiento islamico (Coran, Hadices, Fiqh, Tafsir) como apoyo al estudio.
- Resumen y reformulacion de texto en arabe.
- Extraccion de salida estructurada, por ejemplo JSON.
- Conversacion multi-turno dentro de la ventana efectiva de ~2K tokens.
- Capacidades multilingues limitadas a arabe e ingles.
- No se documenta soporte nativo de tool calling, agentes, vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think en esta version.

## Casos de uso

- Asistencia al estudio de textos islamicos: el adaptador responde preguntas sobre Coran, Hadices y Fiqh como material de apoyo, apoyandose en el ajuste sobre islamweb_fatwa y corpus coranicos; siempre con verificacion humana.
- Atencion al cliente en arabe: gestion de conversaciones multi-turno en fusha dentro de la ventana de 2K tokens, adecuado para consultas acotadas de soporte.
- Resumen de documentos arabes: sintesis de articulos o informes en arabe formal, aprovechando el 10% de datos de resumen del SFT.
- Extraccion estructurada de datos: conversion de texto arabe a JSON para pipelines de procesamiento, gracias a las capacidades de salida estructurada declaradas.
- Prototipado rapido de aplicaciones en arabe: al ser un adaptador de 0,1 GB sobre un base de 1.7B, permite iterar con recursos de GPU limitados.
- Investigacion en ajuste fino de bajo coste: sirve como referencia reproducible de un pipeline CPT + SFT con QLoRA sobre un modelo pequeno para un idioma de bajos recursos.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MMLU-Arabic | No evaluado (problema de esquema en el dataset upstream) |
| CIDAR ROUGE-L | Pendiente (TBD) |
| Sunni-core (subconjunto auto-puntuado) | Pendiente (TBD) |
| Perplejidad en arabe | No medida |

No se han publicado resultados de benchmarks numericos en la informacion disponible. La evaluacion se ejecuta con decodificacion greedy (`do_sample=false`) para reproducibilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.7B en fp16 ocupa aproximadamente 3,4 GB de pesos; el adaptador anade una fraccion minima. Cabe holgadamente en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090); para mayor throughput, A100 o H100 en despliegue por lotes.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el base), vLLM o TGI tras fusionar el adaptador con el modelo base; llama.cpp u Ollama requieren convertir el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baligh-1.7B v0 (este) | 1.7B (adaptador LoRA) | 2K efectivos / 32K nativos | Arabe + islamico, SFT | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3-1.7B-Base | 1.7B | 32K nativos | Modelo base generalista | Apache-2.0 | Hugging Face |
| Alternativas arabes especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos arabes especializados en la informacion proporcionada.

## Limitaciones y advertencias

- No sustituye a academicos islamicos cualificados; no debe usarse para emitir dictamenes religiosos (fatwa).
- Riesgo de alucinacion, especialmente en dictamenes religiosos o citas; verificar contra textos fuente.
- Entrenado y evaluado principalmente en arabe formal (fusha); el rendimiento en dialectos puede variar.
- La ventana efectiva es de 2K tokens en esta version, no los 32K maximos de la arquitectura.
- El conocimiento esta limitado a la fecha de corte de los datos de entrenamiento.
- No apto para decisiones de alto riesgo.
- Es un adaptador, no un modelo completo: requiere cargar el modelo base `unsloth/Qwen3-1.7B-Base` para funcionar.
- Licencia Apache-2.0 permite uso comercial, sujeto a las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Kandil7/Baligh-1.7B-lora
- Repositorio fuente: https://github.com/Kandil7/Baligh-1.7B
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B-Base
- Modelo completo referenciado en la model card: https://huggingface.co/Kandil7/Baligh-1.7B
