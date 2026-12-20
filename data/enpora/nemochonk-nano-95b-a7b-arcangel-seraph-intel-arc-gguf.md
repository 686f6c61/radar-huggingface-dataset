# Enpora/NemoChonk-Nano-95B-A7B-ArcAngel-Seraph-Intel-Arc-GGUF

## Resumen

NemoChonk Nano 95B A7B ArcAngel Seraph es una cuantización híbrida de precisión mixta del modelo NemoChonk Nano 95B A7B, un mixture-of-experts (MoE) de 95.192 millones de parámetros con aproximadamente 7B activos por token. La ficha corresponde a la variante publicada por Enpora, empaquetada en un único archivo GGUF con un layout específico para el motor de inferencia ArcAngel y orientada a GPUs Intel Arc (validada en una Intel Arc B580 de 12 GB con 31 GiB de RAM de sistema).

El modelo resuelve un problema concreto de despliegue: reducir el tamaño en disco de un MoE de 95B sin re-cuantizar pesos. Para ello aplica una configuración denominada Hybrid 179, que en cada capa conserva los 179 expertos más frecuentemente enrutados del archivo Q4 de Unsloth y toma los 333 restantes del archivo IQ2_XXS de AtomicChat, usando un perfil de enrutamiento embebido y fijo en tiempo de construcción del archivo. El resultado pesa 34,9 GiB frente a los 49,7 GiB del Q4_K_XL de Unsloth, un ahorro del 29,8% en almacenamiento.

Es relevante ahora porque demuestra una vía práctica para ejecutar modelos MoE de gran tamaño en hardware de consumo con VRAM limitada (12 GB), apoyándose en una combinación de memoria de GPU, RAM del sistema y almacenamiento SSD. La model card lo describe explícitamente como un preview solo de texto, orientado a código y conversación, con licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; cuantización híbrida de precisión mixta (Hybrid 179) |
| Parametros totales | 95.192.439.439 (95B) |
| Parametros activos | Aproximadamente 7B por token |
| Longitud de contexto | No disponible en la información del modelo; la evaluación se realizó con 8.192 tokens de contexto |
| Tipos de cuantizacion | Q4 (tensores generales y 179 expertos por capa) + IQ2_XXS (333 expertos por capa); layout GGUF específico de ArcAngel |
| Idiomas soportados | Inglés (en) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | GGUF en archivo único, layout propietario de ArcAngel |
| Tamano del archivo | 34,9 GiB (repo: 37,5 GB) |
| Motor de inferencia | ArcAngel (requiere build con soporte de híbrido de archivo único) |
| Hardware validado | Intel Arc B580 (12 GB VRAM) + 31 GiB RAM de sistema |
| Modelo base | unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF, AtomicChat/NemoChonk-Nano-95B-A7B-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) de 95B parámetros totales y unos 7B activos por token. La innovación principal de esta ficha no está en el entrenamiento del modelo base, sino en el proceso de construcción del archivo cuantizado: por cada capa se seleccionan los 179 expertos con mayor frecuencia de enrutamiento según un perfil embebido, se copian sin re-cuantizar desde el GGUF Q4 de Unsloth, y los 333 expertos restantes se copian desde el GGUF IQ2_XXS de AtomicChat. El resto de tensores proviene del archivo Q4. La selección de expertos es fija en el momento de construir el archivo, no dinámica en inferencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal en el modelo base; la model card sí menciona el uso de "copy drafting" durante la evaluación en la Arc B580. El modelo se presenta como un preview solo de texto, sin capacidades multimodales documentadas.

## Capacidades

- Generación de texto conversacional en inglés.
- Generación de código: la evaluación principal es EvalPlus HumanEval (164 tareas de Python), donde obtiene 95,7% pass@1 en HumanEval y 90,9% en HumanEval+.
- Razonamiento de bajo esfuerzo ("low reasoning effort") según la configuración usada en los benchmarks.
- Ejecución en GPUs Intel Arc mediante el motor ArcAngel, con descarga de pesos a RAM de sistema y SSD cuando la VRAM es insuficiente.
- Soporte de cuantización híbrida Q4/IQ2_XXS en un único archivo GGUF, sin necesidad de descargar dos archivos de modelo.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Asistente de código en local para desarrolladores con GPU Intel Arc: el modelo puede ejecutarse en una Arc B580 de 12 GB apoyándose en RAM de sistema y SSD, lo que permite autocompletado y generación de funciones Python con un rendimiento HumanEval pass@1 del 95,7% en la configuración evaluada.
- Evaluación de motores de inferencia alternativos: sirve como banco de pruebas para comparar ArcAngel frente a llama.cpp u otros motores GGUF, midiendo acuerdo de tokens y latencia en un MoE de 95B con solo 7B activos.
- Despliegue con presupuesto de almacenamiento restringido: al ocupar 34,9 GiB frente a 49,7 GiB del Q4_K_XL, encaja en entornos donde el ahorro de 14,8 GiB en disco es determinante, como estaciones de trabajo con un único SSD o contenedores con límite de imagen.
- Prototipado de pipelines de generación de código en CI: con 7B parámetros activos por token, el coste por token es inferior al de un modelo denso de 95B, lo que lo hace viable para tareas batch de generación y revisión de código en inglés.
- Investigación sobre cuantización híbrida de MoE: el archivo permite reproducir el esquema Hybrid 179 y medir el impacto de sustituir 333 expertos por capa con IQ2_XXS, usando el acuerdo de tokens (87,3% en la comprobación teacher-forced de la model card) como diagnóstico.
- Chat conversacional técnico en inglés sobre hardware Intel: el modelo está etiquetado como conversacional y su ventana de contexto operativa en la evaluación fue de 8.192 tokens, suficiente para sesiones multi-turno de documentación y depuración.
- Servicio de inferencia en estaciones con Arc B580 para equipos pequeños: al no requerir GPUs de datacenter, permite ofrecer generación de texto y código a un grupo reducido de usuarios con hardware de consumo.

## Benchmarks y rendimiento

| Modelo | Tamano en disco | % del tamano Q4 | HumanEval pass@1 | HumanEval+ pass@1 |
|---|---:|---:|---:|---:|
| Unsloth UD-Q4_K_XL | 49,7 GiB | 100% | 95,1% | 90,9% |
| ArcAngel Seraph (Hybrid 179) | 34,9 GiB | 70,2% | 95,7% | 90,9% |

Metodología declarada: EvalPlus HumanEval con 164 tareas de Python, una muestra greedy por tarea, low reasoning effort, límite de salida de 6.144 tokens, contexto de 8.192 tokens, KV cache en 16 bits y copy drafting sobre una Intel Arc B580. Cuatro respuestas de Seraph y tres del Q4 alcanzaron el límite de salida. La propia model card advierte que la diferencia de 0,61 puntos porcentuales en HumanEval no establece una ventaja de calidad y que ninguno de los resultados establece precisión general de código.

Diagnóstico adicional: en una comprobación teacher-forced sobre cuatro prompts de código (512 posiciones de token), el híbrido coincidió con una referencia Q4 anterior en el token más probable en el 87,3% de las posiciones. La model card aclara que se trata de acuerdo de tokens, no de precisión de tarea, y que la referencia usó una configuración de motor distinta.

## Requisitos de hardware

- VRAM: el archivo pesa 34,9 GiB; no cabe íntegro en una GPU de 12 GB. ArcAngel reparte la inferencia entre VRAM, RAM de sistema y SSD.
- Configuración validada: Intel Arc B580 (12 GB) con 31 GiB de RAM de sistema.
- Otras GPUs Intel Arc: no verificadas para este archivo según la model card.
- GPUs NVIDIA/AMD: no disponibles; el layout GGUF es específico de ArcAngel y la model card advierte que el soporte GGUF estándar en otros motores no implica compatibilidad.
- Opciones de despliegue: únicamente el motor ArcAngel (https://github.com/itstxl/arcangel) con una build que soporte el híbrido de archivo único. Instalación mediante `./install.sh --model mistral5 --setup nano-hybrid` o `--model /path/to/Seraph.gguf`.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la longitud de contexto, la configuración de caché y la carga de trabajo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArcAngel Seraph (Hybrid 179) | 95B totales / ~7B activos | No disponible (evaluado a 8.192) | 95,7% | Mistral 5 Ecosystem Open-Weight | GGUF ArcAngel, 34,9 GiB |
| Unsloth UD-Q4_K_XL (NemoChonk Nano 95B A7B) | 95B totales / ~7B activos | No disponible | 95,1% | Mistral 5 Ecosystem Open-Weight | GGUF Q4, 49,7 GiB |
| AtomicChat NemoChonk Nano 95B A7B (IQ2_XXS) | 95B totales / ~7B activos | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | GGUF IQ2_XXS |

Las tres variantes comparten modelo base y licencia; la diferencia está en el esquema de cuantización y en el tamaño en disco. No se dispone de datos de benchmarks de AtomicChat IQ2_XXS en la información proporcionada. No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE de ~95B con ~7B activos) con datos verificables.

## Limitaciones y advertencias

- Es un preview solo de texto y solo en inglés; no hay soporte declarado de otros idiomas ni de visión o audio.
- Requiere el motor ArcAngel con soporte de híbrido de archivo único; no es compatible con llama.cpp, Ollama, vLLM ni TGI según la advertencia de la model card.
- Solo está verificado en Intel Arc B580 (12 GB) con 31 GiB de RAM; otras tarjetas Intel Arc no han sido validadas.
- El acuerdo de tokens del 87,3% con la referencia Q4 es un diagnóstico limitado (cuatro prompts, 512 posiciones, configuración de motor distinta) y no debe interpretarse como precisión de tarea.
- La diferencia de 0,61 puntos en HumanEval frente al Q4 no es estadísticamente concluyente; la model card lo señala explícitamente.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos en la información disponible; al ser un modelo de código y texto en inglés, cabe esperar sesgos propios del dataset de entrenamiento del modelo base, no detallado.
- Licencia Mistral 5 Ecosystem Open-Weight: exige licencia comercial separada para determinadas organizaciones grandes y operadores de Model-as-a-Service; revisar LICENSE.md antes de uso comercial.
- Los pesos se copian sin re-cuantizar desde dos fuentes distintas (Unsloth Q4 y AtomicChat IQ2_XXS), por lo que la calidad depende de la selección fija de expertos por capa y no de una re-cuantización uniforme.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es un artefacto reciente (creado el 19 de diciembre de 2026) sin validación comunitaria extensa.
- La longitud de contexto máxima del modelo no está documentada; la evaluación se hizo a 8.192 tokens, pero no se confirma que ese sea el límite.

## Enlaces

- Hugging Face: https://huggingface.co/Enpora/NemoChonk-Nano-95B-A7B-ArcAngel-Seraph-Intel-Arc-GGUF
- Motor ArcAngel: https://github.com/itstxl/arcangel
- Modelo base Q4 (Unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base IQ2_XXS (AtomicChat): https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Licencia (referencia ggml-org): https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/LICENSE.md
- Guía Nano (docs/mistral5.md) y guía de benchmarks (docs/benchmarks.md): dentro del checkout del repositorio de ArcAngel
