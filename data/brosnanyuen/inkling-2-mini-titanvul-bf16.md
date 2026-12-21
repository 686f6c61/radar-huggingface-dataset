# brosnanyuen/inkling-2-mini-titanvul-bf16

## Resumen

Inkling-2-Mini · TitanVul es un ajuste fino (fine-tune) del modelo base `thinkingmachines/Inkling-2-Mini` publicado por el usuario `brosnanyuen` en Hugging Face. Se trata de un clasificador binario de vulnerabilidades (vulnerable/fixed) para funciones de código individuales, entrenado sobre el split completo de entrenamiento de TitanVul (65.802 pares) y evaluado sobre BenchVul. El modelo resultante se distribuye como pesos completos fusionados en bf16, tras aplicar un adaptador LoRA (r=8, α=16) sobre el tronco congelado.

El modelo base es un transformer de tipo MoE con 26.386.415.616 parámetros totales, 128 expertos y un núcleo con bucle de 3 pasadas (3-pass looped core), con soporte multimodal image-text-to-text y una arquitectura denominada `Inkling2LoopForConditionalGeneration`. El ajuste se orienta a la detección de seguridad en código, con especial énfasis en la clasificación fiable de funciones vulnerables frente a corregidas.

La relevancia actual del modelo reside en su rendimiento en BenchVul (MCC 0.7048, ROC-AUC 0.9159 sobre 2.099 muestras), que lo sitúa al nivel de alternativas de mayor tamaño como gemma-4-12B bf16 (MCC 0.7065) en la misma tarea, con una licencia permisiva Apache 2.0 y compatibilidad con el ecosistema `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo en bucle de 3 pasadas (`Inkling2LoopForConditionalGeneration`) |
| Parametros totales | 26.386.415.616 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (durante el entrenamiento se usó max-len 512 y max-code 400) |
| Tipos de cuantizacion | int4 (expertos, group 128) y fp8 (lineales del tronco) en entrenamiento; el repo se distribuye en bf16 |
| Idiomas soportados | code, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (26 shards, 49,2 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `thinkingmachines/Inkling-2-Mini`: un transformer de mezcla de expertos (MoE) con 128 expertos y un núcleo con bucle de 3 pasadas. El ajuste fino se realizó mediante LoRA (r=8, α=16, dropout 0.05) sobre las proyecciones `q_proj.linear`, `k_proj.linear`, `v_proj.linear`, `o_proj.linear` y `o_proj.gate_proj`, lo que supone 4,37 M parámetros entrenables. El tronco se mantuvo congelado en precisión de 4 bits: expertos en int4 (group 128) y lineales del tronco en fp8, desempaquetados a fp8 para `torch._scaled_mm` con escalas de activación dinámicas potencia de dos por tensor.

El entrenamiento se llevó a cabo sobre el split completo de TitanVul (`tv_train.jsonl`, 65.802 pares, 1 época, semilla 42) durante 16.451 pasos (16.451 actualizaciones), con una tasa de aprendizaje de 2e-5 con decaimiento coseno, warmup del 3 %, clipping de 1.0, batch de 4 y acumulación de gradiente 1. La longitud máxima de secuencia fue 512 y la longitud máxima de código 400. El entrenamiento se ejecutó en 1× AMD Radeon AI PRO R9700 (gfx1201) durante 3.445,6 minutos (57,4 h), procesando 25.229.344 tokens a 122 tok/s, con un pico de VRAM de 25,1 GB y 0 batches omitidos. La pérdida descendió de 13,5 a 0,337, con una norma de gradiente media de 4,81.

## Capacidades

- Clasificación binaria de vulnerabilidades (vulnerable/fixed) para funciones de código individuales.
- Evaluación mediante probabilidad de secuencia bidireccional sobre las etiquetas `Yes`/`No`, con `p(vulnerable) = softmax([lp_Yes, lp_No])[0]`.
- Soporte de generación de texto y conversación (pipeline `text-generation`, tags `conversational` y `code`).
- Capacidades multimodales de image-text-to-text heredadas del modelo base (`AutoModelForImageTextToText`, `processor_config.json`).
- Soporte de plantilla de chat (`chat_template.jinja`) y tokenizador compatible con `transformers`.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Capacidades multilingües limitadas a código y inglés (`code`, `en`).
- No se ha documentado soporte explícito de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Revisión automática de pull requests: el modelo puede puntuar cada función modificada en un PR y marcar como vulnerable o corregida según la probabilidad de la etiqueta `Yes`, integrándose en pipelines de CI/CD para bloquear merges con riesgo de seguridad.
- Análisis estático asistido por IA en pipelines de seguridad: uso del modelo como clasificador adicional junto a herramientas SAST tradicionales para reducir falsos positivos en funciones marcadas como sospechosas.
- Detección de regresiones de seguridad en bases de código heredadas: clasificación masiva de funciones extraídas de repositorios históricos para priorizar auditorías manuales en los casos con mayor probabilidad de vulnerabilidad.
- Generación de parches asistida: combinación del modelo con el base para proponer la versión corregida de una función y validar con el clasificador si el parche resultante es efectivamente `fixed`.
- Monitorización de código generado por IA: filtrado de funciones producidas por asistentes de código antes de su integración, usando el clasificador como puerta de calidad de seguridad.
- Investigación en detección de vulnerabilidades: uso como línea base reproducible sobre BenchVul (n=2.099) con métricas publicadas (MCC, F1, ROC-AUC, PR-AUC, ECE) para comparar nuevos enfoques.
- Clasificación por CWE y por lenguaje: el archivo `evals/eval_hf_full.json` incluye resultados desglosados por CWE y por lenguaje, lo que permite usar el modelo para priorizar según el tipo de debilidad.

## Benchmarks y rendimiento

Resultados en BenchVul (n=2.099, probabilidad bidireccional Yes/No):

| Metrica | Valor |
|---|---:|
| MCC | 0.7048 |
| Accuracy | 0.8523 |
| F1 | 0.8507 |
| ROC-AUC | 0.9159 |
| PR-AUC | 0.9180 |
| ECE | 0.1088 |
| Umbral | 0.5174 |
| MCC en mundo real (n=379) | 0.6825 |
| MCC sintetico (n=1.720) | 0.7238 |

Comparativa en los mismos 2.099 prompts:

| Modelo | Pares de entrenamiento | MCC | Accuracy | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini (este repo) | 65.802 | 0.7048 | 0.8523 | 0.8507 | 0.9159 |
| gemma-4-12B bf16 | 65.802 | 0.7065 | 0.8514 | 0.8586 | 0.9229 |
| clef-flash fp8 single-copy | 65.802 | 0.6360 | 0.8152 | 0.8018 | 0.8862 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo ocupa 49,2 GiB en 26 shards, por lo que no cabe en una GPU de 32 GB; se requiere al menos una GPU de 48 GB o repartir con `device_map="auto"` en varias GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para la versión bf16 fusionada.
- Para huella reducida, el autor recomienda usar el adaptador `brosnanyuen/inkling-2-mini-titanvul-lora` junto con la ruta de 4 bits del base.
- Entrenamiento de referencia: 1× AMD Radeon AI PRO R9700 (gfx1201) con pico de 25,1 GB en 4 bits (int4 expertos + fp8 tronco).
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput de referencia durante el entrenamiento: 122 tok/s (no equivale necesariamente al throughput de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MCC (BenchVul) | ROC-AUC | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini · TitanVul (este repo) | 26,4 B (MoE) | no disponible | 0.7048 | 0.9159 | apache-2.0 |
| gemma-4-12B bf16 | no disponible | no disponible | 0.7065 | 0.9229 | no disponible |
| clef-flash fp8 single-copy | no disponible | no disponible | 0.6360 | 0.8862 | no disponible |

## Limitaciones y advertencias

- Entrenamiento con una única semilla (42), lo que limita la estimación de la varianza de los resultados.
- El umbral del archivo de evaluación está ajustado sobre el propio conjunto de evaluación, por lo que Accuracy y F1 son optimistas por construcción; MCC y ROC-AUC son independientes del umbral.
- `max-len 512` y `max-code 400` truncan funciones largas, lo que puede degradar la clasificación en funciones extensas.
- El repo contiene pesos bf16 fusionados (49 GiB) que no caben en una GPU de 32 GB; para despliegues con huella reducida debe usarse el adaptador LoRA con la ruta de 4 bits.
- Idiomas limitados a código e inglés (`code`, `en`); no se documenta soporte de otros idiomas naturales.
- ECE de 0.1088 indica calibración imperfecta de las probabilidades; conviene recalibrar si se usan umbrales estrictos en producción.
- No se dispone de información sobre sesgos específicos del ajuste; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación en la generación de texto libre, aunque la tarea principal es de clasificación binaria.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero debe verificarse la licencia del modelo base `thinkingmachines/Inkling-2-Mini` (no disponible en la información proporcionada).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/brosnanyuen/inkling-2-mini-titanvul-bf16
- Adaptador LoRA: https://huggingface.co/brosnanyuen/inkling-2-mini-titanvul-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código, parches y evaluador: https://github.com/BrosnanYuen/pytorch_clef_flash_fp8
