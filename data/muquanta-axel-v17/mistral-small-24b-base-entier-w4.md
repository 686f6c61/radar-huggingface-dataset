# muquanta-axel-v17/Mistral-Small-24B-Base-entier-W4

## Resumen

Mistral-Small-24B-Base-entier-W4 es una version cuantizada a 4 bits con inferencia puramente entera de Mistral-Small-24B-Base-2501, publicado por el usuario muquanta-axel-v17. El modelo mantiene los 23.572.116.480 parametros del original, pero los almacena en pesos empaquetados de 4 bits (dos pesos por byte) junto con componentes auxiliares en `int8` e `int16`, de modo que todas las operaciones (RMSNorm, embeddings rotatorios, atencion, softmax, SwiGLU y cabeza de salida) se ejecutan con aritmetica entera y el siguiente token se obtiene como argmax de logits enteros. No hay ningun tensor en punto flotante en el artefacto.

La relevancia practica es clara: el modelo original en BF16 ocupa 47,14 GB (43,91 GiB) y no cabe en tarjetas de 24 GB ni de 40 GB, mientras que esta version ocupa 15,82 GB (14,73 GiB) en disco y alcanza un pico de 22,59 GB de VRAM con 4.031 tokens en una NVIDIA L4, lo que permite servir un modelo de 24B en GPUs de 24 GB hasta 4K de contexto. La version v1.2 incorpora un kernel Triton fusionado de atencion de decodificacion Split-T que elimina el cuello de botella de decodificacion en contexto largo, con salidas verificadas bit a bit identicas a v1.1 y entre GPUs.

El modelo esta orientado a generacion de texto en ingles y su model card lo marca con `inference: false` en el Hub, por lo que requiere el runtime propio (`mistral_entier.py`) en lugar de los pipelines estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-Small-24B-Base-2501), inferencia entera con pesos W4 empaquetados |
| Parametros totales | 23.572.116.480 (el Hub muestra ~13,6 B porque cuenta elementos almacenados: dos pesos de 4 bits por byte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens en L4 24 GB con 0 OOM; probado a 4.031 tokens |
| Tipos de cuantizacion | W4 empaquetado (`uint8`, 2 pesos/byte) en capas lineales; `int8` en `v_proj`, `wte`, `lm_head` y correcciones de bajo rango; `int16`/`int64` en tablas y multiplicadores |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (un unico archivo de 15.820.532.088 bytes, 2.131 tensores enteros, 0 tensores en punto flotante) |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only heredada de Mistral-Small-24B-Base-2501. Esta version no reentrena el modelo: es una cuantizacion post-entrenamiento del checkpoint base en BF16. La innovacion tecnica esta en el esquema de cuantizacion y en el runtime: pesos lineales en W4 empaquetado con grupos de 32 y multiplicadores de reescalado en `int32`/`int64`, correcciones de bajo rango (`LR.A`, `LR.B`) en `int8`, proyecciones `v_proj` en `int8`, embeddings `wte` y cabeza `lm_head` en `int8` con escalas, y tablas de lookup enteras para RMSNorm, RoPE, SiLU y `exp`. El coste total es de 5,3692 bits por parametro sobre los 23,57 B del modelo original.

La v1.2 anade un kernel Triton de atencion de decodificacion con Split-T fusionado en `mistral_entier.py`, archivo identico bit a bit al compartido con Mistral-7B-v0.1-entier-W4 v1.2. El kernel reduce la sobrecarga de contexto un 90,5 % en A100 con `SPLIT_T = 16` y un 95,2 % en L4 con `SPLIT_T = 8`. No se dispone de informacion sobre datos de entrenamiento, RLHF o DPO especificos de esta version, ya que no hubo entrenamiento adicional.

## Capacidades

- Generacion de texto autoregresiva en ingles con aritmetica enteramente entera y siguiente token por argmax de logits enteros.
- Razonamiento y conocimiento general heredados del modelo base, con degradacion medida de -0,47 puntos de media en benchmarks zero-shot.
- Capacidades de codigo y matematicas heredadas del base, aunque no se han publicado evaluaciones especificas de HumanEval o GSM8K para esta cuantizacion.
- Determinismo estricto: salidas bit a bit identicas entre GPUs (A100 = L4) y entre versiones v1.1 y v1.2.
- No se menciona soporte de tool calling, function calling, modo agente ni modo thinking en la informacion disponible.
- No dispone de vision, audio ni multimodalidad.
- Multilingue: no, solo ingles.

## Casos de uso

- Servicio de generacion de texto en GPUs de 24 GB: el modelo cabe hasta 4K de contexto en una L4 con 22,59 GB de pico de VRAM, lo que permite desplegar un 24B donde el BF16 original no cabe. Apropiado para entornos con presupuesto de memoria ajustado.
- Decodificacion en contexto largo: el kernel Split-T mantiene 13,2 tok/s en L4 y 35,9 tok/s en A100 a 4.031 tokens, con una sobrecarga de contexto del 5-10 % frente al 16-32 % de v1.1. Util para tareas de resumen o finalizacion de documentos de hasta 4K tokens.
- Inferencia en entornos con requisitos de determinismo: la verificacion bit a bit entre GPUs y versiones permite usar el modelo en pipelines de evaluacion reproducible o auditoria de salidas.
- Despliegue en hardware entero o aceleradores que penalizan la aritmetica en punto flotante: al no existir tensores float, el modelo encaja en stacks con unidades enteras dedicadas.
- Prototipado de aplicaciones de NLP en ingles con presupuesto de VRAM de una sola tarjeta consumer de gama alta o profesional de 24 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: el model card publica perplexity en WikiText-2 y C4, fidelidad top-1 frente a BF16 (94,1 %) y KL media (0,026 nats), lo que lo convierte en una referencia util para estudiar el impacto de W4 con aritmetica entera.
- Uso como base para fine-tuning o destilacion posterior en ingles, siempre que se disponga de un runtime compatible con el formato entero.

## Benchmarks y rendimiento

Calidad (referencia = pesos BF16 de Mistral-Small-24B-Base-2501, mismo codigo y tokenizer):

| Metrica | BF16 | W4 | Diferencia |
|---|---|---|---|
| Peso en disco | 47,14 GB (43,91 GiB) | 15,82 GB (14,73 GiB) | -66,4 % |
| Perplexity WikiText-2 (test completo, ventanas de 2.048 tokens) | 5,290 | 5,391 | +1,9 % |
| Perplexity C4 (64 ventanas de 2.048 tokens) | 8,494 | 8,662 | +2,0 % |

Fidelidad frente a BF16 en 4 ventanas de WikiText-2 (8.192 posiciones): 94,1 % de acuerdo top-1, KL media (BF16 || W4) de 0,026 nats.

Benchmarks zero-shot con `lm-evaluation-harness 0.4.13` en A100 80 GB:

| Tarea | BF16 | W4 | Diferencia (IC 95 %) |
|---|---|---|---|
| ARC-Easy (`acc_norm`) | 84,89 | 84,09 | -0,80 [-1,43; -0,17] |
| ARC-Challenge (`acc_norm`) | 62,97 | 62,29 | -0,68 [-1,79; +0,43] |
| PIQA (`acc_norm`) | 82,75 | 83,35 | +0,60 [-0,11; +1,31] |
| WinoGrande (`acc`) | 80,03 | 79,08 | -0,95 [-1,97; +0,08] |
| HellaSwag (`acc_norm`, 2.000 ejemplos, semilla 1234) | 83,45 | 82,95 | -0,50 [-1,05; +0,05] |
| Media de diferencias | | | -0,47 pts |

El modelo entero elige la misma respuesta que BF16 entre el 94,7 % y el 98,5 % de las preguntas. En HellaSwag 10-shot (benchmark W4-BENCH-002, 2.000 de 10.042 preguntas, A100 40 GB): BF16 85,10 frente a W4 84,70, diferencia -0,40 [-0,85; +0,05], sin diferencia detectada y mismo acierto que BF16 en el 98,9 % de las preguntas.

Rendimiento de decodificacion (v1.2, kernel Split-T):

| GPU | `SPLIT_T` | tok/s a 16 tokens | tok/s a 4.031 tokens | Mejora a 4K vs v1.1 |
|---|---|---|---|---|
| NVIDIA A100-SXM4-40GB | 16 | 39,3 | 35,9 | x1,92 |
| NVIDIA L4 24 GB | 8 | 14,3 | 13,2 | x2,61 |

## Requisitos de hardware

- VRAM en disco: 15,82 GB (14,73 GiB). Pico de VRAM en inferencia: 22,59 GB con 4.031 tokens en NVIDIA L4.
- Cabe en GPU de 24 GB hasta 4K de contexto. No se recomienda en tarjetas de menos de 24 GB.
- GPUs recomendadas: NVIDIA L4 24 GB (14,3 tok/s a 16 tokens, 13,2 tok/s a 4K) y NVIDIA A100-SXM4-40GB (39,3 tok/s a 16 tokens, 35,9 tok/s a 4K). El BF16 original no cabe en GPUs de 24 GB ni de 40 GB.
- No cabe en GPUs consumer de gama media; en consumer de gama alta solo si se dispone de al menos 24 GB de VRAM.
- El despliegue no usa pipelines estandar: el Hub marca `inference: false` y requiere el runtime propio `mistral_entier.py` con el kernel Triton Split-T. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: los valores de tok/s anteriores son los unicos publicados; no se han publicado metricas de latencia por token ni de TTFT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Calidad de referencia |
|---|---|---|---|---|---|
| Mistral-Small-24B-Base-entier-W4 (este) | 23,57 B | hasta 4.096 tokens en L4 24 GB | W4 entero, 15,82 GB | apache-2.0 | Perplexity WikiText-2 5,391; HellaSwag 82,95 |
| mistralai/Mistral-Small-24B-Base-2501 (BF16) | 23,57 B | no disponible en la informacion | BF16, 47,14 GB | apache-2.0 | Perplexity WikiText-2 5,290; HellaSwag 83,45; no cabe en 24 GB ni 40 GB |
| Mistral-7B-v0.1-entier-W4 | no disponible | no disponible | W4 entero, mismo runtime `mistral_entier.py` | no disponible | no disponible |
| Otras cuantizaciones W4 de Mistral-Small-24B (GGUF, AWQ, GPTQ) | 23,57 B | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparativas frente a cuantizaciones GGUF, AWQ o GPTQ del mismo modelo base ni frente a otros modelos de tamano similar.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay evaluacion multilingue publicada.
- No es un modelo de chat ni tiene fine-tuning de instrucciones: es la version base, por lo que no incluye alineamiento conversacional ni formato de chat.
- La cuantizacion W4 introduce una degradacion media de -0,47 puntos en benchmarks zero-shot y un aumento de perplexity de en torno al 2 %; en tareas sensibles a precision puede ser insuficiente.
- Riesgo de alucinacion inherente a un modelo base de 24B sin RLHF ni filtros de seguridad; no se han publicado evaluaciones de seguridad ni de sesgos.
- El Hub marca `inference: false`: no funciona con los pipelines estandar de transformers y exige el runtime propio `mistral_entier.py` con kernels Triton, lo que limita la portabilidad a GPUs NVIDIA.
- El contexto practico esta limitado a unos 4.096 tokens en GPUs de 24 GB; no se han publicado resultados para ventanas mayores.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el runtime deben verificarse por separado; no se detallan restricciones adicionales en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el Hub, y la version es reciente (creada en noviembre de 2026), por lo que no existe validacion independiente de la comunidad.
- Los numeros de parametros mostrados por el Hub (~13,6 B) pueden inducir a error: el modelo conserva los 23,57 B del base, con dos pesos de 4 bits por byte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muquanta-axel-v17/Mistral-Small-24B-Base-entier-W4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Demo (Space): https://huggingface.co/spaces/muquanta-axel-v17/Mistral-Small-24B-entier-W4
- Modelo hermano con runtime compartido: https://huggingface.co/muquanta-axel-v17/Mistral-7B-v0.1-entier-W4
- Informe del benchmark HellaSwag 10-shot: `evaluation/W4-BENCH-002/report.md` (en el repositorio del modelo)
