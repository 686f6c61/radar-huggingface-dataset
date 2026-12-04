# banyohavlusu23/Inkling-2-Mini-Opus-Reasoning-GGUF

## Resumen

Inkling-2-Mini-Opus-Reasoning es un ajuste fino mediante LoRA del modelo multimodal Inkling-2-Mini, desarrollado por Thinking Machines y publicado por el usuario banyohavlusu23 en Hugging Face. Su objetivo es concreto: reducir la longitud de las trazas de razonamiento del modelo base sin degradar la calidad de las respuestas. Para ello se entrenó con SFT sobre trazas cortas de razonamiento estilo Opus, lo que produce un modelo que "piensa menos" pero mantiene la correccion en tareas de codigo y matematicas.

El modelo parte de Inkling-2-Mini, un transformer multimodal (image-text-to-text) de aproximadamente 26.070 millones de parametros, con capacidad de procesar imagenes mediante un proyector separado (`mmproj-F16.gguf`). El ajuste LoRA se aplica solo a las capas de atencion (rango 32) y se distribuye en cuatro cuantizaciones GGUF listas para llama.cpp, Ollama y LM Studio, ademas de un adaptador PEFT para Transformers.

La relevancia actual reside en la eficiencia inferencial: el modelo reduce el pensamiento en codigo de 645 a 147 tokens de media (4,4x menos) manteniendo 20/20 tests superados, y en prompts generales de 2.648 a 983 tokens (2,7x menos). Esto se traduce en menor latencia y menor coste por consulta, a cambio de una cierta perdida de precision en benchmarks estandar (MATH-500 cae de 97,2% a 90,0%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE) segun la configuracion de llama.cpp del autor (capas 6-17 con expertos) |
| Parametros totales | 26.070.390.272 (~26,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion medida por el autor; el modelo base puede soportar mas, no confirmado) |
| Tipos de cuantizacion | Q2_K_XL (9,9 GB), IQ3_XXS (12,3 GB), Q3_K_XL (14,3 GB), Q4_K_M (17,2 GB); LoRA en F16; proyector mmproj en F16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors + PEFT adapter (LoRA), proyector mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer multimodal de ~26 B parametros con arquitectura de mezcla de expertos, tal como se deduce de la configuracion de offloading del autor: las capas 6-17 ejecutan tres veces por token y contienen expertos (`ffn_*_exps`), lo que confirma un diseno MoE con enrutamiento por capas. El ajuste fino es un LoRA de rango 32 aplicado exclusivamente a las capas de atencion, entrenado en la plataforma Tinker de Thinking Machines. Los pesos de atencion se mantienen en F16 tras fusionar el LoRA, lo que anade ~0,6 GB por archivo GGUF.

El entrenamiento consistio en 1 epoca (327 pasos) con SFT sobre 10.464 filas y 7,5 M tokens deduplicados, procedentes de tres datasets de trazas de razonamiento estilo Claude Opus (Roman1111111/claude-opus-4.6-10000x, lordx64/reasoning-distill-claude-opus-4-7-max y nohurry/Opus-4.6-Reasoning-3000x-filtered). Se uso learning rate 5e-4 con decaimiento lineal, batch 32 y longitud maxima 8.192 tokens. El objetivo explicito es el "concise reasoning": comprimir las trazas de pensamiento manteniendo la correccion, entrenando al esfuerzo por defecto de la plantilla (0,9). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento conciso: produce trazas de pensamiento mucho mas cortas que el modelo base, con etiquetas think gestionadas por la plantilla del modelo.
- Razonamiento matematico: resuelve problemas tipo MATH-500 con 90,0% de acierto (frente a 97,2% del base).
- Generacion de codigo: 81,7% en HumanEval+ (frente a 94,5% del base), con reduccion de 1.563 a 409 tokens de pensamiento de media.
- Entrada de imagen: soporta image-text-to-text mediante el proyector `mmproj-F16.gguf`.
- Conversacional multi-turno: pipeline etiquetado como conversational y compatible con endpoints.
- Soporte de llama.cpp con plantilla Jinja (`--jinja`), lo que habilita tool calling y plantillas de chat estructuradas.
- Capacidad de ejecutarse como LoRA sobre cualquier cuantizacion del modelo base (Q4_K_XL, Q8, IQ4, etc.).
- No se documentan capacidades de audio ni modo thinking explicito adicional mas alla del razonamiento conciso.

## Casos de uso

- Asistentes de codigo de baja latencia: el modelo reduce el pensamiento de 645 a 147 tokens en tareas Python manteniendo 20/20 tests, ideal para autocompletado y generacion en IDE donde la latencia importa mas que la profundidad de razonamiento.
- Pipelines de CI/CD con verificacion automatica: al generar codigo mas corto y verificable, encaja en flujos donde cada sugerencia se valida contra tests, reduciendo coste por iteracion.
- Agentes multi-paso en produccion: con tool calling via plantilla Jinja en llama.cpp, puede orquestar llamadas a funciones con menor consumo de tokens de razonamiento y por tanto menor coste por turno.
- Razonamiento matematico asistido: util para tutoria o resolucion de problemas donde se acepta un 90% de acierto en MATH-500 a cambio de respuestas mas rapidas y baratas.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o formularios escaneados usando el proyector F16.
- Despliegue en hardware de consumo: con Q2_K_XL (9,9 GB) cabe en 16 GB de RAM+VRAM, y con Q4_K_M en 24 GB, lo que permite ejecutarlo en estaciones de trabajo o portatiles con GPU modesta.
- Prototipado rapido con Ollama o LM Studio: al publicarse en GGUF con nombres estandar, se prueba en minutos sin infraestructura dedicada.

## Benchmarks y rendimiento

Datos publicados por el autor (Tinker, BF16, temperatura 0,7, hasta 16K tokens nuevos, 1 muestra por problema, esfuerzo 0,9):

| Benchmark | Base | Opus-Reasoning | Tokens de pensamiento base (media) | Tokens de pensamiento LoRA (media) |
|---|---:|---:|---:|---:|
| MATH-500 (500) | 97,2% | 90,0% | 1.346 | 783 |
| HumanEval+ (164) | 94,5% | 81,7% | 1.563 | 409 |

Pruebas de codigo propias (10 tareas Python, 2 muestras, verificadas con asserts):

| Tarea | Tokens base | Tokens LoRA | Tests (base / LoRA) |
|---|---:|---:|---|
| Fibonacci O(log n) | 1.238 | 184 | 2/2 / 2/2 |
| Emparejamiento de parentesis | 1.192 | 58 | 2/2 / 2/2 |
| Aplanar lista anidada | 1.018 | 85 | 2/2 / 2/2 |
| Two-sum | 656 | 433 | 2/2 / 2/2 |
| Subsecuencia comun mas larga | 516 | 115 | 2/2 / 2/2 |
| Fusionar intervalos | 457 | 122 | 2/2 / 2/2 |
| Criba de Eratostenes | 442 | 107 | 2/2 / 2/2 |
| Comprobar palindromo | 362 | 56 | 2/2 / 2/2 |
| Romano a entero | 347 | 110 | 2/2 / 2/2 |
| Busqueda binaria | 222 | 198 | 2/2 / 2/2 |
| **Media** | **645** | **147** | **20/20 / 20/20** |

Throughput medido por el autor en un portatil con RTX 4060 (8 GB VRAM + 32 GB RAM, Q4_K_M, contexto 64K): 17,7 tok/s frente a 4,6 tok/s con `--fit`.

## Requisitos de hardware

- VRAM/RAM combinadas por cuantizacion: Q2_K_XL 9,9 GB (cabe en 16 GB), IQ3_XXS 12,3 GB (16 GB, justo), Q3_K_XL 14,3 GB (24 GB), Q4_K_M 17,2 GB (24 GB).
- Proyector de imagen: `mmproj-F16.gguf` ocupa 0,6 GB adicionales.
- GPU recomendadas: RTX 4060 (8 GB) con offloading de expertos a RAM funciona a 17,7 tok/s; para Q4_K_M completo sin offloading se recomienda una GPU de 24 GB (RTX 4090, A10G, L4) o superior (A100/H100 para mayor throughput).
- Cabe en GPU de consumo: si, en RTX 3060 12 GB / RTX 4060 Ti 16 GB con Q2_K_XL o IQ3_XXS; en RTX 4090 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp (b12622 o superior), Ollama, LM Studio, Transformers + PEFT (para el adaptador LoRA).
- Latencia y throughput: 17,7 tok/s en RTX 4060 portatil con offloading y contexto 64K; sin datos de throughput en GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Opus-Reasoning | ~26,1 B (MoE) | 65.536 | 90,0% | 81,7% | Apache 2.0 | GGUF, LoRA, PEFT |
| Inkling-2-Mini (base) | ~26,1 B (MoE) | no disponible | 97,2% | 94,5% | Apache 2.0 | safetensors, GGUF (unsloth) |
| Alternativas de razonamiento conciso de ~20-30 B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con otros modelos de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste documentado es contra el modelo base, que obtiene mejores resultados en benchmarks a costa de 2,7-4,4x mas tokens de pensamiento.

## Limitaciones y advertencias

- Perdida de precision medible: MATH-500 baja de 97,2% a 90,0% y HumanEval+ de 94,5% a 81,7%; no es adecuado para tareas donde la exactitud sea critica y la latencia no importe.
- Solo ingles: el modelo declara unicamente `en` como idioma soportado; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: al comprimir el razonamiento, el modelo puede omitir verificaciones intermedias; las trazas cortas no garantizan correccion en problemas complejos.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la model card.
- Licencia Apache 2.0 permite uso comercial, pero los datasets de destilacion tienen licencias MIT/Apache 2.0 segun el autor; conviene verificar las condiciones de las trazas de Opus subyacentes antes de un despliegue comercial.
- Dependencia del modelo base: requiere Inkling-2-Mini y su proyector para entrada de imagen; el LoRA solo modifica las capas de atencion, no el resto de la red.
- Configuracion de offloading especifica: el rendimiento medido depende de la receta exacta de `-ot` y cuantizacion de KV cache; sin ella el throughput cae a 4,6 tok/s.
- Fecha de publicacion futura (noviembre de 2026) y solo 4 likes y 1.954 descargas: ecosistema de validacion reducido, sin evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/banyohavlusu23/Inkling-2-Mini-Opus-Reasoning-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones del base (unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Plataforma de entrenamiento Tinker: https://thinkingmachines.ai/tinker/
- Dataset Roman1111111/claude-opus-4.6-10000x: https://huggingface.co/datasets/Roman1111111/claude-opus-4.6-10000x
- Dataset lordx64/reasoning-distill-claude-opus-4-7-max: https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset nohurry/Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
