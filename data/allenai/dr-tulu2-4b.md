# allenai/DR-Tulu2-4B

## Resumen

DR-Tulu2-4B es un modelo denso de 4 000 millones de parámetros desarrollado por el Allen Institute for AI (Ai2) en colaboración con la University of Washington, la University of Waterloo y la Carnegie Mellon University, especializado en tareas de *deep research* (investigación profunda). Se construye sobre Qwen3.5-4B mediante un post-entrenamiento con aprendizaje por refuerzo (RL) aplicado directamente al modelo base, sin SFT ni destilación de un profesor. Su propósito es responder preguntas de forma iterativa: emite búsquedas, lee documentos y razona sobre los resultados a lo largo de múltiples turnos hasta producir una respuesta corta o un informe extenso.

El modelo se entrena con entornos de búsqueda simulados que usan almacenes de datos locales en lugar de la web en vivo, lo que hace la búsqueda reproducible y evita límites de tasa, caídas de servicio y costes por consulta de API de terceros. Según la model card, alcanza resultados de estado del arte entre agentes de deep research abiertos en 9 de 10 benchmarks. Está entrenado con una ventana de contexto de 128 000 tokens y permite hasta 150 llamadas a herramientas por *rollout*.

Es relevante ahora porque ofrece, con licencia Apache 2.0 y pesos abiertos, un agente de investigación completo y de tamaño contenido (4B) que puede desplegarse en hardware modesto, además de un framework asociado (DR-Anything) para crear nuevos entornos de búsqueda y continuar el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (post-entrenado desde Qwen3.5-4B) |
| Parámetros totales | 4 539 265 536 (4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DR-Tulu2-4B es un transformer denso de 4B parámetros derivado de Qwen3.5-4B. El post-entrenamiento se realiza con aprendizaje por refuerzo directamente sobre el modelo base, sin una fase de SFT ni destilación de un modelo profesor. El entrenamiento se lleva a cabo de forma secuencial sobre tres entornos: primero web general (DR-Tulu2-Web), después ciencia (DR-Tulu2-Science) y finalmente finanzas (DR-Tulu2-Finance), lo que refleja cómo puede adaptarse el modelo en la práctica.

La innovación principal es el uso de entornos de búsqueda simulados con almacenes de datos locales, en lugar de búsquedas web en vivo, para hacer el proceso reproducible y evitar dependencias de API externas. El modelo se entrena con una ventana de 128K tokens y hasta 150 llamadas a herramientas por episodio, lo que le permite razonar sobre documentos extensos y encadenar muchas acciones de búsqueda y lectura. El framework DR-Anything permite a los usuarios crear nuevos entornos de búsqueda y continuar el entrenamiento sobre ellos.

## Capacidades

- Generación de texto y razonamiento multi-turno orientado a la búsqueda de información.
- Emisión de consultas de búsqueda y lectura de documentos a través de herramientas.
- Llamadas a herramientas (*tool calling*): búsqueda y terminal web.
- Razonamiento agéntico multi-paso con hasta 150 llamadas a herramientas por episodio.
- Producción de respuestas cortas o informes extensos con síntesis de fuentes.
- Capacidad de operar sobre entornos de búsqueda locales o APIs de búsqueda web.
- Soporte de entrada image-text-to-text según los tags del repositorio (no detallado en la model card).
- Capacidades multilingües: limitadas al inglés.

## Casos de uso

- Investigación documental automatizada: el modelo puede recibir una pregunta de investigación, emitir búsquedas sucesivas, leer los documentos recuperados y sintetizar un informe con las fuentes, gracias a su ventana de 128K tokens y a su entrenamiento específico en entornos de búsqueda.
- Revisión de literatura científica: al haber sido entrenado secuencialmente en el dominio científico (DR-Tulu2-Science), puede navegar por corpus académicos y extraer hallazgos relevantes para un informe.
- Análisis financiero: el entrenamiento final en DR-Tulu2-Finance le permite buscar y sintetizar información de mercado o informes financieros para producir resúmenes.
- Asistente de atención al cliente con base de conocimiento: puede conectarse a un almacén local de documentación y responder consultas multi-turno recuperando y citando pasajes relevantes.
- Generación de informes de inteligencia competitiva: puede rastrear múltiples fuentes sobre una empresa o sector y consolidar los hallazgos en un documento estructurado.
- Verificación de hechos: puede buscar afirmaciones en distintas fuentes y contrastar la evidencia, reteniendo los pasajes de soporte para revisión humana.
- Creación de entornos de búsqueda a medida: mediante DR-Anything, un equipo puede definir un corpus propio (por ejemplo, documentación interna) y continuar el entrenamiento del modelo para ese dominio.

## Benchmarks y rendimiento

La model card afirma que DR-Tulu2-4B alcanza resultados de estado del arte entre agentes de deep research abiertos en 9 de 10 benchmarks, pero no se incluyen en la información disponible las tablas con los valores numéricos de dichos benchmarks ni las comparaciones detalladas.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de 4B en precisión completa se requieren aproximadamente 9 GB (el repositorio ocupa 9,1 GB), y menos con cuantización de 8 o 4 bits.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, una GPU consumer de gama alta (RTX 4090, 24 GB) o superior (A100, H100) es suficiente para inferencia en precisión completa.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 12-24 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- Opciones de despliegue: transformers (librería indicada); compatible con endpoints. No se detallan vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento numérico de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A continuación se indican los datos estructurales conocidos del modelo frente a su base:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| DR-Tulu2-4B | 4B (denso) | 128K | Apache 2.0 | Agente de deep research con RL |
| Qwen3.5-4B (base) | 4B (denso) | no disponible | no disponible | Modelo generalista |
| Otros agentes de deep research abiertos | no disponible | no disponible | no disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en deep research y no está pensado para otros usos agénticos, como programación abierta, ni para responder únicamente con conocimiento paramétrico.
- Solo soporta inglés, lo que limita su uso en otros idiomas.
- Riesgo de alucinación: puede producir informes persuasivos que citan fuentes reales para afirmaciones no respaldadas; se recomienda conservar los pasajes de soporte y verificar que cada cita respalde su afirmación.
- Riesgo de uso indebido: podría recopilar datos dispersos sobre personas u organizaciones (phishing o suplantación) o combinar información para guiar usos dañinos; se recomienda filtrar solicitudes y salidas, y requerir aprobación humana antes de que las herramientas conectadas envíen mensajes.
- Una vez publicados los pesos, terceros pueden modificarlos, redistribuirlos o conectarlos a otras herramientas, y Ai2 no puede revocar copias ya descargadas.
- Licencia Apache 2.0 permite uso comercial, pero Ai2 la orienta a investigación y educación conforme a sus Responsible Use Guidelines.
- No se detallan sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/DR-Tulu2-4B
- Repositorio de código: https://github.com/allenai/dr-tulu2
- Paper: https://allenai.org/papers/dr-tulu2
- Colección en Hugging Face: https://huggingface.co/collections/allenai/dr-tulu2
- Dataset web: https://huggingface.co/datasets/allenai/dr-tulu2-web
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Responsible Use Guidelines: https://allenai.org/responsible-use
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
