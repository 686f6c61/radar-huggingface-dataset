# KyleDerErste/federfine-0.8b

## Resumen

federfine-0.8b es un ajuste fino completo (full fine-tune) del modelo base Qwen/Qwen3.5-0.8B-Base, desarrollado por KyleDerErste y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es la limpieza fiel de dictado por voz en aleman e ingles: recibe una transcripcion en bruto generada por un sistema ASR junto con una lista de terminos de dominio, y devuelve un texto corregido que respeta la intencion original del hablante. El modelo cuenta con 752.393.024 parametros y se distribuye tanto en formato safetensors (BF16) como en cuantizaciones GGUF (Q8_0 y Q4_K_M).

La relevancia de este modelo radica en su especializacion vertical: en lugar de competir como un asistente generalista, se posiciona como una pieza intermedia entre un motor de reconocimiento de voz y un sistema de procesamiento de lenguaje natural. Su contrato de prompt es deliberadamente simple (una linea de JSON con los campos `raw` y `terms`), lo que facilita su integracion en pipelines locales de dictado. El entrenamiento se realizo exclusivamente con datos sinteticos publicos, lo que elimina riesgos de privacidad derivados de transcripciones personales.

El modelo esta pensado como base publica para la herramienta feder y como punto de partida para adaptaciones LoRA privadas. Con un tamano de 0,8B parametros, puede ejecutarse en CPU o en GPU de consumo, lo que lo hace adecuado para aplicaciones de escritorio o entornos sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B-Base) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), Q8_0 (GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen/Qwen3.5-0.8B-Base (revision `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`), por lo que hereda la arquitectura transformer del modelo base. El ajuste se realizo sobre el 100% de los parametros (752.393.024 entrenables), con 1 epoca, tamano de batch efectivo de 16, optimizador AdamW con tasa de aprendizaje 8e-6, precision mixta FP16 con GradScaler y gradient checkpointing, ejecutado en una Tesla T4. Los pesos finales se guardaron en BF16.

Los datos de entrenamiento provienen del dataset publico sintetico KyleDerErste/federfine-data (revision `3ff5704cee78069bdd97b2b1a4e0bd67660d3a7b`), con 3.834 pares de entrenamiento, 1.054 identidades exactas y 200 pares de validacion. No se emplearon transcripciones ni grabaciones personales. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales. El contrato de prompt consiste en una linea de JSON ordenado con los campos `raw` (transcripcion bruta) y `terms` (lista de terminos de dominio), seguida de un salto de linea; la salida es la transcripcion limpia seguida de EOS.

## Capacidades

- Limpieza de dictado por voz: corrige transcripciones ASR en bruto preservando la intencion original del hablante.
- Preservacion de terminos de dominio: acepta una lista de terminos (`terms`) y mantiene su grafia correcta en la salida.
- Correccion de puntuacion, mayusculas y muletillas propias del habla espontanea.
- Soporte bilingue aleman-ingles en el mismo modelo.
- Salida determinista orientada a tareas de reescritura, no a generacion libre.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Integracion en pipelines de dictado local: el modelo se situa entre el motor ASR y la aplicacion final, limpiando la transcripcion bruta antes de mostrarla al usuario. Su tamano de 0,8B permite ejecutarlo en el mismo equipo donde corre el reconocimiento de voz.
- Aplicaciones de escritorio para profesionales germanoparlantes: medicos, abogados o periodistas que dictan notas y necesitan transcripciones limpias con terminologia tecnica preservada mediante la lista `terms`.
- Adaptacion LoRA privada: el modelo sirve como base publica para que organizaciones ajusten un modelo propio con vocabulario especifico sin partir de cero, gracias a la licencia Apache 2.0 y a los pesos abiertos.
- Procesamiento por lotes de transcripciones: con Q4_K_M (510 MB) y una latencia de ~430 ms por ejemplo en CPU, es viable limpiar cientos de transcripciones en un equipo sin GPU.
- Herramientas de accesibilidad: limpieza en tiempo real de dictado para usuarios con movilidad reducida, donde la latencia baja y el despliegue local son criticos.
- Evaluacion y benchmarking de tecnicas de limpieza de dictado: el modelo publica metricas detalladas (Exact, WER, CER, Term Recall, Distractor Rate) que sirven como referencia para comparar otros enfoques.
- Uso como componente en asistentes conversacionales bilingues de aleman e ingles que reciben entrada por voz y necesitan normalizar el texto antes de pasarlo a un LLM mayor.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (v0.4.0):

| Benchmark | Exact | Preserved | WER | CER | Term Recall | Distractor Rate |
|---|---:|---:|---:|---:|---:|---:|
| `examples.jsonl` (12) | 91,67% | 100,0% | 0,0351 | 0,0031 | — | — |
| `meaning.jsonl` (24) | 91,67% | — | 0,0124 | 0,0024 | — | — |
| `validation.jsonl` (200) | 75,50% | 100,0% | 0,0255 | 0,0075 | 94,44% | 0,0% |
| `intent_cases.jsonl` (24) | 87,50% | — | 0,0339 | 0,0220 | — | — |

Rendimiento por cuantizacion:

| Formato | Fichero | Tamano | `examples` Exact / WER | `meaning` Exact / WER | `intent_cases` Exact / WER | Latencia CPU |
|---|---|---:|---:|---:|---:|---:|
| BF16 (safetensors) | `model.safetensors` | 1,50 GB | 91,67% / 0,0351 | 91,67% / 0,0124 | 87,50% / 0,0339 | — |
| Q8_0 (GGUF) | `federfine-0.8b-q8_0.gguf` | 775 MB | 91,67% / 0,0351 | 91,67% / 0,0124 | 83,33% / 0,0452 | ~580 ms/ej |
| Q4_K_M (GGUF) | `federfine-0.8b-q4_k_m.gguf` | 510 MB | 91,67% / 0,0175 | 91,67% / 0,0124 | 91,67% / 0,0113 | ~430 ms/ej |

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB en BF16; ~0,8 GB en Q8_0; ~0,5 GB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16 (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo fue entrenado en una Tesla T4.
- Cabe en GPU de consumo sin problemas: si, en practicamente cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama para los ficheros GGUF; vLLM o TGI para los safetensors; endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: ~430 ms por ejemplo en CPU con Q4_K_M y ~580 ms con Q8_0, segun el autor. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de limpieza de dictado en la informacion proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3.5-0.8B-Base comparte arquitectura y tamano, pero no esta especializado en limpieza de dictado ni incluye el contrato de prompt JSON con lista de terminos.

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| federfine-0.8b | 752 M | No disponible | Limpieza de dictado de/en | Apache 2.0 |
| Qwen/Qwen3.5-0.8B-Base | ~0,8 B | No disponible | Modelo base generalista | Apache 2.0 (segun modelo base) |
| Alternativas especializadas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo soporta aleman e ingles; no se ha entrenado ni evaluado en otros idiomas.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con transcripciones muy largas.
- El rendimiento en `validation.jsonl` (75,50% Exact) es notablemente inferior al de los conjuntos pequenos (`examples`, `meaning`, `intent_cases`), lo que sugiere posible sobreajuste a los casos de ejemplo o mayor variabilidad en datos reales.
- El modelo esta entrenado exclusivamente con datos sinteticos; su comportamiento con transcripciones reales de ASR (ruido, acentos, solapamientos) no esta validado en la informacion disponible.
- Riesgo de alucinacion no cuantificado: al ser un modelo de reescritura, puede introducir cambios no solicitados en el texto; el autor reporta un Distractor Rate del 0,0% en validacion, pero no hay analisis de falsos positivos en otros conjuntos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B-Base debe verificarse por separado para confirmar compatibilidad de licencias en productos derivados.
- No se documentan mecanismos de seguridad, filtrado de contenido ni moderacion; en produccion conviene anadir capas de validacion posteriores.
- El contrato de prompt es estricto (JSON de una linea con `raw` y `terms`); entradas fuera de ese formato pueden degradar la calidad de forma impredecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KyleDerErste/federfine-0.8b
- Dataset de entrenamiento: https://huggingface.co/datasets/KyleDerErste/federfine-data
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Repositorio feder: https://github.com/KyleDerZweite/federfine
