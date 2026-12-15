# fidelizML/AmhariXLM-120M-v3

## Resumen

AmhariXLM-120M-v3 es un modelo de lenguaje de 121 millones de parametros desarrollado por Fideliz AI (fidelizML) y entrenado desde cero en Etiopia para el amharico y el ingles. Su objetivo es cubrir una carencia real: la mayoria de los LLM actuales dedican menos del 0,1 % de sus tokens de entrenamiento al amharico, usan tokenizadores orientados al ingles que fragmentan el silabario ge'ez en bytes y requieren GPU o APIs de pago inaccesibles en entornos educativos etiopes.

El modelo emplea una arquitectura tipo Llama con tokenizador SentencePiece nativo de 24 000 tokens, lo que reduce entre 8 y 12 veces el coste de tokenizacion del amharico frente a modelos disenados para ingles. Entrenado sobre material curricular etiope (textos de primaria y secundaria, Wikipedia en amharico y pares de preguntas y respuestas), incorpora bloques de razonamiento con etiquetas think para mostrar el proceso paso a paso en matematicas y ciencias.

Su relevancia actual radica en el despliegue en el borde: con unos 233 MB en disco y unos 120 MB cuantizado, funciona sin conexion en portatiles de gama baja, Raspberry Pi 5 y telefonos Android, con una licencia Apache 2.0 sin restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia Llama, segun tags del modelo) |
| Parametros totales | 121 082 880 (121M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repositorio); el autor indica ~120 MB cuantizado |
| Idiomas soportados | Amharico (am) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |
| Tokenizador | SentencePiece nativo de 24 000 tokens |
| Tamano del repositorio | 0,9 GB |
| Pipeline | text-generation |
| Libreria | transformers (compatible con text-generation-inference) |

## Arquitectura y entrenamiento

AmhariXLM-120M-v3 es un transformer decoder-only de 121M de parametros, con arquitectura de la familia Llama segun los metadatos y los tags del repositorio. El elemento diferencial es el tokenizador: un SentencePiece entrenado nativamente para amharico con 24 000 tokens, que representa palabras como "ትምህርት ቤት" en 2 tokens frente a los ~24 tokens de byte que emplearia un tokenizador orientado al ingles. Esta eficiencia de tokenizacion es la que permite que el modelo sea viable en CPU y dispositivos moviles.

El entrenamiento se realizo desde cero (no es un fine-tune de un modelo angloparlante) sobre contenido educativo etiope: libros de texto de los grados 1 a 12, Wikipedia en amharico y pares de preguntas y respuestas curriculares. El autor indica una fase de SFT (supervised fine-tuning) y un diseno orientado al razonamiento, con bloques de etiquetas think que exponen el proceso intermedio antes de la respuesta final. No se han publicado datos sobre numero total de tokens de entrenamiento, composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto en amharico e ingles, con especial enfasis en contenido educativo.
- Traduccion amharico-ingles y viceversa (96 % de acierto en la suite interna del autor).
- Razonamiento paso a paso mediante bloques de etiquetas think, orientado a matematicas, ciencias y preguntas curriculares.
- Aritmetica y algebra basica: operaciones combinadas, redondeo, calculo de cambio y ecuaciones de uno y dos pasos.
- Conocimiento curricular de ciencias (biologia, fisica, quimica) y materias de primaria y secundaria etiope.
- Conocimiento de contexto local: geografia etiope, nombres etiopes, moneda local (birr).
- Ejecucion 100 % offline tras la descarga y despliegue en CPU, Raspberry Pi y Android.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Tutoria escolar offline en zonas sin conectividad: el modelo responde preguntas de matemáticas y ciencias del currículo etíope mostrando el razonamiento en etiquetas think, lo que permite al profesor o al alumno inspeccionar cada paso del cálculo.
- Traducción amharico-ingles en el aula: con un 96 % de acierto en la suite interna del autor, sirve para traducir enunciados, textos curriculares y material didáctico en ambos sentidos sin depender de APIs de pago.
- Aplicación Android educativa empaquetada como APK: sus ~120 MB cuantizados caben en teléfonos de 8 GB de RAM, permitiendo distribuir una app de estudio autónoma sin servidor ni coste por consulta.
- Refuerzo de matemáticas de primaria y secundaria: cubre operaciones combinadas, redondeo, cálculo de cambio y ecuaciones de uno y dos pasos, con resolución explicada paso a paso apta para autoaprendizaje.
- Despliegue en ONG y ministerios de educación: la licencia Apache 2.0 permite redistribuir copias a cualquier número de escuelas y adaptar el modelo por región mediante fine-tuning sin costes de licencia.
- Evaluación de bajo coste en portátiles de gama baja: con ~30 tokens/s en un i5 o Ryzen 5 y ~2 GB de memoria, es viable para pilotos educativos en equipos de 200-400 dólares sin GPU.
- Integración en pipelines de generación de texto con transformers y text-generation-inference para prototipos de asistentes locales en amharico.

## Benchmarks y rendimiento

Resultados de la suite interna del autor (155 preguntas de contenido, decodificacion greedy, `repetition_penalty=1.05`):

| Categoria | Resultado |
|---|---|
| Traduccion amharico-ingles | 24/25 (96 %) |
| Ciencias (biologia, fisica, quimica) | 35/40 (88 %) |
| Matematicas (primaria y algebra) | 70/90 (78 %) |
| Exactitud de contenido combinada | 129/155 (83 %) |
| Cumplimiento de formato | 162/165 (98 %) |
| Velocidad en CPU (Kaggle) | 35,4 tokens/s |
| Memoria pico en CPU | ~1,1 GB (el autor cita tambien ~2,1 GB en la tabla de hardware) |

El autor afirma que supera a AmhariXLM-0.5B-v2 (564M) en traduccion al amharico, algebra y ciencias siendo 4,7 veces mas pequeno. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en CPU el autor reporta ~1,1 GB de memoria pico (~2 GB segun la tabla de hardware).
- Tamano en disco: ~233 MB en pesos completos, ~120 MB cuantizado en GGUF.
- Rendimiento medido por el autor: 35,4 tokens/s en CPU de Kaggle; ~30 tokens/s en portatil i5/Ryzen 5; 5-10 tokens/s en Raspberry Pi 5; 3-5 tokens/s en Android con 8 GB de RAM.
- Cabe en cualquier GPU de consumo, pero su diseno esta orientado a CPU y dispositivos moviles.
- Opciones de despliegue: transformers, text-generation-inference, llama.cpp/Ollama mediante los pesos GGUF del repositorio y la APK oficial para Android.
- No se dispone de datos de latencia o throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Amharico nativo | Licencia | Notas |
|---|---|---|---|---|---|
| AmhariXLM-120M-v3 | 121M | No disponible | Si (tokenizador SentencePiece de 24K) | Apache 2.0 | Entrenado desde cero con curriculum etiope; ejecutable en CPU |
| AmhariXLM-0.5B-v2 | 564M | No disponible | Si | No disponible | Version previa del mismo autor; el v3 la supera en traduccion, algebra y ciencias segun el autor |
| Modelos angloparlantes pequenos (p. ej. Llama 3.2 1B) | ~1B | No disponible | No (tokenizacion por bytes del ge'ez) | Licencia propia | Amharico < 0,1 % de tokens de entrenamiento; coste de tokenizacion 8-12 veces mayor |

## Limitaciones y advertencias

- Tamano muy reducido (121M): el conocimiento fuera del curriculo etiope y de temas generales sera limitado y propenso a errores.
- Riesgo de alucinacion en preguntas abiertas o fuera del dominio educativo; los benchmarks publicados son una suite interna del autor, no evaluaciones independientes.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Cobertura linguistica restringida a amharico e ingles; no se documenta soporte de otras lenguas etiopes.
- El formato de razonamiento con etiquetas think requiere que la aplicacion cliente las parsee correctamente para separar razonamiento y respuesta.
- Los datos de rendimiento en hardware movil y Raspberry Pi son estimaciones del autor, no mediciones publicadas de terceros.
- Aunque la licencia Apache 2.0 permite uso comercial sin restricciones, la calidad del modelo en produccion debe validarse con evaluaciones propias por dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fidelizML/AmhariXLM-120M-v3
- Web del autor: https://fideliz.ai
- Canal oficial de Telegram con la APK Android: https://t.me/fidelizai
