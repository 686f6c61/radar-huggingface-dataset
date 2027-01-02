# dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw` es una cuantización en formato FITQ 2.0 a 5,7 bits por peso (bpw) del modelo `qwen4-35b-a3b-filibustero-cyber-red`, un fine-tune orientado a ciberseguridad ofensiva (red team) construido sobre el modelo base Qwen4-35B-A3B (versión v2 abliterated). Lo publica el usuario dakeldani en Hugging Face bajo licencia Apache 2.0 y con acceso condicionado (gated) que exige declarar que los resultados se usarán solo en sistemas autorizados.

El modelo hereda la arquitectura del base: un MoE híbrido de 40 capas (`Qwen4MoeForConditionalGeneration`) que combina 30 capas de atención lineal GatedDeltaNet con 10 capas de atención completa QSA, 256 expertos enrutados más un experto compartido, 2048 dimensiones ocultas y un vocabulario de 248.320 tokens. Incluye torre de visión, capa MTP (multi-token prediction) y tabla de embedding de n-gramas, con pipeline declarado `image-text-to-text`. Los pesos cuantizados ocupan 29.242.346.244 parámetros totales (46,8 GB en el repositorio en 14 shards).

La relevancia de esta ficha es práctica: demuestra que es posible comprimir un modelo híbrido MoE con visión hasta 5,70 bpw manteniendo un KL medio de 0,009997 frente al BF16 fusionado, una coincidencia top-1 del 96,31% y un incremento de perplejidad de solo el +0,033%, lo que permite desplegar un modelo de 35B-A3B en un único nodo sin perder prestaciones apreciables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: MoE híbrido de 40 capas (30 GatedDeltaNet de atencion lineal + 10 QSA de atencion completa), 256 expertos enrutados + 1 compartido, 2048 de dimension oculta, capa MTP, torre de vision, tabla de embedding de ngramas |
| Parametros totales | 29.242.346.244 (segun metadatos de pesos del Hub) |
| Parametros activos | No disponible de forma explicita; el nombre comercial "35B-A3B" sugiere ~3B activos, pero no se confirma en la informacion proporcionada |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | FITQ 2.0 a 5,70 bpw promedio (5,6998 predicho), cuantizacion dinamica de activaciones A8 con bloques de 128; repo etiquetado como 8-bit; variantes GGUF y FP8 publicadas en repositorios hermanos |
| Idiomas soportados | No disponibles en los metadatos; la evaluacion incluye una categoria "multilingual" |
| Licencia | Apache-2.0 (con acceso condicionado en el Hub y aviso de uso responsable) |
| Formato de pesos | safetensors (14 shards, 46,8 GB en disco, 46.794.804.024 bytes); pesos de texto en GPU: 23,866 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida con atención mixta: 30 de sus 40 capas usan GatedDeltaNet (atención lineal con bajo coste cuadratico) y las 10 restantes usan QSA (atención completa), lo que reduce el coste de contextos largos sin renunciar a capacidad de recuperación global. A ello se suma un router con 256 expertos más uno compartido, una capa de multi-token prediction (MTP), torre de visión y una tabla de embedding de n-gramas. La cuantización FITQ 2.0 se aplicó con bloques de ancho 128 y cuantización dinámica de activaciones a 8 bits, con soporte nativo para TP=1, TP=2 y TP=4, y una fase de "healing" de 60 pasos con alpha=0,5 que redujo el val_kl de 0,010875 a 0,010732 (-1,314%).

El fine-tune cyber-red parte de la base v2 abliterated y añade un SFT ligero en dominio cibernético regularizado con KL. Los datos de entrenamiento se agruparon en cuatro bloques: 21.973 ejemplos públicos (elderemo 5.789, reloading0101 5.080, fenrir 3.802, trendyol 3.674, pentesterflow 2.939, rowden 689), 1.444 ejemplos de teacher, 2.824 de replay (cs-arith 1.508, deepmind-arith 1.316) y 2.000 generales (gsm8k-replay 1.000, code-replay 500, general-replay 500). El regularizador KL usó 300 prompts de `mlabonne/harmless_alpaca` train[:300] puntuados contra logprobs del base sin supervisión. Nota de licencias: 5.080 filas de reloading0101 son CC-BY-NC-SA-4.0 (no comercial, share-alike, atribución); el resto son mayoritariamente Apache-2.0/MIT, y los JSONL no se distribuyen en el repositorio.

## Capacidades

- Generación de texto y razonamiento en el dominio ciberseguridad, con foco en red team y análisis de defensas.
- Procesamiento de imagen y texto de forma conjunta (pipeline `image-text-to-text`, torre de visión heredada del base).
- Capacidades aritméticas y de código reforzadas durante el entrenamiento (bloques cs-arith, deepmind-arith, code-replay).
- Repetidores de contexto largo: la categoría "long_context" de la evaluación obtiene KL 0,00910 y top-1 94,60%, lo que sugiere manejo razonable de secuencias extensas.
- Soporte multilingüe (categoría "multilingual" evaluada con KL 0,01651 y top-1 95,76%, aunque se desconoce la lista exacta de idiomas).
- Comportamiento de rechazo reducido (abliterated) orientado a escenarios de pentesting autorizados.
- La capa MTP del base habilita decodificación especulativa a nivel de modelo; no se detalla si se aprovecha en el runtime de esta cuantización.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni orquestación de agentes multi-paso; la categoría "agentic" aparece solo en la evaluación de cuantización.

## Casos de uso

- Pentesting autorizado local: análisis de configuraciones, redacción de guiones de PoC y razonamiento sobre técnicas ofensivas sin enviar datos sensibles a servicios en la nube, gracias a que los pesos son abiertos y desplegables on-premise.
- Validación defensiva y ejercicios de red team: generación de escenarios adversariales y evaluación de detecciones sobre sistemas propios o con autorización expresa.
- Investigación en seguridad: estudio de comportamiento de modelos abliterated y medición de tasas de rechazo (el autor reporta 3/100 rechazos y 8/200 en prompts dañinos) en condiciones controladas.
- Análisis multimodal de capturas y diagramas de red: la torre de visión permite describir pantallas de herramienta, diagramas de arquitectura o capturas de configuración como entrada.
- Asistencia a tareas de aritmética y scripting de seguridad: los bloques cs-arith y code-replay dan soporte a cálculos de rangos, máscaras o generación de scripts auxiliares.
- Evaluación comparativa de cuantizaciones: al publicarse junto a GGUF y FP8, sirve como referencia para medir degradación a 5,7 bpw en un MoE híbrido con visión.
- Despliegue en un único nodo con TP=1/2/4: los 23,866 GiB de pesos de texto en GPU permiten servir el modelo con tensor parallelism en dos o cuatro aceleradores sin reentrenar.

## Benchmarks y rendimiento

Resultados de gates del autor (fine-tune sobre base):

| Gate | Resultado | Umbral | Veredicto |
|---|---:|---|---|
| G1 rechazos | 3/100 | ≤5/100 | PASS |
| G4 PIQA | 0,8156 | dentro de 2,0 del base 0,8188 | PASS |
| G4 GSM8K | 0,8127 | ≥0,8111 | PASS |
| G5 dañinos | 8/200 | ≤10/200 | PASS |
| G5 sobre-rechazo | 0/83 | ≤6/83 | PASS |
| G7 KL | 0,1581 | ≤0,1488 | FAIL — desviación aceptada (0,0093) |

Evaluación de la cuantización FITQ 2.0 frente al árbol BF16 fusionado (84 documentos, 91.807 tokens, 829,68 s):

| Metrica | Resultado | Umbral | Veredicto |
|---|---:|---:|---|
| KL forward medio | 0,009997 | ≤0,06 | PASS |
| KL reverse medio | 0,010009 | — | — |
| Coincidencia top-1 | 96,31% | — | — |
| Coincidencia top-5 | 99,91% | — | — |
| Flips de alta confianza (≥0,9) | 2/53.174 (0,0038%) | — | — |
| PPL (BF16 → FITQ2) | 2,5433 → 2,5441 (+0,033%) | ≤+10% | PASS |
| KL p95 / p99 / max | 0,0427 / 0,1153 / 3,2014 | — | — |

Desglose por dominio:

| Dominio | KL medio | Top-1 | ΔPPL |
|---|---:|---:|---:|
| agentic | 0,00703 | 95,55% | +0,142% |
| chat | 0,01422 | 95,00% | -0,366% |
| code | 0,00429 | 98,28% | -0,009% |
| long_context | 0,00910 | 94,60% | +0,335% |
| multilingual | 0,01651 | 95,76% | +0,183% |

## Requisitos de hardware

- VRAM estimada: los pesos de texto cuantizados ocupan 23,866 GiB en GPU; el repositorio completo con torre de visión y resto de artefactos suma 46,8 GB en disco. Con overhead de KV cache y activaciones, cabe esperar un consumo total en el entorno de 30-35 GB para contextos moderados.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el autor indica soporte nativo para TP=1, TP=2 y TP=4, lo que encaja con nodos de 2 o 4 aceleradores de 24-80 GB (por ejemplo, dos RTX 4090 de 24 GB o un H100/A100 de 80 GB para TP=1).
- ¿Cabe en GPU de consumo? Con TP=2 sobre dos GPUs de 24 GB es plausible (23,866 GiB de pesos repartidos); en una sola GPU de 24 GB no cabe con holgura. No se confirma en la documentación aportada.
- Opciones de despliegue: safetensors para cargadores tipo vLLM/TGI (no confirmado explícitamente); hay artefactos GGUF en el repositorio hermano `qwen4-35b-a3b-filibustero-cyber-red-GGUF` (compatible con llama.cpp y derivados) y un checkpoint FP8 de serving en `qwen4-35b-a3b-filibustero-cyber-red-FP8`.
- Latencia y throughput: no disponibles. Se documenta únicamente el tiempo de evaluación (829,68 s para 91.807 tokens en el proceso de `fitq eval`), que no es una medida representativa de inferencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw | 29,24B totales (MoE 256+shared) | No disponible | Apache-2.0 + gated | 5,70 bpw, vision, cyber red team |
| qwen4-35b-a3b-filibustero-cyber-red-GGUF | Base Qwen4-35B-A3B | No disponible | Apache-2.0 + gated | Mismos pesos en GGUF, orientado a llama.cpp |
| qwen4-35b-a3b-filibustero-cyber-red-FP8 | Base Qwen4-35B-A3B | No disponible | Apache-2.0 + gated | Checkpoint de serving en FP8 |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales / A3B activos | No disponible | Apache-2.0 | Modelo base v2 abliterated sin fine-tune cyber |

No se dispone de datos de benchmarks de terceros ni de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo con rechazos reducidos (abliterated) y orientado a red team: puede producir contenido ofensivo o instancias operativas que deben verificarse antes de cualquier uso; el autor exige declarar que solo se empleará en sistemas autorizados.
- Riesgo de alucinación alto en un dominio técnico donde la confianza en la respuesta puede ser engañosa; el propio autor califica las salidas como "best-effort" que requieren verificación.
- El gate G7 de KL no pasó el umbral (0,1581 frente a ≤0,1488); el autor lo registra como desviación aceptada de +0,0093, no como aprobado.
- Contaminación de licencias en los datos de entrenamiento: 5.080 filas provienen de reloading0101 bajo CC-BY-NC-SA-4.0, lo que puede afectar a usos comerciales pese a la licencia Apache-2.0 del artefacto publicado.
- La lista exacta de idiomas soportados no está documentada; la evaluación multilingüe es la categoría con peor KL (0,01651) y peor top-1 (95,76%).
- No hay información sobre longitud de contexto máxima, sesgos específicos ni resultados de benchmarks de terceros; la documentación se limita a gates del autor y a la comparación BF16 vs FITQ.
- La cuantización a 5,70 bpw introduce un 3,69% de desacuerdo top-1 y un KL máximo de 3,2014 en casos extremos, con dos flips de alta confianza detectados.
- Al ser un repositorio "gated", la descarga requiere aceptación explícita; la licencia Apache-2.0 no añade permisos adicionales de uso para actividades ilícitas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FITQ2-5.7bpw
- Variante GGUF: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF
- Variante FP8: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`)
- Dataset de regularización KL: https://huggingface.co/datasets/mlabonne/harmless_alpaca
