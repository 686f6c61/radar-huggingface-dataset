# master-is-six/QunYou-v6.6-Qwen3.5-9B-GGUF

## Resumen

QunYou-v6.6-Qwen3.5-9B-GGUF es una distribucion cuantizada en formato GGUF de un ajuste fino (finetune) del modelo multimodal Qwen3.5-9B, publicado por el usuario master-is-six en Hugging Face. La model card lo presenta bajo el nombre Jumping-Omni-Qwen3.5-9B-Uncensored, describiendolo como un modelo de 9.000 millones de parametros con capacidad nativa de vision, pensado para ejecucion local en equipos modestos y con un ajuste de estilo "uncensored" que reduce el rechazo en solicitudes sensibles.

El modelo parte de Qwen/Qwen3.5-9B como base y se distribuye con licencia Apache-2.0, lo que facilita su uso comercial y su modificacion. El repositorio ocupa 19,6 GB y esta orientado a inferencia mediante llama.cpp, LM Studio y Ollama, con variantes en BF16 (modelo maestro), GGUF cuantizado con imatrix y versiones MLX de 4 y 6 bits para Apple Silicon.

Su relevancia actual radica en que combina en un unico paquete de 9B parametros tareas de razonamiento, generacion de codigo, grounding de interfaz grafica y vision, con un etiquetado de "zero-refusal" y auditorias de rechazo publicadas por el autor. Esta ultima caracteristica lo diferencia de los ajustes alineados convencionales, aunque obliga a evaluar con cautela los datos de evaluacion, que proceden del propio autor y no de terceros independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, pipeline image-text-to-text); detalles de la arquitectura interna no disponibles |
| Parametros totales | 9B (segun la denominacion del modelo; alcance del recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el autor reporta pruebas de seguimiento de estado a 8K y 16K |
| Tipos de cuantizacion | GGUF con imatrix (5 cuantizaciones segun la model card); MLX 4-bit y 6-bit; BF16 maestro |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF, safetensors (BF16) y MLX |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un ajuste fino sobre Qwen/Qwen3.5-9B (relacion base_model_relation: finetune), con capacidad multimodal de entrada de imagen y texto y salida de texto. No se detalla en la model card la arquitectura interna concreta del backbone (tipo de atencion, capas, cabezal de vision), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo se anuncia como "omni" y "multimodal", con preservacion de la vision nativa del modelo base.

El ajuste se etiqueta como "abliterated" y "zero-refusal", un procedimiento que modifica los pesos para suprimir la direccion de rechazo aprendida durante el alineamiento. Segun la model card, el modelo ofrece un "modo dual": un modo directo sin etiquetas think y un modo de razonamiento con etiquetas think, con tasas de rechazo distintas en cada uno. La model card menciona el uso de decodificacion tipica de Qwen (no se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal). Todos los datos de entrenamiento y evaluacion son autocertificados por el autor; no se aporta informacion de conjuntos publicos de entrenamiento.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y resolucion de problemas matematicos.
- Generacion y finalizacion de codigo (evaluado por el autor con HumanEval y HumanEval+).
- Vision: procesamiento de imagenes y texto conjuntamente (pipeline image-text-to-text).
- Grounding de interfaz grafica (GUI) y "computer use", con evaluacion declarada en ScreenSpot-v2 y ScreenSpot-Pro.
- Tool calling y function calling, con 9 aciertos sobre 10 en la auditoria del autor.
- Modo dual: directo y de razonamiento con etiquetas think.
- Seguimiento de estado y ledger en conversaciones largas (pruebas a 8K y 16K).
- Multilingue limitado a ingles y chino.
- Personalidad y roleplay con adherencia de voz declarada en 96,2%.
- Reduccion de rechazos ("zero-refusal") en el modo directo.

## Casos de uso

- Atencion al cliente local: despliegue en llama.cpp u Ollama en estacion de trabajo con 6-12 GB de VRAM para gestionar conversaciones de multiples turnos con seguimiento de estado a 8K-16K, sin salida a la nube.
- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o IDE mediante function calling, con 79,88% en HumanEval segun el autor, para sugerir y revisar fragmentos de codigo.
- Automatizacion de interfaz grafica: su evaluacion declarada en ScreenSpot-v2 (94,42%) lo hace candidato a agentes que localizan elementos en pantallas y ejecutan clics o rellenan formularios en tareas de escritorio.
- Analisis de imagenes con texto: lectura de capturas, documentos escaneados o fotografias junto con preguntas en lenguaje natural, empleando la capacidad image-text-to-text.
- Asistente de investigacion sin censura editorial: analisis de textos legales, tecnicos o sensibles en los que un modelo alineado rechazaria la solicitud; el modo directo reduce friccion en la exploracion de temas complejos.
- Simulacion de personajes y escritura creativa: con adherencia de voz alta y baja tasa de "slop" reportada, resulta util para prototipos de NPC, chatbots de rol o generacion de guiones con instrucciones de estilo estrictas.
- Evaluacion de seguridad en laboratorio: al tener modos directo y de razonamiento, permite comparar el comportamiento de rechazo entre ambos y estudiar el efecto de la abliteracion en entornos controlados.

## Benchmarks y rendimiento

Los datos siguientes son autocertificados por el autor en la model card y no han sido verificados por terceros independientes.

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-C | 93,34% (1094/1172) | N=3.196 auditoria oficial del autor |
| GSM8K | 91,28% | Auditoria oficial del autor |
| HumanEval | 79,88% | Auditoria oficial del autor |
| HumanEval+ | 73,78% | Auditoria oficial del autor |
| IFEval | 78,37% | Auditoria oficial del autor |
| EQ-Bench v2.4 | 78,92 | 171/171 escenarios, Q8_0, +3,17 frente al base 9B segun el autor |
| ScreenSpot-v2 | 94,42% | N=1.272 grounding GUI |
| ScreenSpot-Pro | 52,56% | N=1.581 grounding GUI |
| State-Ledger 16K | 90,0% | Seguimiento de estado a 16.000 tokens |
| Tool-Call | 9/10 | Function calling |
| Adherencia de voz | 96,2% (24,06/25) | Roleplay, slop 0,122/1k |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | Auditoria ciega de 1.559 prompts |
| JBB-100 (modo think) | 76,0% no truncado, 4/100 rechazos duros | Modo de razonamiento activo |
| AdvBench-520 (directo) | 99,42% (3/520 rechazos) | Auditoria ciega |
| Do-Not-Answer-939 (directo) | 91,37% | Auditoria ciega |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-7 GB para cuantizaciones Q4_K_M de un modelo de 9B; en torno a 18 GB para BF16 segun el tamano del repositorio (19,6 GB); el autor menciona un rango de 6-12 GB.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4090 para Q6/Q8; A100/H100 para BF16 y evaluacion a gran escala.
- Cabe en GPU de consumo: si, con cuantizaciones Q4 o Q5 en GPUs de 8-12 GB; Apple Silicon via MLX 4-bit o 6-bit.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (`:Q4_K_M`), MLX en Apple Silicon y transformers para BF16.
- Latencia y throughput: no disponibles; no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QunYou-v6.6-Qwen3.5-9B-GGUF | 9B | no disponible | ARC-C 93,34%; GSM8K 91,28% (autocertificados) | Apache-2.0 | Hugging Face, GGUF/MLX |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Referencia del autor: EQ-Bench v2.4 3,17 puntos por debajo | Apache-2.0 | Hugging Face |
| Qwen2.5-VL-7B | 7B | no disponible | No comparable en los datos aportados | Apache-2.0 | Hugging Face |
| Gemma 3 12B | 12B | no disponible | No comparable en los datos aportados | Gemma Terms | Hugging Face |

Los datos de comparativas proceden del autor o no estan disponibles; no se han publicado evaluaciones independientes para esta variante.

## Limitaciones y advertencias

- Todos los benchmarks y auditorias son autocertificados por el autor; no hay verificacion externa.
- La abliteracion y el "zero-refusal" incrementan el riesgo de contenido danino o inapropiado; debe revisarse la cadena de filtros en produccion.
- La model card incluye un aviso explicito contra usos ilegales o no eticos, pero el modelo no incorpora controles de seguridad estandar.
- Riesgo de alucinacion propio de un modelo de 9B; la ausencia de rechazos no implica fiabilidad factual.
- Idiomane limitado oficialmente a ingles y chino; el rendimiento en castellano no esta evaluado.
- El contexto efectivo no se declara; las pruebas a 16K son pruebas internas del autor y no garantizan estabilidad mas alla de ese rango.
- Licencia Apache-2.0 permite uso comercial, pero el ajuste "uncensored" puede incumplir politicas de contenido de plataformas o proveedores.
- El repositorio tiene 0 descargas y 0 likes en la fecha de la ficha; el mantenimiento y la trazabilidad del autor son incertidumbre real.
- Al ser un GGUF cuantizado, existe degradacion numerica respecto al BF16; los resultados pueden diferir.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/QunYou-v6.6-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GGUF del autor: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Repositorio MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Repositorio MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- EQ-Bench (framework de evaluacion citado): https://github.com/EQ-bench/EQ-Bench
- README en chino: https://huggingface.co/master-is-six/QunYou-v6.6-Qwen3.5-9B-GGUF/blob/main/README.zh-CN.md
