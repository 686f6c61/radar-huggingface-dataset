# kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF

## Resumen

Mellum2‑12B‑A2.5B‑Instruct‑ROCmFP4‑GGUF es una cuantización de 4 bits del modelo instruct JetBrains/Mellum2‑12B‑A2.5B‑Instruct, publicada por el usuario kingjones777 en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con 12,15 mil millones de parámetros totales y unos 2,5 mil millones de parámetros activos por token, orientado a generación de texto y completado de código. El repositorio ofrece pesos en formato GGUF con tipos de tensor propietarios ROCmFP4, pensados específicamente para la arquitectura AMD gfx1151 (Ryzen AI MAX+ 395 / Strix Halo).

La relevancia de esta publicación es doble: por un lado, hace accesible un modelo MoE de 12B en un fichero de 6,49 GiB que cabe en la memoria unificada de un SoC AMD de clase consumidor; por otro, documenta empíricamente una cuantización que resulta a la vez un 1,12 GiB más pequeña y un 7,2 % más rápida que Q4_K_M en el hardware objetivo, con 96,92 tok/s de decodificación sostenidos. El precio a pagar es operativo: ni llama.cpp estándar ni el upstream de ggml cargan esta arquitectura, por lo que el usuario debe compilar un fork parcheado.

Los tres variantes incluidos (4 bits "COHERENT", 8 bits "AGENT" y 8 bits estándar) cubren el compromiso tamaño/velocidad/fidelidad, con el modelo de 4 bits como opción de despliegue real sobre GPU integrada y los de 8 bits como reserva de precisión para tareas sensibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo `mellum` no integrado en llama.cpp upstream |
| Parametros totales | 12.149.923.072 (12,15 B) |
| Parametros activos | ~2,5 B (según denominación A2.5B del modelo base; no detallado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ROCmFP4 4,5 bits (expertos y atención), Q6_K 6,56 bits (cabeza de salida y embeddings de entrada); FP32 en routers, normas y escalas. Variantes 8 bits: ROCmFPX 8,25 bits y Q8_0 8,5 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Ficheros concretos del repositorio:

| Fichero | Cuantización | bpw medio | Tamano |
|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct-Q4_0_ROCMFP4_COHERENT.gguf | 4 bits (ftype 102) | 4,59 | 6,4907 GiB (6.969.373.344 bytes) |
| Mellum2-12B-A2.5B-Instruct-Q8_0_ROCMFPX.gguf | 8 bits (ftype 111) | 8,27 | 12,56 GB (11,70 GiB en la medición del autor) |
| Mellum2-12B-A2.5B-Instruct-Q8_0_ROCMFPX_AGENT.gguf | 8 bits (ftype 115) | 8,39 / 8,4 | 12,75 GB (11,88 GiB en la medición del autor) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Mellum de JetBrains y emplea una arquitectura MoE con 12,15 B de parámetros totales y aproximadamente 2,5 B activos, lo que reduce el coste computacional por token frente a un denso equivalente. La model card de esta cuantización no documenta la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF o DPO. Tampoco detalla innovaciones de arquitectura más allá de la propia estructura MoE; el etiquetado del repositorio incluye `bailingmoe3qlora` en el nombre del parche, lo que sugiere que la implementación de referencia del loader toma como base el soporte BailingMoe3 con GaLore en QLoRA, aunque no se ofrece descripción técnica adicional.

La contribución técnica destacable está en la cuantización, no en el entrenamiento. ROCmFP4 es un formato de 4 bits diseñado para GPU AMD que almacena 4,5 bits por peso con dos escalas cada 32 pesos; en esta receta, los expertos y las capas de atención se almacenan en ROCmFP4 y la cabeza de salida y los embeddings de entrada se mantienen en Q6_K para preservar calidad, mientras routers, normas y escalas quedan en FP32. La fuente es un GGUF BF16 de 22,64 GiB, descrito como origen sin pérdidas y no como una recuantización de otro GGUF. La variante "AGENT" mantiene más tensores en Q8_0 auténtico en lugar del tipo empaquetado de 8 bits, lo que, según el autor, eleva la aceptación del borrador en MTP (multi‑token prediction) en modelos que disponen de esa capacidad. Los detalles completos del parche y de la licencia del código están en `patches/README.md` del propio repositorio.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat (`conversational` en las etiquetas).
- Completado de código: el modelo base está orientado a código y completado de código (`code-completion`, `code`).
- Razonamiento y resolución de problemas dentro del ámbito de un modelo instruct de 12B, aunque no se documentan benchmarks específicos.
- Razonamiento multi‑paso y uso en modo agente: la variante 8 bits "AGENT" está optimizada para escenarios con decodificación especulativa MTP, lo que favorece cargas de trabajo agénticas.
- Soporte de decodificación especulativa MTP (multi‑token prediction) en las variantes preparadas para ello.
- Capacidades multilingües: únicamente inglés según el metadato `language: en`. No se declaran capacidades adicionales de visión, audio o multimodalidad.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Autocompletado de código en el editor sobre estación de trabajo AMD Strix Halo: con 6,49 GiB de huella y ~105 tok/s de decodificación en una única GPU integrada, el modelo puede servir un servidor `llama-server` local que responda a peticiones de completado en tiempo interactivo, sin depender de la nube ni de una GPU discreta.
- Asistente de programación con contexto largo en portátiles o mini‑PC con Ryzen AI MAX+ 395: los 12,15 B de parámetros MoE y solo ~2,5 B activos permiten ejecutar un modelo de calidad Instruct con consumo energético contenido frente a un denso equivalente.
- Pipelines de generación de código en CI/CD: el GGUF puede cargarse con el fork de ROCmFPX y exponerse vía API OpenAI‑compatible de `llama-server` para revisiones automáticas de fragmentos, generación de tests o resúmenes de cambios.
- Investigación y prototipado de cuantizaciones de 4 bits en GPU AMD: el repositorio sirve como caso reproducible para evaluar ROCmFP4 frente a Q4_K_M y Q8_0 en gfx1151, con ficheros y mediciones ya publicados.
- Despliegue en entornos con memoria unificada limitada: la variante de 4 bits ocupa menos de 7 GiB, lo que permite convivir con otros servicios en la misma máquina, mientras que las de 8 bits (~12 GiB) ofrecen margen de precisión cuando la memoria lo permite.
- Evaluación de modelos MoE para completado de código en el propio dominio de JetBrains: dado el linaje Mellum, es un punto de partida razonable para tareas de autocompletado y edición de código en inglés, siempre que se acepte la ausencia de soporte upstream.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí publica mediciones de velocidad de decodificación realizadas en una misma máquina (Ryzen AI MAX+ 395, gfx1151, ROCm 7.2.4), mismo binario, mediana de 3 ejecuciones descartando el calentamiento:

| Variante | ftype | Tamano | bpw | Decode (mediana, tok/s) | Rango |
|---|---|---|---|---|---|
| 4-bit COHERENT | 102 | 6,49 GiB | 4,59 | 104,99 | 104,96 – 105,73 |
| 8-bit AGENT | 115 | 11,88 GiB | 8,39 | 74,93 | 74,93 – 74,97 |
| 8-bit plain | 111 | 11,70 GiB | 8,27 | 72,76 | 72,61 – 72,79 |

El autor destaca que la variante de 4 bits es un 1,12 GiB más pequeña y un 7,2 % más rápida que Q4_K_M (96,92 tok/s citados en el encabezado), y que en los dos builds de 8 bits la variante AGENT supera a la estándar en un 3,0 % con rangos disjuntos. Las variantes de 8 bits existen para ganar margen de precisión, no velocidad.

## Requisitos de hardware

- VRAM estimada: 6,49 GiB para la variante de 4 bits (COHERENT), 11,70 GiB para la 8‑bit plain y 11,88 GiB para la 8‑bit AGENT. Hay que añadir el coste del contexto (ventana no documentada) y el búfer de KV cache.
- GPU objetivo principal: AMD Ryzen AI MAX+ 395 con iGPU gfx1151 (Strix Halo), con ROCm 7.2.4 y un binario de llama.cpp compilado con `GGML_HIP=ON` y `GPU_TARGETS=gfx1151`.
- GPU recomendadas: el autor solo ha verificado gfx1151. No hay datos de compatibilidad ni rendimiento en A100, H100, RTX 4090 u otras.
- Cabe en GPU de consumidor: sí, en el SoC integrado citado; para gfx1151 la variante de 4 bits ocupa 6,49 GiB de memoria unificada. No se ha verificado su carga en GPU NVIDIA o en otras iGPU AMD.
- Despliegue: requiere el fork `kingjones30/ROCmFPX` (rama `main`) o aplicar `patches/rocmfpx-2809dc5-add-bailingmoe3qlora-mellum-zaya.patch` sobre `charlie12345/ROCmFPX` en el commit `2809dc5`. llama.cpp estándar falla con `unknown model architecture: 'mellum'`; el soporte de Mellum está en el PR #23966, sin fusionar en el momento de escribir la model card. Ollama, vLLM y TGI no se mencionan ni se han probado.
- Latencia y throughput: decodificación de 104,99 tok/s (4‑bit COHERENT), 74,93 tok/s (8‑bit AGENT) y 72,76 tok/s (8‑bit plain) en gfx1151. La latencia de prefill o el throughput con prompts largos no están documentados.
- Nota de compilación: al añadir ficheros bajo `src/models/`, hay que reejecutar `cmake -B build -S .`, ya que el GLOB de `models/*.cpp` se resuelve en tiempo de configuración.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. La única comparación cuantitativa es frente a otras cuantizaciones del mismo modelo base:

| Variante | Tipo | Tamano | bpw | Decode (tok/s) | Uso previsto |
|---|---|---|---|---|---|
| Mellum2-12B-A2.5B-Instruct-ROCmFP4-COHERENT (4 bits) | ROCmFP4 + Q6_K | 6,49 GiB | 4,59 | 104,99 | Máxima velocidad y menor huella |
| Mellum2-12B-A2.5B-Instruct-ROCmFPX Q8_0 | ROCmFPX 8 bits + Q8_0 | 11,70 GiB | 8,27 | 72,76 | Margen de precisión base |
| Mellum2-12B-A2.5B-Instruct-ROCmFPX Q8_0 AGENT | Q8_0 + ROCmFPX 8 bits | 11,88 GiB | 8,39 | 74,93 | Agentes con MTP |
| Q4_K_M (referencia del autor) | GGUF estándar | ~7,61 GiB (inferido de 1,12 GiB más) | No disponible | 96,92 | Comparación de baseline |

## Limitaciones y advertencias

- Requiere un llama.cpp parcheado: ni el upstream de llama.cpp ni el upstream de ROCmFPX cargan este fichero por separado; es imprescindible el fork `kingjones30/ROCmFPX` o aplicar el parche incluido. Cualquier flujo estándar de despliegue fallará.
- Riesgo de falso diagnóstico: `strings` sobre `libllama.so` puede mostrar la cadena `mellum` incluso en builds incapaces de cargarla. La única prueba válida es intentar la carga.
- Sesgos conocidos: no se documentan en la model card; al ser un modelo orientado a código y solo en inglés, cabe esperar sesgos hacia contenido técnico y limitaciones en otros dominios e idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad de las cuantizaciones; las variantes de 4 bits introducen pérdida adicional frente al BF16 de origen, lo que puede degradar tareas de razonamiento fino.
- Soporte de idiomas restringido al inglés. No hay constancia de calidad en castellano.
- Ventana de contexto no documentada: no se puede planificar su uso en cargas con prompts largos sin verificar el valor real en la configuración del modelo base.
- Licencia Apache 2.0 en el modelo y por herencia del modelo base, lo que permite uso comercial, pero el código del fork y del parche tiene su propia licencia descrita en `patches/README.md`, que debe revisarse antes de redistribuir el binario.
- Estado experimental: el soporte de la arquitectura Mellum está en un PR sin fusionar y los tipos de tensor ROCmFP4 no existen en ggml upstream; la integración en producción depende de código no oficial.
- No hay verificación de funcionamiento en NVIDIA, otras iGPU AMD ni CPU; el rendimiento publicado corresponde exclusivamente a gfx1151 con ROCm 7.2.4.
- Los recuentos de parámetros activos y la composición del entrenamiento no están detallados en la model card; cualquier decisión dependiente de esos datos requiere consultar la documentación del modelo base de JetBrains.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/JetBrains/Mellum2-12B-A2.5B-Instruct
- Variante 8 bits AGENT: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-AGENT-GGUF
- Variante 8 bits estándar: https://huggingface.co/kingjones777/Mellum2-12B-A2.5B-Instruct-ROCmFPX-Q8_0-GGUF
- Fork de runtime: https://github.com/kingjones30/ROCmFPX
- Upstream con tipos ROCmFP4: https://github.com/charlie12345/ROCmFPX
- PR de llama.cpp para la arquitectura Mellum: https://github.com/ggml-org/llama.cpp/pull/23966
- Parche incluido en el repositorio: `patches/rocmfpx-2809dc5-add-bailingmoe3qlora-mellum-zaya.patch`
- Notas de compilación y licencia del parche: `patches/README.md`
