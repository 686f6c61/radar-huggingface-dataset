# armstrong64/Voidspark-26B-A4B-GGUF

## Resumen
Voidspark-26B-A4B-GGUF es el conjunto de cuantizaciones GGUF del modelo Voidspark-26B-A4B, publicado por el usuario armstrong64. Se trata de una familia de ficheros derivados de un modelo base de tipo Gemma 4, con arquitectura Mixture-of-Experts (30 capas de atención y 30 MLPs densos compartidos, según los detalles técnicos declarados en la model card), orientada a escritura creativa y conversación de rol con fidelidad de voz, cohesión en contexto largo y preservación de capacidades generales y STEM.

El valor diferencial de este repositorio no está en un modelo nuevo, sino en el método de cuantización: los ficheros etiquetados como HRef combinan una asignación de expertos guiada por Delta-KL (DKL) con refinado Hessiano por experto mediante la herramienta gguf-refine de AesSedai, manteniendo formatos de bloque GGUF estándar que cargan sin modificaciones en llama.cpp, LM Studio y Unsloth. Se ofrecen tres configuraciones principales (18,24 GB, 15,75 GB y 14,20 GB) más una línea base sin refinar.

La relevancia es práctica: el autor publica una evaluación held-out comparando la KLD y el acuerdo Top-1 frente a la referencia BF16, de modo que un desarrollador puede elegir el tamaño de cuantización en función de la pérdida de calidad tolerada en prosa creativa y texto general, sin necesidad de reentrenar nada.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de la familia Gemma 4 (30 capas de atención, 30 MLPs densos compartidos, 659 tensores, cabeza de salida `output.weight` sin atar) |
| Parámetros totales | 26B en el nombre del modelo; no se especifica el recuento exacto ni se verifica en el repositorio |
| Parámetros activos | A4B (aproximadamente 4B activos, según la nomenclatura); no disponible el dato exacto |
| Longitud de contexto | No disponible en la model card (la evaluación usa ventanas de 4K y conjuntos de 8 × 4K tokens) |
| Tipos de cuantización | GGUF estándar: Q8_0 (núcleo completo fijado), IQ4_XS e IQ3_S (gate/up), IQ4_NL (down), con refinado Hessiano y Delta-KL; BPW de 4,37 a 5,61 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp, LM Studio, Unsloth) |

## Arquitectura y entrenamiento
El modelo base es un MoE de la familia Gemma 4 con 659 tensores. La model card especifica que todas las cuantizaciones conservan la cabeza `output.weight` sin atar, fijada en Q8_0, junto con el núcleo siempre activo (embeddings de tokens, las 30 capas de atención y los 30 MLPs densos compartidos), también en Q8_0. La plantilla de chat canónica de Google Gemma 4 se conserva en todos los ficheros. La model card menciona además que el modelo DKL-18G emplea una asignación de expertos MoE guiada por Delta-KL medida, y que las variantes HRef aplican refinado Hessiano por experto (optimización conjunta de palabras de código GGUF frente a las Hessianas de activación por experto) manteniendo formatos de bloque estándar.

El origen del modelo base se describe como un merge de cinco componentes, entre los que se citan Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B (peso de 85 % para su cabeza sin atar) y TheDrummer/Orion-26B-A4B-v1.1; el resto de componentes no está disponible. No se indica el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otra etapa de alineamiento.

## Capacidades
- Generación de prosa creativa y conversacional en inglés orientada a rol, con énfasis en fidelidad de voz de personaje.
- Cohesión en contexto largo (evaluado con ventanas de 4K tokens y conjuntos de 8 × 4K).
- Capacidades generales y de STEM, objeto explícito de evaluación en la model card (se mantienen tras la cuantización).
- Soporte del formato conversacional nativo de Gemma 4 (plantilla de chat canónica).
- Compatible con el ecosistema llama.cpp, LM Studio y Unsloth mediante GGUF estándar.
- No disponible: tool calling, function calling, modo de razonamiento explícito, visión, audio, soporte multilingüe declarado.

## Casos de uso
- Escritura creativa asistida: el modelo está afinado para prosa con voz de personaje definida, y las cuantizaciones HRef reducen la pérdida de KLD en texto creativo (hasta un 34,2 % menos frente a la versión sin refinar en el fichero de 14,20 GB), lo que permite generar narrativa larga con menos deriva estilística.
- Roleplay conversacional: la combinación del modelo base con la cabeza sin atar y la plantilla de chat de Gemma 4 permite mantener personajes consistentes en diálogos multi-turno, con un tamaño de 14-18 GB que cabe en una GPU de consumo de 24 GB.
- Servidor local de escritura en LM Studio: los ficheros GGUF cargan sin modificaciones en LM Studio, por lo que un usuario final puede desplegar un asistente creativo local sin infraestructura adicional.
- Evaluación de cuantizaciones por investigadores: el repositorio incluye `href_benchmark_summary.json` con resultados de KLD y Top-1 frente a BF16, lo que permite usar este modelo como caso de estudio reproducible del efecto de DKL y el refinado Hessiano.
- Despliegue en pipelines de llama.cpp: al emplear formatos de bloque estándar, se puede integrar el modelo en servidores de inferencia basados en llama.cpp sin parches personalizados.
- Selección por presupuesto de memoria: para equipos con 16 GB de VRAM o RAM unificada, la variante de 14,20 GB (4,37 BPW) ofrece un compromiso documentado cuantitativamente frente a la de 18,24 GB.

## Benchmarks y rendimiento
Los resultados publicados comparan la cuantización frente a los logits de referencia en BF16 sobre dos conjuntos held-out de 32.768 tokens (8 × 4K) sin solapamiento con los datos de calibración: Creative 4K (Frankenstein y Wuthering Heights en turnos de chat de Gemma 4, PPL BF16 = 21,62) y General 4K (cola de calibration_datav6 de Bartowski + test de WikiText-103).

| Modelo | Tamaño | KLD media Creative (↓) | KLD mediana Creative (↓) | Top-1 Creative (↑) | KLD media General (↓) | Top-1 General (↑) |
|---|---:|---:|---:|---:|---:|---:|
| DKL-18G-HRef (refinado) | 18,24 GB | 0,01759 (−21,8 %) | 0,00705 (−24,5 %) | 94,08 % | 0,8896 (−17,8 %) | 69,13 % |
| DKL-18G (línea base sin refinar) | 18,24 GB | 0,02251 | 0,00934 | 93,41 % | 1,0821 | 65,94 % |
| HRef-15.5G (refinado) | 15,75 GB | 0,02513 (−22,2 %) | 0,01033 (−27,1 %) | 92,97 % | 1,1038 (−9,7 %) | 65,29 % |
| HRef-15.5G (sin refinar) | 15,75 GB | 0,03230 | 0,01417 | 91,92 % | 1,2225 | 63,40 % |
| HRef-14G (refinado) | 14,20 GB | 0,03774 (−34,2 %) | 0,01536 (−42,0 %) | 91,38 % | 1,2487 (−17,3 %) | 62,35 % |
| HRef-14G (sin refinar) | 14,20 GB | 0,05739 | 0,02650 | 88,89 % | 1,5096 | 58,90 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El ratio de perplejidad frente a BF16 para HRef-15.5G se cita como 1,0067, frente a 1,0154 para DKL-18G sin refinar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial; el repositorio ocupa 66,4 GB en total y los ficheros individuales van de 14,20 GB a 18,24 GB, por lo que la carga del fichero completo de 14,20 GB exige al menos ese espacio en VRAM o memoria unificada, más overhead de contexto KV.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño de fichero, las variantes de 14-18 GB encajan en GPUs de 24 GB (RTX 3090, RTX 4090) y en aceleradores de 40-80 GB (A100, H100) sin problemas de capacidad.
- GPU de consumo: las tres variantes principales caben en GPUs de 24 GB; los ficheros de 18,24 GB requieren margen adicional para el contexto.
- Opciones de despliegue: llama.cpp, LM Studio y Unsloth (citados explícitamente); GGUF estándar, por lo que también es compatible con cualquier runtime que soporte GGUF. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamaño fichero | Método de cuantización | Licencia | Notas |
|---|---|---|---|---|
| Voidspark DKL-18G-HRef | 18,24 GB (5,61 BPW) | DKL + refinado Hessiano | no disponible | Mejor KLD creativa (0,01759) y general (0,8896) de la familia |
| Voidspark HRef-15.5G | 15,75 GB (4,84 BPW) | Refinado Hessiano | no disponible | Ahorra ~2,5 GB y casi iguala al DKL-18G sin refinar |
| Voidspark HRef-14G | 14,20 GB (4,37 BPW) | Refinado Hessiano | no disponible | Ahorra ~4 GB; mayor ganancia relativa por refinado |
| bartowski/armstrong64_Voidspark-26B-A4B-GGUF | no disponible | imatrix estándar | no disponible | Lineup adicional de cuantizaciones citada por el autor |

Otros modelos comparables de la misma categoría (mismo tamaño o misma tarea): no disponibles en la información proporcionada.

## Limitaciones y advertencias
- La model card no declara licencia; antes de uso comercial hay que verificar la licencia del modelo base armstrong64/Voidspark-26B-A4B y, aguas arriba, la de los modelos de origen del merge (Gemma 4, Irrlicht, Orion).
- Los idiomas soportados no están documentados; las evaluaciones publicadas son únicamente en inglés.
- Riesgo de alucinación no cuantificado: los benchmarks publicados miden KLD y Top-1 frente a BF16, no tasas de alucinación ni exactitud en tareas.
- Las métricas de calidad son relativas al modelo base BF16, no comparaciones absolutas frente a otros modelos.
- La longitud de contexto real no está especificada; las evaluaciones usan ventanas de 4K, por lo que el comportamiento más allá de ese tamaño no está validado en la información disponible.
- El recuento de parámetros del repositorio no está verificado y no debe inferirse de los tamaños de fichero.
- Las cuantizaciones de 14,20 GB y 15,75 GB presentan una KLD general mediblemente superior a la de 18,24 GB (1,2487 y 1,1038 frente a 0,8896), lo que puede afectar a tareas generales y STEM no relacionadas con prosa.
- El repo pesa 66,4 GB: la descarga completa requiere espacio de disco considerable; para desplegar solo hay que descargar el fichero GGUF elegido.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/armstrong64/Voidspark-26B-A4B-GGUF
- Modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Herramienta gguf-refine: https://github.com/AesSedai/gguf-refine
- Cuantizaciones adicionales (Bartowski): https://huggingface.co/bartowski/armstrong64_Voidspark-26B-A4B-GGUF
- Componente del merge (Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B): https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Componente del merge (TheDrummer/Orion-26B-A4B-v1.1): https://huggingface.co/TheDrummer/Orion-26B-A4B-v1.1
- Resultados de benchmarks: `href_benchmark_summary.json` (en el propio repositorio)
