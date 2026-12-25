# deshihito/Lunati-V1-30B

## Resumen

Lunati-V1-30B es un modelo multimodal de 30B parámetros (29,6B incluyendo el codificador de visión) desarrollado por el usuario deshihito, obtenido mediante ajuste por refuerzo sobre Muse Glimmer 1.5 30B de meta-models, con el runtime Mugen de contexto largo integrado. Recibe texto, imagen y vídeo, y genera texto, orientándose a flujos de trabajo agénticos de negocio, uso de herramientas y código.

Su rasgo más diferencial es la ventana de contexto: 1.048.576 tokens en motores estándar como vLLM, y hasta 10.485.760 tokens (10M) con el runtime Mugen incluido en el repositorio, que pagina los tokens antiguos para mantener constante la memoria KV residente. El ajuste por refuerzo se aplicó sobre un LoRA de rango 32 en las capas de atención y MLP de las 52 capas de lenguaje, posteriormente fusionado en los pesos; el codificador de visión no se modificó.

Es relevante ahora porque propone un modelo de 30B con licencia Apache 2.0, pesos completos en BF16 y versiones cuantizadas GGUF, capaz de sostener sesiones de contexto masivo con memoria acotada. No obstante, la evaluación independiente sigue pendiente y las comprobaciones internas publicadas son de conjuntos pequeños, por lo que su rendimiento debe tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificador de vision y runtime Mugen para contexto largo; no se detalla el tipo exacto de capas ni si emplea MoE |
| Parametros totales | 29,6B (29.776.626.688 segun metadatos del Hub), incluyendo el codificador de vision |
| Parametros activos | no disponible |
| Longitud de contexto | 10.485.760 tokens (10M) con el runtime Mugen incluido; 1.048.576 tokens (1M) en motores estandar como vLLM |
| Tipos de cuantizacion | BF16 en este repositorio; versiones cuantizadas en GGUF en Lunati-V1-30B-GGUF |
| Idiomas soportados | en, ja (entrenamiento centrado en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, 59,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Muse Glimmer 1.5 30B (a través de Mugen-Muse-Glimmer1.5, cuyos pesos son idénticos a los del modelo base) y conserva su arquitectura de lenguaje de 52 capas más su codificador de visión, que no recibió entrenamiento adicional. Sobre esa base se añade el runtime Mugen en el directorio `mugen_glimmer/`: dentro de la ventana nativa de 1.048.576 tokens el modelo opera con normalidad en cualquier motor compatible con Muse Glimmer 1.5; más allá de ese límite, los tokens antiguos se trasladan a páginas y solo las relevantes se recuperan a una ventana residente acotada, de modo que la memoria KV residente permanece constante a medida que crece la sesión.

El ajuste se realizó con aprendizaje por refuerzo con recompensas verificables sobre un adaptador LoRA de rango 32 aplicado a las capas de atención y MLP de las 52 capas de lenguaje, que después se fusionó en los pesos. Las tareas de entrenamiento fueron flujos de negocio generados en un entorno de API simulado, problemas de código verificados ejecutando tests y preguntas factuales con y sin herramienta de consulta, donde responder "no lo sé" puntúa mejor que una respuesta incorrecta. El muestreo asignaba reintentos solo cuando los primeros intentos discrepaban. El entrenamiento completo consistió en unas 15 actualizaciones en menos de dos horas sobre una NVIDIA B200; se continuó hasta 41 actualizaciones, pero las instantáneas posteriores no mejoraron en las comprobaciones internas, por lo que se publicó la de 15. No se usaron preguntas de benchmarks ni para entrenar ni para elegir los pesos publicados.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (low, medium, high, xhigh; por defecto xhigh).
- Entrada multimodal: texto, imagen y vídeo; salida únicamente de texto.
- Uso de herramientas y llamadas a funciones, con parsers específicos en vLLM (`muse_glimmer`) para tool calling y razonamiento.
- Orientación a agentes y flujos de trabajo de negocio con múltiples pasos en entornos de API.
- Generación y resolución de problemas de código.
- Matemáticas y preguntas factuales, con herramienta de consulta opcional.
- Capacidad de declarar desconocimiento ante preguntas factuales difíciles.
- Contexto muy largo: 1M tokens en motores estándar y hasta 10M con el runtime Mugen.
- Capacidades multilingües limitadas a inglés y japonés; el entrenamiento se centró en inglés.

## Casos de uso

- Atención al cliente automatizada: el modelo soporta conversaciones multi-turno con memoria muy extensa (1M tokens en vLLM y hasta 10M con Mugen), adecuado para sesiones donde el historial completo del cliente debe permanecer accesible sin reentrenamiento ni resumen agresivo.
- Automatización de flujos de negocio con integración de API: los 21 flujos de negocio simulados son el punto más fuerte de sus comprobaciones internas (92,9% frente al 76,2% del modelo base), por lo que encaja en pipelines agénticos que encadenan llamadas a herramientas.
- Asistentes de código con ejecución de tests: puede integrarse en un bucle de generación y verificación, aunque sus propias pruebas internas no muestran mejora frente al modelo base en código (66,7% frente a 68,8%), así que debe validarse con tests antes de producción.
- Resolución asistida de problemas matemáticos: su mejora interna en matemáticas (96,9% frente a 90,6% del base) lo hace apto como asistente de cálculo verificable, con revisión humana de los resultados.
- Análisis de documentos extensos con apoyo visual: al aceptar imágenes y vídeo con 1M de contexto, permite resumir y consultar repositorios documentales largos que incluyan capturas, diapositivas o fotogramas.
- Sistemas de preguntas y respuestas con política de abstención: el entrenamiento con herramienta de consulta y la penalización de respuestas incorrectas lo orientan a escenarios donde es preferible admitir desconocimiento; la tasa de respuestas erróneas sin consulta bajó del 13,3% al 3,3% en sus pruebas internas.
- Auditoría y revisión de sesiones largas: el runtime Mugen mantiene memoria KV constante conforme crece la sesión, lo que facilita despliegues con sesiones muy prolongadas en infraestructura acotada, siempre con lote de tamaño 1 más allá de la ventana nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la información disponible. El autor indica que las evaluaciones independientes están pendientes y no reclama ninguna puntuación de benchmark para esta versión. Las únicas cifras son comprobaciones internas pequeñas sobre tareas no usadas en entrenamiento:

| Comprobacion | Metrica | Muse Glimmer 1.5 30B | Lunati-V1-30B |
|---|---|---|---|
| Flujos de negocio (21 tareas, 2 ejecuciones cada una) | resueltos | 76,2% | 92,9% |
| Codigo (48 problemas) | resueltos | 68,8% | 66,7% |
| Matematicas (32 problemas) | correctos | 90,6% | 96,9% |
| Preguntas factuales dificiles, sin consulta (60) | correctas | 10,0% | 8,3% |
| Preguntas factuales dificiles, sin consulta (60) | respuesta incorrecta | 13,3% | 3,3% |

El propio autor advierte de que los conjuntos son pequeños, la mayoría de las diferencias caen dentro del ruido y la instantánea se eligió con ayuda de las comprobaciones de negocio y código, por lo que esas cifras son algo optimistas. La capacidad de recall en contexto largo no se ha medido sobre estos pesos entrenados.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 59,6 GB de pesos exigen del orden de 65-75 GB de VRAM contando caché KV y activaciones; con cuantizaciones GGUF (disponibles en el repositorio Lunati-V1-30B-GGUF) la huella baja de forma sustancial según el nivel elegido, aunque no se publican cifras concretas.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA B200; para inferencia en BF16 se requieren aceleradores con 80 GB o más (H100, A100 80GB, B200) o varias GPU con reparto de dispositivo.
- En GPU de consumo: no cabe en BF16; las versiones GGUF permiten valorar GPU con 24 GB (RTX 4090) u otras configuraciones, siempre que la cuantización elegida quepa en memoria junto con la caché KV, dato no confirmado en la información disponible.
- Opciones de despliegue: vLLM (con `--enable-auto-tool-choice`, `--tool-call-parser muse_glimmer` y `--reasoning-parser muse_glimmer`), librería transformers con `AutoModelForImageTextToText` o `MugenGlimmerForConditionalGeneration` (ejecutando desde una copia local del repositorio), y GGUF mediante el repositorio cuantizado; no se mencionan Ollama ni TGI.
- Latencia y throughput: no disponible. En el runtime Mugen, más allá de la ventana nativa de 1M tokens hay que usar tamaño de lote 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lunati-V1-30B | 29,6B (incluye vision) | 1M en motores estandar; 10M con runtime Mugen | Solo comprobaciones internas: 92,9% flujos de negocio, 96,9% matematicas, 66,7% codigo | Apache 2.0 | Hugging Face, BF16 y GGUF |
| Muse Glimmer 1.5 30B (base) | no disponible | no disponible (el runtime Mugen amplía a 10M) | 76,2% flujos de negocio, 90,6% matematicas, 68,8% codigo en las mismas comprobaciones | no disponible en la información proporcionada | Hugging Face (meta-models/Muse-Glimmer-1.5-30B) |
| Mugen-Muse-Glimmer1.5 | identico al base | 10M con runtime Mugen | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de otros modelos de la misma categoría para ampliar la comparativa.

## Limitaciones y advertencias

- Puede seguir afirmando hechos incorrectos; el autor recomienda verificar las respuestas importantes.
- No se observaron mejoras en código en sus comprobaciones internas (66,7% frente al 68,8% del base).
- El entrenamiento se centró en tareas en inglés con entrada de texto: visión, vídeo y otros idiomas no se entrenaron ni reevaluaron específicamente.
- No se reevaluó el comportamiento de seguridad tras el entrenamiento; deben añadirse salvaguardas adecuadas al caso de uso.
- El autor recomienda revisar las llamadas a herramientas antes de permitir que el modelo actúe sobre un sistema real.
- Las cifras publicadas provienen de conjuntos pequeños y parcialmente usados para seleccionar la instantánea; no hay benchmarks independientes.
- En contexto largo con Mugen, más allá de la ventana nativa de 1M tokens el recuerdo es selectivo y no sin pérdidas: una página no recuperada no atiende. El recall no se ha medido sobre estos pesos.
- El despliegue con Mugen exige copia local del repositorio y tamaño de lote 1 más allá de la ventana nativa.
- El repositorio es autocontenido (pesos BF16 completos, tokenizador, plantilla de chat y configuración) y no necesita adaptador, pero su tamaño de 59,6 GB condiciona el almacenamiento y la memoria disponibles.
- No se especifican condiciones adicionales de uso comercial más allá de la licencia Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deshihito/Lunati-V1-30B
- Versión cuantizada GGUF: https://huggingface.co/deshihito/Lunati-V1-30B-GGUF
- Repositorio GGUF del modelo base Mugen-Muse-Glimmer1.5: https://huggingface.co/deshihito/Mugen-Muse-glimmer1.5-GGUF
- Modelo base Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
