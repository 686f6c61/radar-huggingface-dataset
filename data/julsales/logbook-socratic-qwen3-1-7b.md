# julsales/logbook-socratic-qwen3-1.7b

## Resumen

Logbook Socratic Tutor es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario julsales para la aplicación de estudio Logbook. Se trata de un tutor conversacional bilingüe (portugués e inglés) entrenado con una metodología socrática, es decir, orientado a guiar al estudiante mediante preguntas en lugar de proporcionar respuestas directas. El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parámetros y se distribuye cuantizado a Q4_K_M en formato GGUF, con un tamaño de aproximadamente 1,1 GB.

El ajuste se realizó mediante QLoRA con rango 16 y alpha 32 sobre 8.033 ejemplos bilingües fundamentados en preguntas reales del examen ENEM (el examen nacional de acceso a la universidad en Brasil), incluyendo modos de conversación con notas y de recuperación de información. El resultado se fusionó con el modelo base y se cuantizó para su despliegue ligero mediante Ollama.

Su relevancia radica en ser un ejemplo de especialización educativa de bajo coste computacional: un modelo de 1,7 mil millones de parámetros que cabe en hardware de consumo y que puede ejecutarse localmente en contextos de tutoría. La licencia Apache 2.0 facilita su reutilización comercial. No obstante, el modelo no cuenta con descargas ni valoraciones en el momento de la consulta y su pipeline no está declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); el modelo base admite otras cuantizaciones GGUF |
| Idiomas soportados | Portugues, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q4_K_M); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer denso de Qwen3-1.7B, con atención estándar y sin componentes MoE. Sobre esta base se aplicó un ajuste fino supervisado mediante QLoRA con rango 16 y alpha 32, entrenado sobre 8.033 ejemplos bilingües en portugués e inglés. Los datos están fundamentados en preguntas reales del examen ENEM e incluyen dos modos de interacción: conversación con notas del estudiante y recuperación de información.

Tras el entrenamiento, los adaptadores se fusionaron con el modelo base y el resultado se cuantizó a Q4_K_M en formato GGUF, generando un artefacto de aproximadamente 1,1 GB con SHA-256 `61f94a1a171e954559e240b930adcd7f0b5904b421bf8150e38d299bb0a530e2` y etiqueta de release `v1`. No se documentan en la información disponible detalles sobre el volumen total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en portugués e inglés, orientada a la tutoría educativa.
- Estilo socrático: guía al estudiante mediante preguntas y pistas en lugar de respuestas directas.
- Modo de conversación con notas: integra el contenido de apuntes del estudiante en el diálogo.
- Modo de recuperación: responde a partir de material de referencia recuperado.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Tutoría socrática para estudiantes de secundaria: el modelo guía al alumno con preguntas progresivas en lugar de dar la solución, adecuado para preparación del ENEM en portugués.
- Aplicación de estudio con notas personales: el estudiante sube sus apuntes y el modelo conversa sobre ellos en modo note-chat, ayudando a repasar contenidos.
- Recuperación aumentada sobre material de referencia: en modo retrieval, el modelo responde apoyándose en textos recuperados, útil para consultas sobre temario concreto.
- Despliegue local en dispositivos modestos: con 1,1 GB en Q4_K_M, puede ejecutarse en portátiles y equipos sin GPU dedicada mediante Ollama.
- Prototipado de asistentes educativos bilingües: sirve como base para experimentar con fine-tuning educativo en portugués e inglés.
- Práctica de conversación guiada: el formato socrático permite entrenar la argumentación del estudiante mediante diálogos estructurados.
- Integración en entornos sin conexión: al ejecutarse localmente, es viable en aulas con conectividad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantización Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: Ollama (recomendado por el autor), llama.cpp y otros runners compatibles con GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| logbook-socratic-qwen3-1.7b | 1,72 B | no disponible | Apache 2.0 | GGUF Q4_K_M | Tutor socratico bilingue pt/en |
| Qwen/Qwen3-1.7B (base) | 1,72 B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo generalista sin especializacion educativa |
| Otros tutores educativos de ~1-2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de comparables verificables en la informacion |

La comparación directa con alternativas especializadas en tutoría socrática no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: entrenado para tutoría socrática en portugués e inglés; su rendimiento fuera de ese dominio puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo de 1,7 B, puede generar contenido incorrecto, especialmente en materias técnicas o matemáticas.
- Idiomas limitados: solo portugués e inglés; no se garantiza calidad en castellano u otros idiomas.
- Contexto no documentado: se desconoce la longitud de contexto efectiva tras el ajuste.
- Dataset pequeño: 8.033 ejemplos es un volumen reducido, lo que puede limitar la generalización.
- Sin validación pública: cero descargas y cero valoraciones en el momento de la consulta; no hay evidencia externa de calidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B, también Apache 2.0.
- En producción, requiere evaluación propia y filtros de seguridad para uso con menores.

## Enlaces

- Hugging Face: https://huggingface.co/julsales/logbook-socratic-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Descarga con Ollama: `ollama pull hf.co/julsales/logbook-socratic-qwen3-1.7b:Q4_K_M`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
