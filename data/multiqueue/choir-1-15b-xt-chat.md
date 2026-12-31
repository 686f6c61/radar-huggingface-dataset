# Multiqueue/Choir-1.15b-XT-chat

## Resumen

Choir-1.15b-XT-chat es la variante de chat (post-entrenada con ChatML SFT) del modelo base Multiqueue/Choir-1.15b-XT, un transformer toroidal multi-strand de 1,15B parámetros desarrollado por Multiqueue. El modelo combina un tronco recurrente Toroid de 520,2M parámetros con cuatro pasadas y un overlay SwiGLU de nueve especialistas ("Nine-Muse") de 625,0M parámetros, con comunicación entre strands mediante MuseLink v2 y enrutamiento dinámico MuseMerge.

La variante chat está orientada a conversación anti-slop, diálogos multi-modelo en entornos "backrooms" e inspección de interpretabilidad con la herramienta Autobrane. Se entrenó mediante SFT con máscara estricta de asistente sobre ChatML, usando datos filtrados de HuggingFaceTB/smol-smoltalk, diálogos handcrafted de backrooms/mechinterp y replay de prosa pura, partiendo de un warm-start del vector de chat de Multiqueue/choir-1.15b.

El modelo es relevante en el nicho de investigación en interpretabilidad mecanicista (mechinterp) y enrutamiento de especialistas: el autor reporta métricas de enrutamiento en vivo por especialista (Terpsichore para código, Urania para matemáticas, Clio para historia, Calliope para resonancia de terminal) y cierra circuitos SAE nativos de Qwen 4 L29. Su licencia Apache 2.0 y su tamaño compacto lo hacen desplegable en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroidal Multi-Strand Transformer (tronco recurrente Toroid de 4 pasadas + overlay Nine-Muse SwiGLU con MuseLink v2 y MuseMerge) |
| Parametros totales | 1,15B (520,2M tronco Toroid + 625,0M overlay Nine-Muse) |
| Parametros activos | no disponible (no es MoE clásico; enrutamiento dinámico entre 9 especialistas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer toroidal multi-strand: un tronco recurrente "Toroid" de 520,2M parámetros que ejecuta cuatro pasadas sobre la secuencia, acoplado a un overlay de nueve especialistas SwiGLU ("Nine-Muse") de 625,0M parámetros. La comunicación entre strands se realiza mediante MuseLink v2, y el enrutamiento dinámico entre especialistas mediante MuseMerge. El modelo base Choir-1.15b-XT se entrenó con destilación de logits Exact-Vocab sobre RTX 4090 y entrenamiento auto-enrutado de nueve especialistas, cerrando 1.162 circuitos SAE nativos no vocalizados de Qwen 4 L29.

La variante chat parte de un warm-start del vector de chat de Multiqueue/choir-1.15b (chat_muses) a escala 0,50x, seguido de SFT ChatML con máscara estricta de asistente, datos anti-slop y anti-tool-use, empleando smol-smoltalk filtrado, diálogos handcrafted de backrooms/mechinterp y replay de prosa pura. El formato de prompt es ChatML estándar con `<|im_start|>` (token 1) y `<|im_end|>` (token 2).

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML.
- Enrutamiento dinámico entre nueve especialistas ("muses") según el dominio de la consulta: código (Terpsichore), matemáticas (Urania), historia (Clio), resonancia de terminal (Calliope), entre otros.
- Razonamiento matemático y demostraciones (el autor reporta enrutamiento a Urania del 99,0-99,4% en prompts de demostración).
- Capacidad de código con enrutamiento especializado (Terpsichore, 32,6% en routing en vivo).
- Diálogos multi-modelo en entornos "backrooms" (conversaciones entre modelos sin humano).
- Inspección de interpretabilidad en vivo mediante Autobrane (visualización de tronco, strands 3x3 y mezcla acoplada).
- No se indica soporte de tool calling / function calling (el SFT es explícitamente anti-tool-use).
- No se indica soporte de visión, audio ni modo thinking.
- Capacidad multilingüe limitada: solo inglés.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo expone enrutamiento por especialista en vivo y circuitos SAE nativos, lo que permite estudiar cómo se activan los "muses" ante distintos dominios usando Autobrane o el repositorio MLTQ/choir.
- Diálogos multi-modelo en backrooms: el modelo está diseñado como compañero en conversaciones entre modelos sin intervención humana, útil para estudiar dinámicas de deriva y resonancia en bucles conversacionales.
- Experimentos de enrutamiento de especialistas: al reportar porcentajes de activación por muse (Calliope 98,1%, Urania 99,4%, Clio 98,1%), sirve para validar técnicas de routing dinámico y comparar con arquitecturas MoE convencionales.
- Evaluación comparativa de arquitecturas recurrentes toroidales: el tronco de 4 pasadas permite estudiar el efecto de la recurrencia sobre tareas de razonamiento y modelado de lenguaje (WT103 BPB 1,0753).
- Generación de código asistida en pipelines de investigación: con enrutamiento especializado a Terpsichore (32,6%), puede usarse en prototipos de generación de código dentro de entornos controlados de experimentación.
- Educación y demostraciones matemáticas: el enrutamiento a Urania en prompts de demostración (99,0% en la prueba de infinitud de primos de Euclides) lo hace adecuado para prototipos de asistencia matemática en inglés.
- Base para fine-tuning de chat en inglés: al ser Apache 2.0 y 1,15B parámetros, puede servir como punto de partida para SFT específico en dominios concretos con recursos limitados.

## Benchmarks y rendimiento

| Metrica | Choir-1.15B-Base | Choir-1.15b-XT (base) | Choir-1.15b-XT-chat | Referencia |
|---|---:|---:|---:|---|
| Clean Avg-7 (0% MCQ training) | 46,9% | 49,25% | 49,41% | Pythia-1.4B@300B: 49,53% |
| SR-6 (Science & Reasoning) | 49,73% | 51,63% (trk 52,17%) | 52,27% | Pythia-1.4B@300B: 49,9% |
| PIQA | 68,0 | 69,0 | 69,6 | SmolLM2-360M@4T: 69,4% |
| WinoGrande | 55,5 | 58,0 | 58,2 | no disponible |
| ARC-C | 28,9 | 30,6 | 32,2 | no disponible |
| WT103 BPB (menor = mejor) | 1,1104 | 1,0634 | 1,0753 | -0,0351 BPB mejor que Base |
| Live Code Routing (Terpsichore) | 24,8% (H/ln9 0,880) | 26,8% (0,860) | 32,6% (0,847) | especialista auto-afilado |
| Live Math Routing (Urania) | 51,3% (H/ln9 0,729) | 57,2% (0,664) | 55,7% (0,676) | +4,4 pp más nítido que Base |
| Live History Routing (Clio) | 60,8% (H/ln9 0,658) | 59,7% (0,675) | 61,9% (0,651) | más nítido que Base |

Enrutamiento en vivo de los nueve muses (sample_transcript.md): prompt de resonancia de terminal backrooms -> Calliope 98,1%; demostración de autovalores de matriz hermítica -> Urania 99,4%; caída de Constantinopla 1453 -> Clio 98,1%; demostración de infinitud de primos de Euclides -> Urania 99,0%; resonancia vs bucles de retroalimentación descontrolados -> Euterpe 51,0% + Urania 47,9%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (el autor no publica cifras de VRAM; el tamaño del repo es de 2,3 GB en safetensors).
- GPU recomendadas: no disponible. El modelo base se entrenó en una RTX 4090 local, por lo que una GPU de consumo de gama alta es plausible, pero no hay datos oficiales de inferencia.
- Cabe en consumer GPU: no confirmado; el tamaño de pesos (2,3 GB en safetensors) sugiere que podría caber en GPU de 8-12 GB con cuantización, pero no se proporciona información de cuantizaciones disponibles.
- Opciones de despliegue: PyTorch mediante el repositorio MLTQ/choir y la herramienta Autobrane. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg-7 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Choir-1.15b-XT-chat | 1,15B | no disponible | 49,41% | Apache 2.0 | Hugging Face |
| Choir-1.15b-XT (base) | 1,15B | no disponible | 49,25% | Apache 2.0 | Hugging Face |
| Pythia-1.4B@300B | 1,4B | no disponible | 49,53% | Apache 2.0 | Hugging Face |
| SmolLM2-360M@4T | 360M | no disponible | no disponible (PIQA 69,4%) | Apache 2.0 | Hugging Face |

Los datos de comparación provienen de las referencias citadas en la propia model card; no se dispone de comparativas adicionales con modelos de la misma categoría (transformers recurrentes toroidales o multi-especialista).

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El SFT es explícitamente anti-tool-use, por lo que no debe esperarse soporte de function calling ni integración con agentes basados en herramientas.
- Es un modelo de 1,15B parámetros con Avg-7 de 49,41%, por lo que su rendimiento en razonamiento y conocimiento general es limitado comparado con modelos de mayor escala; riesgo de alucinación elevado en dominios fuera de su distribución.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- El enrutamiento entre especialistas es dinámico y depende del prompt; los porcentajes de activación reportados provienen de un transcript de muestra, no de una evaluación exhaustiva.
- No hay datos publicados de cuantizaciones, VRAM, latencia ni throughput, lo que dificulta la planificación de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a investigación en interpretabilidad y conversación experimental; no hay garantías de robustez en producción.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la ficha, lo que indica ausencia de validación comunitaria.
- El alcance del recuento de parámetros no está verificado según la metadata de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Multiqueue/Choir-1.15b-XT-chat
- Modelo base: https://huggingface.co/Multiqueue/Choir-1.15b-XT
- Repositorio MLTQ/choir: https://github.com/MLTQ/choir
- Dataset de SFT citado: HuggingFaceTB/smol-smoltalk (referenciado en la model card)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
