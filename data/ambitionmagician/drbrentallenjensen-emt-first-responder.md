# ambitionmagician/drbrentallenjensen-emt-first-responder

## Resumen

El modelo `drbrentallenjensen-emt-first-responder` es un especialista de dominio compacto para conceptos de asistencia sanitaria de emergencia (EMT, *emergency medical technician*), publicado por el investigador independiente Dr. Brent Allen Jensen bajo el sello Radical Blueprinting Research. Se distribuye como cuantización GGUF Q4_K_M (aproximadamente 1,1 GB) derivada de SmolLM2-1.7B con un adaptador especializado fusionado en los pesos. El objetivo es cubrir el orden real de trabajo de un primer interventor: valoración primaria, apertura de vía aérea, control de hemorragias, reconocimiento de shock y seguridad de escena.

Su relevancia práctica no está en el rendimiento general, sino en el formato de despliegue: un fichero GGUF que se ejecuta íntegramente en local, sin red ni cuenta, sobre hardware modesto (portátil, miniPC o Raspberry Pi). El autor lo presenta como una serie de especialistas de "un tema por modelo", pensados como ayuda de estudio más que como asistente clínico.

El contexto no está documentado en la tracta proporcionada (SmolLM2-1.7B se entrenó originalmente con ventanas de 8.192 tokens, pero el autor no lo declara). El idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (base: SmolLM2-1.7B) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el autor no lo declara) |
| Tipos de cuantizacion | GGUF Q4_K_M (única versión publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (cuantización) |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer causal denso de 1.711 millones de parámetros. Sobre esa base se entrenó un adaptador específico de dominio que posteriormente se fusionó (*merged in*) con los pesos del modelo base y se cuantizó a GGUF Q4_K_M para su distribución. El resultado es un único fichero de aproximadamente 1,1 GB.

No se documenta en la model card el número de tokens de entrenamiento, la composición del dataset, ni el uso de etapas de RLHF/DPO o técnicas de optimización como decodificación especulativa. El autor sí ofrece una evidencia interna declarada: sobre un examen sintético "sellado" (fijado antes del entrenamiento) de EMT First Responder, la métrica de F1 media por *token-set* pasa de **0,2350** en el modelo base a **0,7424** en el modelo ajustado, un delta de **+0,5074** frente a un umbral mínimo establecido de +0,05. Esa misma card advierte explícitamente la limitación clave: el entrenamiento fue **sintético y de plantilla**, por lo que el delta demuestra aprendizaje sobre esa distribución sintética, no dominio real de la materia.

## Capacidades

- Generación de texto en inglés orientada a conceptos de primer interventor: valoración primaria, vía aérea, control de sangrado (presión directa hasta torniquete), shock y seguridad de escena.
- Respuesta a preguntas procedimentales concretas del tipo "¿cuándo es el torniquete el primer paso correcto?" o "¿cómo se abre una vía aérea en un paciente traumático?".
- Ejecución completamente offline en hardware convencional mediante llama.cpp o Ollama.
- Formato GGUF compatible con runtimes llama.cpp y con la etiqueta `endpoints_compatible` del Hub.
- No se documentan capacidades de tool calling, razonamiento agéntico, visión, audio, matemáticas avanzadas ni programación. Tampoco se menciona un modo de razonamiento explícito (etiquetas think).

## Casos de uso

- **Estudio y repaso de protocolos EMT**: como entrenamiento de preguntas y respuestas sobre evaluación primaria, control de hemorragias y manejo de shock, con la ventaja de funcionar sin conexión en un aula o en un centro de formación rural.
- **Apoyo a formadores y evaluadores**: generación de preguntas y explicaciones del orden de actuación (vía aérea, respiración, circulación) para construir guiones de clase o exámenes de repaso, dados los ejemplos de consulta que propone el autor.
- **Despliegue en portátiles en campo o entornos sin red**: al ser GGUF de ~1,1 GB, puede ejecutarse en un portátil modesto o miniPC donde no se permite enviar datos a servicios en la nube, útil en simulacros y ejercicios de capacitación.
- **Simulacros de conversación procedimental**: el modelo puede sostener un diálogo de tipo *why/when* sobre decisiones como torniquete frente a presión directa, útil para que el alumno verbalice la justificación de cada paso.
- **Punto de partida para especialistas de dominio**: la metodología del autor (un tema por modelo, adaptador fusionado + GGUF Q4_K_M) sirve de plantilla para crear especialistas ligeros de otros procedimientos operativos.
- **Integración en pipelines offline de procesamiento de texto**: al exponer formato GGUF y pipeline `text-generation`, puede cargarse desde código con Python mediante llama-cpp-python para generar resúmenes o fichas de estudio sobre material de primeros auxilios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica reportada por el autor es la de su propio examen sintético sellado (no un benchmark estándar):

| Metrica | Base | Especialista | Delta |
|---|---|---|---|
| Mean token-set F1 (examen EMT First Responder sintetico, sellado) | 0,2350 | 0,7424 | +0,5074 |

Como advierte la propia card, el entrenamiento fue de plantilla y sintético; este resultado no equivale a dominio real de la materia ni es comparable con benchmarks públicos como MMLU o HumanEval, que no se han publicado para este modelo.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma oficial; el fichero GGUF Q4_K_M ocupa unos 1,1 GB, por lo que la inferencia cabe holgadamente en GPU *consumer* de gama media y también en CPU.
- **GPU recomendadas**: no especificadas; por tamaño de pesos y cuantización, cualquier GPU con 2-4 GB de VRAM libres es suficiente (RTX 3050, RTX 4060, RTX 4090 sobrada). A100/H100 innecesarias.
- **¿Cabe en consumer GPU?**: sí, en cualquier GPU *consumer* reciente con ≥4 GB de VRAM libres; también en iGPU/macOS mediante llama.cpp.
- **Opciones de despliegue**: `ollama run ambitionmagician/drbrentallenjensen-emt-first-responder`, o carga manual del GGUF en cualquier runtime compatible con llama.cpp.
- **Latencia y throughput estimados**: no disponibles; no publicados por el autor.

## Comparativa con modelos similares

No hay benchmarks comparables publicados, por lo que la comparación se limita a la información estructural conocida.

| Modelo | Parametros | Contexto | Licencia | Formato | Nota |
|---|---|---|---|---|---|
| drbrentallenjensen-emt-first-responder | 1,7B denso | No disponible | Apache-2.0 | GGUF Q4_K_M | Especialista EMT en inglés |
| HuggingFaceTB/SmolLM2-1.7B (base) | 1,7B | 8.192 tokens* | Apache-2.0 | Safetensors/GGUF | Modelo generalista de referencia |
| Otros especialistas de dominio comparables | No disponible | No disponible | No disponible | No disponible | No constan alternativas públicas identificables en la información disponible |

\* Contexto del modelo base según el autor de referencia; la card del especialista no confirma explícitamente el contexto efectivo tras el ajuste.

## Limitaciones y advertencias

- **Alucinaciones**: la propia card advierte que el modelo "puede ser fluido y equivocado"; cualquier dato crítico debe verificarse contra fuentes primarias.
- **No es consejo médico**: se presenta como auxiliar de estudio/educación. Ante una emergencia real, hay que llamar a los servicios de emergencia locales y actuar dentro del alcance y la formación de cada uno.
- **Origen sintético**: el entrenamiento y su métrica proceden de datos sintéticos de plantilla, por lo que el rendimiento en casos reales y no vistos no está validado.
- **Idioma**: soporta únicamente inglés; no hay evaluación en español ni en otros idiomas.
- **Contexto**: no documentado por el autor; conviene no asumir ventanas mayores que las del modelo base sin verificar el fichero.
- **Adopción y mantenimiento**: 0 descargas y 0 *likes* en el momento de la consulta, con fecha de publicación del 2026-12-25; el proyecto parecía recién creado y sin tracción.
- **Licencia**: Apache-2.0 permite uso comercial, pero no hay garantías de precisión clínica; si se integra en producción, se recomienda añadir capas de validación humana y avisos legales.
- **Sin soporte de tool calling ni agentes**: no hay evidencia de ello en la información disponible; no apto para flujos automatizados que requieran herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-emt-first-responder
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-emt-first-responder
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Pro kits del autor: https://drbrentallenjensen.gumroad.com
