# mbrown-uno/build-unosquare-summarizer

## Resumen

build.unosquare summarizer es un modelo especializado en compresión de contexto para agentes de código, desarrollado por el usuario mbrown-uno y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, orientado a una única tarea: transformar salidas de herramientas (logs de shell, resultados de búsqueda de código, listados de ficheros, páginas web, informes de investigación e imágenes) en resúmenes cortos y literales que preservan los datos que un agente necesita para actuar. El modelo se distribuye en formato MLX cuantizado a 4 bits, con 4.539.265.536 parámetros totales (aproximadamente 4,5 mil millones) y un tamaño de repositorio de 12,2 GB.

La propuesta de valor es reducir drásticamente el consumo de tokens en la ventana de contexto de agentes de programación: según la model card, consigue un 92 % menos de tokens en todos los outputs y un 96 % en salidas de más de 16.000 caracteres, manteniendo el 84 % de los hechos clave y el 88 % de las rutas, identificadores y códigos exactos. El modelo está pensado para ejecutarse localmente en Apple Silicon mediante MLX, con una latencia mediana de 2,8 segundos por resumen usando el drafter MTP incluido.

Es relevante ahora porque los agentes de código (Claude Code, Cursor, Codex y similares) saturan su contexto con volcados de herramientas, y una compresión fiable y sin invenciones permite mantener sesiones más largas y baratas. El modelo declara capacidades de visión (pipeline image-text-to-text), soporte de un solo idioma (inglés) y una licencia no disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), ajuste fino del base Qwen/Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card limita la entrada por tipo de salida: 32.000 caracteres para shell y búsqueda de código, 10.000 para listas de ficheros, página completa para web, 64.000 caracteres para informes de investigación) |
| Tipos de cuantización | 4 bits (formato MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (librería mlx), cuantización 4-bit |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 12,2 GB |
| Descargas / likes | 91 / 1 |
| Fecha de creación / actualización | 2026-10-16 / 2026-10-27 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 que acepta texto e imágenes como entrada. Sobre esa base, el autor ha realizado un ajuste fino orientado a una tarea concreta de compresión de contexto: resumir salidas de herramientas de agentes de código. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible.

Sí se documentan innovaciones de uso e inferencia destacables. El modelo se sirve con un drafter MTP (multi-token prediction) incluido, que reduce la latencia a una mediana de 2,8 segundos por resumen. El entrenamiento se realizó sobre un formato de petición específico (plantillas con líneas `Intent:`, `Source:`, `Exit code:` y `Content:`), y el modelo está diseñado para operar con el modo thinking desactivado mediante `chat_template_kwargs: {"enable_thinking": false}`. La evaluación comparativa se hizo contra Qwen3.5 9B / 4B / 2B y Gemma 4 E4B sin ajustar, con juicio automático de GPT-6 Astra, sobre tráfico retenido de agentes de código.

## Capacidades

- Resumen de salidas de shell y terminal (builds, tests, instalaciones, scripts, logs): errores y advertencias primero, citados literalmente y deduplicados; luego el resultado, ficheros escritos, identificadores, versiones y la línea de recuento de tests o build.
- Colapso de logs de error largos por código de error con recuentos exactos.
- Procesamiento de comandos encadenados (`&&`, `;`) con una sección por comando.
- Resumen de resultados de búsqueda de código en formato `path:line:text` (grep / ripgrep), agrupados por ruta exacta como `- line N: <línea>`.
- Agrupación de listas de rutas de ficheros por directorio con recuentos exactos y rutas más relevantes literales.
- Extracción de secciones relevantes de páginas web (HTML convertido a texto), conservando código, firmas de API y URLs.
- Respuesta a preguntas de investigación a partir de informes largos (Explore), con referencias `file:line` copiadas exactamente.
- Descripción factual de imágenes y capturas de pantalla: aplicación o página, elementos de UI, estados de error y texto visible citado literalmente.
- Copia literal en lugar de parafraseo: no añade información ausente en la entrada y solo da recuentos cuando son exactos.
- Capacidad multimodal de entrada (imagen-texto) heredada de Qwen3.5.
- No se documenta soporte de tool calling ni de razonamiento multi-paso como agente; el modelo es un componente de compresión, no un agente.

## Casos de uso

- Compresión de logs de test en agentes de código: el agente ejecuta `npm test` o `pytest`, y la integración envía la salida al summarizer con el system prompt de shell; el agente recibe solo los tests fallidos, los errores citados y la línea de recuento, reduciendo el contexto drásticamente sin perder lo necesario para corregir.
- Reducción de salidas de build e instalación: logs de compilación de miles de caracteres se convierten en errores y advertencias deduplicados más el resultado final, lo que permite encadenar varios builds en una misma sesión sin agotar la ventana.
- Búsquedas de código en repositorios grandes: los resultados de `rg` con miles de coincidencias se agrupan por fichero y línea, de modo que el agente ve las rutas y líneas exactas sin volcar todo el listado.
- Navegación web dentro de agentes: páginas completas de documentación o APIs se resumen a las secciones relevantes, conservando firmas de código y URLs, lo que permite consultar documentación extensa sin consumir el contexto.
- Investigación y síntesis de informes: a partir de un informe largo de Explore, el modelo responde directamente a la pregunta del agente con las referencias `file:line` exactas, útil en flujos de análisis de código.
- Descripción de capturas de pantalla y diagramas: en agentes con capacidad visual, el modelo describe la UI, los estados de error y el texto visible, lo que permite al agente razonar sobre errores mostrados en pantalla.
- Ejecución local en Mac para equipos de desarrollo: al ser un modelo de 2,9 GB en MLX 4-bit, se puede servir en Apple Silicon con un servidor compatible con OpenAI, sin enviar logs sensibles a la nube.

## Benchmarks y rendimiento

Resultados declarados en la model card, medidos sobre tráfico retenido de agentes de código y juzgados por GPT-6 Astra. Entre paréntesis, el mejor modelo sin ajustar de la comparativa (Qwen3.5 9B / 4B / 2B y Gemma 4 E4B).

| Métrica | build.unosquare summarizer | Mejor sin ajustar |
|---|---:|---:|
| Reducción de tokens (todos los outputs) | 92 % | no disponible |
| Reducción de tokens (outputs > 16.000 caracteres) | 96 % | no disponible |
| Hechos clave conservados | 84 % | 62 % |
| Rutas, ids y códigos exactos conservados | 88 % | 54 % |
| Casos en que el agente necesita el output crudo | 14,4 % | 32,3 % |
| Afirmaciones no soportadas por la entrada | 4,4 % | 6,9 % |
| Tests fallidos conservados | 100 % | 87,3 % |
| Línea de recuento de tests conservada | 100 % | 27,7 % |
| Hechos clave en outputs de 10.000 a ~139.000 caracteres | 80 % | 45 % |
| Hechos clave en comandos shell encadenados | 82 % | 47 % |
| Hechos clave en logs de error largos | 84 % | 60 % |
| Hechos clave en páginas web completas (~139.000 caracteres) | 90 % | 73 % |
| Hechos clave en respuestas de investigación (Explore) | 87 % | 79 % |
| Capturas y diagramas (victoria o empate vs Qwen3.5-9B) | 64,4 % de 90 | Qwen3.5-4B sin ajustar: 60,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 2,9 GB en cuantización 4-bit MLX, por lo que requiere del orden de 3 a 4 GB de memoria unificada para inferencia, más el espacio del contexto.
- GPU recomendadas: Apple Silicon (MLX) es el entorno documentado; no se indica soporte para CUDA ni GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no se documenta su funcionamiento en RTX 4090 u otras GPU de consumo NVIDIA.
- Opciones de despliegue: servidores compatibles con la API de OpenAI que soporten modelos vision-language de Qwen3.5 en MLX (el autor cita omlx como ejemplo). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 2,8 segundos por resumen con el drafter MTP incluido. No se proporcionan cifras de throughput agregado.
- Configuración de inferencia recomendada: temperatura 0,1, top_p 0,9, top_k 20, repetition_penalty 1,05, thinking desactivado; límites de `max_tokens` por tipo de salida (2.048 para shell, búsqueda de código y listas de ficheros; 4.096 para web; 6.144 para investigación; 1.024 para imágenes) y `presence_penalty` específico para web (1,5) e imagen (1,0).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| build.unosquare summarizer | 4,54 B (4-bit MLX) | no disponible (entradas limitadas por caracteres) | Compresión de salidas de herramientas para agentes de código | no disponible | Hugging Face, MLX |
| Qwen/Qwen3.5-4B (base sin ajustar) | ~4 B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| Qwen3.5-9B (sin ajustar) | ~9 B | no disponible | Modelo generalista multimodal | no disponible | Hugging Face |
| Gemma 4 E4B (sin ajustar) | ~4 B | no disponible | Modelo generalista | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card como referencia de evaluación; no se dispone de datos de otros resumidores especializados para agentes de código en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; los resúmenes en castellano u otros idiomas no están garantizados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo para producción hasta verificarlo con el autor y con la licencia del modelo base Qwen3.5-4B.
- Riesgo de alucinación: aunque la model card reporta un 4,4 % de afirmaciones no soportadas, existe margen de error; el modelo está diseñado para copiar, pero no hay garantía absoluta de fidelidad.
- Dependencia del formato: el modelo fue entrenado con plantillas concretas (`Intent:`, `Source:`, `Exit code:`, `Content:`); usarlo con otro formato degrada la calidad.
- Umbrales de uso: solo debe invocarse con salidas de más de 1.000 caracteres (2.000 para web y listas de ficheros, 4.000 para informes); para entradas cortas es más barato pasarlas directamente.
- Límites de entrada: ventana head/tail para shell de más de 10 KB; 32.000 caracteres para shell y búsqueda de código; 10.000 para listas de ficheros; 64.000 para informes de investigación.
- El resumen de shell ya no incluye la línea `Exit:`; la integración debe aportar el estado de salida al agente.
- Entorno de ejecución restringido a MLX y Apple Silicon según la documentación; no se garantiza funcionamiento en otras plataformas.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un ajuste del base Qwen3.5, puede heredar los del modelo original.
- Madurez: 91 descargas y 1 like en el momento de la consulta; es un modelo reciente (octubre de 2026) con poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mbrown-uno/build-unosquare-summarizer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
