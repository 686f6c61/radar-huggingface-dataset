# kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF

## Resumen
Este repositorio contiene una cuantización de 4 bits en formato ROCmFP4, en fichero GGUF, del modelo JetBrains/Mellum2-12B-A2.5B-Instruct, una arquitectura MoE (mixture of experts) de 12.149.923.072 parámetros totales y 2.500 millones activos por token, orientada a generación de código y texto en inglés. El trabajo lo publica el usuario de Hugging Face kingjones777, no JetBrains (autor del modelo original), y está optimizado específicamente para AMD gfx1151, es decir, el Ryzen AI MAX+ 395 (Strix Halo).

El problema que resuelve es doble: por un lado, reducir el peso del modelo a 6,49 GiB para que quepa y corra con holgura en la memoria unificada de un Strix Halo; por otro, introducir tipos de tensor ROCmFP4 que llama.cpp estándar no reconoce. Según las mediciones del autor, esta variante es un 1,12 GiB más pequeña y un 7,2 % más rápida que Q4_K_M (104,99 tok/s frente a la referencia, con 96,92 tok/s anunciados en la cabecera), y mantiene la cabeza de salida y las embeddings de entrada en Q6_K para preservar coherencia.

Es relevante ahora porque la arquitectura `mellum` todavía no está fusionada en llama.cpp upstream (PR #23966 abierta, sin mergear) y los tipos ROCmFP4 tampoco existen en el repositorio oficial, de modo que el modelo solo puede cargarse con un fork parcheado. La licencia del modelo base es Apache 2.0 y los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura `mellum` en llama.cpp, no soportada en upstream) |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2,5 B (A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ROCmFP4 4,5 bits por peso (expertos y atención) con Q6_K 6,56 bits en cabeza de salida y embeddings; variantes ROCmFPX 8 bits (8,25 bits) |
| Idiomas soportados | en (solo inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (variantes ROCmFP4 y ROCmFPX; fuente BF16 GGUF de 22,64 GiB) |

Detalle de los ficheros publicados en el repositorio:

| Fichero | Bits por peso (media) | Disposición de capas | Tamano |
|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct-Q4_0_ROCMFP4_COHERENT.gguf | 4,59 | ROCmFP4 4,5 bits (expertos y atención); Q6_K 6,56 bits (cabeza de salida y embeddings) | 6,97 GB (6.4907 GiB) |
| Mellum2-12B-A2.5B-Instruct-Q8_0_ROCMFPX.gguf | 8,27 | ROCmFPX 8 bits (expertos y atención); Q8_0 8,5 bits (cabeza de salida y embeddings) | 12,56 GB |
| Mellum2-12B-A2.5B-Instruct-Q8_0_ROCMFPX_AGENT.gguf | 8,4 | Q8_0 8,5 bits (expertos, atención, cabeza y embeddings); ROCmFPX 8 bits (expertos y atención) | 12,75 GB |

Los routers, normas y escalas se mantienen en FP32. El repositorio ocupa 32,3 GB en total (incluye los tres GGUF, parches y documentación).

## Arquitectura y entrenamiento
El modelo base es un MoE de tipo transformer con 12,15 B de parámetros totales y 2,5 B activos por token, según la nomenclatura A2.5B y la etiqueta `moe`. La model card de esta cuantización no documenta detalles del entrenamiento: no hay información disponible sobre número de tokens, composición del dataset, fases de RLHF, DPO, ni sobre innovaciones como decodificación especulativa o atención lineal en el modelo original. El propio repositorio menciona la existencia de MTP (multi-token prediction) como mecanismo cuya tasa de aceptación mejora con el empaquetado Q8_0 verdadero en la variante AGENT, lo que indica que el modelo base incorpora predicción multi-token como mecanismo de borrador.

En cuanto a la cuantización en sí, el autor parte de un BF16 GGUF de 22,64 GiB descrito como fuente sin pérdidas y no de una recuantización de otro GGUF. ROCmFP4 es un formato de 4 bits diseñado para GPUs AMD: 4,5 bits por peso con dos escalas por cada 32 pesos. La variante de 4 bits lleva una etiqueta de nivel `COHERENT` (ftype 102) y un sha256 verificable (`161d23aa5dd6813e348cdcbf6873beb9c1cded3b56d211379429dcaa373fc43e`). El repositorio incluye además un parche (`patches/rocmfpx-2809dc5-add-bailingmoe3qlora-mellum-zaya.patch`) aplicable sobre el commit `2809dc5` de charlie12345/ROCmFPX que añade el soporte de arquitectura `mellum` junto a los tipos ROCmFP4.

## Capacidades
- Generación de texto y completado de código; etiquetas del Hub: `code-completion`, `code`, `text-generation`, `conversational`.
- Modelo de chat instructivo (pipeline text-generation, tag `conversational`).
- Arquitectura MoE que activa 2,5 B de parámetros por token sobre un total de 12,15 B, lo que reduce el coste por token en despliegue.
- Razonamiento y matemáticas: no disponible en la información proporcionada (no hay benchmarks ni descripción explícita de estas capacidades).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: la existencia de la variante AGENT apunta a un uso orientado a agentes, pero la model card no detalla el soporte; no disponible.
- Multilingüe: no, el modelo está etiquetado únicamente como inglés (`en`).
- Capacidades especiales: predicción multi-token (MTP) mencionada de pasada como base de la decodificación; no hay visión ni audio.

## Casos de uso
- Autocompletado de código en equipos de desarrollo con portátiles o equipos Strix Halo: el GGUF de 6,49 GiB cabe en la memoria unificada del Ryzen AI MAX+ 395 y rinde a 104,99 tok/s de decodificación, suficiente para acuñados de código interactivos.
- Asistente de revisión de código en local sin GPU NVIDIA: al depender solo de HIP/gfx1151 y de un binario parcheado de llama.cpp, se puede ejecutar completamente en hardware AMD integrado, evitando costes de nube.
- Generación de documentación técnica en inglés a partir de repositorios: el modelo es instructivo y conversacional, y el tamaño reducido permite desplegarlo en un servidor `llama-server` de un único equipo.
- Entornos de desarrollo aislados o con datos sensibles: la licencia Apache 2.0 y la ejecución local permiten procesar código propietario sin enviarlo a APIs de terceros.
- Prototipado de pipelines de agentes sobre AMD: la variante AGENT (Q8_0 con más tensores en Q8_0 verdadero) existe precisamente para mejorar la tasa de aceptación de MTP en tareas de agente, aunque su velocidad (74,93 tok/s) es inferior al build de 4 bits.
- Laboratorio de experimentación con cuantizaciones ROCmFP4: el repositorio sirve como caso de referencia para evaluar la pérdida de calidad de una cuantización de 4,5 bits con escalas cada 32 pesos frente a Q4_K_M.
- Servidor de completado de código en hotel/cloud de GPUs AMD: con 6,49 GiB por instancia y 105 tok/s, es posible atender varias réplicas concurrentes en una GPU de gama profesional AMD.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K o similares) en la información disponible. Los únicos datos numéricos son de rendimiento de inferencia, medidos por el autor en un único equipo (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4), mediana de 3 ejecuciones, descartando el calentamiento:

| Variante | ftype | Tamano | Bits/peso | Decodificación (mediana, tok/s) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 | 104,96 – 105,73 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,93 | 74,93 – 74,97 |
| 8-bit plano | 111 | 11,70 GiB | 8,27 | 72,76 | 72,61 – 72,79 |

El autor compara la variante de 4 bits con Q4_K_M: 1,12 GiB más pequeña y un 7,2 % más rápida. La cabecera del README cita 96,92 tok/s, cifra distinta de la tabla posterior (104,99 tok/s) para el mismo hardware; no hay explicación de la discrepancia en la información disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 6,49 GiB para la variante 4-bit COHERENT; 11,70 GiB para la 8-bit plana; 11,88 GiB para la 8-bit AGENT. Añadir el espacio de contexto (KV cache) y overhead del runtime: no disponible.
- GPU recomendadas: AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo), que es el objetivo declarado y el único hardware validado (build verificado el 27-08-2026 en gfx1151). Otras GPUs AMD o NVIDIA no están documentadas para los tipos ROCmFP4; no disponible.
- Compatibilidad con consumer GPU: sí, en Strix Halo (memoria unificada). No hay datos de otras tarjetas de consumo; ROCmFP4 es un formato específico de AMD y requiere el fork parcheado.
- Opciones de despliegue: llama-server y llama-quantize del fork kingjones30/ROCmFPX (rama main) o aplicación del parche en `patches/` sobre charlie12345/ROCmFPX en el commit 2809dc5. llama.cpp upstream NO carga el modelo (la arquitectura `mellum` está pendiente en el PR #23966). No hay soporte documentado para vLLM, TGI ni Ollama.
- Compilación: `cmake -B build -DGGML_HIP=ON -DGPU_TARGETS=gfx1151 -DGGML_NATIVE=ON -DCMAKE_BUILD_TYPE=Release` y `cmake --build build --target llama-server llama-quantize -j$(nproc)`. Si se añaden ficheros en `src/models/`, hay que reconfigurar CMake porque el GLOB es de tiempo de configuración.
- Latencia y throughput: 104,99 tok/s de decodificación (mediana) en la variante de 4 bits sobre Ryzen AI MAX+ 395 con ROCm 7.2.4. Prefill y latencia de primer token: no disponible.
- Advertencia de verificación: comprobar con `strings` la presencia de `mellum` en `libllama.so` no es criterio suficiente; el autor señala que el binario contenía el literal y aun así fallaba con `unknown model architecture: 'mellum'`. Hay que intentar la carga real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct ROCmFP4 COHERENT (este) | 12,15 B totales, 2,5 B activos | no disponible | 104,99 tok/s en gfx1151 | Apache 2.0 | GGUF en HF, requiere fork patcheado |
| Mellum2-12B-A2.5B-Instruct (base JetBrains) | 12,15 B totales, 2,5 B activos | no disponible | no disponible | Apache 2.0 (según este repo) | en HF, pesos originales |
| Mellum2-12B-A2.5B-Instruct ROCmFPX Q8_0 AGENT | 12,15 B totales, 2,5 B activos | no disponible | 74,93 tok/s en gfx1151 | Apache 2.0 | GGUF en HF (mismo autor) |
| Mellum2-12B-A2.5B-Instruct ROCmFPX Q8_0 plano | 12,15 B totales, 2,5 B activos | no disponible | 72,76 tok/s en gfx1151 | Apache 2.0 | GGUF en HF (mismo autor) |

No se dispone en la información proporcionada de otros modelos MoE comparables de terceros con datos contrastados, por lo que la comparativa se limita a las variantes del mismo modelo y a su base.

## Limitaciones y advertencias
- Requiere un fork de llama.cpp: el binario oficial no carga la arquitectura `mellum` ni los tipos ROCmFP4. Cualquier "Use this model" autogenerado por el Hub es incorrecto y hay que ignorarlo.
- Soporte en revisión: el PR #23966 de ggml-org/llama.cpp está sin mergear; el parche incluido aplica sobre un commit concreto (`2809dc5`) de charlie12345/ROCmFPX y puede romperse con cambios posteriores.
- Un solo hardware validado: gfx1151 / Ryzen AI MAX+ 395. No hay pruebas de portabilidad a otras GPUs AMD ni a NVIDIA.
- Discrepancia de cifras: la cabecera anuncia 96,92 tok/s y la tabla 104,99 tok/s en el mismo equipo; conviene medir en el propio entorno antes de dimensionar despliegues.
- La cuantización de 4 bits (4,5 bits/peso con dos escalas por cada 32 pesos) no viene acompañada de evaluación de calidad (perplejidad, HumanEval, MMLU); se declara como tier `COHERENT` sin datos cuantitativos de respaldo en el repositorio.
- Sesgos y alucinación: no hay información disponible sobre evaluación de sesgos ni tasas de alucinación del modelo base.
- Idiomas: solo inglés; el uso en castellano no está soportado y degradará la calidad.
- Licencia: Apache 2.0 según los metadatos del repo, lo que permite uso comercial y modificación, pero hay que conservar avisos de atribución; el repositorio no reproduce el texto completo de la licencia en la información disponible.
- El Hub no reconoce los tipos de tensor ROCmFP4, así que las etiquetas y tamaños mostrados por la web pueden no coincidir con los bits por peso reales; hay que leer las cabeceras de los GGUF.
- Repositorio de terceros: no es una publicación oficial de JetBrains; para producción conviene contrastar con el modelo base y valorar el riesgo de mantenimiento del fork.

## Enlaces
- Repositorio de esta cuantización (4-bit): https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF
- Variante 8-bit AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 8-bit plana: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Fork con soporte de `mellum` + ROCmFP4: https://github.com/kingjones30/ROCmFPX
- Repositorio upstream de ROCmFPX: https://github.com/charlie12345/ROCmFPX
- PR de soporte de la arquitectura Mellum en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/23966
- Parche incluido en el repo: `patches/rocmfpx-2809dc5-add-bailingmoe3qlora-mellum-zaya.patch` (notas completas en `patches/README.md`)
