# hermitdave/Muse-Glimmer-1.5-30B-RCO-4.51bpw

## Resumen

Muse-Glimmer-1.5-30B-RCO-4.51bpw es una cuantizacion de precision mixta en formato MLX del modelo multimodal base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario hermitdave el 25 de diciembre de 2026. El artefacto conserva el codificador de vision del modelo original, por lo que habilita inferencia imagen-texto a texto (pipeline `image-text-to-text`) ademas de generacion de texto, y esta pensado para ejecutarse en runtime MLX sobre Apple Silicon.

El modelo base declara aproximadamente 29,6B de parametros totales, incluyendo un codificador de percepcion de unos 1,8B, con arquitectura `muse_glimmer` / `MuseGlimmerForConditionalGeneration` de 52 capas y tamaño oculto 6656. La cuantizacion RCO aplica un objetivo nominal de 4,51 bits por peso (bpw) mediante asignacion mixta: 401 tensores en 4 bits y 16 tensores en 6 bits, con grupo de cuantizacion de tamaño 64.

Su relevancia radica en que permite desplegar el VLM completo (torre de texto y torre de vision) en aproximadamente 23,4 GB de pesos empaquetados, lo que lo hace viable en equipos Apple con memoria unificada de 64 GB, a costa de una penalizacion de velocidad medible frente a recetas alternativas como MACaQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `muse_glimmer` / `MuseGlimmerForConditionalGeneration` (VLM, torre de texto + codificador de percepcion) |
| Parametros totales | ~29,6B (incluye ~1,8B de codificador de percepcion) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M+ anunciada para el modelo base |
| Tipos de cuantizacion | RCO de precision mixta, tamano de grupo 64; 401 tensores en 4 bits y 16 tensores en 6 bits; bpw nominal 4,51; asignacion lineal del LLM de 4,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados (libreria `mlx`), ~21,8 GiB / 23,4 GB |

Datos adicionales del modelo base: 52 capas, hidden size 6656, vocabulario de 202.048 tokens. La build contiene 2.268 tensores en total: 1.459 de texto y 809 de vision. La ruta de vision esta cuantizada en precision mixta, no en BF16.

## Arquitectura y entrenamiento

La ficha disponible no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras etapas de alineacion); estos datos figuran como no disponibles. Lo que si se describe es la arquitectura: un modelo de lenguaje condicional multimodal con 52 capas y hidden size de 6656, al que se anade un codificador de percepcion de aproximadamente 1,8B de parametros junto con adaptador y proyeccion.

La innovacion tecnica de esta publicacion es la receta de cuantizacion RCO, un asignador de precision mixta que busca un objetivo de bits por peso. El objetivo nominal de 4,50 bpw resulto inviable con las opciones disponibles (el presupuesto DP requeria 45.084 unidades frente a 45.000 disponibles), por lo que se uso 4,51, que alcanzo 4,5022 efectivo. Los tensores no lineales, embeddings y rutas residuales se mantienen en BF16, lo que eleva la media del checkpoint por encima de la asignacion lineal del LLM. La copy de solo texto empleada para mediciones tiene 19,57 GB y 1.459 tensores; la build completa de VLM ocupa ~22 GB e incorpora ademas el codificador de vision cuantizado.

## Capacidades

- Generacion de texto conversacional a partir de entradas de imagen y video, con torre de vision retenida en el checkpoint.
- Comprension de imagenes mediante el codificador de percepcion y la proyeccion hacia el espacio del LLM.
- Generacion autoregresiva de texto con contexto anunciado de 1M+ tokens en el modelo base.
- Soporte de conversacion multiturno (tag `conversational`).
- Decodificacion especulativa mediante DFlash2 documentada por el autor sobre runtime oMLX, con modelo borrador `Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` de 1,83 GB, block size 8, verificacion adaptativa y capas objetivo 1/13/25/37/49.
- Capacidades multilingues: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.

## Casos de uso

- Inferencia local de VLM en Mac con memoria unificada: el checkpoint completo cabe en equipos con 64 GB de memoria unificada y permite ejecutar modelos imagen-texto en local mediante `mlx_vlm`, sin depender de GPU dedicadas.
- Clasificacion y descripcion de imagenes en pipelines de investigacion: el codificador de vision cuantizado permite extraer descripciones textuales o responder preguntas visuales sobre lotes de imagenes desde un script MLX.
- Analisis de video de corta duracion: el pipeline `image-text-to-text` admite entradas de video procesadas por el processor, util para resumenes o etiquetado automatico de clips en entornos locales.
- Evaluacion de recetas de cuantizacion: este artefacto sirve como referencia reproducible de cuantizacion RCO (401 tensores 4-bit y 16 tensores 6-bit) para comparar fidelidad y velocidad frente a otras recetas como MACaQ.
- Prototipado conversacional con contexto largo: el contexto anunciado de 1M+ tokens del modelo base permite probar conversaciones con historiales extensos sobre documentos largos y anexos visuales.
- Aceleracion con decodificacion especulativa: el soporte DFlash2 en oMLX con el modelo borrador documentado permite medir y optimizar el throughput de decodificacion en el host objetivo.
- Inferencia de solo texto con `mlx_lm`: mediante una copia de solo texto (19,57 GB, 1.459 tensores) es posible evaluar la torre textual del modelo en tareas zero-shot y mediciones de perplejidad.

## Benchmarks y rendimiento

Los datos que siguen corresponden a la copia de solo texto (19,57 GB, 1.459 tensores), no al VLM completo de ~22 GB. Protocolo: WikiText-2 test, contexto de 2048 tokens, 199.902 tokens puntuados en 98 fragmentos; tareas zero-shot con 400 ejemplos por tarea, prompts identicos, temperatura 0 y resultados emparejados. No se ejecuto baseline en BF16 (el profesor BF16 no residia en el host de 64 GB), por lo que no hay cifras de recuperacion relativas a BF16. WikiText-2 aparece habitualmente en el pretraining, por lo que la perplejidad absoluta es optimista.

| Metrica | RCO 4.51 (solo texto) | MACaQ refined | RCO − MACaQ |
|---|---:|---:|---:|
| PPL (WikiText-2, 2048 ctx, 199.902 tokens) | 6,7781 | 6,8433 | −0,0652 (−0,95 %) |
| ARC-Challenge (400) | 0,5525 | 0,5200 | +3,25 pp |
| ARC-Easy (400) | 0,8350 | 0,8250 | +1,00 pp |
| HellaSwag (400) | 0,4825 | 0,4900 | −0,75 pp |
| WinoGrande (400) | 0,5400 | 0,5525 | −1,25 pp |
| MMLU (400) | 0,5175 | 0,5125 | +0,50 pp |
| Media de cinco tareas | 0,5855 | 0,5800 | +0,55 pp |

Prueba de McNemar emparejada sobre items discordantes (n=400 por tarea, items identicos):

| Tarea | RCO | MACaQ | Δ | Solo RCO | Solo MACaQ | p (nominal) |
|---|---:|---:|---:|---:|---:|---:|
| ARC-Challenge | 0,5525 | 0,5200 | +3,25 pp | 20 | 7 | 0,0192 |
| ARC-Easy | 0,8350 | 0,8250 | +1,00 pp | 11 | 7 | 0,4807 |
| HellaSwag | 0,4825 | 0,4900 | −0,75 pp | 5 | 8 | 0,5811 |
| WinoGrande | 0,5400 | 0,5525 | −1,25 pp | 38 | 43 | 0,6570 |
| MMLU | 0,5175 | 0,5125 | +0,50 pp | 14 | 12 | 0,8450 |
| Agregado | — | — | — | 88 | 77 | 0,4364 |

Solo ARC-Challenge es nominalmente significativo (p=0,0192); con correccion de Bonferroni sobre cinco tareas, p=0,096, por lo que no sobrevive. El p agregado es 0,4364: no hay diferencia de exactitud estadisticamente establecida entre RCO y MACaQ con este tamaño de muestra.

Velocidad y memoria de la copia de solo texto con `mlx_lm.generate`, 128 tokens nuevos, segunda de dos ejecuciones, temperatura 0, Apple M3 Max con 64 GB de memoria unificada:

| Modelo | Decode | Memoria activa al cargar | Pico de memoria (ejecucion de velocidad) |
|---|---:|---:|---:|
| RCO 4.51 (copia solo texto) | 8,13 tok/s | 19,55 GB | 34,35 GB |
| MACaQ refined | 17,24 tok/s | 14,80 GB | 14,80 GB |

RCO es ~2,12x mas lento que MACaQ en esta prueba de decode de solo texto, con ~4,75 GB mas de memoria activa. La memoria y latencia del VLM completo no se midieron y no deben inferirse de estas filas de solo texto.

Las cifras de DFlash TPS en oMLX con DFlash2 como borrador (512 tokens generados, 3 ejecuciones tras warmup de 64 tokens, temperatura 0, mediana de TPS) estan documentadas en la model card, pero no son directamente comparables con las filas de `mlx_lm` anteriores; los valores concretos no se detallan en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria para inferencia: el artefacto completo VLM pesa ~21,8 GiB / 23,4 GB en disco; la copia de solo texto ocupa 19,57 GB. Las mediciones en Apple M3 Max con 64 GB de memoria unificada reportan 19,55 GB activos al cargar la copia de solo texto y un pico de 34,35 GB durante la ejecucion de velocidad.
- GPU recomendadas: Apple Silicon con memoria unificada, dado que la libreria es MLX. Se documenta explicitamente Apple M3 Max de 64 GB. No hay datos para A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: cabe en Apple Silicon; el encaje en GPUs NVIDIA de consumo no esta cubierto por la documentacion disponible.
- Opciones de despliegue: `mlx_vlm` para el VLM completo (imagen/video); `mlx_lm` solo con una copia de solo texto (el loader de texto rechaza los tensores de vision del checkpoint completo). oMLX muestra soporte conocido para el objetivo QAD; el autor advierte de verificar esta build RCO contra el runtime antes de confiar en una ruta de serving concreta.
- Latencia y throughput: 8,13 tok/s de decode en la copia de solo texto con `mlx_lm` frente a 17,24 tok/s de MACaQ refined, ambos en M3 Max de 64 GB. Las cifras DFlash2 en oMLX no son comparables directamente con las anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media de cinco tareas zero-shot) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-RCO-4.51bpw (este) | ~29,6B totales, ~1,8B vision | 1M+ (base) | 0,5855 | Apache 2.0 | Hugging Face, formato MLX |
| RCO 4.51 vs MACaQ refined (misma base) | ~29,6B | 1M+ | 0,5800 (MACaQ) | Apache 2.0 | Mencionado en la model card |
| MACaQ refined (misma base) | ~29,6B | 1M+ | PPL 6,8433 | no disponible | Referenciado en la model card |
| Muse-Glimmer-1.5-30B base (BF16) | ~29,6B | 1M+ anunciada | No medido (profesor no residente en el host de 64 GB) | Apache 2.0 | Referencia en la model card |

No se documentan modelos comparables de terceros en la informacion disponible; la unica comparativa con datos es frente a la receta MACaQ sobre el mismo modelo base, donde las diferencias de exactitud no son estadisticamente concluyentes tras corregir por comparaciones multiples, pero RCO es ~2,12x mas lento y consume ~4,75 GB mas de memoria activa en la prueba de solo texto.

## Limitaciones y advertencias

- Los numeros de fidelidad y velocidad presentados corresponden exclusivamente a la copia de solo texto; el VLM completo de ~22 GB no ha sido medido y su memoria y latencia no deben extrapolarse.
- No se ejecuto baseline en BF16: las metricas son absolutas y no relativas a recuperacion frente al modelo original, y WikiText-2 suele estar presente en el pretraining, por lo que la PPL absoluta es optimista.
- Diferencia de exactitud frente a MACaQ no establecida estadisticamente: solo ARC-Challenge es nominalmente significativa y no sobrevive a la correccion de Bonferroni; el p agregado es 0,4364.
- Penalizacion de rendimiento: decode ~2,12x mas lento y ~4,75 GB mas de memoria activa que MACaQ refined en la prueba de solo texto.
- El objetivo de 4,50 bpw es inviable con la configuracion actual del asignador RCO; el autor advierte explicitamente de no reintentarlo sin cambiar el objetivo, la resolucion o los anchos de bit permitidos.
- `mlx_lm` no puede cargar el checkpoint completo porque contiene tensores de vision; es necesario usar `mlx_vlm` o una copia de solo texto para inferencia textual.
- El soporte de oMLX para la build RCO no esta confirmado; debe verificarse contra el runtime antes de depender de una ruta de serving concreta.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y distribucion de la licencia; el modelo base procede de `meta-models/Muse-Glimmer-1.5-30B`.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y limitaciones de contexto en la practica: no disponibles en la informacion proporcionada.
- No hay evidencia documentada de capacidades de tool calling, agentes o razonamiento multi-paso; no asumir su presencia en produccion.

## Enlaces

- [Hugging Face: hermitdave/Muse-Glimmer-1.5-30B-RCO-4.51bpw](https://huggingface.co/hermitdave/Muse-Glimmer-1.5-30B-RCO-4.51bpw)
- Modelo base referenciado: `meta-models/Muse-Glimmer-1.5-30B` (enlace no disponible en la informacion proporcionada)
- Modelo borrador DFlash2 referenciado: `Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` (enlace no disponible en la informacion proporcionada)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada
