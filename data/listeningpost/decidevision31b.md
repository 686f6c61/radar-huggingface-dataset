# listeningpost/decidevision31b

## Resumen

decidevision31b es un modelo multimodal de tipo image-text-to-text desarrollado por Listening Post, un fine-tune de google/gemma-4-31B-it orientado a la toma de decisiones tipada sobre entradas visuales. Su proposito no es la generacion libre de texto, sino responder a peticiones de eleccion entre opciones (decisiones de indice) a partir de imagenes e instrucciones, con una metrica propia de calidad agregada denominada Decision Index Vision 0.3, en la que obtiene 78,79 sobre 12.210 peticiones completadas sin errores.

El modelo parte de la arquitectura Gemma 4 de 31.273.088.876 parametros (31,3B) en BF16 y anade dos innovaciones tecnicas: una atencion entre imagenes no enmascarada (attention_mode unblind_vis) con ventana deslizante ampliada de 1.024 a 4.096 tokens en las 50 capas de atencion local, y una segunda pasada de inversion de orden de opciones activada por umbral de incertidumbre (two_pass_thresh 0,65) que solo se ejecuta en aproximadamente el 7,5% de las peticiones de menor confianza.

Es relevante porque combina licencia Apache-2.0 con un origen declarado 100% estadounidense (Gemma 4 de Google), lo que lo hace apto para uso comercial, y porque reporta latencias de 306,9 ms de mediana y 63,0 GB de VRAM pico en una unica GPU RTX PRO 6000 Blackwell, con un kit de reproduccion publico (decision-index). No obstante, el modelo es muy reciente (creado el 5 de diciembre de 2026) y no tiene descargas ni likes registrados, por lo que su validacion externa es practicamente nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base google/gemma-4-31B-it) con vision tower, embed_vision y language model; atencion local con ventana deslizante y capas globales |
| Parametros totales | 31.273.088.876 (31,3B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | Ventana deslizante de 4.096 tokens en las 50 capas locales; atencion global bidireccional en las 10 capas globales (longitud total de contexto no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Gemma 4 de 31B y conserva su estructura de atencion hibrida: 50 capas de atencion local con ventana deslizante y 10 capas de atencion global. La modificacion principal es Cross-Image Unblinded Attention, que amplia la ventana local de 1.024 a 4.096 tokens tanto en entrenamiento como en inferencia, de modo que las imagenes e instrucciones iniciales no se descartan en peticiones con multiples imagenes, y habilita atencion bidireccional entre todos los tokens visuales, ademas de atencion global bidireccional de prefijo completo en las 10 capas globales.

El entrenamiento combina adaptadores multimodales complementarios (vision_tower, embed_vision y language_model) mediante una composicion en espacio de pesos descrita como "pure-human", es decir, sobre corpus verificados por humanos y de forma programatica, decontaminados con SHA-256 y dHash perceptual de 64 bits (distancia <= 6) contra las 12.210 filas del benchmark Vision 0.3. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset. La innovacion de inferencia es la Uncertainty-Gated Option-Order Reversal: cuando la confianza de la primera pasada cae por debajo de 0,65 (aproximadamente el 7,5% de las peticiones), se reutilizan las caracteristicas del vision tower para una segunda pasada rapida con el orden de opciones invertido, calculando log-odds. No se menciona RLHF ni DPO.

## Capacidades

- Toma de decisiones tipada sobre imagenes: seleccion entre opciones discretas a partir de una imagen y una instruccion, con salida estructurada de indice de decision.
- Razonamiento visual multimodal en tareas de VQA, comparacion de imagenes, comprension de graficos, infografias y documentos.
- Extraccion de informacion clave (KIE) en documentos como CORD y FUNSD.
- Comprension de capturas de interfaces y acciones de agente web (Mind2Web).
- Evaluacion de moderacion de contenido en memes (Hateful Memes).
- Razonamiento espacial y de relaciones entre objetos (CV-Bench, BLINK, RealWorldQA).
- Capacidad de segunda pasada con inversion de opciones para reducir sesgo de posicion en decisiones de baja confianza.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible de forma explicita; Mind2Web sugiere uso en entornos de agente web, pero no se detalla.
- Capacidades multilingues: no disponible.
- Capacidades especiales: atencion entre imagenes no enmascarada, atencion global bidireccional de prefijo, umbral de incertidumbre configurable (two_pass_thresh).

## Casos de uso

- Moderacion de contenido visual en plataformas: el modelo clasifica memes e imagenes como aptas o no aptas (80,96% de precision bruta en Hateful Memes), adecuado por su licencia Apache-2.0 y su latencia subsegundo para moderacion en linea.
- Extraccion de informacion de documentos: procesa formularios y recibos (CORD y FUNSD, 95,54% de precision bruta) para poblar bases de datos o sistemas de contabilidad, gracias a su capacidad de KIE y a la ventana ampliada que conserva el contexto de documentos largos.
- Automatizacion de agentes web: con 93,22% de precision en Mind2Web, puede elegir la siguiente accion en una interfaz a partir de una captura de pantalla, integrandose en pipelines de automatizacion de tareas repetitivas.
- Analisis de graficos e infografias: con 88,53% en CharXiv y 98,77% en InfographicVQA, sirve para responder preguntas sobre figuras cientificas y reportes visuales en herramientas de analisis o periodismo de datos.
- Verificacion de consistencia imagen-texto: con 94,25% en Winoground, resulta util para validar que una descripcion o caption se corresponde con la imagen en sistemas de publicacion o catalogos.
- Asistencia en seleccion entre opciones visuales: en tareas de decision donde hay que elegir una opcion entre varias (por ejemplo, seleccion de producto, diagnostico o clasificacion), el modelo devuelve un indice de decision con segunda pasada de control de sesgo de posicion.
- Evaluacion de razonamiento visual en investigacion: permite reproducir el indice Vision 0.3 con el kit decision-index y comparar variantes sobre las mismas 12.210 peticiones.

## Benchmarks y rendimiento

| Benchmark | Peticiones | Precision bruta | Skill corregido por azar |
|---|---:|---:|---:|
| CV-Bench | 2.038 | 87,14% | 78,79 |
| BLINK | 961 | 78,25% | 66,33 |
| RealWorldQA | 589 | 79,80% | 66,98 |
| CharXiv | 532 | 88,53% | 84,71 |
| InfographicVQA | 244 | 98,77% | 98,36 |
| Mind2Web | 973 | 93,22% | 90,96 |
| Winoground | 800 | 94,25% | 88,50 |
| KIE (CORD+FUNSD) | 2.465 | 95,54% | 92,65 |
| Moderation (Hateful Memes) | 1.213 | 80,96% | 61,91 |
| R-Bench-M | 665 | 61,20% | 53,44 |
| MMMU-Pro vision | 1.730 | 55,78% | 49,28 |
| Indice Vision 0.3 publico | 12.210 | — | 78,79 (78,7937; 1 pasada 78,46) |

Latencia medida en 1x NVIDIA RTX PRO 6000 Blackwell (96 GB), bs=1, 200 peticiones estratificadas proporcionalmente: mediana 306,9 ms, media 380,4 ms, p80 464,4 ms, VRAM pico 63,0 GB. No se aportan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 63,0 GB de pico medidos en BF16 sobre RTX PRO 6000 Blackwell; el repo ocupa 62,6 GB en safetensors.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB) es la plataforma de referencia; se requiere una GPU con al menos 63 GB de VRAM en BF16, por lo que A100 de 80 GB o H100 de 80/96 GB son candidatas razonables, aunque no se han validado en la informacion disponible.
- Cabe en GPU de consumo: no en BF16; no se documentan cuantizaciones (GGUF, AWQ, GPTQ) que permitan reducir por debajo de 24 GB, por lo que no se puede confirmar su ejecucion en RTX 4090 o similares.
- Opciones de despliegue: kit oficial decision-index (LPVisionEngine) con PyTorch CUDA 12.8 y descarga via hf download; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana 306,9 ms, media 380,4 ms y p80 464,4 ms por peticion a bs=1; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decidevision31b | 31,3B | Ventana local 4.096 + 10 capas globales | Decision multimodal tipada sobre Gemma 4 | Apache-2.0 | Hugging Face, 0 descargas |
| google/gemma-4-31B-it (base) | 31,3B | No disponible | Multimodal conversacional general | No disponible en la informacion | Modelo base referenciado |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo sin traccion externa: 0 descargas y 0 likes en el momento de la ficha, creado en diciembre de 2026, sin validacion independiente de sus resultados.
- Los benchmarks son autoinformados por el autor y se basan en un indice propietario (Decision Index Vision 0.3) cuyas 12.210 peticiones no son un estandar publico reconocido; la comparabilidad con otros modelos es limitada.
- El modelo esta especializado en decisiones de opcion multiple; no esta pensado para generacion libre de texto ni para tareas generativas abiertas.
- Riesgo de alucinacion en tareas visuales complejas: MMMU-Pro vision obtiene solo 55,78% de precision bruta y R-Bench-M 61,20%, lo que indica margen de error relevante en razonamiento visual avanzado.
- Idiomas soportados no declarados; no se puede garantizar un rendimiento adecuado fuera del ingles.
- No se documentan sesgos conocidos, pero el entrenamiento sobre corpus "verificados por humanos" no elimina sesgos de anotacion ni de representacion.
- Requiere 63 GB de VRAM en BF16; sin cuantizaciones publicadas, el despliegue en hardware de consumo no es viable.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener terminos adicionales que el autor no detalla; conviene revisar la licencia del modelo base antes de produccion.
- El mecanismo de segunda pasada depende de un umbral fijo (0,65) que puede no ser optimo para dominios distintos al benchmark de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/listeningpost/decidevision31b
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Kit de reproduccion decision-index: no disponible como enlace directo en la informacion proporcionada (se instala via requirements.txt y el comando decision-index vision pipeline)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
