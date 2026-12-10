# HiggsQi/novel-humanizer

## Resumen

Novel Humanizer v2.0 es una suite de adaptadores LoRA para el pulido de ficción en chino, desarrollada por el usuario independiente HiggsQi. No es un modelo base, sino un conjunto de adaptadores PEFT entrenados sobre Qwen3.5-9B-Base (versión local) y Qwen4-35B-A3B (versión cloud), orientados a eliminar clichés de microexpresión típicos de LLM en textos de ficción china, traducciones literales y diálogos acartonados, preservando íntegramente la trama, los nombres de personajes, el worldbuilding y el punto de vista narrativo.

El proyecto es la rama de escritura creativa del proyecto hermano essay-humanizer, centrado en ensayos argumentativos chinos y resúmenes de artículos STEM bajo norma GB/T 6447. La suite se distribuye en tres variantes: 9B v2.0 (GGUF + LoRA, flagship local), 35B-A3B v2.0 (solo LoRA, flagship cloud) y 9B v1.0-Clean (LoRA, opción conservadora). El modelo base declarado en los metadatos de safetensors suma 9.197.093.888 parámetros.

La relevancia actual del proyecto radica en su enfoque explícito en calidad literaria humana frente a la carrera por evadir detectores de IA: el autor declara abiertamente que no garantiza el 100% de evasión en detectores comerciales de AIGC chinos, y sitúa el foco en la artesanía literaria verificable mediante un benchmark ciego interno de 26 capítulos de géneros cruzados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers Qwen; base Qwen3.5-9B-Base y Qwen4-35B-A3B |
| Parámetros totales | 9.197.093.888 (pesos safetensors del repo; corresponde al adaptador sobre base 9B) |
| Parámetros activos | No disponible (la variante 35B-A3B es MoE según su nombre, pero no se detalla el número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (5,83 GB) para la variante 9B; LoRA en safetensors para el resto |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA) y GGUF (variante 9B) |

## Arquitectura y entrenamiento

La suite se compone de adaptadores LoRA aplicados sobre dos modelos base de la familia Qwen. La variante 9B parte de Qwen3.5-9B-Base y se entrena en tres fases encadenadas: SFT con rejection fine-tuning (RFT), seguido de ORPO y una etapa final de GRPO de 40 pasos. La variante 35B-A3B parte de Qwen4-35B-A3B y sigue un pipeline EOS-safe SFT, una fase Gold y ORPO. La variante 9B v1.0-Clean emplea SFT limpio más ORPO con ediciones estructurales mínimas.

El objetivo de entrenamiento está alineado hacia la artesanía literaria humana: eliminación de clichés mecánicos (瞳孔骤缩, 空气仿佛凝固, 嘴角勾起一抹弧度, 命运的齿轮), traducciones literales, etiquetas de diálogo rígidas y finales moralizantes, manteniendo el 100% de los eventos de trama, nombres, worldbuilding, consistencia de POV y ritmo de capítulos. El benchmark interno de 26 capítulos ciegos de géneros cruzados (fantasía urbana, suspense, ciencia ficción épica y dura, fantasía coral, wuxia clásico) emplea un juez de rúbrica literaria interno con 6 dimensiones ponderadas y 7 puertas duras (N1/N2/N3/N5 mecánicas y N4/N6/N7 semánticas).

## Capacidades

- Reescritura y pulido de ficción en chino con preservación estricta de trama, personajes y worldbuilding.
- Eliminación de clichés de microexpresión y fórmulas de estilo típicas de LLM (reducción reportada del 60% en la variante 9B v2.0).
- Corrección de traducciones literales y diálogos acartonados en textos de ficción.
- Adaptación de registro de género (fantasía urbana, suspense, ciencia ficción, wuxia, etc.).
- Control de longitud de salida (len_ratio entre 0,88 y 0,96 en las variantes v2.0).
- Terminación limpia de secuencia (EOS del 100% en 9B v2.0 GRPO y 96,2% en 35B-A3B v2.0).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo chino declarado.
- Capacidades especiales: modo de reescritura de una sola pasada con parámetros de muestreo recomendados (seed=42, temp=0,68, top_p=0,92, repetition_penalty=1,06).

## Casos de uso

- Pulido de manuscritos de ficción china: el modelo reescribe capítulos completos eliminando clichés de microexpresión y traducciones literales, manteniendo intactos los eventos de trama y los nombres de personajes, lo que permite integrarlo en un flujo editorial sin revisión estructural posterior.
- Localización de novelas traducidas al chino: corrige el sabor a traducción (translationese) y los diálogos rígidos, adaptando el registro al género de destino (wuxia, ciencia ficción, suspense).
- Preedición de web novels para plataformas de serialización: reduce la tasa de sospecha de AIGC (aproximadamente 5% de media según el autor) antes de la publicación, con la advertencia de que no se garantiza el 100% de evasión.
- Armonización de estilo en series largas: la consistencia de POV y el control de longitud (len_ratio 0,88-0,96) permiten aplicar el mismo adaptador a capítulos sucesivos sin deriva estilística.
- Generación asistida con control de calidad literaria: el benchmark interno de 26 capítulos y las 7 puertas duras permiten usar el modelo como filtro de calidad en pipelines de generación de ficción.
- Despliegue local en estaciones de trabajo de escritores: la variante 9B en GGUF Q4_K_M (5,83 GB) cabe en GPUs de consumo de 8-12 GB de VRAM, lo que permite pulir capítulos sin enviar manuscritos a servicios en la nube.
- Investigación en transferencia de estilo textual: la suite ofrece tres variantes con pipelines de alineación distintos (SFT+ORPO+GRPO frente a SFT+Gold+ORPO) como material comparativo para estudiar el efecto de cada etapa en la calidad literaria.

## Benchmarks y rendimiento

Benchmark ciego interno de 26 capítulos de géneros cruzados, con juez de rúbrica literaria interno (6 dimensiones ponderadas y 7 puertas duras):

| Modelo | raw | capped | d4 | d5 | Zero-Gate | Better | EOS | len |
|---|---|---|---|---|---|---|---|---|
| 9B v1.0 | 75,65 | 64,21 | 4,24 | 4,65 | 10/26 | 13/26 | — | 0,94 |
| 9B v1.0-Clean | 77,15 | 71,67 | 4,33 | 4,78 | 17/26 | 18/26 | — | 0,93 |
| 9B v2.0 ORPO | 76,48 | 67,10 | 4,31 | 4,69 | 14/26 | 18/26 | 96,2% | 0,96 |
| 9B v2.0 GRPO | 77,57 | 68,41 | 4,37 | 4,68 | 15/26 | 17/26 | 100% | 0,94 |
| 35B-A3B v2.0 | 77,07 | 68,07 | 4,28 | 4,62 | 12/26 | 17/26 | 96,2% | 0,88 |

Ejemplos de reescritura verbatim (single-shot, seed=42, temp=0,68, top_p=0,92, repetition_penalty=1,06):

| Escena original | Versión | Longitud | Clichés IA | Puntuación ciega (raw/capped) | Puertas duras |
|---|---|---|---|---|---|
| Ejemplo 1: suspense urbano | Borrador IA original | 1.398 car. | 18 impactos | 54,8 / 54,8 (d5=1,5) | N7_ai_preachy_ending |
| | 9B v2.0 GRPO | 1.337 car. (0,96×) | 3 impactos (-83%) | 56,8 / 55,0 (d5=2,0) | N7_ai_preachy_ending |
| | 35B-A3B v2.0 | 821 car. (0,59×) | 2 impactos (-89%) | 78,0 / 78,0 (+23,2, d5=4,0) | Ninguna |
| Ejemplo 2: ciencia ficción dura | Borrador IA original | 1.336 car. | 15 impactos | 58,2 / 55,0 (d5=2,0) | N7_ai_preachy_ending |
| | 9B v2.0 GRPO | 947 car. (0,71×) | 4 impactos (-73%) | 59,0 / 55,0 (d5=2,0) | No disponible en el extracto |

Advertencia del autor sobre detectores de terceros: no se garantiza el 100% de evasión; en pruebas reales con detectores AIGC chinos comerciales, las salidas muestran de media aproximadamente un 5% de tasa de sospecha de IA, con ocasionales ~2% de banderas de alta confianza en muy pocas muestras límite.

## Requisitos de hardware

- VRAM estimada para inferencia: 8-12 GB para la variante 9B en GGUF Q4_K_M (5,83 GB de pesos); el resto de variantes requiere cargar el modelo base completo (9B o 35B-A3B) más el adaptador LoRA.
- GPU recomendadas: RTX 4090, A100 y H100 para la variante 35B-A3B; RTX 3060/4060/4090 para la variante 9B cuantizada.
- Cabe en GPU de consumo: sí, la variante 9B en Q4_K_M en GPUs de 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp/Ollama para GGUF; PEFT/vLLM/TGI para LoRA sobre el modelo base (no se detalla compatibilidad explícita con cada servidor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Novel Humanizer 9B v2.0 | 9,2B (adaptador sobre Qwen3.5-9B-Base) | No disponible | Pulido de ficción china | Apache 2.0 | Hugging Face (GGUF + LoRA) |
| Novel Humanizer 35B-A3B v2.0 | 35B-A3B (MoE, adaptador sobre Qwen4-35B-A3B) | No disponible | Pulido de ficción china | Apache 2.0 | Hugging Face (solo LoRA) |
| Essay-humanizer (HiggsQi) | No disponible | No disponible | Ensayos y resúmenes STEM en chino | No disponible en la información | Hugging Face |
| Modelos base Qwen3.5-9B-Base / Qwen4-35B-A3B | 9B / 35B-A3B | No disponible | Propósito general | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de comparativas con otras suites de humanización de ficción en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino; no se declaran capacidades multilingües.
- No garantiza el 100% de evasión de detectores de IA de terceros; el autor reporta ~5% de sospecha media y ~2% de banderas de alta confianza en casos límite.
- El benchmark es interno, con juez de rúbrica propio, y no ha sido validado por terceros independientes.
- La variante 35B-A3B v2.0 todavía dispara ocasionalmente la puerta N3 por frases literarias de más de 150 caracteres.
- La variante 9B v2.0 GRPO mantiene la puerta N7 (final moralizante) en algunos capítulos del benchmark.
- La variante 35B-A3B solo se distribuye como LoRA, lo que exige cargar el modelo base completo.
- Riesgo de alucinación y de alteración de detalles de trama no evaluado explícitamente en la información disponible; el autor declara preservación del 100% de eventos, pero no se aportan métricas independientes de fidelidad.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen subyacente deben verificarse por separado.
- La fecha de creación del repo (2026-12-07) y el reducido número de descargas (380) y likes (1) sugieren un proyecto reciente y de adopción limitada; conviene validar en producción antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/HiggsQi/novel-humanizer
- Proyecto hermano essay-humanizer: https://huggingface.co/HiggsQi/essay-humanizer
- Métricas agregadas del benchmark: eval/novel_v20_summary_metrics.json (dentro del repo)
- Modelo base 9B: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo base 35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
