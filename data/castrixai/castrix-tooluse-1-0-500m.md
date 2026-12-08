# CastrixAI/castrix-tooluse-1.0-500m

## Resumen

castrix-tooluse-1.0-500m es un modelo de lenguaje de 466.682.112 parámetros entrenado desde cero por Castrix, un proyecto que lo presenta como su tercer y mayor modelo construido íntegramente en una única GPU de portátil (una NVIDIA RTX 5070 Ti) durante aproximadamente un mes. Su propósito no es competir en conocimiento factual, sino especializarse en el uso de herramientas: decidir cuándo llamar a una herramienta, cuál elegir y cómo construir la llamada en JSON. Las cuatro herramientas soportadas son búsqueda web, calculadora, ejecución de Python y búsqueda sobre documentos del usuario.

Arquitectura decoder-only transformer que se carga como `Qwen3ForCausalLM`, con un tokenizador propio de 32.768 tokens byte-level BPE (`castrix-32k-v1`) y una ventana de contexto de 4.096 tokens, ampliada desde los 1.024 tokens originales durante la fase de anneal. El entrenamiento combina 21,25B tokens de preentrenamiento, 3,24B tokens de anneal con alta proporción de datos de herramientas y 50,9M tokens de ajuste supervisado específico de tool use.

Es relevante como caso de estudio de un modelo pequeño y entrenado de forma independiente que aborda el problema del tool calling mediante un protocolo explícito de tokens de decisión (`<|call|>` y `<|answer|>`), en lugar de depender de un modelo grande con instrucciones. Su licencia Apache-2.0 y su reducido tamaño lo hacen fácilmente reproducible e integrable en entornos con recursos limitados, aunque su utilidad práctica está acotada por el idioma (solo inglés) y su escaso conocimiento interno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | decoder-only transformer (se carga como `Qwen3ForCausalLM`) |
| Parametros totales | 466.682.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (preentrenado a 1.024, extendido durante el anneal) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | inglés (ortografía británica en las respuestas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con tokenizador propio de 32.768 tokens byte-level BPE denominado `castrix-32k-v1`. El preentrenamiento se realizó sobre 21,25B tokens combinando FineWeb-Edu, FineWeb, GitHub Code Clean, FineMath, TriviaQA, NQ Open y GSM8K, seguido de una fase de anneal de 3,24B tokens con fuerte presencia de datos orientados a herramientas y, finalmente, 50,9M tokens de ajuste supervisado específico de tool use. Todo el entrenamiento se llevó a cabo en bf16 sobre una sola RTX 5070 Ti de portátil.

La innovación principal es el protocolo de decisión: cada respuesta del modelo comienza obligatoriamente con un token de decisión. `<|call|>` va seguido de una única llamada JSON a herramienta y `<|end|>`; `<|answer|>` va seguido del texto de respuesta y `<|end|>`. El modelo fue entrenado para leer la fecha, la ciudad del usuario y una línea de sistema corta desde el contexto cuando se le proporcionan, y para preguntar o buscar cuando no las tiene. La model card afirma que los pesos exportados reproducen exactamente el checkpoint de entrenamiento original (mismos token ids, logits con diferencia máxima de 0,0 en fp32 y salidas greedy idénticas).

## Capacidades

- Generación de texto en inglés con ortografía británica.
- Tool calling estructurado sobre cuatro herramientas: `web_search`, `calculator`, `python` y `document_search`.
- Decisión explícita entre llamar a una herramienta (`<|call|>`) o responder directamente (`<|answer|>`).
- Construcción de argumentos JSON por herramienta con formas de resultado esperadas y documentadas.
- Razonamiento multi-paso encadenado: llamada, resultado, nueva generación.
- Uso de contexto temporal y geográfico (fecha, ciudad) cuando se le proporcionan.
- Búsqueda sobre documentos del usuario cuando se le pasan nombres de documentos.
- Razonamiento aritmético delegando en la calculadora y computación delegando en Python.
- No dispone de visión, audio, ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente de atención al cliente con herramientas: el modelo decide cuándo consultar la base de conocimiento mediante `document_search` y cuándo responder directamente, con un protocolo de decisión predecible que simplifica el parseo en producción.
- Automatización de cálculo financiero o de precios: ante consultas como porcentajes o conversiones, emite una llamada a `calculator` con la expresión exacta en lugar de arriesgar un cálculo erróneo.
- Ejecución de código en pipelines de análisis: el modelo genera programas Python completos que imprimen el resultado y espera la estructura `stdout`/`stderr`/`exit_code` de vuelta, lo que encaja en entornos de ejecución aislados.
- Búsqueda web aumentada para preguntas de actualidad: al no tener reloj ni conocimiento reciente, se apoya en `web_search` con consultas construidas a partir de la fecha y la ubicación del contexto.
- Enrutador de herramientas en sistemas de agentes: por su tamaño reducido y su salida JSON determinista, puede actuar como clasificador de intención y selector de herramienta antes de invocar un modelo mayor.
- Prototipado educativo y de investigación: reproduce de forma completa el ciclo de tool calling en una sola GPU de consumo, útil para experimentar con protocolos de decisión y ajuste supervisado.
- Demostración de asistentes con contexto documental: pasando `docs=["notes.md", ...]` al chat template, el modelo puede decidir buscar en los documentos del usuario y citar fragmentos.

## Benchmarks y rendimiento

La model card incluye una sección de resultados de capacidad lingüística general del modelo base preentrenado (antes del anneal y del ajuste de herramientas), evaluada en cero disparos con lm-eval 0.4.13, con acc_norm para HellaSwag, ARC, PIQA, SciQ y OpenBookQA, acc para WinoGrande y LAMBADA, y wikitext en bits por byte. La información proporcionada se trunca en la tabla y no incluye los valores numéricos completos ni la comparación con otros modelos, por lo que no es posible reproducirlos aquí.

| Benchmark | Resultado |
|---|---|
| HellaSwag | no disponible (tabla truncada en la información) |
| ARC-e | no disponible |
| ARC-c | no disponible |
| PIQA | no disponible |
| WinoGrande | no disponible |
| SciQ | no disponible |
| OpenBookQA | no disponible |
| LAMBADA | no disponible |
| wikitext (bits por byte) | no disponible |

No se han publicado en la información disponible resultados de benchmarks de tool calling, HumanEval, GSM8K ni MMLU para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 1 GB para los pesos (466M parámetros), más overhead de activaciones y caché KV para 4.096 tokens; cómodo en cualquier GPU con 2-3 GB o más.
- El repo ocupa 1,9 GB, coherente con pesos en safetensors en bf16/fp32.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en la RTX 5070 Ti de portátil usada para el entrenamiento.
- Despliegue mediante `transformers` (probado con la versión 5.17 según la model card); los tags indican compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan opciones de llama.cpp, Ollama ni cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables, por lo que la comparación se limita a características estructurales.

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| castrix-tooluse-1.0-500m | 466,7M | 4.096 | Apache-2.0 | Tool calling desde cero, inglés |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación y demostración: el propio autor advierte que es pequeño, que conoce pocos hechos por sí mismo y que fue construido para consultar en lugar de adivinar.
- Solo inglés; no soporta castellano ni otros idiomas.
- Ventana de contexto de 4.096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Riesgo de alucinación en preguntas factuales cuando no invoca una herramienta.
- No dispone de reloj ni de conocimiento de la fecha; depende de que se le proporcione en el contexto.
- La línea de sistema debe ser corta: solo vio una línea por defecto y unas pocas variantes.
- El modelo espera formas de resultado concretas por herramienta; desviarse de ellas puede degradar el comportamiento.
- Sin datos publicados sobre sesgos; al entrenarse con FineWeb, FineWeb-Edu y GitHub Code, es probable que herede sesgos de esas fuentes, aunque no se documentan explícitamente.
- Licencia Apache-2.0 permite uso comercial, pero la model card remite a las atribuciones de los datos de entrenamiento; conviene revisarlas antes de un despliegue en producción.
- Cero descargas y cero likes en el momento de la consulta: ecosistema y validación externa inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/CastrixAI/castrix-tooluse-1.0-500m
- Paper referenciado en los tags: arxiv:2502.02737
- Repositorio de código, blog o demo: no disponible en la información proporcionada
