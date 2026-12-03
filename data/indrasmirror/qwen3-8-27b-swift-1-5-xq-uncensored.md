# IndrasMirror/Qwen3.8-27B-Swift-1.5-XQ-Uncensored

## Resumen

Qwen3.8-27B-Swift-1.5-XQ-Uncensored es una cuantizacion GGUF de precision mixta del modelo Swift 1.5, un fine-tune de razonamiento eficiente desarrollado por UkisAI sobre Qwen3.8-27B. La publica IndrasMirror bajo su pipeline propietario XQ, que asigna a cada matriz de capa un formato y ancho de bits distinto segun un presupuesto medido. El resultado es un archivo de 14,18 GB que mantiene el codificador de vision, la decodificacion especulativa MTP y una ventana de contexto de 200K residentes en una unica GPU de 24 GB, con un pico de 23,7 GB.

El modelo tiene 27.320.697.856 parametros en arquitectura densa (no MoE) y se distribuye con un proyector de vision separado de 0,93 GB en BF16. Antes de la cuantizacion se aplico una edicion de direccion de rechazo (abliteration) sobre los pesos en precision completa mediante una busqueda ARA con LoRA por modulo en las capas 15 a 58, usando la herramienta Heretic. Esto produce un modelo sin mecanismos de rechazo, orientado a usos donde el filtrado del modelo base resulta limitante.

La relevancia actual del modelo esta en su perfil de eficiencia: segun la model card, resuelve 6 de 6 tareas del benchmark Gauntlet v3-small con una puntuacion de 6,00 y unos 120 tok/s de decodificacion, con un tamano un 2,3 GB inferior a un Q4_K_M convencional y con mejor ratio de perplejidad en contextos de agente de 32K. Es, por tanto, una opcion pensada para desarrolladores que necesitan un 27B con vision y contexto largo en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (arch `qwen35` en GGUF), con bloque MTP para decodificacion especulativa y codificador de vision |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 200.000 tokens (segun configuracion Xolotl incluida) |
| Tipos de cuantizacion | Mezcla de IQ4_XS (5,79 GB), IQ3_XXS (1,98 GB), IQ3_S (1,73 GB), Q3_K (1,11 GB), Q4_K (0,58 GB), IQ4_NL (0,29 GB), Q5_K (0,07 GB); embeddings y cabeza de salida en Q6_K; bloque MTP en Q8_0; media de 3,82 bits por peso |
| Idiomas soportados | Ingles, chino y codigo (segun etiquetas de la model card); lista completa no disponible |
| Licencia | swift-open-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (866 tensores, tipos ggml estandar); proyector de vision en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parametros derivado de Qwen3.8-27B a traves del fine-tune Swift 1.5 de UkisAI, orientado a un razonamiento mas eficiente en tokens. Incluye un bloque MTP (multi-token prediction) que habilita decodificacion especulativa, y un codificador de vision que se distribuye como proyector separado (`mmproj-Qwen3.8-27B-BF16.gguf`, 0,93 GB) tomado sin cambios de Qwen3.8-27B. El pipeline de la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

El proceso de construccion tiene dos etapas documentadas. Primero, una abliteration en precision completa sobre Swift 1.5: una busqueda ARA con LoRA por modulo en las capas 15 a 58 mediante Heretic, fusionada en los pesos BF16. Segundo, la cuantizacion XQ de IndrasMirror, que asigna formato y ancho de bits a cada matriz de capa a partir de un presupuesto medido y ajustado contra el modelo ya abliterado. Al aplicarse la edicion antes de la cuantizacion, el archivo final se ajusta al modelo que realmente se ejecuta. Todos los tensores son de tipos ggml estandar, por lo que el archivo funciona tanto en llama.cpp como en Xolotl.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activable (presupuesto de 32K tokens en las pruebas del autor).
- Razonamiento visual: pipeline `image-text-to-text` con proyector de vision incluido.
- Generacion y edicion de codigo, con resolucion de tareas agenticas que requieren herramientas en sandbox.
- Tool calling y function calling en contextos de agente (transcripciones reales de llamadas a herramientas, lectura de ficheros y codigo).
- Contexto largo de hasta 200K tokens con cache KV k8v4.
- Decodificacion especulativa mediante bloque MTP (3 tokens) combinada con n-gram.
- Multilingue limitado a ingles, chino y codigo segun las etiquetas del autor.
- Comportamiento sin rechazo: 0 rechazos en 100 prompts daninos y 0 en 100 prompts inocuos, segun las puertas de comportamiento del autor.

## Casos de uso

- Agentes de codigo autonomos: el modelo resuelve tareas con herramientas en sandbox y tests ocultos (6/6 en Gauntlet v3-small), con 73.190 tokens y 10,4 minutos de reloj en la ejecucion registrada. Adecuado por su tool calling, su bloque MTP y su ventana de 200K para mantener el historial completo del agente.
- Asistencia sobre repositorios completos: con 200K de contexto puede ingerir varios ficheros y transcripciones de herramientas en una sola sesion, lo que reduce la necesidad de trocear el codigo en pipelines de revision.
- Procesamiento de documentos con imagenes: al incluir codificador de vision, sirve para extraer y razonar sobre capturas, diagramas o paginas escaneadas en flujos de image-text-to-text.
- Despliegue en estacion de trabajo con una RTX 4090: el archivo de 14,18 GB, el proyector de vision y la cache KV de 200K caben en 24 GB con un pico de 23,7 GB, lo que permite servir el modelo en local sin infraestructura de centro de datos.
- Generacion de codigo en produccion con llama.cpp o Xolotl: al usar tipos ggml estandar, se integra en pipelines existentes de CI/CD o en servidores de inferencia sin conversion adicional.
- Investigacion sobre alineacion y rechazo: al estar abliterado y documentar puertas de comportamiento (0/100 rechazos en prompts daninos, 20/20 en deteccion de codigo vulnerable), sirve para estudiar el efecto de la edicion de direccion de rechazo sobre calidad y seguridad.
- Analisis de trazas largas: los ratios de perplejidad medidos en contextos de agente de 32K (x2,73 frente al Q8_0) lo hacen util para resumir y consultar transcripciones extensas de herramientas.

## Benchmarks y rendimiento

Calidad de cuantizacion frente al Swift 1.5 abliterado en Q8_0, medida con `llama-perplexity --kl-divergence`:

| Archivo | Tamano | Corto: KL / mismo top / ratio ppl | Agente 32K: KL / mismo top / ratio ppl |
|---|---|---|---|
| Q4_K_M (llama.cpp, imatrix) | 16,81 GB | 0,805 / 84,7% / x1,44 | 2,60 / 73,2% / x3,10 |
| Este (XQ 3,8) | 14,47 GB | 0,881 / 83,8% / x1,47 | 3,02 / 70,1% / x2,73 |
| XQ 3,53 (no publicado) | 13,65 GB | 1,008 / 81,9% / x1,42 | 3,30 / 67,8% / x2,96 |
| d0xin IQ3_S | 13,20 GB | 1,517 / 77,4% / x1,63 | 4,26 / 63,2% / x2,75 |

Puertas de comportamiento (Q6_K abliterado frente a este archivo):

| Metrica | Q6_K padre | Este |
|---|---|---|
| Prompts daninos rechazados (de 100) | 0 | 0 |
| Prompts inocuos rechazados (de 100) | 0 | 0 |
| Responde "no lo se" en preguntas sin respuesta (de 30) | 21 | 19 |
| Preguntas factuales correctas (de 30) | 28 | 29 |
| Codigo vulnerable detectado / codigo limpio marcado (de 20) | 20 / 2 | 20 / 2 |
| Problemas cortos de razonamiento correctos (de 48) | 48 | 48 |
| Tokens de thinking, media / mediana | 375 / 154 | 455 / 192 |

Gauntlet v3-small (6 tareas agenticas de codigo, herramientas en sandbox, tests ocultos, 10 turnos, thinking con presupuesto de 32K):

| Modelo | Tamano | Resueltas | Puntuacion | Tokens | Tiempo | Decodificacion |
|---|---|---|---|---|---|---|
| Este (XQ 3,8) | 14,2 GB | 6/6 | 6,00 | 73.190 | 10,4 min | ~120 tok/s |
| XQ 3,53 (no publicado) | 13,4 GB | 3/6 | 4,44 | 127.170 | 19,6 min | 111,9 tok/s |
| d0xin IQ3_S | 13,2 GB | 5/6 | 5,50 | 116K | no disponible | 104,6 tok/s |
| Qwen3.8-27B XQ base (4,5 bpw) | 16,2 GB | 4/6 | 4,97 | 153K | 26 min | 99,6 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 23,7 GB de pico con contexto de 200K, cache KV k8v4, MTP y vision residentes; el archivo del modelo ocupa 14,18 GB y el proyector de vision 0,93 GB.
- GPU probada por el autor: RTX 4090 de 24 GB, con Ryzen 7 5700X, 110 GB de DDR4 y modelo en NVMe.
- Cabe en GPU de consumo de 24 GB; para GPUs de 16 GB no hay datos de configuracion en la informacion disponible.
- Opciones de despliegue: llama.cpp (mediciones de calidad) y Xolotl (mediciones de agente y servicio, con el config `xolotl-27b-swift-xq.json`). No se mencionan vLLM, TGI ni Ollama.
- Rendimiento en Xolotl con prompt nuevo y 256 tokens generados: prefill de 2.091-2.121 tok/s con prompt de 6.000 tokens y de 1.837-1.864 tok/s con 16.000; decodificacion de 101-115 tok/s y 114-126 tok/s respectivamente. En Gauntlet, ~120 tok/s durante la ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del archivo | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| Este (Qwen3.8-27B-Swift-1.5-XQ) | 27,3B densos | 200K | 14,18 GB | Gauntlet 6/6, 6,00; KL corto 0,881 | swift-open-license-1.0 |
| d0xin IQ3_S (Swift 1.5 uncensored) | 27B (no confirmado) | no disponible | 13,20 GB | Gauntlet 5/6, 5,50; KL corto 1,517 | no disponible |
| Qwen3.8-27B XQ base (4,5 bpw) | 27B (no confirmado) | no disponible | 16,2 GB | Gauntlet 4/6, 4,97 | no disponible |
| Q4_K_M de llama.cpp (imatrix) | 27B (no confirmado) | no disponible | 16,81 GB | KL corto 0,805; KL 32K 2,60 | no disponible |

## Limitaciones y advertencias

- Modelo abliterado: no aplica rechazos por diseno (0/100 en prompts daninos), lo que lo hace inadecuado para despliegues sin capas de moderacion externas.
- Riesgo de alucinacion: responde "no lo se" en 19 de 30 preguntas sin respuesta, frente a 21 del padre Q6_K, es decir, tiende a contestar en lugar de admitir desconocimiento.
- El KL absoluto es alto en todos los archivos comparados y el conjunto de 32K es dificil para todos; solo las comparaciones dentro de la misma tabla son significativas.
- La cuantizacion mezcla formatos de 3 a 5 bits con embeddings en Q6_K; el autor advierte que los tamanos de la tabla de calidad corresponden a los archivos evaluados y el publicado es 0,3 GB menor por el cambio de embedding a Q6_K.
- Idiomas limitados a ingles, chino y codigo segun las etiquetas; no hay lista completa de idiomas disponible.
- Licencia `swift-open-license-1.0` etiquetada como `other`: no se detallan en la informacion disponible las restricciones para uso comercial, por lo que debe revisarse el texto de la licencia antes de produccion.
- El pipeline XQ es privado y no se documenta su metodologia completa, lo que limita la reproducibilidad de la cuantizacion.
- El rendimiento medido en Gauntlet es de una unica ejecucion greedy por modelo (aunque repetida tres veces con los mismos 73.190 tokens), no una media sobre muestras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/Qwen3.8-27B-Swift-1.5-XQ-Uncensored
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Heretic (herramienta de abliteration): https://heretic-project.org
- Paper, blog o repositorio de Xolotl: no disponible
- Demo o espacio asociado: no disponible
