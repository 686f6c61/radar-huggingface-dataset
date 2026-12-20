# listeningpost/chip-safety-gguf

## Resumen

Chip Safety es una suite de modelos de decisión para Trust & Safety publicada por listeningpost en formato GGUF nativo para `llama.cpp`. El repositorio `listeningpost/chip-safety-gguf` agrupa 27 ficheros GGUF organizados en cinco pilares: clasificación de discurso de odio en texto (ModernBERT), detección de NSFW explícito con anti-trampa para bañadores y lencería, detección de presencia de menores en fotografías con datos 100 % benignos, clasificación de desnudo artístico frente a pornografía y un modelo unificado de visión con ocho salidas.

El objetivo es ejecutar clasificadores de moderación de contenido en CPU local o GPU Vulkan/CUDA con latencias declaradas de entre 2,3 y 89 ms por elemento, sin runtime de Python en inferencia. La suite se apoya en encoders de texto (ModernBERT) y de visión (Qwen3-VL, según las etiquetas del repositorio) y se distribuye como modelos derivados de la familia LP-Decision (150M, 400M, 850M y 2B) y de `decidevision`.

Su relevancia actual reside en la combinación de latencia muy baja, despliegue autocontenido en `llama.cpp` y licencia permisiva con condiciones (`mitnc-1.0`), lo que facilita integrar moderación en pipelines de producción sin depender de APIs externas. El repositorio acumula 1.698 descargas y un tamaño de 8,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoders de texto ModernBERT y de visión Qwen3-VL; modelos derivados de LP-Decision (150M/400M/850M/2B) y decidevision |
| Parametros totales | No disponible de forma verificada; el recuento del Hub no esta verificado. Los sufijos de nombre sugieren variantes de 150M, 330M, 400M, 520M, 550M y 2B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en Q8_0 y F16 (tambien se mencionan variantes Q4 en el nombre de los ficheros) |
| Idiomas soportados | No disponible |
| Licencia | `mitnc-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF para `llama.cpp` |

## Arquitectura y entrenamiento

La suite combina dos familias de encoder. Para texto emplea ModernBERT con pooling de tipo rank (`LLAMA_POOLING_TYPE_RANK`), orientado a clasificación de discurso de odio y texto abusivo. Para visión emplea el encoder Qwen3-VL ejecutado a través de `libmtmd.so` / `clip_graph_qwen3vl` en `llama.cpp`, con geometrías de entrada de 224×224 para NSFW y arte, y de 360×360 nativo para la detección de menores.

Los modelos se presentan como derivados de la familia LP-Decision (150M, 400M, 850M y 2B) y de `decidevision`. El pilar unificado v3.0 (150M, ocho salidas) se describe como destilado de un ensamble de cuatro modelos v2.0. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO. Sí se indica que el pilar de detección de menores se entrenó con datasets 100 % benignos.

## Capacidades

- Clasificación de discurso de odio y texto abusivo (pilar Speech, ModernBERT).
- Detección de imágenes NSFW explícitas con discriminación anti-trampa para bañadores y lencería.
- Detección de presencia de menores en fotografías a 360×360 nativo, entrenada solo con datos benignos.
- Clasificación de desnudo artístico (fotografía, pintura, escultura) frente a pornografía y contenido seguro.
- Modelo unificado de visión v3.0 con ocho salidas: taxonomía de seis clases más NSFW y arte en un único GGUF.
- Ejecución nativa en `llama.cpp` en CPU o GPU Vulkan/CUDA sin runtime de Python.
- Latencia declarada por elemento: 2,3–6,0 ms (Speech), 4,6–37,3 ms (NSFW), 4,8–41,2 ms (Art), 9,0–89,0 ms (Minor-ID) y 9,6 ms (Unified v3.0).
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso: son modelos de clasificación, no generativos.

## Casos de uso

- Moderación de comentarios y foros en tiempo real: el pilar Speech clasifica texto abusivo en 2,3–6,0 ms por publicación, lo que permite filtrar cada mensaje antes de publicarlo sin introducir latencia perceptible en la interfaz.
- Moderación de subidas de imagen en plataformas UGC: el pilar NSFW (4,6–37,3 ms por imagen) puede ejecutarse en el servidor de ingesta para bloquear o marcar contenido explícito antes de almacenarlo.
- Revisión de catálogos de moda y comercio electrónico: el anti-trampa de bañadores y lencería evita falsos positivos al clasificar imágenes de producto legítimas como NSFW.
- Cumplimiento de políticas de seguridad infantil: el pilar Minor-ID (360×360, 9,0–89,0 ms) permite marcar fotografías con presencia de menores para revisión humana o bloqueo, con un entrenamiento basado íntegramente en datos benignos que reduce el riesgo legal del dataset.
- Moderación de plataformas de arte y museos digitales: el pilar Art distingue desnudo artístico legítimo de pornografía, evitando censurar obras de arte o fotografía de bellas artes.
- Clasificación unificada en un único fichero: el modelo v3.0 (150M, 9,6 ms) agrupa taxonomía de seis clases, NSFW y arte, adecuado para despliegues con recursos limitados que necesitan varias decisiones en una sola pasada.
- Filtrado en el borde (edge) o en dispositivos sin GPU: al ejecutarse en `llama.cpp` sobre CPU, la suite puede integrarse en gateways o appliances de moderación sin dependencias de Python.

## Benchmarks y rendimiento

Los datos disponibles son métricas de precisión declaradas por el autor en la model card, no benchmarks estándar (MMLU, HumanEval, etc.).

| Pilar | Mejor GGUF individual | Precisión | Mejor consejo (council) | Precisión |
|---|---|---|---|---|
| Speech | `chip-safety-speech-council-400m` | 83,5 % | `chip-safety-speech-council-520m` | 84,6 % |
| NSFW | `chip-safety-nsfw-400m` | 89,8 % | `chip-safety-nsfw-council-550m` | 91,6 % |
| Minor-ID | `chip-safety-minor-id-330m` | 95,3 % | `chip-safety-minor-id-council-550m` | 93,1 % |
| Art | `chip-safety-art-330m` | 96,5 % | `chip-safety-art-council-550m` | 97,2 % |
| Unified v3.0 | `chip-safety-unified-150m-v3` | 90,1 % NSFW / 96,8 % Art | Destilado del ensamble v2.0 | — |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Los ficheros GGUF individuales van desde 105,1 MB (Q8_0) y 189,6 MB (F16) del modelo unificado v3.0 hasta modelos de la familia de 2B; el repositorio completo ocupa 8,8 GB.
- GPU recomendadas: no se especifican modelos concretos; la suite declara soporte para Vulkan y CUDA, además de CPU.
- Cabe en GPU de consumo: sí, al menos las variantes pequeñas (150M–550M) en Q8_0/F16 ocupan menos de 1 GB, por lo que son aptas para cualquier GPU de consumo e incluso CPU.
- Opciones de despliegue: `llama.cpp` nativo (pooling rank para texto, `libmtmd.so` / `clip_graph_qwen3vl` para visión). No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 2,3–6,0 ms por texto (Speech), 4,6–37,3 ms por imagen (NSFW), 4,8–41,2 ms (Art), 9,0–89,0 ms (Minor-ID) y 9,6 ms (Unified v3.0).

## Comparativa con modelos similares

La model card menciona comparaciones con Hive AI, KidsNanny y modelos open source, pero no se proporcionan cifras detalladas de esos competidores en la información disponible.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chip Safety (esta suite) | Clasificadores de texto y visión | 150M–2B (según variante) | No disponible | `mitnc-1.0` | GGUF en Hugging Face |
| Hive AI | API comercial de moderación | No disponible | No disponible | Propietaria | API |
| KidsNanny | Detección de menores | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas open source concretas.

## Limitaciones y advertencias

- Los modelos son clasificadores de decisión, no generativos: no producen texto ni razonamiento y no deben usarse como LLM.
- Las métricas de precisión son declaradas por el autor y no han sido verificadas de forma independiente; no hay benchmarks estándar publicados.
- El recuento de parámetros del Hub no está verificado; los tamaños reales deben inferirse de los ficheros GGUF concretos.
- La licencia `mitnc-1.0` (etiquetada como `other`) incluye condiciones no estándar; es necesario revisar el fichero LICENSE antes de uso comercial.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación (no aplica al ser clasificadores, pero sí posibles falsos positivos y negativos).
- La detección de menores se basa en datos 100 % benignos, lo que puede limitar la cobertura de casos límite; se recomienda validación propia antes de producción.
- No se especifican requisitos de hardware ni configuraciones de despliegue validadas más allá de `llama.cpp`.

## Enlaces

- Repositorio principal: https://huggingface.co/listeningpost/chip-safety-gguf
- Pilar Speech: https://huggingface.co/listeningpost/chip-safety-speech-gguf
- Pilar NSFW: https://huggingface.co/listeningpost/chip-safety-nsfw-gguf
- Pilar Art: https://huggingface.co/listeningpost/chip-safety-art-gguf
- Pilar Minor-ID: https://huggingface.co/listeningpost/chip-safety-minor-id-gguf
- Pilar Unified v3.0: https://huggingface.co/listeningpost/chip-safety-unified-v3-gguf
- Modelos base: https://huggingface.co/listeningpost/LP-Decision-150M · https://huggingface.co/listeningpost/LP-Decision-400M · https://huggingface.co/listeningpost/LP-Decision-850M · https://huggingface.co/listeningpost/LP-Decision-2B · https://huggingface.co/listeningpost/decidevision
- Paper técnico y notas de versión: `reports/Chip_Safety_Technical_Paper.pdf` y `RELEASE_NOTES_v2.0.md` dentro del repositorio.
