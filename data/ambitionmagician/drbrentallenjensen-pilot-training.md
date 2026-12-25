# ambitionmagician/drbrentallenjensen-pilot-training

## Resumen

Pilot Training Specialist (Demo) es un modelo de generacion de texto de tipo especialista en temas de formacion aeronautica basica (ground school), publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research y distribuido desde la cuenta de Hugging Face `ambitionmagician`. Se construye a partir de `HuggingFaceTB/SmolLM3-3B`, al que se le ha fusionado un adaptador especializado en pilot training y que posteriormente se ha cuantizado a GGUF Q4_K_M. El resultado es un modelo de 3.075.098.624 parametros totales (aproximadamente 3,08 B) pensado para ejecutarse en hardware de consumo, sin conexion a la nube ni cuentas de usuario.

El problema que resuelve es el de disponer de un asistente de estudio offline para conceptos de examenes teoricos de aviacion: explicar ideas de forma sencilla, comparar opciones, recorrer ejemplos resueltos, plantear preguntas tipo test o redactar preguntas para consultar a un instructor certificado. La relevancia actual radica en que demuestra un flujo de especializacion de bajo coste sobre un modelo pequeno abierto (SmolLM3-3B) y su empaquetado en un unico archivo GGUF de unos 1,9 GB, ejecutable con Ollama o cualquier runner compatible con llama.cpp.

El autor lo presenta explicitamente como una demo gratuita de un kit mayor (Pro) que combinaria un especialista mas grande con una biblioteca de referencia consultable. El modelo se publica con licencia Apache-2.0, soporta unicamente ingles y esta orientado a generacion de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base SmolLM3-3B con adaptador especializado fusionado); detalles completos de arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 3.075.098.624 |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada en la informacion disponible) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,9 GB |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Libreria | gguf |
| Pipeline | text-generation |
| Etiquetas | gguf, pilot-training, specialist, text-generation, en, base_model, quantized, endpoints_compatible, conversational |
| Descargas | 142 |
| Likes | 0 |
| Fecha de creacion | 2026-12-19 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM3-3B`, un modelo de 3,08 B de parametros con arquitectura transformer decoder-only, al que se le ha fusionado un adaptador especializado denominado "Pilot Training" para orientarlo a temas de formacion aeronautica basica. Posteriormente, el checkpoint fusionado se ha convertido a GGUF con cuantizacion Q4_K_M, lo que reduce el peso del archivo a aproximadamente 1,9 GB y permite su ejecucion en memoria de GPU o CPU de gama media.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineamiento, ni innovaciones especificas del proceso de adaptacion. El autor aporta un unico dato de evaluacion: un "sealed exam receipt" con un delta de +0,6858 en F1 medio sobre conjuntos de tokens (mean token-set F1) respecto al modelo base en su examen interno de Pilot Training con ejercicios de plantilla dentro de la distribucion de entrenamiento, acompanado de la advertencia de que una puntuacion en ejercicios de plantilla no garantiza comportamiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles orientada a explicaciones de conceptos de ground school.
- Respuesta a preguntas tipo examen y ejercicios de plantilla sobre temario aeronautico basico.
- Comparacion de opciones y recorrido paso a paso de ejemplos resueltos.
- Generacion de preguntas de repaso y simulacion de cuestionarios antes de un examen.
- Redaccion de borradores de preguntas para plantear a un instructor certificado.
- Ejecucion completamente offline en cualquier runner compatible con llama.cpp.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.

No se indica soporte de tool calling, function calling, agentes, razonamiento multi-paso explicito, vision, audio, modo de pensamiento ni otras capacidades multimodales en la informacion disponible.

## Casos de uso

- Repaso de temario de ground school: un estudiante puede pedir explicaciones simplificadas de conceptos concretos y obtener respuestas en ingles sin conexion, util en entornos sin cobertura.
- Simulacros de examen: generar series de preguntas de practica antes de una prueba teorica para autocorregirse y detectar areas debiles.
- Estudio en campo o en vuelo: al ejecutarse offline y en un archivo GGUF de 1,9 GB, puede llevarse en un portatil o dispositivo con GPU modesta para consultas rapidas sin depender de la nube.
- Comparacion de opciones y procedimientos: pedir al modelo que contraste dos alternativas o explique una lista de comprobacion en terminos sencillos como material de lectura previa.
- Preparacion de preguntas para el instructor: redactar preguntas concretas y bien formuladas que el estudiante llevara despues a una sesion real con un instructor certificado.
- Prototipado de expertos de nicho: desarrolladores que quieran replicar el patron (modelo pequeno + adaptador fusionado + cuantizacion GGUF) pueden usar este repositorio como referencia para crear especialistas de bajo coste.
- Asistencia editorial de contenidos de estudio: redaccion de resumenes o borradores de apuntes sobre temario, siempre con revision posterior frente a fuentes primarias.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la contribucion diferencial del adaptador:

| Metrica | Modelo base | Pilot Training Specialist (Demo) | Delta |
|---|---|---|---|
| Mean token-set F1 en examen interno de Pilot Training (preguntas de plantilla en distribucion) | Referencia | No se publica el valor absoluto | +0,6858 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Tamanho del archivo publicado: aproximadamente 1,9 GB en GGUF Q4_K_M.
- VRAM estimada para inferencia en Q4_K_M: no disponible de forma explicita; con un archivo de 1,9 GB mas la cache KV, cabe en tarjetas de consumo tipicas (por ejemplo, 4 a 8 GB de VRAM) para contextos cortos o medios.
- GPU recomendadas: no especificadas en la informacion disponible. Dado el tamano (3,08 B), es ejecutable en RTX 3060/4060 y superiores, y tambien en Apple Silicon mediante llama.cpp.
- Ejecucion en CPU: viable via llama.cpp / Ollama, aunque la latencia concreta no se ha publicado.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-pilot-training`) y cualquier runner compatible con llama.cpp que cargue GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Pilot Training Specialist (Demo) | 3,08 B | No disponible | Ingles | Apache-2.0 | GGUF | Especialista en ground school construido sobre SmolLM3-3B |
| HuggingFaceTB/SmolLM3-3B (base) | ~3 B | No disponible en la informacion proporcionada | Ingles y multilingue segun la documentacion del base (no confirmado aqui) | Apache-2.0 | Safetensors / GGUF (segun distribucion del autor) | Modelo base generalista sin adaptador de pilot training |
| Otros especialistas GGUF de 3 B | No disponible | No disponible | No disponible | No disponible | GGUF | No se han identificado comparables directos en la informacion proporcionada |

No se dispone de datos que permitan comparar el rendimiento de este modelo con alternativas concretas fuera del delta frente a su propio modelo base.

## Limitaciones y advertencias

- Es una demo pequena: el propio autor advierte que puede ser fluida y a la vez equivocada; no debe tomarse como fuente de verdad.
- No sustituye a un instructor certificado, a la legislacion vigente ni a los procedimientos de un aerodromo o compania; es una ayuda de estudio.
- El dato de rendimiento (+0,6858 F1) procede de un examen interno con ejercicios de plantilla en distribucion y no garantiza comportamiento en uso real.
- Solo soporta ingles; no hay informacion sobre cobertura multilingue.
- No se indican datos sobre sesgos, riesgo de alucinacion medido ni evaluaciones de seguridad.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo base en punto flotante, aspecto no cuantificado en la informacion disponible.
- Uso comercial: la licencia Apache-2.0 lo permite, pero se recomienda revisar las condiciones del modelo base SmolLM3-3B (Apache-2.0 segun la informacion disponible) y las advertencias del autor sobre el uso en contextos de seguridad aeronautica.
- El modelo se presenta como demo gratuita de un kit Pro de pago del mismo autor; conviene verificar si el repositorio se mantiene o se sustituye por esa version comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-pilot-training
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-pilot-training
