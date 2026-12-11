# MaxMillion404/MaxGPT-3.5

## Resumen

MaxGPT-3.5 es un modelo de lenguaje de 235 millones de parámetros (252.135.424 según los pesos en safetensors) desarrollado por Maxwell Brohm bajo el identificador MaxMillion404. Se trata de la versión con ajuste fino supervisado para chat de MaxGPT-3, un modelo construido desde cero en PyTorch sin pesos preentrenados y sin la librería `transformers`. El objetivo del proyecto es demostrar que un transformer pequeño, entrenado íntegramente por un autor individual, puede adquirir un formato de asistente coherente y responder de forma estructurada a preguntas del usuario.

La relevancia del modelo es fundamentalmente educativa y de investigación: documenta de forma transparente el proceso de entrenamiento (300K pasos, learning rate 5e-5, unas 16 horas en una RTX 5070) y publica una evaluación humana ciega de 96 respuestas. No compite con modelos de producción, sino que sirve como referencia reproducible de cómo evoluciona un modelo de 23M a 235M parámetros dentro de la familia MaxGPT.

Arquitectura transformer decoder de 16 bloques por 1024 de anchura, con una ventana de contexto de 1.024 tokens y entrenamiento exclusivamente en inglés. La licencia Apache 2.0 permite uso comercial, aunque las capacidades reales del modelo están muy limitadas por su tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder (GPT), 16 bloques x 1024 de anchura |
| Parámetros totales | 252.135.424 (aproximadamente 235M según el autor) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), con código propio en PyTorch |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo GPT con 16 bloques y anchura 1.024, entrenado desde cero en PyTorch sin pesos preentrenados y sin usar la librería `transformers`. MaxGPT-3.5 parte de los pesos de MaxGPT-3 y aplica un ajuste fino supervisado (SFT) sobre datos exclusivamente de chat durante aproximadamente una época: 300K pasos con learning rate 5e-5, lo que supuso unas 16 horas de entrenamiento en una única RTX 5070.

Una innovación destacable es el enmascaramiento de la pérdida a nivel de byte: la función de pérdida solo contabiliza los tokens del asistente, de modo que el modelo aprende a responder en lugar de imitar al usuario. El entrenamiento terminó con una pérdida de entrenamiento de aproximadamente 1,87 y de validación de 1,95, con ambas curvas muy próximas, lo que sugiere ausencia de sobreajuste severo. El formato de prompt es fijo: `USER: pregunta\nASSISTANT: respuesta`, y el tokenizador aprendió el final de la pregunta junto con `ASSISTANT: ` (con espacio) como una sola pieza. El autor corrigió en diciembre de 2026 los scripts de inferencia, que antes terminaban el prompt sin el espacio final y producían respuestas que empezaban a mitad de frase; los pesos no cambiaron.

## Capacidades

- Generación de texto en inglés con formato de asistente limpio (`USER:` / `ASSISTANT:`).
- Conversación multi-turno dentro de la ventana de 1.024 tokens.
- Resolución de referencias a turnos anteriores: según la evaluación humana del autor, pasó del 25% al 58% en resolver una referencia a través de turnos (3/12 a 7/12).
- Uso de contexto previo de forma general: del 19% al 31% tras el ajuste de chat.
- Respuestas que se mantienen en el tema con más frecuencia que MaxGPT-3.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No se documenta capacidad multilingüe: solo inglés.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: sirve para ilustrar en cursos y talleres cómo un transformer de 235M parámetros adquiere formato de chat mediante SFT con enmascaramiento de pérdida a nivel de byte.
- Prototipado de interfaces conversacionales simples: puede integrarse en un chatbot de juguete o en una demo local que responda a preguntas cortas en inglés, con expectativas ajustadas a su tamaño.
- Investigación sobre olvido de contexto: el autor documenta que el modelo no recuerda un nombre mencionado antes en la conversación, lo que lo convierte en un caso de estudio útil para investigar la retención de información en modelos pequeños.
- Reproducción de experimentos de SFT: el repositorio incluye código de entrenamiento e inferencia, lo que permite replicar el ajuste fino y comparar variantes de enmascaramiento de pérdida.
- Evaluación de metodologías de grading humano: el repositorio publica las 96 respuestas y sus calificaciones ciegas, útiles como material para diseñar protocolos de evaluación cualitativa.
- Inferencia en hardware de consumo: al caber en una GPU doméstica (RTX 5070) y ejecutarse también en CPU y Apple MPS, es adecuado para pruebas offline sin infraestructura de servidor.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar (MMLU, HumanEval, GSM8K). La única evaluación disponible es un grading humano ciego de las 96 respuestas de un test multi-turno de 12 conversaciones, con el modelo oculto y las respuestas barajadas:

| Métrica (evaluación humana ciega) | MaxGPT-3 | MaxGPT-3.5 |
|---|---|---|
| Resolución de referencia a través de turnos | 25% (3/12) | 58% (7/12) |
| Uso de contexto previo en general | 19% | 31% |
| Calidad en un solo turno (sobre 5) | 2,5 | 2,3 |

El autor advierte que estos resultados se midieron antes de la corrección del formato de prompt de diciembre de 2026 y no se han vuelto a ejecutar. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 252M parámetros en fp32 los pesos ocupan aproximadamente 1 GB; en fp16, unos 0,5 GB. El repositorio ocupa 1,0 GB.
- GPU recomendadas: el autor entrenó en una RTX 5070; cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente para inferencia.
- Cabe en GPU consumer: sí, en tarjetas de gama media y baja (RTX 3060, RTX 4060, RTX 5070, entre otras).
- Opciones de despliegue: el autor proporciona `run.py` con PyTorch y safetensors, con soporte para CUDA, Apple MPS y CPU. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación de ejemplo muestrea 120 tokens con temperatura 0,3 y top-k 50.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MaxGPT-3.5 | 235M | 1.024 | Apache 2.0 | Hugging Face, código propio | SFT de chat sobre MaxGPT-3, sin `transformers` |
| MaxGPT-3 | 235M | 1.024 | No disponible en la información | Hugging Face (familia MaxGPT) | Mismo tamaño, sin ajuste de chat |
| MaxGPT-Mini (Neo series) | 113M | 1.024 | No disponible en la información | Hugging Face (familia MaxGPT) | GQA, RoPE, SwiGLU; SFT y DPO |
| GPT-2 small (referencia externa) | 124M | 1.024 | MIT | Hugging Face | Referencia habitual para modelos pequeños desde cero |

No se dispone de datos de benchmarks comparativos con modelos externos a la familia MaxGPT en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que el contenido de las respuestas es a menudo incorrecto: es un modelo de 235M parámetros, con alta probabilidad de alucinación.
- No puede recordar un nombre mencionado anteriormente en la conversación, una limitación documentada explícitamente.
- La calidad en un solo turno empeoró ligeramente tras el ajuste de chat (de 2,5 a 2,3 sobre 5).
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o conversaciones extensas.
- El formato de prompt es estricto: si se omite el espacio final tras `ASSISTANT:`, las respuestas pueden empezar a mitad de frase.
- Los resultados de evaluación se midieron antes de la corrección del formato de prompt y no se han vuelto a ejecutar.
- Aunque la licencia Apache 2.0 permite uso comercial, las capacidades reales hacen desaconsejable su uso en producción para tareas que requieran fiabilidad.
- No se documentan sesgos específicos, pero al entrenarse solo en inglés y con datos no descritos, es probable que herede sesgos del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaxMillion404/MaxGPT-3.5
- Repositorio de código y documentación: https://github.com/MaxwellBrohm/MaxGPT
- Sitio del autor: https://maxwellbrohm.com
