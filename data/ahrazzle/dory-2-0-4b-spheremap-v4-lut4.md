# ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4

## Resumen

Dory-2.0-4B-SphereMap-v4-LUT4 es una cuantizacion de cuatro bits de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicada por el usuario ahrazzle en Hugging Face. El modelo mantiene la arquitectura y el tokenizador del checkpoint base de NVIDIA y sustituye las proyecciones de los bloques mezcladores (mixer) por una representacion denominada SphereMap, cuantizada a cuatro bits con tablas de consulta LUT4 y transformada de Hadamard aplicada antes del producto escalar.

El objetivo es reducir el peso de los tensores de proyeccion de 8.232.405.632 bytes (BF16) a unos 2.833.826.496 bytes manteniendo la perplexidad y la fidelidad de prediccion lo mas cerca posible del modelo original. Segun la model card, la variante v4 con busqueda de escala obtiene una KL de 0,04565827 nats por token frente a BF16 en la evaluacion completa de WikiText-2 (590 ventanas), con una coincidencia de top-1 del 89,45116 %. Es relevante porque demuestra una via de cuantizacion extrema (4 bits en las proyecciones del mixer) con kernels Triton y CUDA personalizados y evaluacion detallada de divergencia respecto al modelo en precision completa.

El checkpoint incluye codigo de carga propio (`dory_lut4_v4`), por lo que no es directamente compatible con librerias estandar de inferencia sin adaptacion. El repositorio ocupa 3,0 GB y los metadatos del Hub declaran 2.721.398.112 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques recurrentes y proyecciones "mixer" cuantizadas mediante SphereMap (transformada de Hadamard + tablas LUT4); arquitectura base no detallada en la informacion disponible |
| Parametros totales | 2.721.398.112 (metadatos del Hub); modelo base denominado 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; la evaluacion usa ventanas de hasta 512 tokens con cuatro pasadas recurrentes |
| Tipos de cuantizacion | 4 bits en proyecciones mixer (LUT4 + Hadamard) con 29 de 231 proyecciones en 8 bits; embeddings y cabeza de vocabulario en 8 bits; resto de parametros no-mixer en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors empaquetado con codigo personalizado (`custom_code`, `custom-cuda`, Triton) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre el entrenamiento del modelo base NVIDIA Nemotron Labs Dory2.0-4B: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La model card de esta version se centra exclusivamente en el proceso de cuantizacion.

La innovacion tecnica principal es el esquema SphereMap: las proyecciones de los bloques mixer se representan con centroides almacenados en un fichero de configuracion de 94.581 bytes, y los pesos se reconstruyen mediante tiles acotados. En la ruta acelerada para compute capability 8.6, un kernel CUDA compilado al primer uso aplica la transformada con signo (Hadamard) antes del producto escalar; cuatro warps procesan ocho filas a la vez. La verificacion reportada indica diferencias de bits FP32 ordenadas iguales a cero y un error relativo L2 maximo frente a FP64 de 1,964e-07. La recarga en frio coincide bit a bit con los logits y perdidas de 2.048 objetivos, con los 128 IDs greedy y con la respuesta de chat; el replay de grafo difiere del modo eager en 0 de 128 IDs greedy.

El proceso de seleccion comparo varias variantes (v3, Adaptive, Six down, Ranked y Ranked + scale search) sobre 32 ventanas de seleccion de WikiText-2 que cubren las primeras 16.384 posiciones de las 590 ventanas totales (301.616 objetivos). La variante v4 final mantiene 29 de 231 proyecciones del mixer en 8 bits.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Modo conversacional (pipeline `text-generation`, tag `conversational`).
- Inferencia con cache de estados recurrentes (las pruebas usan pasos con cache y warmup de ocho pasos).
- Ejecucion en CPU mediante la ruta portable (`accelerated=False`) y ejecucion acelerada en GPU con compute capability 8.6.
- Captura de grafo (graph replay) para reducir latencia de generacion.
- No consta soporte de tool calling, function calling, vision, audio, modo "thinking" ni capacidades de agentes en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Inferencia local en portatil con GPU de 4-6 GB: el checkpoint empaquetado ocupa 3,0 GB en disco y la telemetria del autor muestra 3.539,19 MiB de memoria de placa asignada en la ruta v4 eager, con 19,470919 tok/s en modo graph; es una opcion realista para generar texto sin depender de la nube.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores que estudien la divergencia KL respecto a BF16 pueden reproducir la tabla de resultados de 590 ventanas sobre WikiText-2 y comparar v3 frente a v4 con la misma metodologia de ventanas de 512 tokens y cuatro pasadas recurrentes.
- Prototipos de generacion de texto en ingles de baja latencia en entornos restringidos: los 19,47 tok/s en modo graph con una GPU de portatil son suficientes para tareas interactivas cortas (resumenes breves, respuestas de chat de un turno).
- Integracion en pipelines de investigacion con Hugging Face Hub: se puede descargar con `hf download` y cargar con `load_packed`, lo que facilita evaluaciones reproducibles con el SHA-256 de pesos documentado (58042494b1ed744d2aa2bf0e50cb095127e6d30e18afe3cb06068e13ecdfccee).
- Pruebas de eficiencia energetica en hardware de consumo: la model card incluye telemetria de placa a 100 Hz (3,92 J/tok en modo graph, 0,255 tok/J) que sirve como referencia para estudios comparativos de consumo entre precisiones.
- Benchmarking de kernels personalizados: desarrolladores de CUDA/Triton pueden reutilizar el kernel byte-pair incluido y el patron de transformada de Hadamard previa al producto escalar para validar implementaciones propias en arquitecturas sm_86.

## Benchmarks y rendimiento

Evaluacion sobre WikiText-2 raw test con ventanas de inicio en el token 1, prediccion de hasta 512 tokens y cuatro pasadas recurrentes (KL frente a BF16 en nats por token):

| Variante | Bytes | 32 PPL | KL | Top 1 % | 590 PPL | KL | Top 1 % |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 8232405632 | 14,122039 | 0,00000000 | 100,00000 | 15,591947 | 0,00000000 | 100,00000 |
| v3 | 2947072704 | 14,651476 | 0,05524937 | 89,13574 | 16,095822 | 0,05541897 | 88,31892 |
| Adaptive | 2833826496 | 14,732219 | 0,06715684 | 87,41455 | - | - | - |
| Six down | 2947072704 | 14,726674 | 0,05728224 | 88,54980 | - | - | - |
| Ranked | 2949579424 | 14,484544 | 0,05475893 | 88,47656 | - | - | - |
| Ranked + scale search (v4) | 2949579424 | 14,453300 | 0,04634506 | 89,59961 | 15,920562 | 0,04565827 | 89,45116 |

Respecto a v3 en la evaluacion completa, v4 mejora la perplexidad en -0,175260, la KL en -0,00976070 nats por token y la coincidencia top-1 en +1,13223 puntos porcentuales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en disco ocupa 3,0 GB; la model card reporta 2.868,20 MiB de memoria del allocator y 3.479,19 MiB de memoria de placa en la ruta v4 graph.
- GPU recomendadas: el autor solo menciona la ruta acelerada para compute capability 8.6 (por ejemplo, RTX 30/40). No se documentan pruebas en A100, H100 ni otras arquitecturas.
- GPU de consumo: cabe en GPUs de portatil y de sobremesa con al menos 4 GB de VRAM dedicada; la telemetria se obtuvo en un portatil.
- Opciones de despliegue: no es soportado por vLLM, llama.cpp, Ollama ni TGI de forma nativa; se usa el codigo incluido `dory_lut4_v4.load_packed` con `accelerated=True/False`. La libreria declarada es `custom-cuda`.
- Latencia y throughput: en telemetria de portatil, v4 eager a 14,643398 tok/s, v4 graph a 19,470919 tok/s, v3 a 13,549508 tok/s y BF16 a 3,173896 tok/s (medianas de tres ejecuciones greedy de 128 pasos con ocho pasos de warmup).
- Consumo energetico (mediciones no controladas): 76,576612 W de placa en v4 eager y 76,329491 W en v4 graph; 5,229429 y 3,920179 J/tok respectivamente, frente a 13,728036 J/tok en BF16.
- La ruta "Adaptive loops" aparece como no elegible ("Ineligible") en la tabla de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Rendimiento WikiText-2 (590) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Dory-2.0-4B-SphereMap-v4-LUT4 | 2.721.398.112 (4B nominal) | 4 bits mixer + 8 bits emb/head + BF16 resto | 512 tokens evaluados; no disponible el maximo | PPL 15,920562; KL 0,04565827 | OpenMDW 1.1 | Hugging Face, codigo custom |
| NVIDIA Nemotron Labs Dory2.0-4B-BF16 (base) | 4B nominal | BF16 | No disponible | PPL 15,591947; KL 0 | Segun modelo base (no disponible) | Hugging Face |
| Dory-2.0-4B-SphereMap-v3 | 4B nominal | 4 bits mixer + 8 bits emb/head | 512 tokens evaluados | PPL 16,095822; KL 0,05541897 | OpenMDW 1.1 | Hugging Face |
| Otras variantes de cuantizacion de 4 bits del mismo base | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados en la informacion proporcionada sobre modelos comparables de terceros del mismo tamano.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; no hay informacion sobre comportamiento multilingue.
- La cuantizacion introduce divergencia respecto a BF16: KL de 0,04565827 nats por token y coincidencia top-1 del 89,45116 %, con una perplexidad de 15,920562 frente a 15,591947 del modelo original.
- La longitud maxima de contexto no esta documentada; la evaluacion se limita a ventanas de 512 tokens con cuatro pasadas recurrentes, por lo que el comportamiento en contextos mas largos es desconocido.
- La licencia OpenMDW 1.1 conviene revisarla con detalle antes de uso comercial; el modelo base pertenece a NVIDIA y puede imponer condiciones adicionales no resumidas aqui.
- Requiere codigo personalizado incluido en el repositorio (`dory_lut4_v4`, kernel CUDA y Triton); no funcionara con cargadores estandar de transformers sin adaptacion.
- La ruta acelerada solo se ha documentado para compute capability 8.6; en otras GPUs hay que usar la ruta portable, potencialmente mas lenta.
- La telemetria energetica es provisional y no controlada (temperaturas, curva de ventilador y limites dinamicos de potencia no fijados), por lo que no debe citarse como afirmacion de eficiencia.
- No hay evaluaciones de seguridad, sesgos ni tasas de alucinacion en benchmarks de capacidades; los riesgos tipicos de un modelo generativo pequeno en ingles aplican sin cuantificar.
- El checkpoint no ha recibido descargas ni likes en el Hub en la fecha de la ficha, y la fecha de creacion y actualizacion es la misma (2026-12-28), lo que indica publicacion muy reciente y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v4-LUT4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Mediciones incluidas en el repositorio: ./FINDINGS.md
- Manifiesto de pesos: ./quant_manifest.json
- Fichero de licencia del repositorio: ./LICENSE
