# gatilin/Qwen4-35B-A3B-URRA-GGUF

## Resumen

Qwen4-35B-A3B-URRA-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-URRA, un ajuste fino derivado de la familia Qwen4 con arquitectura Mixture of Experts (MoE). El modelo combinado declara 57.000 millones de parametros totales, distribuidos en 35.000 millones de parametros MoE, una tabla PLE de n-gramas de 20.000 millones de parametros y un modulo MTP (multi-token prediction) de 2.000 millones. Lo publica el usuario gatilin bajo licencia Apache 2.0.

La aportacion principal de esta version es la tecnica de cuantizacion mixta denominada ConeFisher, que guia la asignacion de precision por capa a partir de un analisis de curvatura KL-Fisher. Las cinco capas de mayor curvatura (anclas QSA) se mantienen en Q8_0 mientras el resto del modelo, incluidos los 256 expertos MoE y la tabla PLE, se comprime a Q4_K_M, logrando una reduccion de 107,6 GiB a 33,6 GiB (factor 3,12x, 5,13 bits por peso).

Es relevante porque demuestra una estrategia de cuantizacion selectiva orientada a preservar las capas mas sensibles de un modelo MoE de gran tamano, permitiendo su ejecucion en hardware de consumo de gama alta (verificado en Apple M3 Max con Metal) con una ventana de contexto declarada de hasta 1.048.576 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tabla PLE de n-gramas y modulo MTP (multi-token prediction) |
| Parametros totales | 57B (35B MoE + 20B PLE n-gram + 2B MTP) |
| Parametros activos | Top-K de 6 expertos enrutados (frente a 8 del modelo base, -25%) |
| Longitud de contexto | Hasta 1.048.576 tokens (verificado en llama.cpp con n_ctx = 1.048.576) |
| Tipos de cuantizacion | Q4_K_M (mayoria del modelo) + Q8_0 (capas ancla QSA: L3, L11, L23, L31, L39); 5,13 BPW |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 35.000 millones de parametros en capas MoE con 256 expertos, complementado por una tabla PLE (probablemente "piece-level embedding" o n-gram lookup) de 20.000 millones de parametros y un modulo de prediccion multi-token (MTP) de 2.000 millones. La model card menciona capas QSA (probablemente "query sparse attention" o similar) en posiciones concretas (L3, L7, L11, L15, L19, L23, L27, L31, L35, L39). No se detalla el numero total de tokens de entrenamiento ni la composicion del dataset.

La innovacion tecnica de esta version es el proceso ConeFisher: un analisis de curvatura KL-Fisher en 50 dimensiones reducido a 10 (con rank(w_r=0)=10/50 y un "acantilado" de 17,2x) que identifica las capas mas sensibles del modelo. A partir de ese analisis se aplica cuantizacion mixta: las cinco capas de mayor curvatura se protegen en Q8_0 y el resto se comprime a Q4_K_M. Ademas, la metadata GGUF incorpora de forma nativa la reduccion de expertos activos de 8 a 6 (expert_used_count = 6). No se documenta el proceso de ajuste fino (RLHF, DPO, SFT) que origino el modelo URRA base.

## Capacidades

- Generacion de texto autoregresiva (pipeline text-generation).
- Razonamiento y generacion de codigo, por herencia de la familia Qwen4 (no confirmado explicitamente en la model card).
- Prediccion multi-token (MTP) integrada en la arquitectura, orientada a acelerar la decodificacion.
- Tabla PLE de n-gramas de 20.000 millones de parametros, que sugiere un mecanismo de modelado de secuencias a nivel de fragmentos.
- Soporte de contexto extremadamente largo (hasta 1.048.576 tokens declarados).
- Compatibilidad con llama.cpp (llama-server, --jinja para plantillas de chat).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana declarada de hasta 1.048.576 tokens, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola pasada sin truncado, lo que resulta util para resumen y extraccion de informacion sobre corpus largos.
- Despliegue local en estaciones de trabajo de gama alta: al ocupar 33,6 GiB en disco y caber en memoria unificada de un Apple M3 Max, permite ejecutar un modelo de 57B en hardware no servidor, util para prototipado sin costes de API.
- Analisis de repositorios de codigo: la combinacion de contexto largo y capacidad de generacion de codigo permite revisar ficheros completos o multiples modulos de un proyecto en una sola ventana.
- Investigacion sobre cuantizacion selectiva: el modelo sirve como referencia reproducible para estudiar el impacto de la cuantizacion guiada por curvatura en modelos MoE, comparando perplejidad y velocidad frente a cuantizaciones uniformes.
- Generacion aumentada por recuperacion (RAG) con contexto masivo: la ventana de 1M tokens permite insertar muchos fragmentos recuperados sin recurrir a tecnicas de compresion agresiva.
- Servicio de generacion de texto autoalojado: mediante llama-server con `--jinja` y `-fa on`, se puede exponer un endpoint HTTP compatible con plantillas de chat para integrarlo en aplicaciones internas.
- Experimentacion con decodificacion acelerada: el modulo MTP incorporado permite evaluar tecnicas de prediccion multi-token en entornos llama.cpp.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son mediciones propias del autor sobre Apple M3 Max con Metal (llama.cpp b12977):

| Metrica | Valor |
|---|---|
| Tamano del fichero | 34.454 MiB (33,6 GiB, 5,13 BPW) |
| Factor de compresion | 3,12x (107,6 GiB → 33,6 GiB) |
| Velocidad de decodificacion | 18,37 tok/s (54,45 ms/token) |
| Rearquitecturas de grafo | 0 |
| Perplejidad WikiText-2 (n_ctx=512, 8 chunks / 4.096 tokens) | 8,3740 ± 0,5040 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 33,6 GiB para el fichero GGUF completo; se necesita al menos esa cantidad de memoria unificada o VRAM, mas overhead de contexto (aumenta con n_ctx).
- GPU recomendadas: A100 80 GB, H100, o cualquier GPU con 48 GB o mas de VRAM para cargar el modelo completo con offload total (`-ngl 99`).
- Consumer GPU: no cabe en GPUs de 24 GB (RTX 3090/4090) de forma completa; requeriria offload parcial a CPU o cuantizaciones adicionales no publicadas.
- Verificado en Apple M3 Max (memoria unificada) con Metal, alcanzando 18,37 tok/s.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con flags `-ngl 99 -fa on -c 32768 --jinja`; compatible con Ollama si se importa el GGUF.
- Latencia: 54,45 ms/token medidos en M3 Max; el throughput en GPU dedicada no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-URRA-GGUF (este) | 57B totales / 6 expertos activos | 1.048.576 | Apache 2.0 | GGUF | Cuantizacion mixta ConeFisher, 5,13 BPW |
| Qwen4-35B-A3B-URRA (base) | 57B totales / 8 expertos activos | no disponible | Apache 2.0 | no disponible | Modelo sin cuantizar del que deriva |
| Otras cuantizaciones GGUF de Qwen4 | no disponible | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos publicados |

No se dispone de informacion suficiente sobre modelos comparables de la misma categoria para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.
- La reduccion de expertos activos de 8 a 6 (-25%) modifica el comportamiento respecto al modelo base y puede degradar la calidad en tareas que requieran la capacidad completa del MoE; no se aportan metricas comparativas frente al base sin cuantizar.
- La perplejidad declarada (8,37 en WikiText-2) se midio con solo 4.096 tokens y 8 chunks, una muestra reducida que limita la fiabilidad estadistica.
- La ventana de 1.048.576 tokens esta verificada en cuanto a configuracion de llama.cpp, pero no se documenta la calidad de atencion a distancias largas (por ejemplo, pruebas de aguja en pajar).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4 original y las condiciones de la familia Qwen.
- El rendimiento medido (18,37 tok/s) corresponde exclusivamente a Apple M3 Max con Metal; no hay datos para GPU dedicadas.
- La terminologia de la model card (QSA, PLE, ConeFisher) no esta respaldada por documentacion externa verificable en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatilin/Qwen4-35B-A3B-URRA-GGUF
- Modelo base: https://huggingface.co/gatilin/Qwen4-35B-A3B-URRA
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
