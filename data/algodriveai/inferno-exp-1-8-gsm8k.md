# AlgoDriveAI/Inferno-Exp-1.8-GSM8K

## Resumen

Inferno-Exp-1.8-GSM8K es un checkpoint experimental de 139 millones de parámetros desarrollado por AlgoDriveAI dentro de su serie Inferno, orientado específicamente a la resolución de problemas matemáticos de nivel escolar (GSM8K). El modelo se entrena desde cero y produce razonamiento paso a paso en inglés dentro de un bloque delimitado por etiquetas think, tras el cual emite una solución breve y una respuesta final encerrada en `\boxed{}`. Toda la aritmética se ejecuta dentro del propio modelo: no emplea intérprete de código, calculadora ni verificador externo.

La relevancia de esta ficha radica en que documenta un experimento de investigación, no un modelo de propósito general. Con 139M de parámetros y una ventana de contexto de 4.096 tokens, es lo bastante pequeño para ejecutarse en CPU, y su receta de entrenamiento (pretraining sintético con énfasis en matemáticas, ajuste fino supervisado sobre soluciones verificadas y RL que premia únicamente respuestas correctas y bien formateadas) resulta interesante como referencia metodológica para modelos pequeños de razonamiento.

El modelo duplica la precisión de su predecesor, Inferno-Exp-1.5-GSM8K, pasando de 8,87% a 17,66% en GSM8K zero-shot con decodificación greedy. Sin embargo, tras el ajuste matemático deja de responder bien a indicaciones no matemáticas, por lo que debe evaluarse estrictamente como un razonador especializado y no como un asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con GQA (custom_code) |
| Parámetros totales | 138.689.280 (139M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con atención de consultas agrupadas (GQA) y requiere `custom_code` para cargarse con Transformers. El modelo se entrena desde cero (no es un ajuste fino de un modelo publicado), sobre datos sintéticos diversos de carácter general con prioridad explícita para las matemáticas; la model card deja el tamaño total del corpus de pretraining como pendiente (TODO).

El pipeline de post-entrenamiento consta de dos fases: primero un ajuste fino de razonamiento sobre soluciones paso a paso verificadas, y después una fase de aprendizaje por refuerzo que recompensa únicamente respuestas correctas y correctamente formateadas. El resultado es un formato de salida muy estable: el 99% de las respuestas usan correctamente el bloque de etiquetas think y el 98% terminan limpiamente con una respuesta en `\boxed{}`. La innovación destacable no es arquitectónica sino de formato y receta: razonamiento en lenguaje natural íntegramente dentro del modelo, sin ejecución de código, con una tasa de parada limpia muy alta para su tamaño.

## Capacidades

- Razonamiento aritmético de varios pasos sobre problemas matemáticos de nivel escolar, con cálculo interno sin herramientas externas.
- Generación de cadenas de razonamiento en inglés dentro de un bloque de etiquetas think, seguidas de una respuesta final en `\boxed{}`.
- Formato de salida altamente consistente (99% de uso correcto del formato, 98% de parada limpia con respuesta enmarcada).
- Seguimiento de cantidades y operaciones a lo largo de un enunciado de varias frases.
- Muestreo múltiple útil: la respuesta correcta aparece en alguna de 8 muestras en el 38,97% de los problemas.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento configurable.
- Multilingüe: no disponible; el modelo está declarado únicamente en inglés.
- Conocimiento factual muy limitado: no es un almacén de hechos.

## Casos de uso

- Evaluación de recetas de RL para modelos pequeños: el checkpoint sirve como referencia reproducible para estudiar cómo el ajuste fino de razonamiento más RL sobre recompensa de corrección mejora la precisión en GSM8K (de 8,87% a 17,66% con decodificación greedy).
- Investigación sobre formatos de razonamiento: permite analizar la estabilidad del formato de etiquetas think y de la respuesta en `\boxed{}` en modelos de menos de 150M de parámetros, con tasas de formato correcto del 99%.
- Experimentos de decodificación y muestreo: la brecha entre pass@1 (16,45%) y pass@8 (38,97%) lo convierte en un banco de pruebas para técnicas de voto mayoritario y selección de muestras (maj@8 = 20,17%).
- Inferencia en entornos sin GPU: con 139M de parámetros y un repo de 0,6 GB, puede ejecutarse en CPU para pruebas de integración, docencia o demostraciones de razonamiento paso a paso.
- Generación de datos sintéticos de razonamiento matemático: útil para producir trazas de cadena de pensamiento en inglés que después se filtran por corrección, dado su formato de salida predecible.
- Estudio de alineación de formato frente a capacidad: permite medir hasta qué punto un formato de respuesta limpio (98-99% de parada correcta) convive con una precisión baja, como caso de análisis en publicaciones técnicas.
- Prototipado de pipelines de evaluación GSM8K: su prompt canónico (`Question: <question>\nAnswer:`) y su protocolo de grading documentado lo hacen adecuado para validar harness de evaluación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los 1.319 problemas del split de test de GSM8K, zero-shot, con prompt `Question: <question>\nAnswer:` y hasta 1.024 tokens nuevos. Las métricas muestreadas usan 8 muestras por problema (temperatura 0,8, top-k 50, top-p 0,95).

| Métrica | Resultado |
|---|---|
| Precisión greedy (una respuesta por problema) | 17,66% (233/1.319; IC 95% 15,6-19,7%) |
| maj@8 (voto mayoritario de 8 muestras) | 20,17% |
| pass@1 (media de una muestra) | 16,45% ± 0,79 |
| pass@8 (alguna de 8 muestras correcta) | 38,97% |
| Parada limpia (respuesta enmarcada o EOS), greedy / muestreado | 98% / 99% |
| Respuesta en `\boxed{}` tras el bloque think, greedy / muestreado | 98% / 99% |
| Uso correcto del formato de etiquetas think, greedy / muestreado | 99% / 99% |

Comparación con su predecesor:

| Métrica | Inferno-Exp-1.5-GSM8K | Inferno-Exp-1.8-GSM8K |
|---|---|---|
| Parámetros | 76M | 139M |
| Precisión greedy | 8,87% | 17,66% |
| maj@8 | 9,86% | 20,17% |
| pass@1 | 5,61% | 16,45% |
| pass@8 | 25,55% | 38,97% |
| Parada limpia, greedy / muestreado | 88% / 91% | 98% / 99% |
| Post-entrenamiento | solo GRPO | SFT de razonamiento y después RL |
| Formato de respuesta | línea `#### <answer>` | bloque think y `\boxed{}` |

Contexto comparativo publicado por el autor (protocolos distintos, no comparable como leaderboard):

| Modelo | Parámetros | GSM8K | Configuración |
|---|---|---|---|
| SmolLM2-135M | 135M | 1,4% | 5-shot; pretraining de 2T tokens |
| MobileLLM-R1-140M | 140M | 4,1% | post-entrenado, 0-shot pass@1 |
| SmolLM2-360M-Instruct | 360M | 7,4% | 5-shot |
| Inferno-Exp-1.5-GSM8K | 76M | 8,87% | zero-shot, greedy, razonamiento en lenguaje natural |
| MobileLLM-R1-140M-base | 140M | 16,3% | modelo base (paper) |
| Inferno-Exp-1.8-GSM8K | 139M | 17,66% | zero-shot, greedy, etiquetas think, especializado en GSM8K |
| Phi-GSM 125M (TinyGSM) | 125M | 63,1% | soluciones en Python ejecutadas por intérprete; ajuste sobre 1,8B tokens de problemas estilo GSM8K |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 139M de parámetros en fp16 el peso ronda los 0,28 GB, y en cuantizaciones de 8 o 4 bits sería inferior a 0,2 GB, aunque el autor no publica cifras ni variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 o superiores. El autor indica que es lo bastante pequeño para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM efectiva para el modelo y el contexto.
- Opciones de despliegue: Transformers (requiere `custom_code`), text-generation-inference (etiqueta `text-generation-inference` en el repo) y endpoints compatibles. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI más allá de la etiqueta del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inferno-Exp-1.8-GSM8K | 139M | 4.096 | 17,66% (zero-shot, greedy) | Apache 2.0 | Hugging Face |
| Inferno-Exp-1.5-GSM8K | 76M | no disponible | 8,87% (zero-shot, greedy) | no disponible | Hugging Face |
| MobileLLM-R1-140M | 140M | no disponible | 4,1% (0-shot pass@1, model card); 16,3% en el base (paper) | no disponible | Hugging Face |
| SmolLM2-135M | 135M | 8.192 (SmolLM2-135M) | 1,4% (5-shot) | Apache 2.0 | Hugging Face |
| Phi-GSM 125M (TinyGSM) | 125M | no disponible | 63,1% (con intérprete de Python) | no disponible | Hugging Face |

La comparación debe leerse con cautela: los protocolos difieren (zero-shot frente a 5-shot, razonamiento en lenguaje natural frente a ejecución de código). La ventaja de Phi-GSM procede del intérprete que ejecuta las soluciones en Python, una capacidad que Inferno no incorpora.

## Limitaciones y advertencias

- Modelo especializado, no general: tras el ajuste matemático no responde bien a indicaciones no matemáticas; las preguntas generales, de chat o de instrucciones suelen recibir una respuesta de estilo matemático, confusa o ninguna.
- No es un almacén de hechos: con 139M de parámetros retiene muy poco conocimiento del mundo; fallará o inventará datos sobre fechas, nombres, lugares o trivia.
- Riesgo de alucinación en el razonamiento: aunque el formato sea estable, el contenido de los pasos puede ser incorrecto; la precisión greedy es del 17,66%, de modo que la mayoría de las respuestas son erróneas.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Licencia Apache 2.0, que permite uso comercial, pero el propio autor califica el checkpoint como experimento de investigación; no hay garantías de calidad para producción.
- Requiere `custom_code` para cargarse con Transformers, lo que añade complejidad de despliegue y dependencia del código del autor.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- No hay datos publicados sobre cuantizaciones, latencia ni throughput, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.8-GSM8K
- Dataset de evaluación GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Repositorio de referencia de SmolLM2 (comparativa): https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper de MobileLLM-R1 (comparativa): no disponible en la información proporcionada
- Paper de Phi-GSM / TinyGSM (comparativa): no disponible en la información proporcionada
- Blog o repositorio de AlgoDriveAI: no disponible en la información proporcionada
