# ambitionmagician/drbrentallenjensen-depositional-systems

## Resumen

`drbrentallenjensen-depositional-systems` es un modelo de generacion de texto en ingles especializado en geologia sedimentaria, en concreto en sistemas deposicionales: ambientes fluviales, deltaicos, costeros, de plataforma, marinos profundos, lacustres, eolicos, glaciares y sistemas formadores de carbon y turba, ademas de modelos de facies. Lo publica el autor independiente ambitionmagician en el Hub de Hugging Face, con el contenido tecnico atribuido a Brent Allen Jensen (Radical Blueprinting Research).

Tecnicamente es un ajuste fino de HuggingFaceTB/SmolLM2-1.7B (1.711.376.384 parametros) distribuido unicamente como archivo GGUF cuantizado Q4_K_M de 1,055,609,184 bytes, con etiquetado para ejecucion en Ollama y llama.cpp. El autor lo plantea como un asistente de preguntas y respuestas en ingles, de un solo turno y respuestas breves, pensado para funcionar sin conexion en CPU con unos 2 GB de RAM libre.

Su relevancia es acotada pero clara: demuestra el patron de "modelo especialista pequeno y offline" para dominios cientificos con fuentes en dominio publico, y publica una evaluacion reproducible de 49 preguntas con mejora de F1 frente al modelo base de +0.0807 (IC bootstrap al 95 % [+0.0301, +0.1336]). El propio autor advierte de que la calidad es baja en terminos absolutos (F1 0.2250) y de que el conocimiento proviene en buena parte de textos de 1913 y 1916.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B; no se detallan capas ni dimensiones en la model card) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de SmolLM2-1.7B, un transformer causal decoder-only de 1,7 mil millones de parametros publicado por Hugging Face con licencia Apache-2.0. Sobre esa base se ha realizado un ajuste fino orientado a preguntas y respuestas de geologia sedimentaria; la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO o solo ajuste supervisado.

Las fuentes declaradas de conocimiento son obras de dominio publico y publicaciones del Servicio Geologico de Estados Unidos: Grabau, *Principles of Stratigraphy* (1913); Miller, *An Introduction to Historical Geology* (1916); Flores, *Depositional Systems and Their Peat/Coal-Forming Environments*, USGS Open-File Report 88-406 (1988); Roehler, USGS Bulletin 1575 (1987); y Flores, Cavaroc y Bader, USGS Professional Paper 1625-A (1999). No se describen innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal, etc.); el uso previsto es ChatML con temperatura 0 y parada en la etiqueta de fin de turno de ChatML.

## Capacidades

- Generacion de texto y respuesta a preguntas abiertas en ingles sobre sistemas deposicionales.
- Cobertura declarada de sistemas fluviales (rios trenzados y meandricos, canales, barras de meandro, diques, abanicos de rotura, llanuras de inundacion, abanicos aluviales), deltaicos (llanura deltaica, frente deltaico, prodelta, distributarios, capas fore-set, top-set y bottom-set), costeros (playas, islas barrera, lagunas, estuarios, llanuras mareales), plataforma y marino profundo (sedimentos de plataforma, oozes y arcillas, arrecifes), lagos, desiertos e hielo (lacustre, eolico, glaciar), carbon y turba, y lectura y apilamiento de facies.
- Respuestas breves orientadas a definiciones y descripciones de ambientes y depositos.
- Formato conversacional de un solo turno con mensaje de sistema fijo recomendado por el autor.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y flujo de despliegue via Ollama y llama.cpp.
- No dispone de tool calling, agentes, multimodalidad, modo de razonamiento extendido, calculo ni capacidades multilingues: la model card limita explicitamente el alcance a respuestas cortas y de un turno.

## Casos de uso

- Apoyo docente en geologia sedimentaria: introducir conceptos de ambientes fluviales, deltaicos o costeros mediante preguntas cortas en ingles, usando el mensaje de sistema fijado por el autor para mantener la terminologia.
- Busqueda de vocabulario tecnico en campo sin conexion: ejecucion en portatil o en una Raspberry Pi con Ollama para consultar definiciones de facies, estructuras y terminos clasicos durante una salida geologica.
- Prototipado de un asistente de nicho: sirve como ejemplo de referencia para construir ajustes finos pequenos sobre SmolLM2-1.7B con documentos de dominio publico.
- Triaje inicial de lecturas de USGS: obtener una primera descripcion orientativa de un ambiente deposicional antes de consultar el informe original, siempre con verificacion posterior.
- Comparacion de interpretaciones historicas: al estar entrenado con textos de 1913 y 1916, permite ilustrar terminologia y enfoques antiguos frente a los modernos en ejercicios de historia de la geologia.
- Banco de pruebas de despliegue GGUF: por su tamano (1,06 GB) y ejecucion en CPU con ~2 GB de RAM libre, es util para validar pipelines de inferencia local con Ollama o llama.cpp antes de pasar a modelos mayores.
- Generacion de borradores de texto breve para glosarios o guiones de clase, que el docente revisa contra las fuentes originales.

## Benchmarks y rendimiento

La model card publica una evaluacion propia ("sealed exam", n = 49 preguntas) medida con F1 de conjuntos de tokens, con el mismo prompt, decodificacion greedy y evaluador para ambos modelos.

| Evaluacion (n = 49) | F1 de conjuntos de tokens |
|---|---|
| Modelo base (SmolLM2-1.7B) | 0.1443 |
| drbrentallenjensen-depositional-systems | 0.2250 |
| Mejora | +0.0807 (IC bootstrap al 95 % emparejado: [+0.0301, +0.1336]) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: alrededor de 2 GB de RAM libre para inferencia en CPU con el archivo Q4_K_M de 1,06 GB segun el autor.
- Cabe en GPU de consumo: al ser un GGUF Q4_K_M de ~1,06 GB, cabe con holgura en cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060 o superiores), aunque no se publican cifras de VRAM especificas por GPU.
- GPU de datacenter: innecesarias; el caso de uso declarado es CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-depositional-systems`), llama.cpp, y cualquier runtime compatible con GGUF y etiquetas de chat ChatML; el repositorio figura como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-depositional-systems | 1,7 B | no disponible | Especialista en sistemas deposicionales (ingles) | Apache-2.0 | GGUF Q4_K_M en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,7 B | no disponible en la informacion proporcionada | Modelo generalista en ingles | Apache-2.0 | safetensors y GGUF en Hugging Face |
| Otros modelos especializados en geologia del ecosistema GGUF de 1-3 B | no disponible | no disponible | Dominio geologico | no disponible | no disponible |

El unico punto de comparacion con datos verificables es el modelo base: el ajuste fino mejora el F1 en la evaluacion propia del autor (+0.0807) a costa de acotar el dominio y el idioma. No se dispone de comparaciones homologas con otros especialistas en geologia.

## Limitaciones y advertencias

- Calidad baja en terminos absolutos: un F1 de 0.2250 implica que las respuestas comparten parte de los terminos clave con la referencia pero a menudo omiten o distorsionan la idea principal, y pueden afirmar datos erroneos con seguridad. El autor recomienda verificar cada respuesta contra una fuente.
- Conocimiento historicamente desfasado: buena parte procede de textos de 1913 y 1916, por lo que ciertos terminos e interpretaciones estan obsoletos.
- Cobertura desigual: el material moderno se centra en sistemas carboniferos de llanura aluvial, deltaicos y de llanura costera del oeste de Estados Unidos y del norte de Alaska.
- Respuestas cortas y de un solo turno: no mantiene conversaciones largas, no realiza calculos y no cita paginas por si mismo.
- Solo ingles: no soporta castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar tareas que dependan de ventanas largas.
- Uso prohibido para decisiones: el autor excluye explicitamente su uso en decisiones de ingenieria, de recursos, regulatorias o de seguridad.
- Licencia Apache-2.0 permisiva para uso comercial, pero la responsabilidad sobre la verificacion de los contenidos recae en quien despliega el modelo.
- La model card enlaza un kit de pago (9 USD) que incluye biblioteca de fuentes y un arnes de preguntas; no es necesario para ejecutar el modelo, pero conviene tenerlo en cuenta al evaluar la propuesta.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-depositional-systems
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Kit de inicio del autor (Gumroad): https://drbrentallenjensen.gumroad.com/l/iddci
