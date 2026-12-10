# LYS2004/wku-chatbot-run08

## Resumen

wku-chatbot-run08 es un ajuste fino mediante LoRA del modelo Qwen/Qwen2.5-0.5B-Instruct, publicado por el usuario LYS2004 en Hugging Face. No se trata de un modelo de propósito general, sino de un adaptador especializado en responder preguntas sobre la Universidad Wonkwang (원광대학교) basándose en un conjunto cerrado de cinco documentos de referencia. El modelo ha sido entrenado para emitir respuestas en un contrato JSON estricto con tres claves: `answers`, `sources` y `abstain`.

El modelo resuelve un problema muy acotado: un chatbot de evaluación académica (asignatura de fin de curso) que debe responder preguntas factuales y compuestas sobre la universidad, citar las fuentes correctas y abstenerse cuando la información no está en los documentos. Con 494 millones de parámetros, es un modelo extremadamente pequeño orientado a un dominio cerrado, no a conversación abierta.

Su relevancia es limitada fuera del contexto del proyecto: es un artefacto de evaluación con 90 preguntas de entrenamiento, licencia Apache-2.0 heredada del modelo base y soporte exclusivo del idioma coreano. Resulta útil como ejemplo de ajuste fino LoRA para tareas de extracción factual con citación de fuentes y control de abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajustado con LoRA y fusionado con el modelo base |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | GGUF f16 (único artefacto publicado) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`wku-run-08.gguf`, 994 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct (revisión `7ae557604adf67be50417f59c2c2f167def9a775`), un transformer decoder-only de 0,5 mil millones de parámetros. Sobre él se aplicó un LoRA de rango 16 sobre 7 capas lineales, que posteriormente se fusionó con el modelo base y se convirtió a GGUF en precisión f16. El entrenamiento consistió en 5 épocas (115 pasos) con tasa de aprendizaje 0,0002 sobre GPU CUDA, con una duración total de 85,3 segundos y una pérdida media de 0,0525.

El conjunto de entrenamiento es muy reducido: 90 preguntas (43 factuales, 23 compuestas y 24 de tipo "desconocido" o abstención), derivadas de 40 ejemplos iniciales de la plantilla del proyecto y ampliadas manualmente con ayuda de herramientas de IA. Las preguntas de validación y las 20 preguntas públicas quedaron excluidas del entrenamiento mediante comprobaciones automáticas (`uv run check` y `uv run train`). No se documenta uso de RLHF ni DPO; el ajuste es supervisado sobre pares pregunta-respuesta con documentos de referencia inyectados por el arnés (`src/student_bot`).

## Capacidades

- Generación de respuestas JSON con contrato fijo de tres claves (`answers`, `sources`, `abstain`).
- Extracción de hechos a partir de documentos de referencia proporcionados en el contexto por el arnés.
- Composición de respuestas que combinan información de varios documentos (preguntas de tipo composite).
- Abstención explícita (`abstain: true`) cuando la información no figura en los documentos de referencia.
- Citación de fuentes mediante identificadores de documento (`wku-history`, `wku-values`, `wku-symbols`, `wku-location`, `wku-services`).
- Manejo de preguntas con múltiples subpreguntas y formato de lista de respuestas.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- No está diseñado para conversación general ni para uso fuera del arnés de evaluación.

## Casos de uso

- Evaluación académica de ajuste fino: sirve como referencia reproducible de un pipeline LoRA completo (entrenamiento, fusión, conversión a GGUF, evaluación con rúbrica de 100 puntos) para asignaturas de IA.
- Chatbot de preguntas frecuentes sobre una institución concreta: integrado en un arnés que recupera documentos y los inyecta en el prompt, responde consultas factuales sobre historia, símbolos, ubicación y servicios de la universidad.
- Extracción factual con citación de fuentes: el contrato JSON permite auditar qué documento respalda cada respuesta, útil en sistemas donde la trazabilidad es requisito.
- Control de abstención en dominios cerrados: el modelo aprende a rechazar preguntas cuya respuesta no está en el corpus, patrón reutilizable en asistentes documentales con riesgo de alucinación.
- Prototipado de bajo coste: con 494 millones de parámetros y un GGUF de 994 MB, puede ejecutarse en CPU o GPU de gama baja para validar flujos de recuperación aumentada antes de escalar a modelos mayores.
- Docencia sobre limitaciones de los LLM: los fallos documentados (confusión de años, fuentes incorrectas, respuestas parciales en preguntas compuestas) constituyen material didáctico sobre evaluación rigurosa y análisis de errores.
- Despliegue local con Ollama: la model card indica compatibilidad con Ollama 0.34.2, lo que facilita probar el modelo en un portátil sin infraestructura adicional.

## Benchmarks y rendimiento

Los datos de la model card corresponden a una rúbrica propia de evaluación (100 puntos) sobre dos conjuntos de 20 preguntas, no a benchmarks estándar como MMLU o HumanEval.

| Conjunto | Preguntas | Total | Fact | Composite | Unknown |
|---|---:|---:|---:|---:|---:|
| valid | 20 | 93,70 | 100,00 | 93,50 | 75,00 |
| public | 20 | 95,40 | 98,33 | 82,00 | 100,00 |

Fallos destacados en valid: una respuesta a pregunta no respondible (valid-20, penalización de 100 puntos) y una respuesta compuesta incompleta con fuente errónea (valid-14). En public, los fallos se concentran en citación de fuentes incorrectas (public-09, public-14, public-16) y en una respuesta compuesta que fusionó dos valores en una sola cadena (public-15). No se han publicado resultados en benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en f16 (994 MB de pesos más overhead de contexto); en cuantizaciones de 4 bits cabría en menos de 1 GB, aunque solo se publica el GGUF f16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1650, e incluso iGPU con suficiente memoria compartida).
- Opciones de despliegue: Ollama (versión 0.34.2 citada en la model card), llama.cpp por tratarse de GGUF; vLLM y TGI requerirían convertir el modelo fusionado a safetensors, no publicado.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por respuesta en GPU y de decenas a pocos cientos de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| wku-chatbot-run08 | 494 M | no disponible | Apache-2.0 | QA cerrado sobre universidad, salida JSON | GGUF en HF |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (según ficha oficial de Qwen) | Apache-2.0 | Asistente general, multilingüe | safetensors, GGUF en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32 768 tokens (según ficha oficial de Qwen) | Apache-2.0 | Asistente general, multilingüe | safetensors, GGUF en HF |

El modelo solo es comparable en tamaño con su base; frente a ella pierde generalidad y capacidades multilingües, pero gana adherencia al contrato JSON y abstención en su dominio. No se dispone de datos para comparar rendimiento con otros ajustes LoRA similares.

## Limitaciones y advertencias

- No es un modelo de conversación general: sin el arnés `src/student_bot` que inyecta instrucciones de sistema y documentos de referencia, no produce respuestas válidas.
- Riesgo de alucinación documentado: en valid-20 respondió "1967" a una pregunta cuya respuesta correcta era la abstención; en valid-14 confundió el año de fundación (1953) con el de instalación del posgrado (1967).
- Errores de citación frecuentes: en public, cuatro de veinte preguntas perdieron puntos por fuentes incorrectas u omitidas.
- Dominio extremadamente estrecho: solo cubre hechos de cinco documentos sobre la Universidad Wonkwang; cualquier pregunta fuera de ese corpus debe rechazarse.
- Idioma limitado al coreano; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Entrenamiento con solo 90 ejemplos, lo que limita la generalización y aumenta el sobreajuste a los formatos exactos de las preguntas de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero la utilidad práctica fuera del proyecto académico es mínima.
- Fecha de creación indicada como 2026-12-10, posterior a la fecha actual; conviene verificar la integridad del repositorio antes de reutilizarlo.
- Sin descargas ni "likes" en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LYS2004/wku-chatbot-run08
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
