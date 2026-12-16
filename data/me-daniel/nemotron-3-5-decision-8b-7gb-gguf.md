# Me-Daniel/Nemotron-3.5-Decision-8B-7GB-GGUF

## Resumen

Nemotron-3.5-Decision-8B-7GB-GGUF es una cuantización comunitaria en formato GGUF del modelo NVIDIA Nemotron-3.5-Decision-8B-BF16, publicada por el usuario Me-Daniel. No es una versión oficial de NVIDIA, sino una conversión optimizada para llama.cpp que reduce el peso original a 7,0 GB manteniendo una fidelidad muy alta respecto al modelo BF16 de referencia.

El modelo base es un "decision model" de 8.489.553.920 parámetros (aproximadamente 8,5 mil millones) diseñado para tomar decisiones acotadas en el contexto de agentes: lee evidencia y una pregunta, y devuelve probabilidades sobre opciones (una elección entre alternativas, una probabilidad sí/no o una valoración) en un único forward pass, sin generar texto. Es relevante porque permite enrutar peticiones entre modelos o herramientas, validar acciones propuestas y hacer triaje con un modelo pequeño que cabe en equipos de consumo (Mac de 16 GB o GPU de 12 GB).

La cuantización emplea una matriz de importancia (imatrix) construida con lecturas de decisión y una disposición mixta: capas a 6 bits, claves y valores de atención a 8 bits y embedding de tokens a 5 bits. Según el autor, su divergencia KL media frente a BF16 es la mitad que la de un Q6_K estándar del mismo tamaño y catorce veces menor que la de los pesos NVFP4 oficiales de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención bidireccional en una pasada y token de lectura final (decision model; detalles de capas no disponibles) |
| Parametros totales | 8.489.553.920 (8,5 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF DMix: capas a 6 bits (Q6_K), claves y valores de atención a 8 bits, embedding de tokens a 5 bits (Q5_K); archivo de 7,0 GB |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp); archivo `Nemotron-3.5-Decision-8B-7.0G-DMix-Q6_K.gguf` |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-3.5-Decision-8B-BF16, es un modelo de decisión de 34 capas según la model card. La entrada (estado y pregunta) se lee en ambos sentidos en una sola pasada y termina en un token de lectura; la salida es una probabilidad por opción. No genera texto libre: está especializado en clasificación y decisión acotada (elección entre opciones, sí/no o valoración en escala).

La cuantización comunitaria se construyó en tres pasos: (1) una matriz de importancia a partir de 790 peticiones de decisión de benchmarks no usados para la evaluación, renderizadas con la plantilla de decisión propia del modelo; (2) una tabla de sensibilidad que determinó bajar las claves y valores de atención solo hasta 8 bits (moverlos movía las salidas unas 10 veces más por byte ahorrado que bajar las capas feed-forward), con el embedding de tokens en Q5_K y el resto, incluida la cabeza de salida, en Q6_K; y (3) herramientas estándar de llama.cpp (`llama-quantize`), sin parches. El autor indica que el modelo base BF16 GGUF coincide con el código de Transformers de NVIDIA (KL media 0,0002, misma respuesta en 20 de 20 comprobaciones).

## Capacidades

- Decisión acotada con probabilidades por opción: elección entre alternativas, probabilidad sí/no y valoración en escala (por ejemplo, 5 niveles).
- Clasificación de intenciones (evaluado en CLINC150 con 151 intenciones) y clasificación de texto (SST-2).
- Enrutamiento de peticiones a modelos o herramientas y comprobación de acciones propuestas en agentes.
- Tarea de uso de herramientas (evaluado en When2Call como elección de acción de tool use).
- Razonamiento de opción múltiple (ARC-Challenge, ANLI, MMLU-Pro en el conjunto de selección de layout).
- Salida sin texto generado: devuelve probabilidades en un único forward pass, lo que reduce latencia y coste frente a modelos generativos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en sistemas multi-modelo: el modelo recibe el estado de la conversación y la pregunta, y devuelve la probabilidad de cada destino (modelo o herramienta). Su salida probabilística permite fijar umbrales de confianza y derivar a un modelo mayor solo cuando la certeza es baja.
- Validación de acciones de agentes: antes de ejecutar una acción propuesta (llamada a herramienta, escritura, envío), el modelo evalúa la probabilidad de que sea correcta o segura, funcionando como filtro previo en pipelines agénticos.
- Triaje de tickets y solicitudes: con CLINC150 (151 intenciones) como referencia, puede clasificar la intención de una petición entrante y asignarla a una cola o equipo en una sola pasada, sin generar texto.
- Moderación y comprobaciones binarias: la salida sí/no (evaluada en SST-2) permite construir clasificadores de aprobación/rechazo rápidos y de baja latencia en flujos de producción.
- Valoración automática de reseñas o feedback: la salida de rating en 5 niveles (evaluada en Amazon reviews) permite puntuar opiniones de usuarios de forma consistente y calibrada.
- Despliegue en equipos de consumo: al ocupar 7,0 GB, cabe en Mac de 16 GB y GPU de 12 GB, lo que permite ejecutar decisiones locales en estaciones de trabajo sin GPU de datacenter, por ejemplo en prototipos de agentes o entornos con requisitos de privacidad.
- Selección de herramienta en asistentes con muchas herramientas: la tarea When2Call mide la elección de acción de tool use; el modelo puede decidir si llamar a una herramienta y cuál, antes de que un modelo generativo redacte la respuesta.

## Benchmarks y rendimiento

Datos de la model card: KL media a BF16 sobre las probabilidades por opción, 80 lecturas retenidas por benchmark (menor es mejor). Se compara con un Q6_K estándar de dbirks (7,0 GB) y con los pesos NVFP4 oficiales de NVIDIA convertidos a GGUF (7,1 GB).

| Benchmark | Tipo de tarea | Este DMix 7,0 GB | Q6_K (dbirks) 7,0 GB | NVFP4 oficial 7,1 GB |
|---|---|---|---|---|
| ARC-Challenge | elección, 4 opciones | 0,00002 | 0,00003 | 0,0014 |
| ANLI | elección, 3 opciones | 0,0009 | 0,0019 | 0,0095 |
| CLINC150 | elección, 151 intenciones | 0,0009 | 0,0019 | 0,0166 |
| When2Call | elección, acción de tool use | 0,0002 | 0,0007 | 0,0033 |
| Amazon reviews | rating, 5 niveles | 0,0005 | 0,0004 | 0,0040 |
| SST-2 | sí/no | 0,0001 | 0,0002 | 0,0018 |
| Global | | 0,0004 | 0,0009 | 0,0061 |
| Misma respuesta que BF16 | | 479/480 | 479/480 | 471/480 |
| Precisión (BF16: 79,8 %) | | 79,8 % | 80,0 % | 79,4 % |

Frente al Q6_K estándar, la KL media es 0,50 veces la suya (intervalo del 95 %: 0,35–0,75); frente al NVFP4 oficial, 0,071 veces (0,054–0,093). La calibración de confianza no se desplaza: temperatura ajustada 1,008 (elección), 1,015 (sí/no) y 1,002 (rating); la confianza en la respuesta elegida cambia +0,04 puntos de media (máximo 8 puntos en una lectura, frente a 27 del NVFP4); Brier score 0,330 frente a 0,329 de BF16. La evaluación se hizo con el endpoint `/v1/systemone` de llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: archivo de 7,0 GB; en GPU ocupa unos 70 MB más (1 %) que un Q6_K estándar por las claves y valores a 8 bits, ya que llama.cpp mantiene el embedding de tokens en memoria de CPU.
- GPU recomendadas: el autor indica que está pensado para GPU de 12 GB y Mac de 16 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en GPU con al menos 12 GB de VRAM según el autor.
- Opciones de despliegue: llama.cpp (requiere una build que incluya el PR #33620, según la model card); etiqueta `endpoints_compatible` en el Hub. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL media a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este DMix 7,0 GB (Me-Daniel) | 8,5 B | no disponible | 0,0004 | openmdw-1.1 | GGUF, llama.cpp |
| Q6_K de dbirks | 8,5 B (base) | no disponible | 0,0009 | openmdw-1.1 (base) | GGUF, llama.cpp |
| NVFP4 oficial de NVIDIA (GGUF de parasite6) | 8,5 B (base) | no disponible | 0,0061 | openmdw-1.1 | GGUF, llama.cpp |
| Q6_K de prithivMLmods | 8,5 B (base) | no disponible | no disponible (mismo tamaño y construcción que el estándar) | openmdw-1.1 (base) | GGUF, llama.cpp |

Todos los comparables son cuantizaciones del mismo modelo base NVIDIA-Nemotron-3.5-Decision-8B-BF16; no se dispone de información sobre modelos de decisión alternativos de otros fabricantes.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no una publicación de NVIDIA; el autor lo indica explícitamente.
- El modelo devuelve probabilidades por opción y no genera texto: no sirve para tareas generativas, solo para decisión y clasificación acotada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual (no genera texto), pero las probabilidades pueden estar mal calibradas en dominios fuera de los evaluados; la model card solo verifica la calibración en los benchmarks citados.
- Longitud de contexto e idiomas soportados: no disponibles; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: openmdw-1.1; conviene revisar los términos completos en el enlace de licencia antes de uso comercial.
- Requiere una build de llama.cpp con el PR #33620; versiones anteriores pueden no cargar el archivo correctamente.
- Los benchmarks de evaluación son conjuntos retenidos de decisión (ARC-Challenge, ANLI, CLINC150, When2Call, Amazon reviews, SST-2); el rendimiento en otras tareas de decisión no está verificado.
- El autor indica que hay archivos más pequeños "en preparación"; solo está publicado el de 7,0 GB.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Me-Daniel/Nemotron-3.5-Decision-8B-7GB-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- PR de llama.cpp #33620: no se incluye URL en la información disponible (referenciado en la model card)
