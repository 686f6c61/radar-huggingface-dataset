# mcp-tool-shop/jam-actions-v1-qwen25-3b

## Resumen

`jam-actions-v1-qwen25-3b` es un conjunto de dos adaptadores LoRA (semillas 13 y 42) entrenados sobre el modelo base Qwen2.5-3B-Instruct por el estudio mcp-tool-shop. El modelo resuelve una tarea muy acotada: dado un catálogo de 54 herramientas (formato MCP) y unos valores acústicos de una canción, el adaptador escribe la resta de cada valor contra su umbral (gate) y emite una etiqueta de fallo o acierto usando el vocabulario exacto del corpus. Está entrenado sobre el dataset `jam-actions-v1` versión 1.1.0 (154 registros de entrenamiento, 59 de test, 96 tomas acústicas).

La relevancia de esta ficha es metodológica: documenta un experimento controlado sobre el número de tomas por canción como factor limitante del aprendizaje, con resultados reproducibles por semilla y comparaciones contra el modelo base en los mismos splits. No es un modelo de propósito general: el propio autor indica que la ruta recomendada para construir encima es el adaptador equivalente sobre Qwen3-4B-Instruct-2507 (Apache-2.0), y que este 3B se publica como registro del hallazgo, no como base de producción.

La arquitectura subyacente es la del transformer Qwen2.5-3B-Instruct (3.000 millones de parámetros, contexto nativo de 32.768 tokens), sobre el que se aplica un LoRA en bf16 con rango 16 y alpha 32 en las proyecciones q/k/v/o/gate/up/down. El entrenamiento usa `max_seq_len` de 16.384 tokens porque cada ejemplo incluye el catálogo completo de 54 herramientas (aproximadamente 13.000-13.400 tokens por ejemplo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptadores LoRA |
| Parametros totales | 3.000 millones (modelo base); adaptadores LoRA con r=16, alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el base; entrenado con max_seq_len de 16.384 |
| Tipos de cuantizacion | no disponible (adaptadores en bf16; el base admite las cuantizaciones habituales de Qwen2.5, no documentadas en la ficha) |
| Idiomas soportados | ingles (`en` en los tags) |
| Licencia | CC-BY-SA-3.0-DE para los adaptadores; el base Qwen2.5-3B-Instruct usa la Qwen Research licence, que restringe el uso comercial |
| Formato de pesos | safetensors (LoRA), libreria transformers |
| Tamano del repo | 0,3 GB |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Datasets de entrenamiento | mcp-tool-shop/jam-actions-v1 (1.1.0), mcp-tool-shop/jam-actions-v1-probe |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros con contexto nativo de 32.768 tokens. El LoRA se entrena en bf16 con rango 16, alpha 32, dropout 0,1 y se aplica a las proyecciones q, k, v, o, gate, up y down. La receta usa learning rate 1,5e-4 con scheduler coseno y 10 pasos de warmup, batch efectivo de 8 (1 x 8 de acumulación), tres épocas, `max_seq_len` de 16.384 tokens y peso de pérdida de prompt de 0,1 con cross-entropy por chunks. Las predicciones se generan de forma greedy con `max_new_tokens` de 128 (la línea de cálculo mostrada ocupa entre 51 y 56 tokens).

El corpus `jam-actions-v1` 1.1.0 contiene 154 registros de entrenamiento y 59 de test sobre once canciones verificadas, con 96 tomas acústicas y cuatro tomas por cada par (canción, clase). El experimento compara esta configuración con la 1.0.0 (48 tomas, dos por par): con 1.0.0 el mismo 3B alcanzaba 14/17 y 12/17 en held-out y 11/24 y 13/24 en la sonda near-gate, mientras que con 1.1.0 alcanza 17/17 y 17/17 en held-out y 23/24 y 24/24 en la sonda. La conclusión del autor es que el factor limitante era el número de tomas por canción, no el número de canciones. Cada adaptador incluye un recibo con la semilla, el SHA-256 de los datos, hiperparámetros, versiones de paquetes y la curva de pérdida.

## Capacidades

- Generación de texto con razonamiento paso a paso (chain-of-thought) sobre la tarea de comparación de umbrales acústicos.
- Uso de herramientas en formato MCP: el modelo recibe un catálogo de 54 herramientas y produce la llamada correspondiente.
- Cálculo aritmético exacto de restas sobre valores decimales (por ejemplo, `|66.9| - 50 = 16.9`) y emisión de etiquetas de fallo o acierto.
- Emisión de etiquetas restringidas al vocabulario del corpus (sin inventar palabras de gate no vistas en entrenamiento).
- Capacidad multilingüe: no disponible; el modelo está entrenado y etiquetado solo en inglés.
- Modo de pensamiento explícito: no disponible; no se documentan etiquetas think ni modo de razonamiento extendido.
- Visión, audio y otras modalidades: no disponible.
- Agentes multi-paso generales: no disponible; el modelo está entrenado para una única comparación con etiqueta, no para planificación multi-paso.

## Casos de uso

- Validación de umbrales acústicos en pipelines de música: el adaptador recibe los valores de cents, onset y ratio cromático de una toma y emite la resta contra el umbral y la etiqueta de fallo, integrándose como paso de verificación dentro de un pipeline de análisis de audio.
- Agente MCP de control de calidad musical: al estar entrenado con el catálogo de 54 herramientas en formato MCP, puede seleccionar la herramienta de comparación adecuada y devolver el resultado estructurado en un flujo de agente.
- Generación de explicaciones auditables: cada predicción incluye la línea de cálculo intermedia (`|66.9| - 50 = 16.9, against the gate`), lo que permite revisar por qué se emitió cada etiqueta en un sistema de control.
- Investigación sobre aprendizaje con pocos datos: el par de adaptadores (semillas 13 y 42) sirve como referencia reproducible para estudiar el efecto del número de tomas por clase en el ajuste fino con LoRA.
- Evaluación de robustez de adaptadores: la sonda near-gate (24 casos) y los splits held-out por canción permiten medir la generalización a valores nunca vistos en el entrenamiento.
- Prototipado de asistentes de producción musical: en un entorno de estudio, el modelo puede señalar qué parámetro (pitch, onset o ratio cromático) falla en una toma concreta y con qué margen.
- Docencia y reproducción de experimentos: el repositorio fuente incluye scripts de entrenamiento, predicción y puntuación, lo que permite reproducir la receta completa y comparar semillas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los splits held-out y la sonda near-gate:

| Directorio | Base | Semilla | 1.1.0 held-out acústico (36) | 1.0.0 held-out acústico (17) | 1.0.0 global (40) | Sonda near-gate (24) |
|---|---|---|---|---|---|---|
| `3b-4d-s13/` | Qwen2.5-3B-Instruct | 13 | 36/36 | 17/17 | 38/40 | 23/24 |
| `3b-4d-s42/` | Qwen2.5-3B-Instruct | 42 | 36/36 | 17/17 | 37/40 | 24/24 |
| Base (sin adaptador) | Qwen2.5-3B-Instruct | — | 13/36 | 5/17 | 20/40 | 6/24 |

Desglose adicional publicado: en sus propias tomas held-out, la semilla 42 parsea, copia ambos números y resta de forma exacta en 36/36 y 17/17; la semilla 13 lo hace en 35/36 y 16/17. En la sonda, la resta es exacta en 22/24 y 19/24 (desviaciones de 0,2 a 1,0 en el término de cents). La palabra de gate sigue siempre a la resta del propio modelo, y ninguna línea usa una palabra de gate que no aparezca en el corpus (el adaptador 1.0.0 con semilla 42 había inventado cinco). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB en bf16 para el base de 3.000 millones de parámetros; alrededor de 2-3 GB con cuantización de 4 bits (estimación a partir del tamaño del modelo, no documentada por el autor).
- GPU recomendadas: A100, H100 o L40S para servir el contexto completo de 16.384 tokens con throughput alto; RTX 4090 o RTX 3090 para uso individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 8 GB o más en cuantización de 4 bits.
- Opciones de despliegue: transformers con el adaptador LoRA cargado sobre el base; vLLM y TGI para servir el modelo fusionado; llama.cpp y Ollama si se convierte el modelo fusionado a GGUF. La ficha solo declara compatibilidad con `transformers` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jam-actions-v1-qwen25-3b (esta ficha) | 3B + LoRA | 16.384 en entrenamiento (32.768 en base) | 36/36 y 36/36 en 1.1.0 held-out; 23/24 y 24/24 en sonda | CC-BY-SA-3.0-DE (adaptadores) + Qwen Research (base, restringe uso comercial) | Hugging Face, repo de 0,3 GB |
| jam-actions-v1-qwen3-4b | 4B + LoRA | no disponible en esta ficha | El autor indica que alcanza las mismas cifras; ruta recomendada | Apache-2.0 (base) | Hugging Face |
| jam-actions-v1-qwen25-1.5b | 1,5B + LoRA | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| jam-actions-v1-qwen25-7b | 7B + LoRA | no disponible en esta ficha | Adaptadores entrenados sobre 1.0.0; no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen2.5-3B-Instruct (base sin adaptar) | 3B | 32.768 | 13/36, 5/17, 20/40, 6/24 | Qwen Research (restringe uso comercial) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demográficos ni de otro tipo en la información disponible; el corpus se limita a once canciones verificadas y a valores acústicos sintéticos.
- Riesgo de alucinación: el adaptador puede desviarse en la resta (desviaciones de 0,2 a 1,0 en el término de cents en 2/24 y 5/24 casos de la sonda) y en versiones anteriores inventó palabras de gate; la versión 1.1.0 no lo hace en los conjuntos evaluados.
- Limitaciones de contexto e idioma: solo inglés; el modelo está entrenado para comparar contra tres umbrales concretos (50 cents, 40 ms, ratio cromático 0,2) y un vocabulario de herramientas concreto, por lo que no es un evaluador general.
- Restricciones de licencia: los adaptadores son CC-BY-SA-3.0-DE y el modelo base Qwen2.5-3B-Instruct usa la Qwen Research licence, que restringe el uso comercial. Para uso comercial el autor recomienda los adaptadores sobre Qwen3-4B o Qwen2.5-7B, con base Apache-2.0.
- Caveat para producción: el autor indica explícitamente que esta ficha es el registro de un hallazgo experimental y no la ruta recomendada para construir encima; la ruta recomendada es el adaptador de 4B sobre Qwen3-4B-Instruct-2507.
- Dependencia del catálogo: cada ejemplo de entrenamiento incluye el catálogo completo de 54 herramientas (13.000-13.400 tokens), por lo que cambiar el catálogo o el formato de herramientas puede degradar el rendimiento.
- Datos de entrenamiento sintéticos: las tomas acústicas son sintéticas, lo que limita la generalización a grabaciones reales no representadas en el corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-3b
- Adaptador recomendado (Qwen3-4B): https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen3-4b
- Adaptador de 1,5B: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-1.5b
- Adaptador de 7B: https://huggingface.co/mcp-tool-shop/jam-actions-v1-qwen25-7b
- Organización en Hugging Face: https://huggingface.co/mcp-tool-shop
- Código fuente: https://github.com/mcp-tool-shop-org
- Tienda del estudio: https://mcptoolshop.com
- Dataset de entrenamiento: mcp-tool-shop/jam-actions-v1 (referenciado en la model card)
- Dataset de sonda: mcp-tool-shop/jam-actions-v1-probe (referenciado en la model card)
