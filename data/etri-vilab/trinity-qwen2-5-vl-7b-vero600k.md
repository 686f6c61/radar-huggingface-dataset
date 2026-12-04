# etri-vilab/Trinity-Qwen2.5-VL-7B-Vero600K

## Resumen

Trinity-Qwen2.5-VL-7B-Vero600K es un modelo vision-lenguaje multimodal desarrollado por el laboratorio etri-vilab (ETRI, Instituto de Investigacion de Electronica y Telecomunicaciones de Corea del Sur). Se construye sobre Qwen2.5-VL-7B-Instruct mediante un bucle de aprendizaje por refuerzo auto-evolutivo denominado Trinity, que entrena al modelo exclusivamente con imagenes sin etiquetar del corpus Vero-600K, sin utilizar los pares pregunta-respuesta del conjunto de datos.

El modelo resuelve el problema del coste de anotacion en el ajuste fino de modelos vision-lenguaje para razonamiento cientifico y matematico. La innovacion clave es que un unico modelo desempena tres roles (Questioner, Solver y Verifier), donde el Verifier es una copia EMA de la propia politica, eliminando la necesidad de jueces externos o etiquetas humanas. El entrenamiento emplea GSPO (Group Sequence Policy Optimization) con recompensas condicionadas por el verificador.

Con 8.292 millones de parametros totales y licencia Apache 2.0, el checkpoint liberado es un modelo Qwen2.5-VL estandar que responde con razonamiento paso a paso y una respuesta final en formato caja. Es relevante ahora porque demuestra mejoras medibles sobre el modelo base en benchmarks de razonamiento matematico y cientifico visual sin supervision, y porque su metodologia es replicable sobre otros backbones (existen variantes con Qwen3-VL-8B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL) con entrenamiento RL GSPO |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal con encoder visual y decoder de lenguaje. Sobre esta base se aplica el bucle Trinity de aprendizaje por refuerzo auto-evolutivo. En cada iteracion, la politica propone G pares pregunta-respuesta candidatos por imagen; el Verifier (copia EMA de la politica) filtra y conserva el par mas dificil que este fundamentado en la imagen y sea correcto; despues la politica, actuando como Solver, responde K veces y el Verifier puntua las respuestas. Las recompensas R_Q y R_S alimentan una actualizacion conjunta GSPO, tras la cual el Verifier se actualiza como media movil exponencial de la politica.

El entrenamiento utiliza exclusivamente imagenes sin etiquetar del corpus Vero-600K: nunca se emplean las preguntas, respuestas ni trazas de razonamiento del corpus. El cribado de QA verifica la factualidad de la pregunta (todas las premisas visibles en la imagen, no respondible sin ella), la correccion de la respuesta y un nivel de dificultad en cuatro grados. La evaluacion de respuestas combina coincidencia basada en reglas, una guarda de discrepancia numerica dura y una comprobacion de equivalencia por el Verifier. Existe un mecanismo de resolucion de disputas: si al menos el 75% de las respuestas del Solver coinciden en un valor distinto al de referencia y todas se marcan como erroneas, el Verifier vuelve a resolver el problema y, si da la razon a los Solvers, corrige la referencia y revoca el credito del Questioner. Las recompensas se definen como R_Q = R_fact · (0.3 · R_diff + 0.7 · R_chal) con penalizacion de -0.5 por formato invalido, donde R_chal = 1 - correccion media del Solver; y R_S = 0.5 · R_correct + 0.3 · R_reason · R_correct + 0.2 · R_fmt. Solo el Solver se usa en despliegue.

## Capacidades

- Generacion de texto y razonamiento paso a paso con respuesta final en formato caja.
- Razonamiento matematico visual: resolucion de problemas de matematicas a partir de imagenes (MathVision, MathVerse, MathVista).
- Razonamiento cientifico visual: interpretacion de figuras, diagramas y datos cientificos (SciVQR-Bio, MME-SCI).
- Comprension de imagenes y texto conjuntamente (pipeline image-text-to-text).
- Generacion de preguntas a partir de imagenes (capacidad del rol Questioner durante el entrenamiento).
- Autoevaluacion y verificacion de respuestas (capacidad del rol Verifier durante el entrenamiento).
- Capacidades multilingues: limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito: no disponible; el modelo produce razonamiento paso a paso pero no se documenta un modo thinking separado.

## Casos de uso

- Tutoria de matematicas a partir de fotografias: el modelo puede recibir la imagen de un problema matematico manuscrito o impreso y generar una resolucion paso a paso con respuesta final en caja, gracias a su entrenamiento especifico en MathVision, MathVerse y MathVista.
- Analisis de figuras cientificas en educacion: interpretacion de diagramas de biologia, graficas y tablas para responder preguntas de estudiantes, aprovechando las mejoras en SciVQR-Bio (+2.8 sobre el base).
- Asistencia en laboratorios de investigacion: extraccion de valores numericos y tendencias de graficas cientificas en articulos, con razonamiento verificable paso a paso.
- Evaluacion automatizada de material didactico visual: el modelo puede actuar como Solver para comprobar la correccion de preguntas y respuestas asociadas a imagenes de libros de texto.
- Generacion de problemas de practica: aunque en despliegue solo se usa el Solver, la metodologia permite derivar variantes que generen preguntas a partir de imagenes sin etiquetar para plataformas educativas.
- Investigacion en aprendizaje auto-supervisado multimodal: el checkpoint sirve como referencia reproducible para estudiar los efectos del RL auto-evolutivo con verificador EMA frente al modelo base.
- Procesamiento de documentacion tecnica con componentes visuales: interpretacion de esquemas, planos y diagramas en flujos de extraccion de informacion, limitado al idioma ingles.

## Benchmarks y rendimiento

Resultados de la Tabla 2 del paper (precision en %, ejecucion unica greedy con el mismo prompt de formato caja):

| Modelo | MathVision | MathVerse | MathVista | EMVista | SciVQR-Bio | MME-SCI |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| Qwen2.5-VL-7B-Instruct (base) | 26.6 | 50.0 | 70.7 | 43.9 | 38.3 | 11.1 |
| VisPlay | 31.2 | 39.1 | – | – | – | – |
| iReasoner | 25.3 | 45.9 | 69.7 | – | – | – |
| V-Zero | 27.0 | 42.6 | 69.2 | – | – | – |
| EvoLMM | 24.8 | 44.9 | 70.5 | 46.3 | 38.3 | 12.0 |
| Trinity (Vero-600K) | 27.7 | 51.5 | 71.9 | 46.9 | 41.1 | 11.7 |

La reevaluacion del checkpoint liberado (greedy, mismo prompt) da 71.7 en MathVista (paper: 71.9) y 47.19 en EMVista (paper: 46.9). Las ganancias sobre el modelo base son: +3.0 EMVista, +2.8 SciVQR-Bio, +1.5 MathVerse, +1.2 MathVista, +1.1 MathVision y +0.6 MME-SCI. Es el unico metodo de la tabla que no cae por debajo del base en MathVerse ni en MathVista. Nota: los baselines marcados con daga usan numeros de sus propios papers y protocolos distintos, por lo que la comparacion es indicativa. El prompt de formato caja mejora a Trinity en +5.1 puntos en MathVista testmini (McNemar p < 1e-4) frente a +1.8 del base (no significativo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~8.3 mil millones de parametros, en FP16 requeriria aproximadamente 16-17 GB de VRAM; en cuantizacion de 8 bits unos 8-9 GB; en 4 bits unos 5-6 GB. Estas cifras son estimaciones genericas, no datos publicados por el autor.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabe en GPUs de 24 GB (RTX 4090, A10G) en FP16 y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) en FP16 y en GPUs de 8-12 GB con cuantizacion, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible) y vLLM (usado por el autor en la evaluacion con lmms-eval). Otras opciones como llama.cpp u Ollama no se confirman.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MathVista | MathVerse | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Trinity-Qwen2.5-VL-7B-Vero600K | 8.29B | no disponible | 71.9 | 51.5 | Apache 2.0 | Checkpoint publico |
| Qwen2.5-VL-7B-Instruct (base) | 7B aprox. | no disponible | 70.7 | 50.0 | Apache 2.0 | Checkpoint publico |
| EvoLMM | no disponible | no disponible | 70.5 | 44.9 | no disponible | Publicado por sus autores |
| iReasoner | no disponible | no disponible | 69.7 | 45.9 | no disponible | Sin checkpoint liberado segun el paper |

Trinity supera al modelo base en todos los benchmarks medidos y es el unico de los metodos auto-evolutivos comparados que no retrocede en MathVerse ni MathVista. VisPlay obtiene mejor MathVision (31.2) pero cae en MathVerse (39.1) y no publica resultados cientificos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Qwen2.5-VL hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; el razonamiento paso a paso no garantiza correccion. El propio bucle de entrenamiento incorpora mecanismos de resolucion de disputas precisamente porque el Verifier puede equivocarse.
- Limitaciones de idioma: la model card declara unicamente ingles; el rendimiento en castellano no esta evaluado.
- Limitacion de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-VL-7B-Instruct.
- Dependencia del formato de prompt: el rendimiento depende significativamente de la instruccion de formato caja (\\boxed{}); sin ella, la puntuacion en MathVista cae de 72.1 a 67.0. En produccion debe replicarse el prompt de entrenamiento.
- Evaluacion con ejecucion unica y decodificacion greedy: los numeros no incluyen intervalos de confianza salvo el test de McNemar citado.
- Comparaciones con baselines no equiparables: varios resultados provienen de papers con protocolos distintos.
- Uso en despliegue: solo el rol Solver esta disponible; las capacidades de Questioner y Verifier no se exponen como funcionalidad del checkpoint.
- Madurez: modelo con 0 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/etri-vilab/Trinity-Qwen2.5-VL-7B-Vero600K
- Paper Trinity (arXiv:2610.04469): https://arxiv.org/abs/2610.04469
- Paper adicional referenciado (arXiv:2604.04917): https://arxiv.org/abs/2604.04917
- Modelo base Qwen2.5-VL-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Variante Trinity-Qwen3-VL-8B-OmniScience: https://huggingface.co/etri-vilab/Trinity-Qwen3-VL-8B-OmniScience
- Variante Trinity-Qwen3-VL-8B-Vero600K: https://huggingface.co/etri-vilab/Trinity-Qwen3-VL-8B-Vero600K
- Qwen3-VL-8B-Instruct (backbone de las variantes): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- lmms-eval (framework de evaluacion): https://github.com/EvolvingLMMs-Lab/lmms-eval
