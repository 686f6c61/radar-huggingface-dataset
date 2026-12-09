# chenyumo/MoziAier-35B-A3B-MOE

## Resumen

MoziAier-35B-A3B-MOE es una build cuantizada y empaquetada para despliegue local del modelo base Qwen4-35B-A3B de Alibaba Qwen, un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, distribuidos en 256 expertos. La publica el usuario chenyumo bajo la marca MoziAier, y su valor diferencial no esta en los pesos (que son puro post-training quantization, sin entrenamiento adicional) sino en la infraestructura de despliegue: una cuantizacion hibrida por capas guiada por imatrix y una capa de protocolo insertada en la plantilla de chat.

El modelo resuelve el problema de llevar un MoE de clase 35B a una unica GPU de consumo. El archivo principal pesa 24,68 GiB (24,02 GiB de pesos efectivos) y carga con unos 16,5 GiB en VRAM, manteniendo el resto de pesos residentes en memoria del sistema: una tarjeta de 20 GB ejecuta 256K de contexto con holgura, y 500K requiere 24 GB o mas. El base soporta 1M de tokens de forma nativa, con 256K como valor de fabrica.

La capa de protocolo anade un modo de razonamiento en siete dimensiones con clasificacion por complejidad, descomposicion de tareas, recuperacion activa para preguntas sensibles al tiempo y autocorreccion en bucle. Incluye proyector de vision y cobertura multilingue heredada del base. La licencia declarada es "other", aunque el autor afirma que es libre para uso comercial por herencia de la Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4B segun safetensors); la model card declara 35B totales / 3B activos |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M nativo en el base; 256K por defecto de fabrica; 500K medido con 32 GB combinados |
| Tipos de cuantizacion | Cuantizacion hibrida por capas (MoziSmartBit) guiada por imatrix; GGUF |
| Idiomas soportados | Ingles y chino (declarados); cobertura multilingue adicional heredada del base, no evaluada por el autor |
| Licencia | other (el autor afirma uso comercial libre por herencia de Apache-2.0 del base) |
| Formato de pesos | GGUF (libreria llama-cpp); repo de 104,7 GB con safetensors de referencia |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos, 35B parametros totales y 3B activos por token, lo que permite un coste de computo por token propio de un modelo mucho mas pequeno. Sobre esa base, MoziAier aplica unicamente post-training quantization (PTQ): no hay entrenamiento adicional ni ajuste fino. La innovacion esta en la cuantizacion hibrida por capas, que asigna distinta precision a tensores segun su sensibilidad, calibrada con imatrix, y en el reparto de pesos entre VRAM y memoria del sistema para que el modelo quepa en tarjetas de 20-24 GB.

La segunda pieza propia es una capa de protocolo escrita en la plantilla de chat, no en los pesos. Define un modo de razonamiento en siete dimensiones (entender la intencion, recuperar informacion, optimizar la tarea, gestionar el proceso, planificar recursos, evaluar impacto y riesgo, y verificacion cruzada) con clasificacion por complejidad: preguntas simples reciben una dimension y respuesta directa, las analiticas expanden a 3-5 dimensiones y las complejas usan las siete. Incluye descomposicion de tareas multicomponente, recuperacion activa (el modelo declara intencion de busqueda y genera una consulta en lugar de responder con datos de entrenamiento) y un bucle de autocorreccion "ejecutar, evaluar, ajustar, verificar". El autor reporta un 92% en su propio conjunto de 120 preguntas de protocolo. El modelo integra decodificacion especulativa MTP activada por defecto dentro del GGUF principal.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto muy largo (256K por defecto, hasta 1M nativo).
- Razonamiento estructurado en siete dimensiones con clasificacion automatica de complejidad.
- Descomposicion de tareas complejas en pasos ejecutables antes de empezar.
- Recuperacion activa: declara intencion de busqueda y genera consultas para preguntas sensibles al tiempo.
- Autocorreccion en bucle con marcador de finalizacion por ronda.
- Vision: pipeline image-text-to-text con proyector de vision incluido.
- Decodificacion especulativa MTP integrada y activa por defecto.
- Capacidades multilingues heredadas del base (ingles y chino declarados; cobertura adicional no evaluada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte explicito de agentes multi-paso: no disponible como caracteristica declarada, aunque el bucle de autocorreccion y la descomposicion de tareas son afines.

## Casos de uso

- Analisis de documentos largos en local: con 256K de contexto por defecto en una GPU de 20 GB, se pueden procesar contratos, informes o bases de codigo extensas sin fragmentar ni recurrir a la nube.
- Asistencia tecnica con contexto acumulado: conversaciones multi-turno largas donde el historial completo cabe en la ventana, manteniendo coherencia sin resumen intermedio.
- Tareas de investigacion con datos recientes: la recuperacion activa hace que el modelo declare que necesita informacion actual y emita una consulta, lo que encaja en pipelines con busqueda web o RAG conectado.
- Descomposicion de proyectos complejos: planificacion de tareas multicomponente o entre sistemas, donde el modo de siete dimensiones y el bucle de verificacion producen planes por etapas en lugar de un plan vago.
- Procesamiento de imagenes y texto combinados: el proyector de vision permite extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en el mismo flujo local.
- Despliegue en hardware de consumo para equipos pequenos: un unico equipo con GPU de 20-24 GB sirve un modelo de clase 35B con cuantizacion hibrida, sin coste de API ni dependencia de proveedor.
- Prototipado de agentes con protocolo predefinido: equipos que necesitan un formato listo de identidad, tipado de tarea, bucle y declaracion de recuperacion sin construirlo desde cero, gracias a la plantilla embebida en el GGUF.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Protocolo propio (120 preguntas) | 92% |
| VRAM a 256K | 16,49-16,64 GiB |
| VRAM instantanea a 512K | 17,99 GiB (asignacion verificada, sin prueba de saturacion) |
| VRAM pico a 500K (cold start, 509.740 tokens inyectados) | 22,65 GiB |
| Decodificacion a 256K (tier 20 GB) | ~100 t/s |
| Decodificacion a 500K (tier 24 GB) | 60,18 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 16,5 GiB para 256K de contexto; 18 GiB a 512K; 22,65 GiB de pico medido a 500K.
- El archivo principal pesa 24,68 GiB (24,02 GiB de pesos efectivos); unos 11,5 GiB de pesos residen en memoria del sistema, no en VRAM.
- GPU de 20 GB: ejecuta 256K con comodidad (recomendado por el autor, ~100 t/s de decodificacion).
- GPU de 24 GB o mas: necesaria para 500K (pico medido de 22,65 GiB, 60,18 t/s).
- 32 GB combinados de VRAM y RAM del sistema alcanzan 500K-1M (1M es el techo nativo, no probado).
- Cabe en GPU de consumo de 20-24 GB; el autor no especifica modelos concretos de tarjeta.
- Despliegue: llama.cpp (libreria declarada), con compatibilidad de endpoints indicada en los tags; vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- La asignacion de VRAM es adaptativa y automatica, con desbordamiento de pesos y cache KV a memoria del sistema; no requiere ajuste manual.
- Latencia: no disponible; solo se publican cifras de throughput de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| MoziAier-35B-A3B-MOE | 35B (56,4B en safetensors) | 3B | 256K por defecto, 1M nativo | other (uso comercial segun autor) | GGUF |
| Qwen4-35B-A3B (base) | 35B | 3B | 1M nativo | Apache-2.0 | safetensors |
| Alternativas MoE de clase 30-40B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa mas relevante es con el propio base Qwen4-35B-A3B: mismos pesos en esencia, pero el base requiere cuantizacion manual y no incluye la capa de protocolo ni el reparto hibrido VRAM/RAM. No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia declarada es "other"; aunque el autor afirma uso comercial libre por herencia de Apache-2.0 del base, conviene verificar los terminos reales antes de integrarlo en produccion.
- Los pesos son puro PTQ: el comportamiento del protocolo depende de la plantilla de chat, no del modelo. Un cliente que no respete la plantilla pierde las capacidades de razonamiento tipado, recuperacion y bucle.
- El 92% del conjunto de protocolo es una evaluacion propia del autor sobre 120 preguntas, no un benchmark independiente.
- El rendimiento a 1M de tokens es el techo nativo declarado y no ha sido probado; 500K solo se midio en cold start con inyeccion de tokens, sin prueba de saturacion a 512K.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la recuperacion activa mitiga parcialmente preguntas sensibles al tiempo, pero no sustituye a una verificacion externa.
- Idiomas: solo ingles y chino estan declarados y evaluados por el autor; la cobertura multilingue adicional del base no se ha evaluado y puede degradarse con la cuantizacion.
- La cuantizacion hibrida introduce perdida de precision no cuantificada frente al base en safetensors; no hay comparativa de calidad publicada.
- El reparto de pesos a memoria del sistema implica que el rendimiento depende del ancho de banda de RAM y del estado de la maquina; cargas concurrentes pueden degradar el throughput.
- Soporte de tool calling y de agentes multi-paso no esta documentado de forma explicita; validar antes de disenar pipelines que dependan de ello.

## Enlaces

- Hugging Face: https://huggingface.co/chenyumo/MoziAier-35B-A3B-MOE
- Model card en espanol referenciada: V4.0/README.es.md (dentro del repositorio)
- Model card en chino: README.zh.md (dentro del repositorio)
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.
