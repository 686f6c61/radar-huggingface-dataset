# gabrielmtzcarrillo/qwen3-4b-heretic-gguf

## Resumen

Qwen3 4B Heretic GGUF es una conversión a formato GGUF de Qwen3-4B-Instruct-2507, el modelo denso de 4.000 millones de parámetros publicado por el equipo Qwen de Alibaba. El autor del repositorio, gabrielmtzcarrillo, indica que los pesos originales fueron modificados localmente antes de la conversión, sin detallar en la model card qué tipo de modificación se aplicó ni con qué finalidad; el sufijo "heretic" suele asociarse en la comunidad a procesos de ablación de comportamientos de rechazo, pero el repositorio no lo documenta explícitamente.

El interés práctico del artefacto es que empaqueta un modelo de 4B en cuantizaciones F16 y Q4_K_M generadas con llama.cpp (commit 5f436dd), lo que permite ejecutarlo en hardware de consumo sin depender de GPUs de datacenter. Al derivar de la variante Instruct-2507, hereda su orientación a conversación, instrucciones y tool calling, y su licencia Apache 2.0, que facilita el uso comercial.

La información publicada es escasa: no hay idiomas declarados, no hay benchmarks propios y la model card se limita a describir el proceso de conversión y cuantización. Cualquier evaluación de calidad debe hacerse contra el modelo base o mediante pruebas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | F16 y Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.022 millones de parámetros entrenado por el equipo Qwen. La model card de este repositorio no aporta detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce aquí.

La única modificación documentada por el autor es que "los pesos de origen fueron modificados localmente antes de la conversión a GGUF", sin especificar la técnica. La conversión y cuantización se realizaron con llama.cpp en el commit 5f436dd. Se ofrecen dos ficheros: una conversión F16 (equivalente en precisión a los pesos de origen) y una Q4_K_M con cuantización de 4 bits por bloque. No se declaran innovaciones arquitectónicas adicionales ni cambios en el tokenizador.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, heredadas de la variante Instruct-2507.
- Razonamiento de un solo turno orientado a respuestas directas (la variante 2507 se caracteriza por no usar modo de pensamiento extendido; no confirmado en esta model card).
- Generación de código y resolución de problemas matemáticos a nivel de modelo de 4B.
- Soporte de tool calling y function calling según el modelo base (no verificado en esta conversión).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Ejecución local en CPU y GPU mediante llama.cpp y formatos GGUF.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think en este repositorio.

## Casos de uso

- Asistente conversacional local: desplegado con llama.cpp u Ollama, el fichero Q4_K_M permite mantener un chatbot multi-turno en un portátil con GPU de 6-8 GB de VRAM, sin enviar datos a servicios externos.
- Clasificación y extracción de información en pipelines por lotes: al ser un modelo de 4B cuantizado, se pueden procesar miles de documentos en CPU con un throughput aceptable para tareas de etiquetado, resumen o extracción de entidades.
- Prototipado de agentes con tool calling: integrado en frameworks como LangChain o LlamaIndex mediante el endpoint compatible de llama.cpp, sirve para validar flujos de llamadas a funciones antes de migrar a modelos mayores.
- Generación de código en entornos con restricciones de red: el GGUF puede distribuirse en un repositorio interno y usarse como autocompletado o generador de tests en estaciones de trabajo sin acceso a APIs externas.
- Educación e investigación sobre cuantización: la disponibilidad de F16 y Q4_K_M del mismo modelo permite medir la degradación de calidad por cuantización en tareas concretas.
- Aplicaciones de escritorio y edge computing: al caber en 4-5 GB en Q4_K_M, es viable en mini-PC, Raspberry Pi 5 con suficiente RAM o dispositivos con NPU que soporten GGUF.
- Filtrado y preprocesado de datos para entrenamiento: uso como modelo auxiliar para deduplicar, reformatear o puntuar muestras antes de pasarlas a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye evaluaciones propias ni comparaciones con el modelo base. Cualquier cifra de MMLU, HumanEval o GSM8K debe consultarse en la model card de Qwen/Qwen3-4B-Instruct-2507 o medirse localmente.

## Requisitos de hardware

- VRAM estimada: F16 requiere aproximadamente 8 GB solo para pesos (4.022 M parámetros × 2 bytes), más overhead de contexto; Q4_K_M ocupa alrededor de 2,5 GB de pesos y 3,5-4,5 GB con contexto moderado.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 o A100/H100 para despliegues con alta concurrencia; cualquier GPU con 6 GB o más puede ejecutar Q4_K_M.
- Consumer GPU: sí, cabe en GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB y superiores con Q4_K_M; F16 requiere 10-12 GB para trabajar con comodidad.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio, text-generation-webui, KoboldCpp; vLLM y TGI no soportan GGUF de forma nativa, por lo que para esos motores habría que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Heretic GGUF (este) | 4.022 M | no disponible | Apache 2.0 | GGUF F16/Q4_K_M | Pesos modificados, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | 4.022 M | no disponible | Apache 2.0 | safetensors | Modelo base oficial, con benchmarks publicados por Qwen |
| Llama 3.2 3B Instruct | 3.210 M | 128k | Llama 3.2 Community | safetensors, GGUF | Alternativa de tamaño similar con ecosistema amplio |
| Gemma 3 4B IT | 4.000 M aprox. | 128k | Gemma Terms | safetensors, GGUF | Multimodal en algunas variantes, licencia no Apache |

La comparación de rendimiento frente a estos modelos no puede establecerse con los datos disponibles; se recomienda evaluar el modelo base y asumir que la versión Heretic puede presentar diferencias de comportamiento no cuantificadas.

## Limitaciones y advertencias

- La modificación de los pesos no está documentada: se desconoce qué comportamiento se alteró y con qué método, lo que impide garantizar que el modelo mantenga las salvaguardas del original.
- Riesgo de alucinación inherente a un modelo de 4B, especialmente en tareas de conocimiento factual y razonamiento multi-paso.
- No hay información sobre idiomas soportados ni sobre calidad en castellano; el rendimiento multilingüe debe validarse empíricamente.
- La cuantización Q4_K_M introduce degradación adicional respecto a F16, más perceptible en matemáticas y código.
- Aunque la licencia es Apache 2.0, el usuario debe verificar que la modificación de pesos no introduzca obligaciones adicionales derivadas de la licencia del modelo base.
- Ausencia de benchmarks propios y de documentación sobre el proceso de edición: no apto para producción sin una evaluación previa contra el modelo base.
- El repositorio tiene 273 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gabrielmtzcarrillo/qwen3-4b-heretic-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit de llama.cpp usado para la conversión: https://github.com/ggml-org/llama.cpp/commit/5f436dddb440a288ee5611d7d1eca564a6aca9f4
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
