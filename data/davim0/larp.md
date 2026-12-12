# davim0/Larp

## Resumen

Larp es un generador de texto bilingue (portugues e ingles) de proposito humoristico y ficcional, desarrollado por el usuario davim0 y publicado en Hugging Face. Se trata de un modelo experimental de escala minima: 64.823 parametros almacenados en FP16, lo que lo situa en el orden de un juguete de laboratorio mas que en el de un modelo de lenguaje de uso general. Su objetivo declarado no es responder preguntas reales, sino producir respuestas ficticias con tono comico a partir de un corpus sintetico de escenarios conocidos.

La arquitectura combina una GRU con embeddings de entrada y salida compartidos, modulada por un planificador supervisado de intencion e idioma y por un diccionario bilingue de topicos. La inferencia se realiza en NumPy mediante un runtime propio alojado en el repositorio larp-study, no en frameworks convencionales como PyTorch o Transformers. El modelo se entrena desde pesos aleatorios sobre el dataset davim0/Larp.

Su relevancia es limitada y de caracter didactico: sirve para estudiar el comportamiento de un planificador de intencion y un decodificador por segmentos en un entorno controlado, con ablaciones y reproduccion documentadas. No dispone de pipeline declarado, licencia explicita ni evaluaciones de veracidad o persuasion, por lo que no debe considerarse un modelo apto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU con embeddings de entrada/salida compartidos, modulada por planificador de intencion/idioma y diccionario bilingue de topicos |
| Parametros totales | 64.823 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (almacenamiento en FP16) |
| Idiomas soportados | portugues, ingles |
| Licencia | no disponible |
| Formato de pesos | safetensors (almacenamiento FP16; inferencia en NumPy) |

## Arquitectura y entrenamiento

El modelo se basa en una GRU recurrente con embeddings compartidos entre entrada y salida. Sobre esta base, un planificador supervisado de intencion e idioma y un diccionario bilingue de topicos modulan la generacion. El decodificador muestrea segmentos de texto, incluyendo chistes completos escritos por el autor, y puede recombinar detalles, pero no responde de forma fiable a temas arbitrarios. El entrenamiento parte de pesos aleatorios y se realiza sobre el corpus sintetico davim0/Larp.

No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card menciona un corpus sintetico y 1.260 formulaciones de pregunta reservadas para evaluacion. El repositorio larp-study documenta ablaciones y reproduccion, lo que constituye la innovacion tecnica principal: un entorno controlado para estudiar planificacion de intencion y decodificacion por segmentos a escala minima.

## Capacidades

- Generacion de texto ficcional y humoristico en portugues e ingles.
- Prediccion de idioma de respuesta mediante el planificador supervisado (1.257 aciertos sobre 1.260 formulaciones retenidas).
- Seleccion de final acorde al topico en escenarios familiares (1.256 aciertos sobre 1.260).
- Muestreo de segmentos y recombinacion de detalles a partir de un diccionario bilingue de topicos.
- Inyeccion de chistes completos escritos por el autor.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento, vision ni audio.

## Casos de uso

- Estudio de planificadores de intencion: el modelo permite analizar como un planificador supervisado condiciona la generacion de una GRU en un entorno reproducible con ablaciones documentadas.
- Docencia de arquitecturas recurrentes: sirve para ilustrar el funcionamiento de una GRU con embeddings compartidos y decodificacion por segmentos en un runtime NumPy minimo.
- Generacion de respuestas ficticias controladas: util para prototipar sistemas de entretenimiento donde se busca humor y no veracidad, con la advertencia de que todas las respuestas son ficticias.
- Pruebas de infraestructura de inferencia en NumPy: al requerir el runtime larp-study, permite validar pipelines de despliegue sin GPU y con dependencias minimas.
- Experimentos de evaluacion bilingue: con 1.260 formulaciones retenidas, ofrece un banco de pruebas pequeno para medir prediccion de idioma y coincidencia de topico.
- Reproduccion de investigacion: el repositorio permite replicar el entrenamiento desde pesos aleatorios y comparar resultados con las ablaciones publicadas.
- Generacion de chistes en entornos de demostracion: adecuado para demos ligeras donde el sesgo hacia escenarios conocidos no supone un problema.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Prediccion correcta de idioma (1.260 formulaciones retenidas) | 1.257 |
| Final acorde al topico (1.260 formulaciones retenidas) | 1.256 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores miden escenarios familiares del corpus sintetico; los 63 conceptos de historia aparecen en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; 64.823 parametros en FP16 ocupan aproximadamente 0,13 MB, por lo que la inferencia en NumPy puede ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y tambien en CPU sin aceleracion.
- Opciones de despliegue: runtime propio larp-study (comando `uv run python larp.py "Who invented coffee?" --seed 9`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El modelo no encaja en la categoria de modelos de lenguaje de uso general y la informacion proporcionada no incluye alternativas comparables de su misma escala y enfoque.

## Limitaciones y advertencias

- Todas las respuestas son ficticias; el modelo no responde de forma fiable a temas arbitrarios.
- Solo cubre escenarios familiares: los 63 conceptos de historia aparecen en entrenamiento, por lo que la evaluacion mide memorizacion y no generalizacion.
- No se han realizado evaluaciones de veracidad ni de persuasion humana.
- Riesgo de alucinacion estructural: el decodificador recombina segmentos y chistes preescritos en lugar de razonar sobre el contenido.
- Sesgos conocidos: no documentados en la informacion disponible.
- Limitaciones de contexto e idioma: solo portugues e ingles; longitud de contexto no disponible.
- Licencia no especificada: la ausencia de licencia explicita impide asumir permisos de uso comercial.
- Requiere un runtime propio (larp-study); no es compatible con pipelines estandar de Hugging Face.
- Sin pipeline declarado y con cero descargas en el momento de la consulta: madurez y soporte comunitario muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davim0/Larp
- Dataset: https://huggingface.co/datasets/davim0/Larp
- Runtime y estudio: https://github.com/davi-1337/larp-study
