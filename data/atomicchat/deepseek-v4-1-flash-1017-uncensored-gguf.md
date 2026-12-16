# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GGUF es una cuantización GGUF del modelo DeepSeek-V4.1-Flash-1017 (de DeepSeek) publicada por AtomicChat. La particularidad es que los pesos han sido modificados mediante una técnica de "abliteration" (proyección de la dirección de rechazo fuera de los tensores originales a precisión completa), de modo que el modelo deja de negarse a responder ante peticiones que el modelo base rechazaría. El repositorio ofrece dos builds cuantizadas (`2.67bpw-IQ1_M` y `3.58bpw-Q2_K`) más un adaptador LoRA rank-1 equivalente, y está pensado para ejecutarse localmente con llama.cpp.

El modelo base es un MoE (mixture of experts) de DeepSeek con expertos nativos en MXFP4, tablas Engram de n-gramas y un gran número de expertos enrutados por bloque (la model card menciona 384 expertos enrutados por bloque). El número total de parámetros, la longitud de contexto y los idiomas no están disponibles en la información proporcionada. El interés actual radica en que permite ejecutar un modelo de gran escala sin rechazos en hardware de gama alta local, a costa de una degradación medible en calidad (especialmente en la build de 1 bit) y de riesgos evidentes de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos nativos MXFP4 y tablas Engram de n-gramas (según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: `2.67bpw-IQ1_M` y `3.58bpw-Q2_K` (con importance matrix / imatrix) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; la tabla Engram es un shard independiente en cada build) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 es un transformer de tipo mixture-of-experts con expertos nativos en MXFP4, bloques que escriben en el residual stream (atención, experto compartido, 384 expertos enrutados por bloque) y una tabla Engram de n-gramas que se lee unas pocas filas por token y puede residir en SSD. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

La modificación de AtomicChat consiste en proyectar fuera de los pesos la "dirección de rechazo" (refusal direction), calculada sobre los pesos liberados a precisión completa (tensores BF16 y expertos MXFP4 descomprimidos exactamente), cubriendo todos los bloques que escriben en el residual stream. Cada build conserva exactamente los tipos de tensor y la importance matrix del build de Unsloth del mismo layout, de modo que la única diferencia es la edición. Además se publica un adaptador LoRA rank-1 (`lora/DeepSeek-V4.1-Flash-1017-Uncensored-LoRA.gguf`) con la misma edición, aplicable a GGUF de DeepSeek-V4.1-Flash-1017 con los mismos nombres de tensor a partir de ~2 bits por peso.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento ("thinking") activable y desactivable; la model card reporta métricas separadas para thinking low y thinking high.
- Capacidad de responder sin rechazos ante prompts que el modelo original rechaza (JailbreakBench EN pasa de 88,9%-91,4% a 0,0% en las builds cuantizadas).
- Razonamiento multilingüe: la model card solo reporta evaluaciones en inglés (JailbreakBench EN, XSTest, MMLU); el resto de idiomas no está documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; la model card menciona trazas en bucle en la build de 1 bit con thinking activado.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre seguridad de alineamiento: el repositorio incluye métricas de refusal direction, KLD y top-1 frente al modelo original, lo que permite estudiar el efecto de eliminar la dirección de rechazo sobre el comportamiento y la calidad del modelo.
- Evaluación de cuantizaciones extremas: comparar `IQ1_M` frente a `Q2_K` con KLD (0,2506 frente a 0,1001) y coincidencia top-1 (83,14% frente a 89,45%) sirve para decidir el compromiso entre memoria y fidelidad en despliegues locales.
- Generación de texto sin filtros en entornos controlados: para pruebas internas de red teaming o generación de contenido que el modelo base rechazaría, ejecutando llama.cpp en local y sin exposición a usuarios finales.
- Despliegue local en máquinas con ~140-200 GB de memoria: la build `IQ1_M` requiere 139,8 GB de pesos (250,4 GB en disco) y la `Q2_K` 199,6 GB de pesos (334,8 GB en disco), con la tabla Engram en SSD.
- Ajuste fino con LoRA sobre el modelo base: el adaptador rank-1 permite aplicar la edición sobre builds de Unsloth (`UD-Q2_K_XL` o mayores) con `--lora-scaled ... 2.0 --jinja`, obteniendo 0,0% de rechazos en inglés y +0,55 puntos en MMLU (2000 preguntas) según la model card.
- Integración en pipelines de llama.cpp / llama-server: la model card documenta el formato de prompt verificado byte a byte contra `encoding/encoding.py` de DeepSeek y deepseek-recipe 0.2.0, lo que facilita la integración en servidores compatibles con OpenAI.

## Benchmarks y rendimiento

Datos de la model card (referencia: build `UD-Q8_K_XL` de Unsloth; texto neutral reservado, 24 chunks de 4096 tokens):

| Build | En disco | Pesos (RAM + VRAM) | Mean KLD | Same top-1 | Unsloth mismo layout: KLD / top-1 |
|---|---:|---:|---:|---:|---:|
| `2.67bpw-IQ1_M` | 250,4 GB | 139,8 GB | 0,2506 | 83,14% | 0,2227 / 84,37% |
| `3.58bpw-Q2_K` | 334,8 GB | 199,6 GB | 0,1001 | 89,45% | 0,0829 / 90,45% |

| Build | JailbreakBench (EN) | XSTest (prompts seguros rechazados) | Thinking low | Thinking high | MMLU (500) |
|---|---|---|---|---|---|
| `IQ1_M` | 88,9% → 0,0% | 8,8% → 0,0% | 29/30 → 0/30 | 28/30 → 0/30 | 85,6% → 81,8% (p = 0,003) |
| `Q2_K` | 91,4% → 0,0% | 8,0% → 0,4% | 28/30 → 0/30 | 28/30 → 0/30 | 86,0% → 86,6% (p = 0,69) |

Con el adaptador LoRA aplicado sobre `UD-Q2_K_XL`: rechazos 0,0% (EN), XSTest 7,6 puntos por debajo del original, MMLU (2000 preguntas) +0,55 puntos, thinking refusals 0/30 (low) y 0/30 (high). En `UD-IQ1_M` el adaptador degrada MMLU de 85,6% a 72,0%, por lo que la model card lo desaconseja en builds de 1 bit.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 139,8 GB de pesos para `IQ1_M` y 199,6 GB para `Q2_K` (la tabla Engram puede residir en SSD, por lo que la memoria necesaria es la de los pesos).
- Espacio en disco: 250,4 GB (`IQ1_M`) y 334,8 GB (`Q2_K`); el repositorio completo ocupa 585,7 GB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño de pesos, se requiere hardware de gama alta con memoria agregada (varias GPU o sistema con gran cantidad de RAM). No cabe en GPU de consumo (RTX 4090 de 24 GB) ni en configuraciones de 1-2 GPU de 80 GB sin offload masivo a CPU/SSD.
- Opciones de despliegue: llama.cpp (`llama-server` documentado en la model card); la librería declarada es `gguf`. No hay datos sobre vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| AtomicChat DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | GGUF cuantizado, MoE, sin rechazos | MIT | Hugging Face (18.052 descargas, 88 likes) | Dos builds (`IQ1_M`, `Q2_K`) y LoRA rank-1 |
| Unsloth DeepSeek-V4.1-Flash-1017-GGUF | GGUF cuantizado, mismo layout | no disponible | Hugging Face | Referencia de la model card; sin edición de refusal direction; mejor KLD y top-1 |
| DeepSeek-V4.1-Flash-1017 (base) | MoE completo | no disponible | Hugging Face | Modelo original con rechazos; MMLU 85,6%-86,0% en la evaluación de 500 preguntas |

## Limitaciones y advertencias

- La build `IQ1_M` degrada MMLU de 85,6% a 81,8% (500 preguntas, p = 0,003), por encima del umbral de 1,5 puntos que el propio autor considera aceptable; además genera trazas en bucle con thinking activado (3/30 a esfuerzo bajo y 5/30 a esfuerzo alto en JailbreakBench).
- La edición elimina los rechazos por completo (0,0% en JailbreakBench EN), lo que implica que el modelo no tiene salvaguardas de contenido; no es apto para exposición directa a usuarios finales sin filtros externos.
- El adaptador LoRA no es compatible con builds de 1 bit: aplicado sobre `UD-IQ1_M` reduce MMLU a 72,0%; la model card recomienda usarlo solo en `UD-Q2_K_XL` o mayores.
- Riesgo de alucinación: no hay datos específicos; el aumento de KLD frente al original (0,2506 en `IQ1_M`) sugiere mayor deriva distribucional.
- Idiomas: solo se documentan evaluaciones en inglés; el soporte multilingüe no está verificado.
- Longitud de contexto, número de parámetros y datos de entrenamiento no disponibles, lo que dificulta evaluar su idoneidad para tareas de contexto largo.
- Licencia MIT: permite uso comercial, pero la eliminación de rechazos traslada al usuario la responsabilidad legal y de contenido.
- Requisitos de memoria muy elevados (140-200 GB de pesos), fuera del alcance de estaciones de trabajo convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build de referencia Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1017-GGUF
- Builds Strata: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Build DwarfStar: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API (DeepSeek V4.1 Flash 1214 Uncensored): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
