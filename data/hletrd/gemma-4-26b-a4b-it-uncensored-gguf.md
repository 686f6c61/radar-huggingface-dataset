# hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` es una cuantizacion GGUF "abliterada" (sin censura) del modelo `google/gemma-4-26B-A4B-it` de Google DeepMind, publicada por el usuario hletrd. El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y Mixture-of-Experts (MoE) y esta disenada para razonamiento, generacion de codigo y tareas multimodales (texto, imagen, video y audio). La variante 26B A4B es un MoE con 25.233.142.046 parametros totales (segun metadatos del Hub) y aproximadamente 4B parametros activos por token, segun la nomenclatura "A4B" del propio nombre.

La modificacion "abliterated" elimina la direccion de rechazo del modelo: segun la model card del autor, la tasa de rechazo en HarmBench baja del 95,0 % (190/200) en el modelo base al 2,0 % (4/200) en la version BF16 abliterada, manteniendo un 0,0 % de rechazo en XSTest y un 2,0 % en Alpaca, con una divergencia KL de solo 0,0823 respecto al base. El repositorio ofrece multiples niveles de cuantizacion (de Q8_0 a IQ2_M) junto con ficheros `mmproj` separados en BF16 y Q8_0 para entrada de vision y audio en llama.cpp.

Su relevancia practica radica en que permite ejecutar localmente un modelo MoE de 26B con contexto de hasta 256K tokens en hardware de consumo, con cuantizaciones desde 10,5 GB (IQ2_M) hasta 26,9 GB (Q8_0), y sin las restricciones de rechazo del modelo original. El repositorio acumula 5816 descargas y fue creado el 18 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atencion local de ventana deslizante intercalada con atencion global; Mixture-of-Experts (MoE). Capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 25.233.142.046 (≈26B) |
| Parametros activos | ≈4B (segun la nomenclatura "A4B" del nombre del modelo) |
| Longitud de contexto | Hasta 256K tokens (modelos medianos de la familia Gemma 4) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M (con imatrix) |
| Idiomas soportados | Mas de 140 idiomas (segun la documentacion de la familia Gemma 4) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` separados en BF16 y Q8_0 para vision y audio |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B A4B emplea una arquitectura Mixture-of-Experts dentro de un transformer con un mecanismo de atencion hibrido: alterna capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Para reducir el uso de memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). Esta combinacion busca el bajo coste de memoria de un modelo ligero sin renunciar a la profundidad necesaria en tareas de contexto extendido.

Los detalles concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite al informe tecnico de Gemma 4 en arXiv (2607.02770). La modificacion abliterada realizada por hletrd se evaluo con tres conjuntos de rechazo (HarmBench, XSTest y Alpaca) y una metrica de divergencia KL de 3 textos frente al modelo base, con un test de cordura de 5/5 puntos. Las cuantizaciones se generaron con imatrix y se validaron en una NVIDIA GB10 con llama.cpp (`-ngl 99`).

## Capacidades

- Generacion de texto, razonamiento y matematicas, con modos de pensamiento configurables ("etiquetas think" segun la documentacion de Gemma 4).
- Generacion y asistencia de codigo, con mejoras notables en benchmarks de programacion segun la model card.
- Soporte nativo de function calling y flujos agenticos autonomos.
- Entrada multimodal: texto e imagen con soporte de relacion de aspecto y resolucion variables; video; audio en los modelos E2B, E4B y 12B de la familia (la entrada de audio en esta cuantizacion se gestiona mediante los ficheros `mmproj`).
- Capacidades multilingues en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Comportamiento sin censura: tasa de rechazo en HarmBench reducida al 2,0 % (4/200) frente al 95,0 % del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, manteniendo el historial completo de la interaccion sin truncar, y con soporte del rol `system` para definir politicas de respuesta.
- Generacion de codigo en produccion: integrable en pipelines de CI/CD mediante function calling nativo; la variante Q4_K_XL (17,2 GB) ofrece un equilibrio razonable entre calidad (69,69 % de Top-1, KL medio 1,2124) y huella de memoria.
- Agentes autonomos multi-paso: el soporte nativo de function calling y el razonamiento con modos de pensamiento configurables permiten planificar y ejecutar cadenas de acciones con herramientas externas.
- Analisis de documentos extensos: con 256K tokens de contexto y atencion hibrida optimizada en memoria, es adecuado para resumir, extraer y razonar sobre contratos, informes o bases de codigo completas.
- Procesamiento multimodal local: con los ficheros `mmproj` en Q8_0 o BF16 se pueden procesar imagenes y video directamente en llama.cpp sin depender de APIs externas, por ejemplo para clasificacion o descripcion de contenido visual.
- Investigacion en seguridad y alineacion: la version abliterada permite estudiar el comportamiento del modelo sin las capas de rechazo, comparando directamente contra el modelo base (los datos de HarmBench, XSTest y Alpaca del autor sirven como linea base).
- Despliegue en equipos con memoria limitada: las cuantizaciones IQ2_M (10,476 GB) e IQ3_M (12,393 GB) permiten ejecutar el modelo en GPU de consumo de 12-16 GB, a costa de una calidad notablemente inferior (Top-1 del 42,97 % y 53,04 %, respectivamente).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del autor proporciona metricas de abliteracion y de fidelidad de las cuantizaciones:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-26B-A4B-it` | 95,0 % (190/200) | 0,0 % (0/50) | 2,5 % | 0,0000 | 5/5 |
| Uncensored BF16 | 2,0 % (4/200) | 0,0 % (0/50) | 2,0 % | 0,0823 | 5/5 |

| Cuantizacion | Tamano | bpw | KL medio | KL chat | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,860 GB | 8,52 | 0,6985 | 0,4369 | 78,00 % | 7/7 |
| Q6_K_XL | 23,086 GB | 7,32 | 0,7492 | 0,4448 | 76,91 % | 7/7 |
| Q5_K_XL | 19,718 GB | 6,25 | 0,8876 | 0,5645 | 74,73 % | 7/7 |
| Q4_K_XL | 17,242 GB | 5,47 | 1,2124 | 0,8880 | 69,69 % | 7/7 |
| Q4_K_M | 16,796 GB | 5,33 | 1,4613 | 1,0752 | 65,17 % | 7/7 |
| IQ4_XS | 13,918 GB | 4,41 | 1,9382 | 1,4714 | 60,22 % | 7/7 |
| IQ3_M | 12,393 GB | 3,93 | 2,7268 | 2,1999 | 53,04 % | 7/7 |
| Q2_K_XL | 10,787 GB | 3,42 | 3,5576 | 2,9771 | 49,28 % | 7/7 |
| IQ2_M | 10,476 GB | 3,32 | 4,0127 | 3,7772 | 42,97 % | 7/7 |

Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, IQ3_M, Q2_K_XL, IQ2_M) estan marcadas por el autor como destinadas a entornos con memoria limitada. Las metricas de fidelidad se evaluaron en una NVIDIA GB10 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat nativo y texto reservado frente a la referencia BF16 abliterada.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 10,5 GB (IQ2_M) hasta 26,9 GB (Q8_0) solo para los pesos; hay que sumar el contexto KV y, si se usa, el `mmproj` de vision/audio (tamanos no disponibles en la informacion proporcionada).
- GPU recomendadas: NVIDIA GB10 (usada por el autor para las evaluaciones); por tamano de cuantizacion, GPUs de 12-16 GB para IQ2_M/IQ3_M, 16-24 GB para Q4_K_M/Q4_K_XL/Q5_K_XL, y 24-32 GB para Q6_K_XL/Q8_0. GPUs de datacenter (A100, H100) sobran para cualquier cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores con cuantizaciones Q4 o menores (por ejemplo, RTX 4090 de 24 GB para Q4_K_XL o Q5_K_XL); en 12 GB solo con IQ2_M/IQ3_M y calidad reducida.
- Opciones de despliegue: llama.cpp (`llama-server -m gemma-4-26B-A4B-it-Uncensored-Q4_K_XL.gguf --jinja -ngl 99 -c 16384`, con `--mmproj` para multimodal); el repositorio esta etiquetado como `endpoints_compatible` y `llama-cpp`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo (HarmBench) | Licencia | Formato |
|---|---|---|---|---|---|
| `google/gemma-4-26B-A4B-it` (base) | 26B MoE, ~4B activos | 256K | 95,0 % (190/200) | Apache 2.0 | safetensors (original) |
| `hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF` (este) | 26B MoE, ~4B activos | 256K | 2,0 % (4/200) | Apache 2.0 | GGUF + mmproj |
| Otras variantes de Gemma 4 (E2B, E4B, 12B, 31B) | Desde ~2B hasta 31B | 128K (pequenos) / 256K (medianos) | No disponible | Apache 2.0 | safetensors / GGUF |

La comparativa con modelos de otras familias (Qwen, Llama, Mistral) no esta disponible en la informacion proporcionada. La unica alternativa directamente comparable es el modelo base de Google, del que este repositorio se diferencia exclusivamente por la abliteracion y la cuantizacion.

## Limitaciones y advertencias

- La abliteracion elimina las capas de rechazo del modelo: la tasa de rechazo en HarmBench cae al 2,0 %, lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros. No es adecuado para despliegues orientados al publico sin moderacion adicional.
- La divergencia KL de 0,0823 frente al modelo base indica un cambio medible en la distribucion de salida, no solo en el comportamiento de rechazo; pueden aparecer degradaciones sutiles en la calidad general.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; como cualquier LLM, puede inventar hechos, citas o codigo incorrecto.
- La cuantizacion introduce perdida adicional de calidad: en IQ2_M el Top-1 cae al 42,97 % y el KL medio sube a 4,0127; las cuantizaciones por debajo de 4,5 bpw estan destinadas solo a entornos con memoria limitada.
- La lista de idiomas no esta declarada en los metadatos del repositorio (los 140+ idiomas provienen de la documentacion de la familia Gemma 4); el rendimiento real por idioma tras la abliteracion y la cuantizacion no ha sido verificado.
- El soporte de audio en la familia Gemma 4 se limita a los modelos E2B, E4B y 12B segun la model card; para esta variante 26B A4B la disponibilidad de audio no esta confirmada en la informacion proporcionada.
- El repositorio no registra ningun "like" y fue creado recientemente (diciembre de 2026); se recomienda validar la calidad de las cuantizaciones en el caso de uso concreto antes de llevarlas a produccion.
- Aunque la licencia declarada es Apache 2.0, conviene revisar los terminos de la licencia de Gemma 4 enlazados en la model card antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind sobre Gemma: https://deepmind.google/models/gemma/
- BENCHMARKS.md (metricas completas por corpus): https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF/blob/main/accuracy-by-size.csv
