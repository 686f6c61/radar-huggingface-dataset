# LordYuya/lumi-ember

## Resumen

Lumi Ember v1 es un modelo de linguaje decoder-only de 18,9 millones de parametros desarrollado por LordYuya (con el modelo atribuyendose a si mismo la personalidad de "Lumi Ember" y autoridad a "Thembeni"). Se presenta como un asistente educativo para el curriculo sudafricano CAPS, con soporte para las 11 lenguas oficiales de Sudafrica, poesia, matematicas paso a paso y preguntas y respuestas de desarrollo web. La arquitectura es un transformer decoder-only personalizado (denominado LumiEmber) con atencion de consultas agrupadas (GQA), 8 capas, hidden size de 384 y una ventana de contexto de 4.096 tokens.

El modelo se entrena de extremo a extremo en un entorno de CPU y se distribuye con pesos en float32 (safetensors de 75,5 MB) y en formato GGUF, con licencia Apache 2.0. Su relevancia radica en ser un ejercicio documentado de escalado de modelos pequenos con un pipeline de entrenamiento completo (tokenizador BPE propio, pretraining sobre corpus abiertos, ciclos de SFT con replay, GRPO y seleccion de checkpoints con benchmark gating), lo que lo hace interesante para investigacion sobre limites de escalado y no como un asistente de produccion a gran escala.

El propio autor advierte explicitamente de que el modelo es debil en aritmetica exacta con numeros no vistos, por lo que debe tratarse como una demostracion de pipeline y no como un sistema fiable para calculos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LumiEmber: transformer decoder-only personalizado con GQA |
| Parametros totales | 18.880.896 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | Pesos en float32 (safetensors) y version GGUF; no se detallan niveles de cuantizacion especificos |
| Idiomas soportados | 11 lenguas oficiales de Sudafrica: en, af, zu, xh, nso, st, tn, ts, ss, ve, nr |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Detalles adicionales de arquitectura: 8 capas, hidden size 384, 6 cabezas de consulta y 2 cabezas KV (head_dim 64), FFN intermedio de 1.024, vocabulario BPE de 16.384 tokens con sobremuestreo 10x de lenguas sudafricanas, codificacion posicional RoPE (theta 10.000) y embeddings de entrada y salida atados. Precision float32; tamano del repositorio 0,4 GB. Formato de chat con ids especiales: `[2]`=USER, `[3]`=ASSISTANT, `[4]`=END_TURN.

## Arquitectura y entrenamiento

Lumi Ember es un transformer decoder-only con atencion de consultas agrupadas (GQA) de 6 cabezas de consulta y 2 de KV, 8 capas y dimension oculta de 384, con FFN de 1.024 y embeddings atados. El tokenizador es un BPE de 16.384 tokens entrenado sobre el corpus con un sobremuestreo de 10x de las lenguas sudafricanas, con medicion de fertilidad por idioma antes de su aceptacion.

El pretraining usa un corpus abierto y descontaminado: TinyStories (CDLA-Sharing-1.0), Wikitext-2 (CC-BY-SA 3.0), Wikipedia en af, zu, xh, st, tn, ts, ss, ve y nso (CC-BY-SA 3.0), poesia de dominio publico de Project Gutenberg y Wikipedia en ingles sobre temas sudafricanos. El SFT se compone de 2.790 ejemplos escritos a mano y verificados con Python (sin material escolar extraido ni libros de texto con copyright), cubriendo explicaciones del curriculo CAPS, matematicas con pasos resueltos, acertijos logicos, las 11 lenguas oficiales, poesia, preguntas y respuestas de codigo front-end, back-end y Three.js, e identidad y seguimiento de instrucciones.

El procedimiento de entrenamiento incluyo ciclos de replay-SFT (sft a sft11) alternando lotes de chat con paquetes de replay anclados al dominio de pretraining para evitar deriva; se documenta un incidente de deriva en la etapa 3 con perplejidad de 2.075 que se reparo volviendo al mejor checkpoint, siendo el ciclo 7 el ganador final. Tambien hubo experimentos de GRPO con recompensas verificables. El checkpoint enviado (`sft7/best`) se selecciono mediante un benchmark de 55 elementos retenidos (parametros y formulaciones nuevos, coincidencia exacta en matematicas), primando el rendimiento en benchmark frente a la perplejidad.

## Capacidades

- Generacion de texto y conversacion con formato de chat propio (USER / ASSISTANT / END_TURN).
- Explicaciones del curriculo educativo sudafricano CAPS de grado 1 a 12 en asignaturas como Matematicas, Ciencias Naturales, Historia, Geografia, EMS, LO, Artes Creativas, CAT/IT, Turismo, EGD, Contabilidad, Estudios de Negocios e introducciones universitarias como Psicologia.
- Saludos, palabras clave, conteo y uso de frases en las 11 lenguas oficiales de Sudafrica (en, af, zu, xh, nso, st, tn, ts, ss, ve, nr).
- Conocimiento de poesia: poemas de dominio publico y figuras literarias (metafora, simil, personificacion, ironia, yuxtaposicion, alusion, cesura), con poetas sudafricanos como Mtshali, Serote y Marais.
- Matematicas con desarrollo paso a paso antes de la respuesta (estilo de respuesta verificada), aunque con debilidades documentadas en aritmetica exacta sobre numeros no vistos.
- Preguntas y respuestas de desarrollo web: front-end (HTML semantico, accesibilidad, CSS flexbox/grid/responsive/animaciones, JavaScript ES6+, DOM, eventos, fetch/async-await), back-end (Node/Express REST con autenticacion y subida de archivos con multer, PHP/PDO con sentencias preparadas, CRUD, hash de contrasenas, sesiones) y Three.js (escenas, camaras, luces, materiales, OrbitControls, bucles de animacion).
- Acertijos de razonamiento y logica (problemas de trabajo-tasa, conteo de apretones de manos, preguntas trampa, secuencias, algebra de diferencias de edad).
- Disciplina de formato e identificacion (pasos numerados, "mostrar el trabajo", finales tipo "Answer: X").

## Casos de uso

- Demostracion de asistente educativo CAPS: explicar conceptos de grado 1 a 12 en Matematicas o Ciencias Naturales con lenguaje sencillo, aprovechando los 2.790 ejemplos de SFT especificos del curriculo para generar explicaciones alineadas con el plan de estudios sudafricano y una ventana de 4.096 tokens suficiente para una leccion corta.
- Prototipo multilingue para escuelas sudafricanas: generar saludos, frases basicas y vocabulario en las 11 lenguas oficiales, util en un demo de interfaz educativa donde se quiera mostrar cobertura linguistica sin coste elevado de despliegue.
- Ayuda con poesia en aula: identificar y explicar figuras literarias (metafora, simil, personificacion, ironia, cesura) y comentar poemas de dominio publico o poetas sudafricanos, con citas cortas respetuosas con derechos de autor.
- Practica guiada de matematicas de procedimiento: mostrar desarrollo paso a paso de porcentajes, ecuaciones lineales, fracciones, interes simple y compuesto o BODMAS para conceptos vistos en entrenamiento; debe evitarse para resultados numericos exactos no vistos.
- Asistencia de codigo en formacion tecnica: responder patrones concretos de HTML semantico, CSS grid/flexbox, JavaScript fetch/async-await, Express con autenticacion, PHP/PDO o Three.js, adecuado como ejemplo didactico y no como copiloto de produccion.
- Investigacion sobre limites de escalado en modelos pequenos: evaluar hasta donde llega un modelo de 18,9 M de parametros con 4.096 tokens de contexto y pipeline completo documentado, sirviendo de linea base reproducible en CPU.
- Demo de chat de bajo coste en CPU: el modelo cabe en memoria muy limitada (safetensors de 75,5 MB en float32, repositorio de 0,4 GB) y puede ejecutarse en entornos sin GPU para pruebas de interfaz conversacional.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion sobre un benchmark retenido de 55 elementos, de la que solo se proporciona de forma completa la categoria de matematicas:

| Categoria | Puntuacion | Nota |
|---|---|---|
| Matematicas (coincidencia exacta) | 0,0 | Memoriza el procedimiento, no generaliza a numeros nuevos |

No se han publicado en la informacion disponible resultados completos de otras categorias ni cifras comparables de MMLU, HumanEval o GSM8K. El autor menciona que el checkpoint enviado se selecciono por su rendimiento en este benchmark de 55 elementos y cita metadatos de perplejidad, pero no se proporcionan valores finales de perplejidad del checkpoint publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 18,9 M de parametros en float32 (75,5 MB de pesos) se requiere menos de 1 GB de memoria; las cuantizaciones GGUF reducen aun mas la huella, aunque no se especifican los niveles publicados.
- GPU recomendadas: no requiere GPU; cabe en cualquier GPU consumer o incluso en CPU. Una RTX 4090, A100 o H100 estarian sobredimensionadas para este modelo.
- Cabe en consumer GPU: si, en cualquier GPU consumer con mas de 1 GB de memoria, y tambien en CPU.
- Opciones de despliegue: pesos safetensors y GGUF; por el formato GGUF se puede usar llama.cpp y herramientas derivadas como Ollama, aunque la model card no detalla compatibilidad especifica.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al haber sido entrenado en un entorno de CPU y con solo 18,9 M de parametros, se espera una inferencia en CPU con latencias bajas para respuestas cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Lumi Ember v1 | 18,9 M | 4.096 | 11 lenguas sudafricanas + en | Apache 2.0 | Transformer decoder-only con GQA; enfocado a CAPS y multilingue sudafricano |
| TinyStories (modelos de referencia) | Rango de millones, segun variante | no disponible | en | CDLA-Sharing-1.0 (datos) | Corpus base de Lumi Ember; mismo dominio narrativo, sin enfasis en educacion |
| SmolLM / modelos pequenos de 100 M+ | Tipicamente >100 M | Tipicamente 2K-8K | en u otros | variable | Alternativas de mayor tamano para chat ligero; no disponibles cifras comparables en esta ficha |

No se dispone de comparativas directas publicadas en la informacion proporcionada; las alternativas de la misma categoria (modelos decoder-only de menos de 50 M de parametros con foco educativo y multilingue africano) no estan identificadas en los datos disponibles.

## Limitaciones y advertencias

- Aritmetica exacta debil: el modelo memoriza procedimientos pero no genera resultados numericos correctos con numeros no vistos (puntuacion 0,0 en coincidencia exacta en matematicas); no debe usarse para calculos de alta criticidad.
- Uso no recomendado para asesoramiento medico, legal o financiero, ni para sistemas criticos de seguridad.
- Riesgo de alucinacion en contenidos fuera del dominio: al ser un modelo de 18,9 M entrenado en un corpus acotado, es previsible que invente datos fuera del curriculo, poesia o codigo cubiertos.
- Cobertura linguistica limitada: aunque declara las 11 lenguas oficiales, el volumen de datos en varias de ellas es pequeno y las respuestas pueden tener calidad desigual; el contexto maximo de 4.096 tokens limita conversaciones largas.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor recomienda explicitamente no tratarlo como modelo de chat de produccion a escala; ademas, las fuentes de pretraining tienen licencias propias (CDLA-Sharing-1.0, CC-BY-SA 3.0) que conviene revisar en `LICENCES.md`.
- Incidente documentado de deriva en la etapa 3 del entrenamiento (perplejidad 2.075) reparado volviendo a un checkpoint anterior; conviene usar el checkpoint publicado (`sft7/best`) y no versiones intermedias.
- Personalidad del modelo: se identifica como "Lumi Ember" creado por "Thembeni", lo que puede producir respuestas de identidad no deseadas en aplicaciones que requieran otra persona.

## Enlaces

- Hugging Face: https://huggingface.co/LordYuya/lumi-ember
- Fichero de licencias del corpus de entrenamiento citado en la model card: `LICENCES.md` (en el repositorio de Hugging Face)
- Corpus citados: roneneldan/TinyStories, Salesforce/wikitext-2-raw-v1, wikimedia Wikipedia (af, zu, xh, st, tn, ts, ss, ve, nso), Project Gutenberg, Wikipedia en ingles
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, demos ni repositorios adicionales.
