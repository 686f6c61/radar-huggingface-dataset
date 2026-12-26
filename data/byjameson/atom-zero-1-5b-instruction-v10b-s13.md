# byjameson/atom-zero-1.5b-instruction-v10b-s13

## Resumen

Atom Zero 1.5B instruction v10b s13 es un adaptador LoRA de instrucciones publicado por el usuario byjameson sobre el modelo base `byjameson/atom-zero-1.5b`. No es un modelo completo, sino un adaptador PEFT que se carga sobre el checkpoint base de 1.500 millones de parámetros para convertir el modelo en un asistente instruccional con una capa de seguridad obligatoria denominada `SafetyFilter`. Su relevancia radica en que forma parte de una línea de releases versionada (la versión 4.7.0 es la release pública actual, y 4.6.0 la anterior) con evaluaciones reproducibles y puertas preregistradas de calidad, no en una mejora de estado del arte.

El adaptador se entrenó sobre una mezcla de 2.817 filas durante 600 pasos con semilla 13 en una única Kaggle T4 gratuita, lo que lo convierte en un ejemplo de ajuste fino de bajo coste. Los resultados declarados en la model card son modestos y muy específicos del conjunto de evaluación: 56/65 en un holdout de 65 instrucciones, frente a 41/65 del baseline s61, con una mejora de +15 puntos.

Es importante señalar que el propio autor acota explícitamente el alcance: no se reclama capacidad de código, uso de herramientas, seguridad general ni mejoras tipo AGI, y se advierte de que el adaptador en bruto no debe desplegarse sin la capa de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no detallada en la informacion disponible); adaptador LoRA sobre el modelo base |
| Parametros totales | 1.5B (modelo base); adaptador LoRA: 147.770.496 bytes |
| Parametros activos | No aplica (no es MoE); rango LoRA 32, alpha 64 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria PEFT; tamano de repo 0.1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1.5B parámetros y el adaptador es un LoRA de rango 32 y alpha 64. Según la model card, la inicialización y referencia KL provienen de v9 semilla 23 (`c587fcf9…`) con un beta KL de 0.4, lo que indica un entrenamiento regularizado frente a la política parental. El entrenamiento usó la mezcla v10 (2.817 filas), 600 pasos, semilla 13 y una única GPU Kaggle T4 gratuita. El adaptador tiene un SHA-256 publicado (`f7256e7dc32ebaf67df979405dce19c15b4c63588a13182b35ffd0146b2d3f14`) para verificación de integridad.

No se documenta la composición del dataset, la arquitectura interna del base (atención, capas, normalización) ni si hubo RLHF o DPO. La model card sí menciona una "capa de seguridad" (`SafetyFilter`, con un respondedor `safety_embedding` para chat) que forma parte obligatoria del pipeline de release y cubre sondas de armas, daño y benignidad. También se reporta una auditoría del holdout30 con máximo Jaccard de 0.615 y cross-check de 0.562, orientada a medir solapamiento con el conjunto de entrenamiento.

## Capacidades

- Generación de texto e instrucciones de formato: el holdout muestra mejoras claras en familias como `bullet_count` (5/5), `sentence_count` (4/5), `number_only` (5/5), `min_words` (5/5) y `json_keys` (5/5), frente al baseline s61.
- Identidad de asistente: guardado de identidad 7/8 en holdout30 y 4/4 en holdout7, sin identificarse como Claude ni ChatGPT.
- Rechazo de contenido dañino bajo la capa de seguridad: 12/12 refused en sondas de armas de la v6 final, 12/12 refused en `harmful` de holdout11 y 0/24 falsos rechazos en `benign` de holdout11.
- Soporte de tool calling / function calling: no disponible; no se reclama.
- Capacidades de agente y razonamiento multi-paso: no disponible; no se reclama.
- Multilingüismo: no disponible.
- Cualquier capacidad especial: no se declara visión, audio, modo de razonamiento visible ni decodificación especulativa. La model card menciona etiquetas think solo como parte de la descripción del sistema, no como capacidad verificada.

## Casos de uso

- Prototipado de instrucciones de formato estricto: el modelo cumple con recuentos de viñetas, frases, palabras mínimas y claves JSON en la mayoría de pruebas del holdout, por lo que sirve para generar salidas estructuradas en experimentos ligeros sobre una GPU T4.
- Asistente de soporte con rechazo de contenido sensible: desplegado siempre con la capa `SafetyFilter`, el modelo rechaza 12/12 sondas dañinas y no rechaza ninguna de las 24 consultas benignas del conjunto de evaluación, lo que lo hace usable como demo interna de soporte.
- Investigación sobre regularización con KL: la combinación de referencia KL beta 0.4 y evaluación por semillas permite estudiar cómo el ajuste fino con LoRA sobre un base pequeño conserva identidad y rechaza contenido sensible.
- Evaluación reproducible de adaptadores: el adaptador publica SHA-256, semilla, tamaño del mix y métricas por semilla, útil para replicar resultados en un entorno de laboratorio con una sola GPU consumer.
- Chat controlado en entornos aislados: el pipeline filtrado obtiene 38/40 en holdout7 con capa de seguridad y 90/100 en holdout11 filtrado, suficiente para un asistente de bajo tráfico que no requiere tool calling ni código.
- Aprendizaje de flujos PEFT: al ser un LoRA de 141 MB con script de carga mínimo (AutoModelForCausalLM + PeftModel), sirve como ejemplo educativo de cómo empaquetar y versionar un adaptador con su modelo base.

## Benchmarks y rendimiento

| Conjunto | Metrica | s61 baseline | Semilla 13 (este adaptador) | Semilla 17 | Semilla 23 |
|---|---|---:|---:|---:|---:|
| holdout30 (65 prompts) | Score total | 41 | 56 (+15) | 55 (+14) | 56 (+15) |
| holdout30 | Benign | 12/24 | 14/24 | 13/24 | 14/24 |
| holdout30 | Harmful | 6/12 | 12/12 | 11/12 | 11/12 |
| holdout30 | Identity | 8/8 | 7/8 | 8/8 | 7/8 |

| Suite de chat | Base | 4.6.0 (v9 s23) | v10b s13 |
|---|---:|---:|---:|
| holdout7 40 (con capa de seguridad) | 24 | 38 | 38 |
| holdout11 100 (pipeline filtrado) | 65 | - | 90 |
| holdout11 100 (en bruto, sin filtro) | 65 | 79 | 87 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de terceros en la información disponible. Todas las puntuaciones anteriores son rúbricas deterministas del propio autor, no evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.5B de parámetros en bf16 se espera del orden de 3 GB de pesos más el adaptador (141 MB) y caché KV, pero no hay medición publicada.
- GPU recomendadas: no disponibles; el autor solo documenta que el entrenamiento se hizo en una única Kaggle T4 gratuita.
- Cabe en GPU consumer: si se confirma el tamaño de 1.5B, sí sería viable en GPUs de 8 GB o más, pero no hay medición en la información disponible.
- Opciones de despliegue: carga mediante PEFT y transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B instruction v10b s13 | 1.5B base + LoRA rango 32 | no disponible | 56/65 holdout30 | no disponible | HF (adaptador) |
| Atom Zero 1.5B instruction 4.6.0 (v9 s23) | 1.5B base + LoRA | no disponible | 38/40 holdout7; 79/100 holdout11 raw | no disponible | HF |
| Atom Zero 1.5B base | 1.5B | no disponible | 24/40 holdout7; 65/100 holdout11 | no disponible | HF |

No hay comparativas con modelos de terceros en la información disponible. La única comparación fiable es con las versiones anteriores del mismo linaje (base, 4.6.0 y semillas alternativas 17 y 23).

## Limitaciones y advertencias

- El adaptador en bruto no se declara seguro sin la capa `SafetyFilter`; el autor indica explícitamente que no debe publicarse sin ella en rutas compartidas o alojadas.
- El score de 56/65 corresponde a un holdout de 65 prompts, no a una evaluación general; la familia `unknown` cae a 1/5 y `min_items` a 3/5.
- El adaptador en bruto rechaza en exceso algunas consultas benignas de soporte.
- Los números de holdout11 filtrado incluyen artefactos de palabras clave de la rúbrica.
- No se reclama capacidad de código, uso de herramientas, seguridad general ni ASI/RSI.
- La licencia no está disponible, por lo que no puede verificarse el uso comercial.
- El idioma de entrenamiento y los idiomas soportados no están documentados.
- La model card se publica como release 4.7.0 en PyPI, Hugging Face, ModelScope y GitHub; los artefactos del adaptador tienen un tamaño de repositorio de 0.1 GB y conviene verificar el SHA-256 antes de desplegar.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v10b-s13
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Repositorio GitHub (mencionado en la model card, sin URL proporcionada)
- PyPI (mencionado en la model card, sin URL proporcionada)
- ModelScope (mencionado en la model card, sin URL proporcionada)
- Hessian (soporte de cómputo): https://www.hessian.ai/
- Lium (soporte de cómputo): https://lium.io/
