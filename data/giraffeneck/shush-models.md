# giraffeneck/shush-models

## Resumen

Shush-models es un repositorio de modelos de lenguaje especializados en la limpieza de transcripciones de dictado, desarrollado por el usuario giraffeneck. Contiene cuatro variantes denominadas Trill 1.0, Hum 1.0, Hum 1.1 y Hum 1.3, todas ellas ajustadas mediante LoRA sobre dos modelos base: Qwen3 1.7B (para Trill 1.0) y Gemma 4 E2B (para la familia Hum). El problema que resuelven es concreto: tomar el texto en bruto producido por un modelo de reconocimiento automatico del habla (ASR), con muletillas, falsos arranques y correcciones, y devolver una transcripcion limpia y legible.

El repositorio forma parte de Shush, una aplicacion de dictado de codigo abierto para Windows que ejecuta un pipeline local en tres fases: transcripcion de audio, limpieza del texto y aplicacion de reglas de formato segun la ventana activa. Los modelos se distribuyen unicamente en formato GGUF cuantizado a Q4_K_M para su uso con llama.cpp. Su relevancia actual radica en que ofrecen una solucion ligera (1.11 GB para Trill 1.0 y 3.42 GB para los modelos Hum) que cabe en GPU de consumo y procesa dictados de 40 palabras en decenas de milisegundos.

La informacion disponible no detalla la longitud de contexto, el numero exacto de parametros de los modelos base ni la composicion completa del dataset de entrenamiento, por lo que esos datos se marcan como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste LoRA (rank 64, alpha 128, dropout 0.05, todas las capas lineales) sobre modelos base Qwen3 1.7B y Gemma 4 E2B |
| Parametros totales | No disponible (el autor indica que el recuento del Hub no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles, espanol, italiano, portugues, frances y aleman |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Variantes por modelo:

| Modelo | Modelo base | Fecha de publicacion | Pares de entrenamiento | Tamano | Cambios respecto a la version anterior |
|---|---|---|---|---|---|
| Trill 1.0 | Qwen3 1.7B | 2026-12-03 | 27.639 | 1,11 GB | Primera version |
| Hum 1.0 | Gemma 4 E2B | 2026-12-03 | 30.061 | 3,42 GB | Primera version sobre Gemma 4 E2B |
| Hum 1.1 | Gemma 4 E2B | 2026-12-18 | 33.648 | 3,42 GB | Saludos y despedidas, parrafos, listas |
| Hum 1.3 | Gemma 4 E2B | 2026-12-23 | 43.868 | 3,42 GB | Tres niveles de limpieza, listas solo cuando se dictan o en nivel Strong, emoji hablado dejado como palabras |

## Arquitectura y entrenamiento

Cada modelo es un ajuste fino por LoRA (rank 64, alpha 128, dropout 0.05, aplicado a todas las capas lineales) entrenado durante 2 epocas con una tasa de aprendizaje de 2e-4. Tras el entrenamiento, los adaptadores se fusionan con el modelo base, se convierten a GGUF y se cuantizan a Q4_K_M con llama.cpp. Los modelos base son Qwen3 1.7B para Trill y Gemma 4 E2B (una variante de 2B de la familia Gemma 4) para la linea Hum.

El conjunto de entrenamiento es completamente sintetico. Se partio de dictados guionizados con muletillas, falsos arranques y autocorrecciones, se convirtieron a voz sintetica, se degradaron las senales y se transcribieron con modelos de reconocimiento de voz. Cada transcripcion resultante se emparejo con el texto limpio previsto como referencia. No se mencionan datos sobre el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El modelo Hum 1.3 introdujo un cambio adicional: entreno al modelo para reconocer tres niveles de limpieza seleccionados mediante el prompt de sistema (Light, Standard y Strong), lo que permite controlar la agresividad de la correccion.

## Capacidades

- Limpieza de transcripciones de voz: elimina muletillas, repeticiones, falsos arranques y palabras redundantes de un dictado para producir texto legible.
- Correccion de errores de reconocimiento automatico del habla: reduce el numero de palabras erroneas por cada 100, de 18,2 a 1,4-2,0 en voz generada y de 25,7 a 6,1-6,5 en voz real.
- Control del nivel de limpieza: el modelo Hum 1.3 acepta tres niveles (Light, Standard, Strong) mediante el prompt de sistema; el nivel Strong convierte enumeraciones dictadas en listas.
- Gestion de formato de salida: inclusión de parrafos, listas y separacion de saludos y despedidas en lineas propias (introducido en Hum 1.1).
- Tratamiento de emoji hablado: Hum 1.3 deja las palabras "thumbs up emoji" en texto plano en lugar de insertar el caracter emoji, lo que permite a la aplicacion Shush decidir el formato final segun la ventana activa.
- Multilingue: entrenado para ingles, espanol, italiano, portugues, frances y aleman.
- Integracion con llama.cpp: pensado para ejecutarse localmente con GGUF y soporta ejecucion con aceleracion CUDA, Vulkan o solo CPU.

## Casos de uso

- Aplicacion de dictado integrada en el escritorio: Shush-models es el componente de limpieza del pipeline de la aplicacion Shush. Como procesa 40 palabras en 53-96 ms en GPU CUDA (RTX 5090, RTX 4090, A40) y en ~1 segundo solo CPU, permite escribir correos, notas o mensajes mediante voz en tiempo real sin salir del equipo.
- Correccion de transcripciones de reuniones o entrevistas: un flujo de trabajo puede combinar un modelo ASR y un modelo Hum 1.1 o 1.3 para convertir transcripciones literales con muletillas en actas limpias y estructuradas, con parrafos y listas cuando se dictan enumeraciones.
- Redaccion de correos y mensajes profesionales: el formato de saludos y despedidas en lineas propias (Hum 1.1/1.3) y la seleccion de nivel Standard o Strong encajan con la redaccion de emails. La aplicacion ajusta en una fase posterior reglas especificas segun la ventana activa.
- Entrada de voz en entornos de accesibilidad: el modelo de 1,11 GB (Trill 1.0) o los de 3,42 GB (Hum) pueden ejecutarse en equipos sin GPU dedicada (solo CPU, ~1 s por dictado de 40 palabras), lo que permite dictar a usuarios con movilidad reducida sin depender de servicios en la nube.
- Normalizacion de notas de campo o registros de voz en movil o portatil: dictados de 10 palabras se procesan en 11-20 ms en CUDA, lo que hace viables inscripciones rapidas y frecuentes durante trabajo de campo, con la limpieza en el propio dispositivo.
- Investigacion en post-procesado de ASR: el repositorio documenta parejas de entrenamiento (27.639-43.868), tasas de error y comparativas por habilidad entre versiones, lo que lo convierte en una referencia reproducible para quienes trabajan en limpieza de transcripciones sinteticas o entrenamiento con datos generados.
- Preprocesado de texto para asistentes de IA: el formato Hum 1.3 mantiene los emoji hablados como palabras, lo que permite usarlo como entrada de un asistente que decida despues si inserta el emoji, lo describe o lo elimina segun el contexto.

## Benchmarks y rendimiento

Los datos publicados se centran en exactitud de palabras (palabras erroneas por cada 100) y tasa de transcripciones completamente correctas por habilidad, mas pruebas de integracion con la aplicacion Shush.

Palabras erroneas por cada 100:

| Condicion | Sin limpieza | Trill 1.0 | Hum 1.0 | Hum 1.1 | Hum 1.3 |
|---|---|---|---|---|---|
| Voz generada | 18,2 | 2,0 | 1,8 | 1,4 | 1,7 |
| Voz real | 25,7 | 9,0 | 6,1 | 6,3 | 6,5 |

Porcentaje de transcripciones con todas las palabras correctas (agregado de ocho habilidades):

| Condicion | Sin limpieza | Gemma sin ajustar | Trill 1.0 | Hum 1.0 | Hum 1.1 | Hum 1.3 |
|---|---|---|---|---|---|---|
| Exactitud total (%) | 28 | 56 | 84 | 87 | 89 | 86 |

Acierto por nivel de limpieza (sobre 209 dictados; se exige coincidencia de palabras y maquetacion):

| Nivel | Trill 1.0 | Hum 1.0 | Hum 1.1 | Hum 1.3 |
|---|---|---|---|---|
| Light (%) | 51 | 54 | 83 | 95 |
| Standard (%) | 73 | 77 | 83 | 88 |
| Strong (%) | 23 | 23 | 48 | 93 |

Pruebas de integracion con Shush:

| Prueba | Trill 1.0 | Hum 1.0 | Hum 1.1 | Hum 1.3 |
|---|---|---|---|---|
| Emoji escritos correctamente (de 60) | 55 | 50 | 45 | 59 |
| Maquetacion por ventana correcta (de 60) | 47 | 38 | 49 | 60 |
| Emoji dejados como palabras (de 69) | 60 | 43 | 40 | 69 |

Latencia mediana (ms) por dictado de 10 / 40 / 150 palabras:

| Hardware | Trill 1.0 | Hum 1.0 | Hum 1.1 | Hum 1.3 |
|---|---|---|---|---|
| RTX 5090, CUDA | 11 / 53 / 108 | 19 / 91 / 210 | 20 / 88 / 229 | 18 / 88 / 183 |
| RTX 5090, Vulkan | 32 / 129 / 250 | 57 / 209 / 447 | 55 / 226 / 502 | 56 / 218 / 423 |
| RTX 4090, CUDA | 13 / 61 / 126 | 20 / 94 / 214 | 20 / 93 / 242 | 20 / 96 / 198 |
| RTX 4090, Vulkan | 32 / 120 / 232 | 55 / 195 / 384 | 53 / 206 / 446 | 51 / 187 / 378 |
| A40, CUDA | 20 / 93 / 196 | 32 / 136 / 323 | 32 / 144 / 371 | 30 / 149 / 309 |
| A40, Vulkan | 59 / 226 / 439 | 96 / 316 / no disponible | no disponible | no disponible |
| RX 9070 XT, Vulkan (datos parciales) | 111 (mediana de 40 palabras) | 141 | 161 | 155 |
| Solo CPU (mediana de 40 palabras) | 787 | 1.004 | 1.048 | 1.073 |

## Requisitos de hardware

- VRAM estimada: 1,11 GB de pesos para Trill 1.0 y 3,42 GB para los modelos Hum, todos en Q4_K_M. Al cargar en llama.cpp con contexto reducido y overhead de KV cache, el consumo real sera algo superior a esas cifras.
- GPUs recomendadas: los datos de latencia cubren RTX 5090, RTX 4090, A40 y RX 9070 XT. Trill 1.0 y los modelos Hum caben con holgura en cualquier GPU de consumo con 6 GB o mas de VRAM (RTX 3060 y superiores).
- Ejecucion en CPU: soportada; ~1 segundo por dictado de 40 palabras en el equipo de pruebas, suficiente para dictado interactivo.
- Opciones de despliegue: llama.cpp (formato GGUF directo); la aplicacion Shush lo usa como backend. El autor no menciona vLLM, TGI ni Ollama, aunque GGUF es compatible con podings de llama.cpp.
- Latencia y throughput: medianas de 88-96 ms (Hum) y 53-61 ms (Trill) para 40 palabras en RTX 5090 o RTX 4090 con CUDA. En Vulkan la latencia es aproximadamente el doble; en CPU oscila entre 787 y 1.073 ms para 40 palabras.

## Comparativa con modelos similares

| Modelo | Modelo base | Parametros | Contexto | Licencia | Formato | Uso principal |
|---|---|---|---|---|---|---|
| Trill 1.0 | Qwen3 1.7B | 1,7B (base) | No disponible | Apache 2.0 | GGUF Q4_K_M | Limpieza de dictado |
| Hum 1.3 | Gemma 4 E2B | 2B aprox. (E2B) | No disponible | Apache 2.0 | GGUF Q4_K_M | Limpieza de dictado con tres niveles |
| Gemma 4 E2B sin ajustar | Gemma 4 | No disponible | No disponible | No disponible en esta ficha | No disponible | Propósito general |
| Qwen3 1.7B sin ajustar | Qwen3 | 1,7B | No disponible | No disponible en esta ficha | No disponible | Propósito general |

La comparativa directa con modelos de la misma tarea (limpieza de transcripciones) no esta disponible en la informacion proporcionada; el propio autor la hace entre sus cuatro variantes. Si el lector quiere evaluar alternativas, la unica referencia de calidad que ofrecen los datos es el 56% de exactitud de Gemma 4 E2B sin ajustar frente al 86-89% de los Hum tras el ajuste.

## Limitaciones y advertencias

- Datos de entrenamiento sinteticos: el modelo se entreno con voz generada y degradada artificialmente; los resultados sobre voz real muestran mas errores (6,1-6,5 palabras erroneas por 100 frente a 1,4-1,8 en voz generada), por lo que el rendimiento en acentos, ruido o condiciones reales puede degradarse.
- Idiomas: aunque se listan seis idiomas, el documento indica que Trill 1.0 se queda atras respecto a Hum 1.1 en lenguas distintas del ingles; no hay datos de rendimiento por idioma.
- Niveles de limpieza solo en Hum 1.3: los modelos anteriores no fueron entrenados con los prompts de nivel, por lo que su acierto en Strong (23% en Trill 1.0 y Hum 1.0) es muy bajo.
- Emoji: Hum 1.0 y Hum 1.1 escriben a menudo el caracter emoji, lo que puede provocar perdida de tono de piel o insercion en la ventana equivocada si no se usa la version 1.3.
- Dependencia del pipeline: los modelos no ven la ventana activa; la aplicacion Shush aplica despues reglas independientes. Usar solo el modelo sin esas reglas cambia el comportamiento de saludos, listas y emoji.
- Umbral de descarte: aplicacion descarta el texto limpio si difiere demasiado de la transcripcion, lo que puede ocurrir con dictados muy largos o muy degradados.
- Longitud de contexto no disponible: se desconoce el limite real de entrada; los datos de velocidad llegan hasta dictados de 150 palabras.
- Recuento de parametros sin verificar: el autor advierte que el recuento de parametros del Hub no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones habituales de atribucion y aviso de cambios.
- Sin datos publicados de sesgos, alucinaciones (tipicamente en forma de texto insertado en la limpieza) ni evaluacion independiente fuera del autor.

## Enlaces

- Hugging Face: https://huggingface.co/giraffeneck/shush-models
- Modelo base Trill: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Hum: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de codigo de la aplicacion Shush: no disponible en la informacion proporcionada
- Paper o articulo tecnico: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
