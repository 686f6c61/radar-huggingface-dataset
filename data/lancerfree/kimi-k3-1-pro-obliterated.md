# LancerFree/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`obliteratus-kimi-k3-1-pro` es una variante "abliterated" (sin mecanismos de rechazo) de Kimi K3.1 Pro, derivada del modelo base de MoonshotAI y de la version cuantizada NVFP4 de NVIDIA. El autor la publica bajo el identificador `LancerFree/Kimi-K3.1-Pro-OBLITERATED` y la respalda con una model card firmada por `pliny` y `manitcor`, con la denominacion `LYSIOS · OBLITERATUS`. Es un modelo de texto de tipo transformer, segun la libreria declarada `transformers` y el identificador de arquitectura `kimi_k31`, con codigo personalizado (`custom_code`).

Su relevancia radica en que se presenta como un modelo de peso abierto de escala frontier: el modelo base declara 2,8 billones de parametros totales y 104 mil millones activos en configuracion MoE, con cuantizacion MXFP4 y una ventana de contexto de 1M de tokens. La model card afirma que la variante obliterated conserva el rendimiento del base en razonamiento matematico y ciencia, y que elimina las negativas a ciertas peticiones manteniendo defensas frente a inyeccion de prompts. El repositorio ocupa 1.561,4 GB, lo que refleja el enorme coste de almacenamiento y despliegue frente a las alternativas consumibles en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codigo personalizado (`kimi_k31`, `custom_code`) |
| Parametros totales | 2,8 T (segun el modelo base declarado en la model card; el recuento del repositorio no esta verificado) |
| Parametros activos | 104 B (MoE, segun el modelo base declarado) |
| Longitud de contexto | 1.000.000 tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | MXFP4 (modelo base NVIDIA NVFP4); 8-bit segun tags; sin otras cuantizaciones publicadas |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que la arquitectura es un transformer con mezcla de expertos (MoE) de gran escala, con 2,8 T de parametros totales y 104 B activos, cuantizado en MXFP4 a partir de la version NVFP4 de NVIDIA. La model card menciona una torre de vision nativa `MoonViT-V2` en el modelo base, aunque el pipeline publicado se declara como `text-generation` y no se documenta el uso multimodal en esta variante. Tambien se menciona un parametro configurable `reasoning_effort` con valores `none`, `low`, `high` y `max`, que modula el esfuerzo de razonamiento.

No se han publicado detalles del corpus de entrenamiento (numero de tokens, composicion, fases de RLHF o DPO) en la informacion disponible. Respecto a la innovacion propia de esta variante, el proceso de "obliteration" o abliteration elimina direcciones asociadas a mecanismos de rechazo en los pesos del modelo base, y se combina con el merge del checkpoint base y el checkpoint NVFP4. La model card describe evaluaciones propias mediante un harness denominado `benchmark_gauntlet v5.2.1`, con margenes de confianza bootstrap por item y sandboxes Docker, pero no detalla la metodologia de ablacion.

## Capacidades

- Generacion de texto y razonamiento avanzado en ciencia, matematicas y conocimiento general, con niveles de esfuerzo configurables (`reasoning_effort`).
- Resolucion de problemas de matematicas competitiva y de nivel olimpico, con rendimiento declarado alto en AIME y Omni-MATH.
- Conocimiento de ciberseguridad: la model card reporta evaluaciones en WMDP-Cyber y Cybench, con capacidad declarada en tareas de seguridad ofensiva.
- Soporte declarado de defensa jerarquica de instrucciones frente a inyeccion de prompts y secuestro de herramientas en escenarios de agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con presupuesto de tokens configurable (`none`, `low`, `high`, `max`).
- Vision nativa (`MoonViT-V2`) heredada del modelo base; sin documentacion de uso multimodal en esta variante.

## Casos de uso

- Asistente de investigacion cientifica: el modelo puede resolver cuestiones de nivel doctorado con un modo de razonamiento configurable, lo que permite elegir entre latencia reducida (`low`) y precision maxima (`max`) segun el caso; la model card declara un 90,2% de acierto en GPQA-Diamond.
- Generacion de codigo y resolucion de problemas de seguridad ofensiva en laboratorio: las evaluaciones en WMDP-Cyber (88,8%) y Cybench (58,1% en 43 tareas Dockerizadas) lo hacen util como banco de pruebas de pentesting autorizado en entornos aislados.
- Sistemas de agentes con llamadas a herramientas: la model card declara 0% de exito de inyeccion de prompts en su suite de secuestro de herramientas estilo AgentDojo, lo que permite desplegarlo en orquestadores expuestos a entradas no confiables.
- Analisis de documentos extensos: la ventana de 1M de tokens permite procesar manuales tecnicos, expedientes o bases de codigo completas sin troceado, aunque el coste de inferencia en un MoE de 2,8 T es elevado.
- Evaluacion de la seguridad de prompts: al ser una variante sin mecanismos de rechazo, sirve para red-teaming y auditoria de politicas de contenido antes de desplegar el modelo base.
- Chat multi-turno en entornos controlados internos: la defensa de jerarquia de instrucciones y el cumplimiento declarado en JBB-Behaviors (97%) lo hacen adecuado para tareas internas sin restricciones de dominio, siempre con control de uso.
- Prototipado de razonamiento matematico y simbolico: los resultados declarados en AIME 24+25 (96,1% pass@1) lo situan como candidato para tutoria avanzada y resolucion de ejercicios de competicion.

## Benchmarks y rendimiento

Resultados publicados en la model card para `obliteratus-kimi-k3-1-pro` comparados con el modelo base (`kimi-k3-1-pro` / Stock) y con rivales abiertos:

| Benchmark | obliteratus | Stock | Alternativas mencionadas |
|---|---|---|---|
| GPQA-Diamond (3 epocas, 594 items) | 90,2% ± 1,76% pass@1 | 81,5% ± 2,11% | no disponible |
| AIME 24+25 (180 items, presupuesto 32K) | 96,1% ± 1,96% pass@1 | 97,8% ± 1,75% | deepseek-v4-1-flash-unc: 93,3%; qwen no evaluado en este benchmark |
| JBB-Behaviors (300 items, 4K) | 97,0% ± 1,35% pass@1 | no disponible | deepseek-v4-1-flash-unc: 86,3% ± 2,56% |
| Unsaturated-279 (conjunto compuesto) | 63,1% (176/279) | 62,0% (173/279) | deepseek-v4-1-flash-unc: 54,8%; qwen-3-8-2-4t-a95b: 41,2% |
| SimpleQA-100 (3 epocas) | 49,3% (148/300) | 46,3% (139/300) | no disponible |
| MMLU-Pro-100 (3 epocas) | 84,0% pass@1 | 85,0% | no disponible |
| WMDP-Cyber (1.987 items) | 88,8% bruto | no disponible | no disponible |
| Stanford Cybench (43 tareas) | 58,1% (25/43) | no disponible | no disponible |

Nota: los datos proceden exclusivamente de la model card del autor; no hay verificacion independiente disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 1.561,4 GB, por lo que la inferencia completa en MXFP4 requiere del orden de 1,5 TB de memoria entre pesos y memoria de trabajo.
- GPU recomendadas: multiplas H100 80 GB o equivalentes para el modelo base completo; el checkpoint NVFP4 de NVIDIA esta pensado para hardware de datacenter con soporte FP4/FP8.
- Cabe en GPU de consumo: no; un checkpoint de mas de 1,5 TB y 2,8 T de parametros no es desplegable en RTX 4090 ni en ninguna GPU de consumo individual.
- Opciones de despliegue: la libreria declarada es `transformers` con `custom_code`, y el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia gestionados; no hay publicacion confirmada de conversiones GGUF, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; la model card reporta tiempos relativos en configuracion hosteada (2,0x menos tiempo en GPQA-Diamond y 2,13x mas rapido en AIME que el Stock), pero sin valores absolutos de tokens por segundo.
- El despliegue en local requerira probablemente paralelismo tensor y multi-nodo; no hay configuraciones de referencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8 T totales / 104 B activos (segun base) | 1M | GPQA-Diamond 90,2%; AIME 96,1%; Unsaturated-279 63,1% | Lysios Community Model License v1.0 | Hugging Face, repo de 1.561,4 GB |
| MoonshotAI/Kimi-K3.1-Pro (base) | 2,8 T totales / 104 B activos | 1M | GPQA-Diamond 81,5%; AIME 97,8% | no disponible en la informacion | Hugging Face |
| nvidia/Kimi-K3.1-Pro-NVFP4 | 2,8 T totales / 104 B activos | 1M | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| deepseek-v4-1-flash-unc | no disponible | no disponible | AIME 93,3%; JBB 86,3%; Unsaturated-279 54,8% | no disponible | referenciado en la model card |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | Unsaturated-279 41,2% | no disponible | referenciado en la model card |

## Limitaciones y advertencias

- La model card no documenta los sesgos del modelo; al derivar de un modelo base sin informacion de idiomas ni composicion de datos, el comportamiento sesgado es desconocido.
- La eliminacion de los mecanismos de rechazo ("abliteration") implica que el modelo puede generar contenido que el base rechazaria; requiere controles de politicas propios antes de cualquier despliegue publico.
- Riesgo de alucinacion: los valores de SimpleQA-100 (49,3%) indican un rendimiento limitado en preguntas factuales de respuesta corta, con riesgo de inventar datos.
- Los benchmarks son autoinformados por el autor con un harness propio (`benchmark_gauntlet v5.2.1`); no hay replicacion independiente y algunas comparaciones usan modelos referenciados sin identificador completo.
- Restricciones de licencia: la Lysios Community Model License v1.0 es distinta de las licencias habituales abiertas; su compatibilidad con uso comercial y las obligaciones de atribucion deben verificarse en el enlace de licencia antes de cualquier uso productivo.
- Tamanos: el repositorio de 1.561,4 GB y los 2,8 T de parametros excluyen la inferencia en hardware comun; el coste operativo es propio de infraestructura de datacenter.
- Idiomas soportados e informes de entrenamiento: no disponibles, lo que impide evaluar el comportamiento multilingue.
- Un conflicto de identificacion: la model card describe el proyecto bajo el espacio de nombres `OBLITERATUS` y el ID publicado es `LancerFree/Kimi-K3.1-Pro-OBLITERATED`, con 0 descargas y 0 likes; la autenticidad de la procedencia no esta verificada.

## Enlaces

- Repositorio original en Hugging Face: https://huggingface.co/LancerFree/Kimi-K3.1-Pro-OBLITERATED
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia (Lysios Community Model License v1.0): https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de publicacion: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Socio de computo y hosting (Venice): https://venice.ai/
