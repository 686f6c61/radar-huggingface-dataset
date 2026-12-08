# mradermacher/Eduardo-4b-GGUF

## Resumen

Eduardo-4b es un modelo de lenguaje de aproximadamente 4.841 millones de parámetros (4,84 B) desarrollado por el grupo eth-nlped y especializado en educación, tutoría y pedagogía matemática. Se trata de un modelo ajustado mediante aprendizaje por refuerzo (reinforcement learning) sobre conversaciones multi-turno, según indican sus etiquetas y el pipeline declarado. La versión aquí documentada es una cuantización GGUF estática producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo está pensado para asistir en tareas de tutoría educativa, resolución de problemas matemáticos paso a paso y diálogo pedagógico. Su entrenamiento con RL multi-turno sugiere un énfasis en mantener coherencia a lo largo de interacciones educativas, no solo en respuestas puntuales. El idioma declarado es únicamente inglés, lo que limita su uso directo en castellano.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo educativo de 4,8 B en equipos locales, con cuantizaciones que van desde 2,3 GB (Q2_K) hasta 9,8 GB (f16), y con un suplemento multimodal (mmproj) que sugiere capacidad de visión en el modelo base. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; pipeline de reinforcement-learning) |
| Parámetros totales | 4.841.450.496 (4,84 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | inglés (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer de 4,84 B de parámetros. El modelo base (eth-nlped/Eduardo-4b) se presenta con pipeline de reinforcement-learning y etiquetas que apuntan a multi-turn-rl, lo que indica un ajuste mediante RL sobre diálogos multi-turno orientados a educación y pedagogía. El conjunto de datos empleado se identifica como dmacjam/eduardoRL-transfer-dataset.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineamiento más allá del RL multi-turno mencionado. La presencia de un suplemento multimodal (mmproj) en la cuantización sugiere que el modelo base incorpora un codificador visual, aunque la model card no lo confirma explícitamente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo educativo multi-turno.
- Tutoría y explicación pedagógica, con énfasis declarado en matemáticas y resolución de problemas.
- Razonamiento paso a paso en contextos de enseñanza (según las etiquetas de pedagogía y math).
- Posible capacidad multimodal (visión) por la presencia de archivos mmproj en la cuantización, aunque no se confirma en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el RL multi-turno sugiere cierta tolerancia a interacciones encadenadas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Tutoría matemática interactiva: el modelo puede guiar a un estudiante paso a paso en la resolución de problemas, manteniendo el hilo a lo largo de varios turnos gracias a su entrenamiento con RL multi-turno.
- Asistente de refuerzo educativo en plataformas de e-learning: integrado como backend conversacional para explicar conceptos y corregir ejercicios en inglés, con despliegue local vía llama.cpp.
- Generación de explicaciones pedagógicas: producir explicaciones graduadas por dificultad para materiales didácticos, aprovechando el ajuste orientado a pedagogía.
- Práctica de conversación guiada: simular un tutor que formula preguntas y evalúa respuestas del alumno en sesiones multi-turno.
- Evaluación formativa automatizada: analizar respuestas de estudiantes y ofrecer retroalimentación constructiva en inglés, con la ventaja de ejecutarse en hardware de consumo.
- Prototipado de investigación en RL educativo: servir como base para experimentos de ajuste fino o evaluación de técnicas de RL multi-turno en dominios de tutoría, dado su origen en ese pipeline.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse localmente con cuantizaciones de 3-4 GB, permite procesar datos de estudiantes sin enviarlos a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB con Q4_K_M (3,2 GB de pesos) o Q4_K_S (3,0 GB); alrededor de 5-6 GB con Q8_0 (5,3 GB); en torno a 10-12 GB con f16 (9,8 GB).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100/H100 solo necesarias para f16 con lotes grandes o fine-tuning.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más usando cuantizaciones Q4 o Q5; incluso en 4 GB con Q2_K o Q3_K_S (2,3-2,4 GB).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF; el modelo base en safetensors podría servirse con vLLM o TGI, aunque no se confirma compatibilidad.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Eduardo-4b (esta ficha) | 4,84 B | no disponible | en | cc-by-4.0 | GGUF, safetensors | Especializado en tutoría y matemáticas vía RL multi-turno |
| Modelos educativos de ~4 B (genéricos) | ~4 B | variable | multi | variable | safetensors, GGUF | No disponible comparativa directa con benchmarks |
| Alternativas de propósito general ~7 B | ~7 B | variable | multi | variable | safetensors, GGUF | Mayor tamaño; no especializados en pedagogía |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa fiable con alternativas concretas. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con un dataset específico de tutoría, puede reflejar sesgos de ese corpus.
- Riesgo de alucinación: presente como en cualquier modelo de 4,8 B; en contextos matemáticos puede producir pasos incorrectos con apariencia de corrección.
- Limitaciones de contexto e idioma: solo inglés declarado; la longitud de contexto no se especifica, lo que dificulta planificar conversaciones largas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar al autor original (eth-nlped) y al cuantizador (mradermacher) según corresponda.
- Caveats para producción: la model card no documenta evaluación, alineamiento ni seguridad; no se confirma tool calling ni soporte de agentes; la capacidad multimodal (mmproj) no está descrita formalmente.
- El modelo base tiene pocas descargas y ninguna valoración (0 likes), lo que reduce la evidencia comunitaria sobre su calidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Eduardo-4b-GGUF
- Modelo base: https://huggingface.co/eth-nlped/Eduardo-4b
- Cuantizaciones ponderadas/iMatrix: https://huggingface.co/mradermacher/Eduardo-4b-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Eduardo-4b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/dmacjam/eduardoRL-transfer-dataset
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
