# metazero/Inkling-2-Mini-pi-adapted-GGUF

## Resumen

Inkling-2-Mini-pi-adapted es un modelo de lenguaje multimodal (texto e imagen) desarrollado originalmente por Thinking Machines y posteriormente adaptado por el equipo de `harness-hub` mediante aprendizaje por refuerzo AsyncGRPO para funcionar como agente de programación dentro del arnés `pi`. La versión aquí descrita es una recopilación de cuantizaciones GGUF publicadas por el usuario `metazero`, pensadas para su uso con `llama.cpp` y orientadas a despliegues locales de agentes de código.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.070 millones de parámetros totales, según los datos reales de safetensors, y conserva la totalidad de las 96 tensores de atención adaptados mediante LoRA en precisión `Q8_0` en todas las cuantizaciones del repositorio. Esta decisión de diseño busca preservar la fidelidad del ajuste fino realizado sobre la atención, que es precisamente donde reside la adaptación al arnés de agente.

La relevancia actual del repositorio radica en que ofrece un abanico de cuantizaciones derivadas directamente de BF16 (sin doble cuantización desde Q8) con métricas de divergencia KL frente a `Q8_0` sobre WikiText-2 y sobre Terminal-Bench 2.1, lo que permite elegir el compromiso entre tamaño, calidad y VRAM de forma informada. El repositorio ocupa 238,3 GB e incluye variantes desde 8,56 GB hasta más de 22 GB, cubriendo desde GPUs de 12 GB hasta configuraciones de 32 GB o Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer con adaptación LoRA en atención (etiqueta `inkling2_loop`) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 64k tokens (referenciado en la tabla de VRAM objetivo) |
| Tipos de cuantizacion | UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, IQ4_NL, NVFP4, Q4_K_M, Q5_K_M, Q6_K, UD-Q8_K_XL, entre otras |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivados de BF16; tensores LoRA de atención en Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, una arquitectura de mezcla de expertos con unos 26.070 millones de parámetros totales, y fue adaptado por `harness-hub` mediante aprendizaje por refuerzo con el algoritmo AsyncGRPO para el arnés de agente de programación `pi`, operando con `reasoning_effort="high"`. La etiqueta `inkling2_loop` sugiere un mecanismo de bucle o iteración interna propio de la familia Inkling 2, aunque la información disponible no detalla su funcionamiento exacto.

La innovación técnica más destacable de esta publicación es el proceso de cuantización: todas las variantes se derivan directamente de BF16 (evitando la doble cuantización desde Q8) y mantienen los 96 tensores de atención adaptados por LoRA en `Q8_0` en los bloques `blk.0` a `blk.23` (`attn_q`, `attn_k`, `attn_v`, `attn_output`). Se emplean calibraciones `imatrix` y cuantizaciones dinámicas de `unsloth` (UD-*), además de una variante NVFP4 para hardware Blackwell. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles sobre las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de razonamiento de alto esfuerzo (`reasoning_effort="high"`).
- Procesamiento de imagen y texto (`image-text-to-text`), lo que permite entrada multimodal.
- Programación y tareas de agente de código, optimizado específicamente para el arnés `pi`.
- Soporte de agentes y razonamiento multi-paso mediante el adaptador de arnés (`harness-adapter`).
- Compatibilidad con `llama.cpp` y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Modo de pensamiento explícito: no confirmado en la información disponible.

## Casos de uso

- Agente de programación local: el modelo está adaptado específicamente al arnés `pi` con `reasoning_effort="high"`, por lo que puede ejecutar tareas de edición de código, navegación de repositorios y resolución de incidencias en un entorno de agente con contexto de 64k tokens.
- Asistente de terminal y automatización de shell: la evaluación sobre Terminal-Bench 2.1 indica que el modelo está orientado a tareas de línea de comandos; puede integrarse en flujos de trabajo que requieran interpretar salida de terminal y proponer comandos.
- Despliegue en estaciones de trabajo con 12 GB de VRAM: la variante `UD-Q2_K_XL` (9,21 GB) permite ejecutar el modelo en GPUs de gama media manteniendo un 88,6% de coincidencia top-1 frente a `Q8_0`.
- Servicio de atención al desarrollador con contexto largo: los 64k tokens de ventana permiten mantener conversaciones con documentación extensa o historiales de incidencias largos dentro de un mismo contexto.
- Análisis de capturas de pantalla y diagramas: la capacidad `image-text-to-text` permite interpretar imágenes junto con texto, útil para revisar interfaces, diagramas de arquitectura o mensajes de error capturados.
- Inferencia en Apple Silicon: la variante `UD-Q8_K_XL` (22,44 GB) o `Q6_K` (23,60 GB) están pensadas para configuraciones de 32 GB o más, incluyendo memoria unificada de equipos Apple.
- Evaluación de calidad de cuantizaciones: el repositorio incluye métricas KLD por variante, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en un MoE adaptado por LoRA.

## Benchmarks y rendimiento

Los datos disponibles son métricas de divergencia KL frente a `Q8_0` sobre WikiText-2 y sobre Terminal-Bench 2.1 (held-out, `reasoning_effort="high"`), no resultados de benchmarks de capacidad como MMLU o HumanEval.

| Variante | Tamano | KLD WikiText-2 | Top-1 igual | PPL | KLD TB-2.1 | Top-1 TB-2.1 |
|---|---:|---:|---:|---:|---:|---:|
| UD-IQ2_XXS | 8,56 GB | 0,0942 | 86,9% | 7,6500 | no disponible | no disponible |
| UD-Q2_K_XL | 9,21 GB | 0,0737 | 88,6% | 7,5054 | no disponible | no disponible |
| UD-IQ3_XXS | 11,71 GB | 0,0275 | 92,8% | 7,2650 | 0,0198 | 93,7% |
| IQ3_S | 12,90 GB | 0,0279 | 92,7% | 7,2817 | no disponible | no disponible |
| UD-Q3_K_XL | 13,67 GB | 0,0141 | 95,1% | 7,1969 | 0,0112 | 95,3% |
| UD-IQ4_XS | 15,75 GB | 0,0040 | 97,2% | 7,1568 | 0,0047 | no disponible |
| UD-Q4_K_M | 16,61 GB | 0,0035 | 97,5% | 7,1624 | no disponible | no disponible |
| UD-Q4_K_XL | 17,63 GB | 0,0033 | 97,7% | 7,1592 | 0,0047 | no disponible |
| IQ4_NL | 17,63 GB | 0,0094 | 95,8% | 7,1599 | no disponible | no disponible |
| NVFP4 | 17,63 GB | 0,0035 | 97,5% | 7,1498 | 0,0046 | 97,5% |
| Q4_K_M | 17,70 GB | 0,0101 | 95,8% | 7,1811 | no disponible | no disponible |
| Q5_K_M | 20,07 GB | 0,0057 | 96,8% | 7,1587 | no disponible | no disponible |
| UD-Q8_K_XL | 22,44 GB | 0,0036 | no disponible | no disponible | 0,0049 | no disponible |
| Q6_K | 23,60 GB | 0,0042 | no disponible | no disponible | 0,0053 | no disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para 64k de contexto según la tabla del autor: 12 GB (`UD-IQ2_XXS`, `UD-Q2_K_XL`), 16 GB (`UD-IQ3_XXS`, `IQ3_S`), 16–24 GB (`UD-Q3_K_XL`), 24 GB (`UD-IQ4_XS`, `UD-Q4_K_M`, `UD-Q4_K_XL`, `IQ4_NL`, `Q4_K_M`), 24–32 GB (`Q5_K_M`), 32 GB o más (`UD-Q8_K_XL`, `Q6_K`).
- GPU recomendadas: RTX 50-series (Blackwell) para la variante NVFP4; GPUs de 24 GB como la RTX 4090 para las variantes Q4; A100/H100 para despliegues de mayor concurrencia.
- Compatibilidad con GPU de consumo: sí, desde 12 GB con las variantes de 2 bits; 24 GB permite las variantes Q4 de alta calidad (KLD ~0,0033–0,0047).
- Opciones de despliegue: `llama.cpp` (formato nativo), y por extensión servidores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints. No se mencionan vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este) | ~26,07 B (MoE) | 64k | Apache 2.0 | GGUF | Adaptado por RL (AsyncGRPO) para el arnés `pi`; incluye cuantizaciones con métricas KLD |
| Inkling-2-Mini (base) | ~26,07 B (MoE) | no disponible | no disponible | safetensors (presumible) | Modelo original de Thinking Machines sin adaptación al arnés |
| Inkling-2-Mini-pi-adapted GSQ-RCO (metazero) | ~26,07 B (MoE) | 64k | Apache 2.0 | GGUF | Cuantizaciones GSQ-RCO de 9,19–11,57 GB con asignación por sensibilidad (ISTA-DASLab) |

No se dispone de datos de benchmarks de capacidad para establecer una comparación cuantitativa con modelos de la misma categoría; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- El modelo está adaptado específicamente al arnés `pi`; su comportamiento fuera de ese entorno puede degradarse y no se garantiza paridad con el modelo base.
- Las cuantizaciones de 2 y 3 bits presentan divergencia notable frente a `Q8_0` (KLD de 0,0737 a 0,0942 en WikiText-2 y coincidencia top-1 por debajo del 89%), lo que puede afectar a tareas de agente sensibles a errores.
- Los tensores de atención LoRA se mantienen en `Q8_0` incluso en las variantes más pequeñas, lo que limita cuánto se puede reducir el tamaño total sin degradar la adaptación.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador provienen de terceros (`thinkingmachines`, `harness-hub`); conviene verificar sus condiciones originales.
- El repositorio ocupa 238,3 GB, por lo que la descarga completa requiere planificación de almacenamiento; se recomienda descargar solo la variante necesaria.
- El rendimiento en Terminal-Bench 2.1 se reporta como KLD frente a `Q8_0`, no como tasa de éxito absoluta en la tarea.

## Enlaces

- Repositorio GGUF: https://huggingface.co/metazero/Inkling-2-Mini-pi-adapted-GGUF
- Modelo adaptado base: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GSQ-RCO alternativas: https://huggingface.co/metazero/Inkling-2-Mini-pi-adapted-GSQ-RCO-GGUF
- Arnés `pi`: https://github.com/earendil-works/pi
