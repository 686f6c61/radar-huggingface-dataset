# jacob-valdez/tensorcode-chatbot-cognitive-experimental-001

## Resumen

El modelo `tensorcode-chatbot-cognitive-experimental-001`, desarrollado por el usuario jacob-valdez, es un sistema experimental de respuesta a preguntas condicionada por evidencia (evidence-conditioned question answering) construido sobre la librería propietaria TensorCode. No se trata de un modelo monolítico entrenado de extremo a extremo, sino de un pipeline cognitivo que integra varios componentes: un codificador/decodificador de lenguaje, un generador de hipótesis, un verificador de fuentes, operaciones de ranking, un espacio de trabajo (workspace) y un codificador de recuperación. El checkpoint completo contiene 517.246.628 parámetros y ocupa 4,1 GB en el repositorio.

El sistema está diseñado para que el usuario proporcione explícitamente la evidencia documental; el modelo genera hipótesis, las contrasta contra las fuentes y puede abstenerse de responder. Esta revisión (`main`, publicada el 24 de septiembre de 2026) reentrena el generador de propuestas y el realizador de lenguaje sobre una arquitectura de workspace acotado (`memory_update="relative_rms_bounded"`), mientras reutiliza byte a byte el verificador SNLI, el ranker Electra y los embeddings de recuperación MiniLM.

Su relevancia es principalmente metodológica: documenta con transparencia un enfoque de QA con abstención y verificación de fuentes, aunque sus resultados cuantitativos son muy limitados (2 respuestas correctas de 32 preguntas fijas) y el propio autor advierte que la competencia en QA documental no está establecida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline cognitivo multi-componente sobre TensorCode (workspace acotado, generador flan-t5-small, realizador flan-t5-base, verificador SNLI, ranker Electra, embeddings MiniLM) |
| Parametros totales | 517.246.628 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el workspace acota el diálogo previo a 128 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | tensorcode (requiere TensorCode 0.4.0a4, commit `090ebc4`) |

## Arquitectura y entrenamiento

El sistema no es un transformer único, sino una composición de módulos con responsabilidades separadas. El generador de propuestas (flan-t5-small) se reentrenó sobre objetivos declarativos humanos QA2D; el realizador de lenguaje (flan-t5-base) se entrenó para preservar un enunciado ya seleccionado, no para responder preguntas. El verificador SNLI se reutiliza con calibración de temperatura sobre datos retenidos (T=1,9768), y sus juicios a nivel de fuente se filtran mediante umbrales definidos manualmente. El ranker Electra comparte pesos con `jacob-valdez/tensorcode-investigator-hotpot-001`, y la recuperación usa embeddings MiniLM con media enmascarada y normalización L2.

La revisión actual introduce un workspace con actualización acotada (`relative_rms_bounded`), que sustituye la actualización no acotada de la revisión anterior. Los pesos previos solo cargan con el commit `6607a8b` de TensorCode; los actuales requieren el commit `090ebc4` (o el wheel de PyPI con archivos idénticos). No se documentan en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas condicionada por evidencia: el usuario debe aportar las fuentes explícitamente en la llamada.
- Generación de hipótesis a partir de preguntas y evidencia, con verificación posterior contra las fuentes.
- Abstención explícita cuando la evidencia no respalda una respuesta (29 de 32 abstenciones en la evaluación fija).
- Recuperación de pasajes: MiniLM alcanza 100% top-1 y top-5 sobre los 64 pasajes de soporte oracle.
- Preservación del enunciado seleccionado en todas las respuestas emitidas (3/3 en la evaluación).
- Gestión de sesiones independientes con historial de evidencia separado.
- Persistencia de sesiones (guardado y carga) y episodios nuevos (`new_episode`).
- Soporte de tool calling: no disponible.
- Soporte de agentes multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Verificación documental con abstención: el sistema puede integrarse en flujos donde se prefiere no responder antes que emitir una afirmación sin respaldo; los controles de omisión y sustitución de fuente produjeron abstención en 16 de 16 casos.
- Recuperación de pasajes relevantes: el codificador MiniLM incluido puede usarse para ranking top-k sobre corpus documentales, con 100% top-1 en la evaluación sobre pasajes oracle.
- Auditoría de pipelines de QA: la separación entre generador, verificador y realizador permite inspeccionar en qué etapa falla una respuesta, útil para investigación sobre fiabilidad de sistemas generativos.
- Prototipado de asistentes con fuentes citables: el esquema de entrada exige `source_id` y texto de origen, lo que facilita construir interfaces que muestren la procedencia de cada afirmación.
- Experimentación académica sobre calibración: el verificador SNLI con temperatura calibrada y umbrales manuales sirve como banco de pruebas para estudiar la relación entre soporte estimado y corrección factual.
- Evaluación de preservación de enunciados: el realizador flan-t5-base entrenado para conservar el enunciado seleccionado puede emplearse en tareas de reformulación fiel controlada.
- Docencia y reproducción de experimentos: la fijación de hashes de configuración y componentes (`final-freeze.json`) permite reproducir ejecuciones concretas en entornos de investigación.

## Benchmarks y rendimiento

Evaluación sobre 32 preguntas fijas de HotpotQA distractor-validation (filas 272-303, revisión 1908d6af) con pasajes de soporte oracle. El autor advierte que son casos reutilizados, no un test retenido.

| Metrica (32 preguntas fijas) | Revision anterior (8836ba5) | Revision actual |
|---|---|---|
| Respondidas (sin abstención) | 2 | 3 |
| Correctas tras revisión de fuente | 1 | 2 |
| Incorrectas o no respuesta | 1 no respuesta circular | 1 respuesta incorrecta |
| Abstenciones | 30 (93,75%) | 29 (90,625%) |
| Enunciado seleccionado preservado | sí | sí (3/3) |
| Llamadas fallidas, truncamientos, violaciones de veto | 0 | 0 |

Controles y recuperación:

| Prueba | Resultado |
|---|---|
| Controles de omisión de fuente (8) | 8/8 abstención |
| Controles de sustitución de fuente (8) | 8/8 abstención |
| Fixture de conflicto de puerta | abstención |
| Recuperación MiniLM top-1 / top-5 (64 pasajes) | 100% / 100% |
| Solapamiento léxico top-1 / top-5 | 96,875% / 100% |
| Generador, declaración exacta QA2D/SQuAD | 36/128 (anterior 30/128) |
| Generador, token F1 | 0,84 |

El smoke test sobre `docs/pretrained.md` respondió "The preferred model host for TensorCode is nugging Face .", corrompiendo "Hugging Face", y el verificador lo aceptó con 0,836 de soporte. Con el extracto anterior del documento, esta revisión sí se abstuvo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,1 GB en safetensors, lo que sugiere que la inferencia en FP32 requiere aproximadamente 2 GB solo para pesos, más el overhead de los componentes auxiliares (flan-t5-small, flan-t5-base, Electra, MiniLM).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: probablemente sí por tamaño de pesos, pero no confirmado por el autor.
- Opciones de despliegue: la única vía documentada es la librería TensorCode (`Chatbot.from_pretrained`), con la versión 0.4.0a4 y el commit `090ebc4`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría. Las alternativas conceptuales serían sistemas de QA con recuperación y abstención (por ejemplo, pipelines RAG con verificación), pero no se aportan métricas de esos sistemas en la documentación disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tensorcode-chatbot-cognitive-experimental-001 | 517.246.628 | no disponible | no disponible | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Fiabilidad factual muy baja: solo 2 de 32 respuestas correctas, y el único error emitido es una afirmación factual incorrecta (fecha de nacimiento del primer oficial de EgyptAir 990 respondida con la fecha del accidente).
- El verificador puede dar soporte falso a afirmaciones incorrectas (0,836 de soporte en el caso EgyptAir 990) y aceptó una corrupción textual en el smoke test (0,864 de soporte).
- El smoke test de QA documental corrompió "Hugging Face" como "nugging Face"; la competencia en QA documental no está establecida según el propio autor.
- La evaluación usa 32 casos reutilizados de revisiones anteriores, no un conjunto retenido; tres respuestas son muestra insuficiente para estimar fiabilidad.
- La revisión de corrección es una revisión asistente, no anotación humana independiente.
- La calibración SNLI no proporciona probabilidades de verdad calibradas para QA sobre evidencia.
- El modelo solo soporta inglés y requiere que el usuario aporte la evidencia explícitamente; no recupera fuentes por sí mismo en el flujo principal.
- Dependencia estricta de una versión concreta de TensorCode (0.4.0a4, commit `090ebc4`); los pesos anteriores solo cargan con el commit `6607a8b`.
- Licencia no especificada: no se puede confirmar el uso comercial.
- Riesgo de alucinación mitigado parcialmente por la abstención, pero no eliminado.
- Sesgos conocidos: no documentados en la información disponible.
- Cero descargas y cero likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jacob-valdez/tensorcode-chatbot-cognitive-experimental-001
- Repositorio relacionado (ranker Electra): https://huggingface.co/jacob-valdez/tensorcode-investigator-hotpot-001
- Revisión anterior: https://huggingface.co/jacob-valdez/tensorcode-chatbot-cognitive-experimental-001/tree/8836ba59275dc6d8ceeb04462b4191beb9813452
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
