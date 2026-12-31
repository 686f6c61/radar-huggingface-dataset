# mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-LoRA

## Resumen
NemoChonk-Nano-95B-A7B-Omni-v3-LoRA es un adaptador LoRA (librería PEFT) publicado por el usuario mcgonzo sobre el modelo base `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, una variante derivada de la familia NemoChonk-Nano de 95B parámetros con 7B activos (arquitectura MoE, según la nomenclatura A7B). El adaptador se orienta a eliminar regresiones de bucles de razonamiento (thinking loops), mejorar la calidad de escritura en alemán, el tool calling con salida JSON estructurada y la precisión de razonamiento, manteniendo un tamaño reducido (30,3 MB en safetensors, 28,9 MB en GGUF).

Se entrenó con rango 24 (alpha 24,0) combinando 38 filas curadas, 75 trazas de replay OpenThoughts con etiquetas think, 19 prompts RLVR y 6 pares DPO-P anti-loop, y se comprimió mediante SVD con una energía mínima retenida del 90,295%. El adaptador fue seleccionado como ganador en una comparativa A/B de cinco candidatos ejecutada en vivo en el puerto 8080, con una puntuación de 140,00 y cobertura de repetición 0,0000. Su relevancia actual reside en que demuestra un ajuste ligero y verificable para mitigar bucles de razonamiento en modelos MoE grandes sin necesidad de reentrenar ni distribuir pesos completos.

La ficha se publica bajo la licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en Hugging Face) y su pipeline declarado es image-text-to-text, lo que indica capacidades multimodales heredadas del modelo base, aunque la model card no detalla las modalidades exactas soportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE; arquitectura interna del modelo base no disponible |
| Parametros totales | 95B en el modelo base (nomenclatura NemoChonk-Nano-95B); adaptador LoRA de 30,3 MB en safetensors |
| Parametros activos | 7B en el modelo base (nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante `variant-omni-v3.gguf`, 28,9 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles (la card menciona mejora en alemán, pero no lista idiomas oficiales) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta HF: other) |
| Formato de pesos | safetensors (LoRA PEFT) y GGUF |

Datos adicionales del adaptador: rango r=24, alpha=24,0, escala DELTA-WiSE d=0,50; calidad espectral min_energy=90,295%, mean_b_norm=0,34072, max_b_norm=0,4229. Composición nocturna con `host-env/raw-current.gguf` vía `host-tinylora compose` (r=152, 38,16 MB, min_energy_retained=1,0).

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 24 aplicado sobre un modelo base MoE de 95B parámetros totales y 7B activos (según la nomenclatura A7B). El entrenamiento combinó 38 filas curadas de razonamiento, herramientas y alemán con 75 trazas de replay OpenThoughts que incorporan etiquetas think (189 ejemplos en total), 19 prompts RLVR y 6 pares DPO-P anti-loop orientados a suprimir repeticiones. Tras el entrenamiento, el adaptador se comprimió mediante SVD con una energía mínima retenida del 90,295%.

La innovación principal es el enfoque anti-loop: se documenta una cobertura de repetición de 0,0000 en la evaluación A/B, frente a valores de 0,1304 y 0,1313 en los candidatos runner-up. El adaptador se validó en un entorno en vivo (puerto 8080) frente a cuatro candidatos LoRA/SuperMix y se promovió como ganador. El despliegue se realiza mediante el motor Strata (`strata-nemochonk`) con el adaptador GGUF cargado como LoRA sidecar (`--lora omni=variant-omni-v4-standalone.gguf:1.00`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF adicional.

## Capacidades
- Generación de texto y razonamiento, con mitigación de bucles de razonamiento (anti-loop) verificada en evaluación A/B.
- Tool calling estructurado con salida JSON, según el objetivo declarado del adaptador.
- Escritura en alemán mejorada, según la model card.
- Pipeline declarado image-text-to-text, lo que sugiere capacidades multimodales imagen-texto heredadas del modelo base (no detalladas).
- Razonamiento con modo think (etiquetas think), según las trazas de replay OpenThoughts empleadas en el entrenamiento.
- Capacidades RLVR (razonamiento verificable con recompensa) presentes en el entrenamiento, aunque no se documentan tareas específicas.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles (solo se menciona alemán).

## Casos de uso
- Asistentes de razonamiento en producción: el adaptador reduce bucles de repetición (cobertura 0,0000 en la evaluación A/B), lo que lo hace adecuado para pipelines donde la generación degenerativa dispara costes y latencia.
- Tool calling con JSON estructurado: el ajuste específico en ejemplos de herramientas permite integrar el modelo en orquestadores de agentes que requieren salidas JSON válidas.
- Generación de contenido en alemán: la mejora declarada en escritura alemana lo hace útil para aplicaciones de redacción y atención al cliente en ese idioma.
- Modelos multimodales imagen-texto: el pipeline image-text-to-text permite describir imágenes, extraer información de capturas o documentos escaneados (modalidades exactas no detalladas).
- Despliegue ligero sobre modelos MoE grandes: al ser un adaptador de 28,9 MB en GGUF, puede aplicarse sobre el modelo base cuantizado sin redistribuir pesos completos, útil en entornos con VRAM limitada mediante offloading a host.
- Evaluación y benchmarking interno: el formato LoRA permite intercambiar adaptadores y comparar variantes (SuperMix, anti-loop) en un mismo servidor, como se documenta en la evaluación A/B en vivo.
- Investigación sobre mitigación de bucles: los pares DPO-P anti-loop y las métricas de cobertura de repetición sirven como referencia metodológica para otros equipos que ajusten modelos MoE.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card incluye una evaluación A/B interna en vivo (puerto 8080) con cinco candidatos:

| Candidato | Puntuación | Bucles | Cobertura máx. | Em-dash | Sondas | Veredicto |
|---|---:|---:|---:|---:|---|---|
| v4 (Omni-v4) | 140,00 | 0 | 0,0000 | 0 | 2/5 (10/20) | Ganador (desplegado) |
| pre3 (pre-antislop) | 126,70 | 0 | 0,1304 | 0 | 1/5 (9/20) | Runner-up (rollback) |
| sm10 (SuperMix 1.0) | 126,69 | 0 | 0,1313 | 0 | 1/5 (9/20) | Runner-up |
| sm0 (SuperMix 0.0) | 124,00 | 0 | 0,0000 | 0 | 1/5 (7/20) | Eliminado |
| sm05 (SuperMix 0.5) | 119,00 | 0 | 0,0000 | 1 | 1/5 (7/20) | Eliminado |

Estos datos provienen de una evaluación interna del autor y no son comparables con benchmarks públicos.

## Requisitos de hardware
- VRAM del adaptador: despreciable; el GGUF del LoRA ocupa 28,9 MB y la card indica 0 MiB de VRAM en pinned-host con el motor Strata.
- VRAM del modelo base: el modelo base MoE de 95B parámetros totales y 7B activos no cabe en GPU de consumo en precisión completa; las necesidades dependen de la cuantización y del offloading (no detalladas en la información disponible).
- GPU recomendadas: no disponibles. Un MoE de 7B activos puede ejecutarse con cuantización en GPUs de gama alta (A100, H100) o consumer con suficiente memoria para los pesos totales cuantizados; no se confirman valores concretos.
- Cabe en GPU consumer: no confirmado; depende de la cuantización del modelo base y del soporte de offloading del motor Strata.
- Opciones de despliegue: motor Strata (`strata-nemochonk`) documentado en la card; GGUF permite teóricamente llama.cpp u Ollama, pero no se confirma compatibilidad. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Omni-v3-LoRA (este) | 95B totales / 7B activos + LoRA r=24 | no disponible | A/B interno: 140,00 | mistral-5-ecosystem-open-weight-license | Hugging Face (mcgonzo) |
| NemoChonk-Nano-95B-A7B-Preview-uncensored (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face (spellbreak) |
| NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar | adaptador sidecar | no disponible | no disponible | no disponible | Hugging Face (mcgonzo) |
| NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3 (baked) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face (mcgonzo) |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias
- El modelo base está etiquetado como "uncensored", lo que implica ausencia de filtros de seguridad y riesgo de generar contenido inapropiado en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad fuera de la A/B interna; los modelos de razonamiento con modo think pueden producir cadenas plausibles pero incorrectas.
- Los benchmarks son internos (evaluación A/B en vivo con puntuación propia de 140,00) y no comparables con MMLU, HumanEval u otros estándares.
- Idiomas soportados no disponibles; las mejoras documentadas se centran en alemán y no se garantiza calidad en castellano u otros idiomas.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Licencia `mistral-5-ecosystem-open-weight-license`: deben revisarse las restricciones de uso comercial del ecosistema Mistral 5 antes de desplegar en producción.
- Dependencia del motor Strata: la configuración documentada usa `strata-nemochonk`; la compatibilidad con otros runners (vLLM, llama.cpp, Ollama) no está confirmada.
- Repositorio con 0 descargas y 1 like: ecosistema muy reducido, sin validación independiente de la comunidad.
- El adaptador se entrenó con un conjunto pequeño (189 ejemplos + 19 RLVR + 6 pares DPO-P), lo que puede limitar la generalización fuera de los dominios cubiertos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-LoRA
- Modelo base: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo completo (baked): https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Spellbreak-Omni-v3
- Loop sidecar: https://huggingface.co/mcgonzo/NemoChonk-Nano-95B-A7B-Omni-v3-Looped-Sidecar
