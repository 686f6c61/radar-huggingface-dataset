# ciruai/Muse-Glimmer-1.5-30B-Ciru-CROWN

## Resumen

Muse Glimmer 1.5 30B · Ciru CROWN es una cuantización de muy alta fidelidad del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` (y su variante assistant), publicada por el usuario ciruai. El modelo base es un VLM de 30.000 millones de parámetros con arquitectura transformer densa de 52 capas, ventana de contexto nativa de 1M de tokens y un codificador de visión de 50 capas. CROWN aplica cuantización de 7,25 bits por peso (`G7U_Fscale`, con rotación Hadamard `H_256` y calibración Col-GPTQ/LDLQ sobre 183.000 tokens de múltiples dominios) manteniendo embeddings en BF16 exacto y el codificador de visión íntegro en BF16 (3,58 GiB).

La release está optimizada específicamente para AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) mediante un motor propio en C++20/HIP llamado `muse15-halo` v2.3, que incluye decodificación especulativa DFlash-2 con emparejamiento Coupled Gumbel-Max y caché KV paginada en F16 de hasta 1M de tokens. El autor reporta 0,0040 de KL y 99,01 % de Top-1 frente a BF16, con 30,55 tok/s en modo greedy y 548 tok/s de prefill a 4K en un nodo único de 128 GB.

Es relevante porque demuestra que un VLM de 30B con contexto de 1M puede ejecutarse íntegramente en memoria unificada de APU AMD con pérdida de precisión casi despreciable, ofreciendo una alternativa local a despliegues en GPU NVIDIA. La licencia es Apache 2.0 y el repositorio ocupa 33 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión); 52 capas de texto + codificador de visión de 50 capas |
| Parametros totales | 30.000 millones (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens nativos (caché KV paginada en F16) |
| Tipos de cuantizacion | 7,25 bpw `G7U_Fscale` con rotación Hadamard `H_256` y Wave32-SoA (pesos del LLM y `lm_head`); embeddings BF16 exactos; codificador de visión BF16; caché KV F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios del motor `muse15-halo` (C++20/HIP); el repo ocupa 33,0 GB; no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con `lm_head` y un codificador de visión de 50 capas. CROWN no re-entrena el modelo: es una cuantización post-entrenamiento de `Muse-Glimmer-1.5-30B` y `Muse-Glimmer-1.5-30B-assistant`. Cada una de las 52 capas y el `lm_head` se almacenan en 7,25 bits por peso con formato `G7U_Fscale`, aplicando rotación Hadamard `H_256` y disposición Wave32-SoA para aprovechar las unidades de matriz del `gfx1151`. La calibración combina Col-GPTQ y LDLQ de rango completo sobre 183.000 tokens de múltiples dominios. Los embeddings se conservan en BF16 exacto y el codificador de visión, de 3,58 GiB, se carga de forma perezosa en BF16 sin cuantizar.

La innovación principal está en el motor de inferencia: `muse15-halo` v2.3 compila 65 kernels GPU con 0 spills y 0 scratch, y añade decodificación especulativa DFlash-2 con un drafter Coupled Gumbel-Max de 0 ULP de pérdida, capturado de extremo a extremo en `hipGraph`. Según el autor, esto multiplica por 3,38 el rendimiento de autoregresión simple en modo greedy (hasta 39,65 tok/s en generación de HTML/JS/GLSL y 68,7 tok/s en matemáticas). La versión 2.3 corrige además dos fallos de la 2.2: la lectura imprecisa de prompts por encima de 4.096 tokens y un tokenizado incorrecto cuando faltaba `libpcre2-8`, que rompía las llamadas a herramientas. No se dispone de información sobre el dataset de entrenamiento original, tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multiturno con contexto de hasta 1M de tokens.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`): descripción de imágenes, preguntas visuales y conversación sobre imágenes.
- Llamadas a herramientas (tool calling / function calling), según el propio autor, que menciona que el tokenizado correcto es necesario para no romperlas.
- Razonamiento de varios pasos orientado a agentes.
- Generación de código: HTML, JavaScript y GLSL, con rendimiento especulativo destacado por el autor.
- Razonamiento matemático: el autor reporta 68,7 tok/s en tareas de matemáticas y resultados de HumanEval, sin detallar la puntuación.
- Modo de razonamiento extendido no confirmado explícitamente; la model card no describe etiquetas think.
- Capacidades multilingües: no disponibles.
- Visión y audio: visión sí; audio no disponible.

## Casos de uso

- Atención al cliente multimodal: un asistente que recibe capturas de pantalla o fotos del producto junto con texto y responde en conversaciones largas, aprovechando la ventana de 1M tokens para mantener el historial completo sin truncar.
- Análisis de documentos extensos con imágenes: extracción y resumen de informes de cientos de páginas que incluyen gráficos, gracias a la caché KV de hasta 1M y al codificador visual en BF16.
- Generación de código front-end y shaders: el autor reporta hasta 39,65 tok/s en HTML, JS y GLSL, lo que permite usarlo como asistente interactivo de desarrollo en un equipo con APU AMD Strix Halo.
- Agentes con uso de herramientas: integración en pipelines con function calling para consultar APIs, ejecutar comandos y encadenar pasos; requiere compilar con `libpcre2-8` para que el tokenizado no rompa las llamadas.
- Servidor local para equipos pequeños: el motor v2.3 soporta varios usuarios simultáneos con decodificación especulativa; con 8 usuarios reporta 67,5 tok/s agregados y 10,0 tok/s por usuario, adecuado para un equipo de desarrollo.
- Tutoría matemática y técnica: el rendimiento especulativo en matemáticas (68,7 tok/s reportados) favorece la interacción en tiempo real con explicaciones paso a paso.
- Automatización de QA visual: análisis automático de rendimientos de interfaz a partir de capturas y generación de informes, ejecutado localmente sin enviar datos a terceros.
- Prototipado de investigación en cuantización: el repositorio incluye los benchmarks, sumas SHA-256 y el motor, útil para reproducir y comparar esquemas de cuantización de 7 bits frente a BF16.

## Benchmarks y rendimiento

Los datos publicados por el autor provienen de un nodo único de 128 GB AMD Strix Halo (`gfx1151`) con `muse15-halo` v2.2/v2.3. Las métricas de calidad, needle y HumanEval son de la v2.2; el autor indica que el texto KL más largo es de 2.560 tokens, por lo que el fallo de prompts largos de la 2.2 no afecta esas cifras.

| Metrica | Ciru CROWN | Ciru MASTERCLASS |
|---|---|---|
| Peso LLM + DFlash-2 en disco / GPU | 27,16 / 27,80 GiB | 17,87 / 18,51 GiB |
| Codificador de visión | 50L BF16 (3,58 GiB) | 50L BF16 (3,58 GiB) |
| Códec de pesos | `G7U_Fscale` (7,25 bpw) | `IU4_G256` + `G6U` spine |
| KL a 8 dominios frente a BF16 | 0,004026 | No disponible |
| Top-1 frente a BF16 | 99,01 % | No disponible |
| Incremento de PPL | +0,06 % | No disponible |
| Tok/s greedy (T=0) | 30,55 | No disponible |
| Tok/s muestreo (T=1,0) | 29,27 | No disponible |
| Prefill 4K | 548 tok/s (1,31x frente a llama.cpp ROCm 17GB) | No disponible |
| Throughput agregado B=16 | 136,5 tok/s | No disponible |

Rendimiento multiusuario del servidor v2.3 con DFlash-2 activado (respuestas de 160 tokens, T=1,0, top_p 0,95, top_k 64):

| Usuarios simultaneos | CROWN total | CROWN por usuario | MASTERCLASS total | MASTERCLASS por usuario |
|---:|---:|---:|---:|---:|
| 1 | 28,1 tok/s | 31,1 tok/s | 39,1 tok/s | 39,5 tok/s |
| 2 | 34,3 tok/s | 29,0 tok/s | 54,1 tok/s | 42,4 tok/s |
| 4 | 59,1 tok/s | 19,3 tok/s | 87,6 tok/s | 26,8 tok/s |
| 8 | 67,5 tok/s | 10,0 tok/s | 95,2 tok/s | 13,2 tok/s |
| 16 | 108,3 tok/s | 8,5 tok/s | 161,9 tok/s | 12,2 tok/s |

No se han publicado puntuaciones comparables de MMLU, GSM8K o HumanEval más allá de la referencia a las "receipts" de HumanEval en el repositorio. No se dispone de benchmarks frente a modelos de otros proveedores.

## Requisitos de hardware

- VRAM/GPU: los pesos del LLM y DFlash-2 ocupan 27,80 GiB en GPU (27,16 GiB en disco); el codificador de visión añade 3,58 GiB de carga perezosa. Con caché de prefijo por defecto se reservan unos 20 GiB adicionales a contexto de 131K, reducibles a unos 10 GiB con `--kv-tokens 131072 --prefix-snapshots 8`.
- Hardware objetivo: APU AMD Strix Halo (`gfx1151`, Ryzen AI Max+ 395 / Radeon 8060S) en configuración de 128 GB de memoria unificada. El motor usa kernels HIP/ROCm específicos para esta arquitectura, por lo que no es portable a GPU NVIDIA sin adaptación.
- GPU consideradas: el autor solo documenta resultados en Strix Halo; no hay datos para A100, H100 ni RTX 4090. Por el tamaño de pesos, una GPU con al menos 32 GB sería el mínimo teórico, pero no está validado.
- Consumer GPU: no cabe en GPUs de consumo NVIDIA habituales (8-16 GB) sin una cuantización agresiva adicional que este repositorio no ofrece.
- Despliegue: motor propio `muse15-halo` v2.3 compilado con `build.py`, dependiente de ROCm/HIP y `libpcre2-8`. No se distribuye GGUF ni instrucciones para vLLM, Ollama o TGI.
- Rendimiento: 30,55 tok/s greedy y 29,27 tok/s con muestreo en un solo hilo; 548 tok/s de prefill a 4K; 217 GB/s de ancho de banda efectivo (94,3 % del techo del kernel); 136,5 tok/s agregados con B=16; 108,3 tok/s agregados con 16 usuarios simultáneos en servidor.
- Nota importante: hay que actualizar `engine/` a la v2.3 si se descargó la 2.2, porque esta última lee mal los prompts por encima de 4.096 tokens y puede romper el tool calling si se compiló sin `libpcre2-8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modo de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (este repo) | 30B | 1M | 7,25 bpw con alta fidelidad (KL 0,004) | Apache 2.0 | Repo HF con motor propio para AMD Strix Halo |
| Ciru MASTERCLASS | 30B | 1M | 4 bits (`IU4_G256` + `G6U`) | Apache 2.0 | Repo HF hermano, orientado a velocidad y menor huella (17,87 GiB) |
| `meta-models/Muse-Glimmer-1.5-30B` | 30B | 1M | BF16 original | No disponible | Repo HF del autor original |
| `Muse-Glimmer-1.5-30B-assistant` | 30B | No disponible | BF16 original | No disponible | Repo HF del autor original |

No hay datos de comparación con otros VLM de 30B ni con modelos de contexto de 1M de otros proveedores en la información disponible.

## Limitaciones y advertencias

- El motor `muse15-halo` está escrito para AMD Strix Halo (`gfx1151`); no hay soporte documentado para GPU NVIDIA, Apple Silicon ni CUDA, y el formato de pesos es específico del propio motor.
- El repositorio no ofrece GGUF ni ficheros safetensors estándar, lo que limita la interoperabilidad con vLLM, llama.cpp, Ollama o TGI.
- La v2.2 del motor tenía un fallo de lectura de prompts por encima de 4.096 tokens y otro de tokenizado si faltaba `libpcre2-8`, que rompía las llamadas a herramientas; es imprescindible recompilar con la v2.3.
- Los benchmarks son autoinformados por el autor en un único tipo de hardware; no hay validación externa ni comparativas con modelos de otras familias.
- No hay información sobre sesgos, datos de entrenamiento del modelo base, tokens vistos, número de idiomas ni riesgos de alucinación específicos; el riesgo de alucinación es el propio de un modelo conversacional de 30B y debe mitigarse con validación externa en usos críticos.
- La cuantización de 7,25 bpw introduce una pérdida mínima pero no nula (KL 0,004026; 0,00009 en mediana), por lo que para tareas con requisitos de precisión muy altos conviene contrastar con BF16.
- Con 16 usuarios simultáneos, la velocidad por usuario baja a 8,5 tok/s y la decodificación especulativa se desactiva porque no queda espacio para borradores; para uso intensivo conviene dimensionar el servidor o usar MASTERCLASS.
- La licencia Apache 2.0 permite uso comercial, pero no se indica si los términos de los modelos base (`meta-models/Muse-Glimmer-1.5-30B` y su variante assistant) añaden restricciones adicionales; conviene verificarlo antes de producción.
- El autor no documenta cuantizaciones más agresivas de este repositorio (4 bits, GGUF Q4/Q8), por lo que no hay ruta de despliegue alternativa oficial.
- No se especifica la tasa de acierto del drafter especulativo ni su comportamiento con entradas multimodales.

## Enlaces

- Repo Hugging Face: https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-CROWN
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Hermano 4-bit (MASTERCLASS): https://huggingface.co/ciruai/Muse-Glimmer-1.5-30B-Ciru-MASTERCLASS
- Guía de compilación y CLI del motor: `engine/README.md` dentro del repositorio
- Demos interactivas 3D: https://llm.ciru.ai/pixeltest/enhanced-pagoda/
- Resultados de benchmarks: carpeta `benchmarks/` (incluye `multi_user_v23_sozo.json`)
- Sumas SHA-256: fichero `SHA256SUMS`
- Créditos y licencias: fichero `NOTICE.md`
