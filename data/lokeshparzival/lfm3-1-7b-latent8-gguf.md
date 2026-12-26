# LokeshParzival/LFM3-1.7B-Latent8-GGUF

## Resumen

LFM3-1.7B-Latent8-GGUF es una variante experimental de un modelo de generacion de texto de 1,7 B de parametros, derivada a su vez de una cuantizacion sin censura de LFM3-1.7B de Liquid AI. La publica el usuario LokeshParzival y se distribuye en formato GGUF, el formato estandar para inferencia con llama.cpp y derivados como Ollama.

El modelo introduce un ajuste fino con 113.056 parametros de adaptador y 3.600 ejemplos sinteticos que modifica las embeddings de entrada, mantiene separada la matriz original de salida y anade una plantilla de prompt con ocho posiciones latentes. El objetivo es sustituir el razonamiento explicito en cadena de pensamiento por un mecanismo de razonamiento latente fijo, inspirado en investigacion publica sobre modelos sin CoT.

Es relevante ahora porque explora una direccion concreta, el razonamiento latente, sobre un modelo pequeno y ejecutable en GPU de consumo (el autor informo de entrenamiento en una RTX 3070), con mejoras medidas en tareas de eleccion de digitos y recuperacion de informacion a cambio de un coste muy bajo en velocidad de decodificacion. Se trata de un prototipo con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de LFM3-1.7B (Liquid AI) con embeddings de entrada modificadas y matriz de salida original separada; no se detalla en la informacion disponible si el modelo base usa atencion hibrida o SSM |
| Parametros totales | 1.990.945.600 (aprox. 1,7 B) segun metadatos del Hub; 113.056 parametros de adaptador para las modificaciones latentes |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; se mencionan cuantizaciones generadas con imatrix (tag "imatrix"), pero no se listan niveles concretos (Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | No disponible (el campo de idiomas del Hub figura como no disponible) |
| Licencia | LFM Open License v1.0 (license_name: lfm-open-license-v1.0; en el Hub aparece como "other"), con limites de uso comercial |
| Formato de pesos | GGUF (safetensors no incluido en el repo); tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de AtomicChat/LFM3-1.7B-Uncensored-GGUF, una cuantizacion GGUF de LFM3-1.7B de Liquid AI. Sobre esa base, el autor aplica un ajuste fino de 113.056 parametros de adaptador entrenado sobre 3.600 ejemplos sinteticos en una RTX 3070. Las modificaciones consisten en unas embeddings de entrada alteradas, una matriz de salida original conservada de forma separada y una plantilla de prompt con ocho posiciones latentes ("Latent8"), pensada para un decodificado latente restringido y fijo. No se especifica el numero exacto de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

El autor describe el trabajo como un prototipo independiente inspirado en investigacion publica sobre modelos sin cadena de pensamiento (no-CoT), y aclara que la arquitectura interna del "Model 7" de Anthropic no es publica. Para el enrutado dinamico y la reproduccion se incluyen en el repositorio los archivos ARCHITECTURE.md y research-code.zip. El modelo incluye una plantilla de chat propietaria y requiere una version de llama.cpp compatible con LFM3.

## Capacidades

- Generacion de texto conversacional en espanol e ingles u otros idiomas segun el modelo base (idiomas no disponibles en la ficha). El tag "conversational" indica formato de chat multi-turno.
- Razonamiento latente fijo mediante ocho posiciones latentes en la plantilla de prompt; el autor compara este modo con el "native thinking" del modelo original a un limite de 1.536 tokens.
- Tareas de eleccion y recuperacion de informacion evaluadas por el autor: eleccion de digito sintetica, tareas tipo grid y lookup, y un subconjunto de ARC-Challenge.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta vision, audio ni otras modalidades.
- Se descarta la mencion a etiquetas think nativas del modelo base: el prototipo emplea decodificado latente restringido en su lugar.

## Casos de uso

- Evaluacion de investigacion sobre razonamiento latente: permite reproducir el experimento (entrenamiento de adaptadores, plantilla Latent8) con research-code.zip y comparar el decodificado latente fijo frente al razonamiento explicito en un modelo de 1,7 B.
- Pruebas de concepto en escritorio con GPU de consumo: al ser un GGUF de 1,3 GB y con capacidad de correr en llama.cpp, sirve para validar plantillas de prompt y cuantificaciones en una RTX 3070 o similar antes de escalar a modelos mayores.
- Prototipos de clasificacion y respuesta corta: las tareas grid y lookup (73 % y 84 % de acierto segun el autor) sugieren su uso como componente para seleccion de opciones o recuperacion de un valor a partir de un contexto dado.
- Generacion de texto conversacional sin filtros de contenido: el linaje "Uncensored" del modelo base lo orienta a usos creativos y exploratorios; debe verificarse la licencia y las responsabilidades legales antes de cualquier despliegue.
- Banco de pruebas de velocidad de decodificacion: el autor reporta una mediania de 234,1 tokens/s en el modo Latent8 frente a 234,9 tokens/s en directo, por lo que sirve para medir la sobrecarga de la plantilla latente en llamadas cortas.
- Ajuste fino de adaptadores sobre una base GGUF pequena: el repo detalla el extremo de entrenamiento (113.056 parametros) como referencia para quien quiera experimentar con adaptaciones similares sobre el modelo base.
- Demos ligeras de endpoints compatibles: el tag "endpoints_compatible" permite servirlo con herramientas tipo Ollama o llama.cpp server en entornos de laboratorio.

## Benchmarks y rendimiento

El autor publica estas mediciones en la model card (no son resultados de terceros):

| Medicion | Original directo | Latent8 fijo |
|---|---:|---:|
| Tokens/s de decodificacion (mediana) | 234,9 | 234,1 |
| Precision sintetica de eleccion de digito (500 items) | 23,8 % | 59,2 % |
| Grid (100) | 8 % | 73 % |
| Lookup (100) | 10 % | 84 % |
| Subconjunto ARC-Challenge (100) | 55 % | 63 % |

Ademas, en 50 tareas emparejadas, el razonamiento nativo con limite de 1.536 tokens obtuvo 49/50 frente a 28/50 del decodificado latente restringido. El autor advierte de que la mejora en ARC es incierta (intervalo de confianza emparejado al 95 % de -1 a +18 puntos porcentuales). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1,3 GB para los pesos en el rango de cuantizacion incluido en el repo (1,3 GB de tamano de repositorio), con margen adicional para la cache KV y el contexto; el valor exacto depende del nivel de cuantizacion, no listado.
- GPU: cabe en cualquier GPU de consumo con 4 GB o mas de VRAM (RTX 3050, RTX 3060, RTX 3070, RTX 4090). El propio autor entrenó los adaptadores en una RTX 3070.
- Opciones de despliegue: llama.cpp (se exige una version compatible con LFM3 y la plantilla de chat incluida), Ollama u otros frontales que carguen GGUF; el tag "endpoints_compatible" indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: 234,1 tokens/s de mediania en decodificacion en comparacion con 234,9 tokens/s del modo directo, segun la medicion del autor (hardware no especificado en detalle salvo la mencione a RTX 3070 para el entrenamiento).
- En CPU no se aportan datos; por el tamano (1,3 GB) el modelo es probablemente ejecutable en CPU con llama.cpp, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Nota |
|---|---|---|---|---|---|
| LFM3-1.7B-Latent8-GGUF | Aprox. 1,7 B (1.990.945.600) | No disponible | LFM Open License v1.0 (limites comerciales) | GGUF en repo de 1,3 GB; 0 descargas, 0 likes | Prototipo con Latent8 |
| AtomicChat/LFM3-1.7B-Uncensored-GGUF | Aprox. 1,7 B (modelo base) | No disponible | LFM Open License v1.0 | GGUF en el Hub | Cuantizacion sin censura del LFM3 base |
| LFM3-1.7B de Liquid AI | Aprox. 1,7 B | No disponible | LFM Open License v1.0 | Hub de Liquid AI | Modelo original |

No hay datos publicados de rendimiento comparable para los modelos de la tabla en la informacion disponible, salvo las mediciones internas del propio prototipo.

## Limitaciones y advertencias

- Es un prototipo experimental y de investigacion: cuenta con 0 descargas y 0 likes y una model card que la describe explicitamente como experimental; no debe considerarse listo para produccion.
- El modo Latent8 fijo empeora el resultado del razonamiento nativo en las 50 tareas emparejadas (28/50 frente a 49/50), por lo que la ventaja del mecanismo latente no es concluyente.
- La mejora en ARC-Challenge tiene un intervalo de confianza que cruza el cero (-1 a +18 puntos), segun el propio autor.
- Herencia de contenido sin censura: el linaje "Uncensored" puede producir respuestas que no cumplen politicas de contenido; requiere filtros o moderacion en aplicaciones publicas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el entrenamiento con 3.600 ejemplos sinteticos y el decodificado latente restringido no garantizan fidelidad en tareas abiertas.
- Licencia LFM Open License v1.0 con limites de uso comercial: hay que revisar LICENSE antes de cualquier uso comercial o redistribucion.
- Contexto e idiomas no documentados: no se puede planificar un despliegue con ventanas largas ni con requisitos de idioma concretos sin validacion previa.
- Dependencia de una version de llama.cpp compatible con LFM3 y de la plantilla de chat incluida; un uso incorrecto de la plantilla invalida el decodificado latente.
- No se documentan soporte de tool calling, agentes ni multimodalidad; no debe usarse en esos escenarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LokeshParzival/LFM3-1.7B-Latent8-GGUF
- Modelo base cuantizado (Uncensored): https://huggingface.co/AtomicChat/LFM3-1.7B-Uncensored-GGUF
- Documentacion incluida en el repositorio: RESEARCH.md (revision de literatura), BENCHMARK.md (informe completo de benchmarks), ARCHITECTURE.md (arquitectura y reproduccion), research-code.zip (codigo de reproduccion) y LICENSE (LFM Open License v1.0).
- Modelo original de Liquid AI: no se proporciona enlace en la informacion disponible.
