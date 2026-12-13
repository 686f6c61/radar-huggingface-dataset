# koldfrontier/tinfield-1-swift-ablit-q5km-basalt

## Resumen

Tinfield-1 Swift Ablit Q5_K_M Basalt es un empaquetado cuantizado en formato `.basalt` del modelo Tinfield-1, un finetune orientado a agentes, terminal y generación de código sobre Qwen3.8-Flash-Next. El pack lo publica el usuario koldfrontier e incorpora dos LoRAs adicionales aplicadas sobre el checkpoint base: Swift-1.5 (de nchapman) y una LoRA de abliteración de rango 1 (de nazeshinjite). El resultado es un modelo de pesos cuantizados en Q5_K_M pensado para ejecutarse en el motor Basalt y su port para V100, Lapilli.

La relevancia de este artefacto es doble. Por un lado, demuestra un flujo de trabajo de composición de deltas (finetune más dos LoRAs) fusionado en un único checkpoint cuantizado, con el drafter MTP y el proyector visual extraídos del propio modelo. Por otro, incluye mediciones de calidad frente al pack de Qwen al que reemplaza: perplejidad de 2,1147 frente a 2,1877 y divergencia KL de 0,09644 frente a 0,11384 sobre un corpus de 16 fragmentos y 4080 filas evaluadas.

El modelo hereda la arquitectura de Qwen3.8-Flash-Next, con secciones densas y de expertos, además de un drafter MTP para decodificación especulativa y un proyector visual. El pack pesa 122.226.060.397 bytes (unos 122 GB) y está validado únicamente sobre 2x V100-SXM2 de 32 GB con el fork Lapilli. No se publica el checkpoint F16 de origen (354 GB), por lo que este repositorio distribuye exclusivamente pesos cuantizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas densas y de expertos (MoE), drafter MTP integrado y proyector visual; empaquetado en formato Basalt |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el modelo base presenta secciones `experts`, pero no se detalla el ratio de activación) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q5_K_M (única variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (el campo `license` figura como `other` con `license_name: qwen-community-1.0`) |
| Formato de pesos | `.basalt` (pack de 18 secciones); existe una variante GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es Tinfield-1, un finetune de Qwen/Qwen3.8-Flash-Next orientado a tareas agénticas, uso de terminal y código. Sobre ese checkpoint se aplicaron dos LoRAs mediante `llama-export-lora`: Swift-1.5, de nchapman, y una LoRA de abliteración de rango 1, de nazeshinjite. Ambas LoRAs fueron derivadas sobre el modelo base Qwen, no sobre Tinfield, de modo que el pack resultante es "Tinfield con esos dos deltas aplicados" y no una abliteración calculada a partir de las activaciones propias de Tinfield.

El pack incluye 18 secciones: `dense`, `dense.index`, `experts`, `experts.layout`, `gguf`, `hc8`, `meta`, `mtp/dense`, `mtp/dense.index`, `mtp/draft_vocab`, `mtp/experts`, cinco secciones `tokenizer/*`, `vision/mmproj` y `vision/text_vocab`. A diferencia de otros packs que heredan estos componentes de un fichero base, este incorpora el proyector visual propio de Tinfield (333 tensores `visual.*`) y el drafter MTP propio (31 tensores `mtp.*`), extraídos del propio checkpoint. El subconjunto de vocabulario del drafter (`mtp/draft_vocab`) se reutiliza de un pack con tokenizador idéntico (sha256 `47f715795cdd20c6` en `tokenizer.json`), por lo que el subconjunto aplica a la misma vocabulario. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en las etapas de finetune o de las LoRAs.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen3.8-Flash-Next.
- Generación de código y uso de terminal, por el finetune agéntico de Tinfield-1.
- Capacidades agénticas y de razonamiento multi-paso, coherentes con el perfil del finetune.
- Procesamiento visual: el pack incluye proyector visual (`vision/mmproj`, `vision/text_vocab`) y 333 tensores `visual.*`.
- Decodificación especulativa mediante drafter MTP integrado (31 tensores `mtp.*`), que acelera la generación.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia agéntica en hardware V100: el pack está validado sobre 2x V100-SXM2 de 32 GB con Lapilli, por lo que encaja en despliegues con GPUs Volta que no pueden usar kernels modernos de otras pilas; el drafter MTP integrado aporta decodificación especulativa (61,6 tok/s medidos en esa configuración).
- Automatización de terminal y operaciones: al ser un finetune de terminal, puede emplearse para generar comandos, interpretar salidas y encadenar pasos en scripts de administración, con la ventaja de que el pack ya incluye el drafter para reducir latencia en bucles multi-paso.
- Asistencia de código en pipelines locales: el modelo puede integrarse en flujos de revisión o generación de parches ejecutados en infraestructura propia con V100, evitando depender de APIs externas.
- Procesamiento de documentos con componente visual: gracias al proyector visual incluido, puede emplearse en tareas que combinen texto e imagen, como extracción de información de capturas o diagramas, siempre que el motor Basalt soporte la ruta multimodal.
- Evaluación de calidad de cuantización: el pack sirve como referencia reproducible para comparar Q5_K_M frente a F16 (PPL 2,1147 frente a 2,0507 del modelo fusionado sin cuantizar) en experimentos de compresión.
- Despliegue en llama.cpp, LM Studio u Ollama: la variante GGUF publicada en repositorio separado permite usar el mismo conjunto de pesos en pilas estándar, útil para prototipado rápido fuera del motor Basalt.
- Investigación sobre abliteración: permite estudiar el efecto de aplicar una dirección de rechazo de rango 1 sobre un finetune agéntico, con la advertencia de que el autor no aporta batería de benchmarks de seguridad.

## Benchmarks y rendimiento

Datos medidos con `basalt-bench --quality 16`, corpus de 16 fragmentos, 4080 filas puntuadas, mismo arnés para ambos packs:

| Métrica | Este pack (Tinfield + Swift + ablit) | Pack Qwen al que reemplaza | Delta |
|---|---:|---:|---:|
| Perplejidad | 2,1147 | 2,1877 | 3,3% menor |
| Divergencia KL | 0,09644 | 0,11384 | 15,3% menor |
| Acuerdo top-1 | 91,96% | 91,52% | +0,44 puntos |
| Decodificación, 2x V100 | 61,6 tok/s | no medido | — |

El modelo fusionado sin cuantizar obtiene PPL 2,0507, de modo que la cuantización cuesta 0,064 de perplejidad (3,1%). Frente a la compilación anterior de estos mismos pesos (sin `mtp/draft_vocab`), los resultados coinciden dentro del ruido de ejecución: PPL 2,1154 frente a 2,1147 y KLD 0,09598 frente a 0,09644. El autor advierte que cada pack se evaluó contra la línea base F16 de su propio modelo, por lo que la comparación de perplejidad es directa, mientras que KL y top-1 comparan referencias distintas y son indicativas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el pack pesa unos 122 GB en Q5_K_M; se necesita al menos esa cantidad de memoria agregada, más overhead del motor.
- GPU validadas: 2x V100-SXM2 de 32 GB (64 GB agregados) con el fork Lapilli; es la única configuración probada por el autor.
- GPU consumer: no cabe en una sola GPU consumer de 24 GB (RTX 4090) ni de 48 GB; requeriría múltiples GPUs o swap a RAM/CPU, no documentado.
- Opciones de despliegue: motor Basalt y Lapilli (formato `.basalt`); para llama.cpp, LM Studio u Ollama debe usarse la variante GGUF del repositorio `koldfrontier/tinfield-1-swift-ablit-q5km-gguf`.
- Latencia y throughput: 61,6 tok/s en decodificación sobre 2x V100 con el drafter MTP; no se reportan cifras de prefill ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tinfield-1 Swift Ablit Q5_K_M (este pack) | no disponible | no disponible | qwen-community-1.0 | Hugging Face, formato `.basalt` y GGUF | PPL 2,1147; 61,6 tok/s en 2x V100 |
| Pack Qwen al que reemplaza | no disponible | no disponible | qwen-community-1.0 | referenciado en la model card | PPL 2,1877; KLD 0,11384 |
| badtheorylabs/Tinfield-1 (base del finetune) | no disponible | no disponible | no disponible en la información | Hugging Face | Sin las dos LoRAs aplicadas |
| Qwen/Qwen3.8-Flash-Next (modelo original) | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Base sobre la que se derivan Tinfield y ambas LoRAs |

No se dispone de parámetros, contexto ni benchmarks estándar de los modelos comparables en la información proporcionada, por lo que la comparación se limita a linaje, licencia y las métricas internas del arnés Basalt.

## Limitaciones y advertencias

- La abliteración no está evaluada: la dirección es una LoRA publicada por un tercero y no hay batería HarmBench ni XSTest que respalde la afirmación; "abliterated" debe interpretarse como "se aplicó una dirección de rechazo", sin más garantías.
- Validación limitada a 2x V100-SXM2 de 32 GB con el fork Lapilli; no hay pruebas documentadas en otras GPUs ni en otras pilas.
- El pack no está en 16 bits: la fuente F16 (354 GB) no se publica, por lo que no es posible reproducir el checkpoint sin cuantizar a partir de este repositorio.
- El formato `.basalt` solo lo lee el motor Basalt/Lapilli; para otras pilas hay que acudir a la variante GGUF.
- Las LoRAs se derivaron sobre Qwen3.8-Flash-Next y no sobre Tinfield, de modo que la abliteración no se calculó sobre las activaciones del finetune; el comportamiento de rechazo puede diferir del esperado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base y del finetune.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base.
- Licencia: la qwen-community-1.0 permite redistribuir derivados con atribución, pero impone condiciones adicionales; conviene revisar el texto completo antes de uso comercial. Las dos LoRAs conservan sus propias licencias.
- Este repositorio distribuye pesos cuantizados, es decir, una copia modificada y no el checkpoint original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-basalt
- Variante GGUF: https://huggingface.co/koldfrontier/tinfield-1-swift-ablit-q5km-gguf
- Modelo base del finetune: https://huggingface.co/badtheorylabs/Tinfield-1
- LoRA Swift-1.5: https://huggingface.co/nchapman/Qwen3.8-Flash-Next-Swift-1.5-LoRA
- LoRA de abliteración: https://huggingface.co/nazeshinjite/Qwen3.8-Flash-Next-Abliterated-LoRA
- Modelo original Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia qwen-community-1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor Basalt: https://github.com/jesdga95/basalt
- Port Lapilli para V100: https://github.com/chris83-dev/lapilli-v100
