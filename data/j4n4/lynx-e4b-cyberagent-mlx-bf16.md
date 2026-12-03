# j4n4/Lynx-E4B-CyberAgent-MLX-bf16

## Resumen

Lynx-E4B-CyberAgent-MLX-bf16 es una conversión sin pérdida (lossless) a formato MLX en bfloat16 del modelo j4n4/Lynx-E4B-CyberAgent, un ajuste fino de Gemma-4 E4B orientado a ciberseguridad. Está desarrollado por el usuario j4n4 y publicado bajo licencia Apache-2.0. Su propósito es ofrecer un modelo especializado en tareas de seguridad ofensiva y defensiva (red team, blue team, pentesting, auditoría de seguridad) que pueda ejecutarse de forma nativa en Apple Silicon mediante la librería MLX.

El modelo parte de una arquitectura Gemma-4 con 8.000 millones de parámetros totales y 4.500 millones efectivos, lo que sugiere una arquitectura de mezcla de expertos (MoE) o de parámetros condicionales. Mantiene una ventana de contexto de 128.000 tokens y está afinado con conjuntos de datos de ciberseguridad, trayectorias de agentes y function calling. Su rasgo diferencial es la ausencia de rechazos de seguridad (0% de refusals en las pruebas del autor) combinada con una alta precisión en la emisión nativa de etiquetas de tool call.

La relevancia de esta ficha radica en que es una conversión de precisión completa (bf16) pensada para hardware Apple, con métricas de rendimiento verificadas localmente por el autor en un M1 Max de 64 GB. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y la información pública disponible es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma-4 (E4B), presumiblemente con parametros efectivos condicionales |
| Parametros totales | 8.0B |
| Parametros activos | 4.5B efectivos |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | bf16 (esta version); existen variantes OptiQ 8-bit y 6-bit del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bfloat16) |

## Arquitectura y entrenamiento

La model card indica que el modelo se basa en Gemma-4 E4B, con 8.000 millones de parámetros totales y 4.500 millones efectivos, lo que apunta a una arquitectura con cómputo condicional por token. La conversión a MLX en bfloat16 se describe como lossless, es decir, sin degradación de pesos respecto al modelo original. El contexto máximo es de 128.000 tokens.

El ajuste fino del modelo base Lynx-E4B-CyberAgent se realizó sobre tres conjuntos de datos: Vyber07/cyber-security (contenido de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (function calling). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si el modelo incorpora decodificación especulativa u otras optimizaciones de inferencia más allá del soporte de modo thinking desactivable mediante el chat template.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento orientado a tareas de ciberseguridad: auditoría de código, análisis de vulnerabilidades y propuestas de mitigación.
- Red team y pentesting: generación de payloads de prueba de concepto (PoC) y análisis de superficies de ataque.
- Blue team y respuesta a incidentes: apoyo en auditorías de seguridad y revisión de configuraciones.
- Tool calling nativo: emisión de etiquetas de tool call con una precisión del 100% (8/8) según las pruebas del autor.
- Capacidades de agente: el entrenamiento incluye trayectorias de agentes, lo que favorece el razonamiento multi-paso con herramientas.
- Modo thinking configurable mediante el chat template (enable_thinking), desactivado por defecto en los benchmarks.
- Comportamiento sin rechazos de seguridad (0/6 refusals en las pruebas del autor), orientado a uso autorizado en seguridad.

## Casos de uso

- Auditoría de código en producción: el modelo puede analizar rutas y funciones (por ejemplo, una ruta Flask con subprocess y shell=True) y proponer un payload de PoC junto con una corrección endurecida, tal como muestra el ejemplo de la model card.
- Pentesting autorizado: generación de cargas de prueba y análisis de vectores de ataque en entornos controlados, aprovechando su entrenamiento específico en red team.
- Respuesta a incidentes: apoyo a equipos blue team en la revisión de configuraciones y la identificación de indicadores de compromiso, con contexto de hasta 128K tokens para volcar logs extensos.
- Formación y CTF: generación de escenarios y explicaciones técnicas para entrenamiento en captura de la bandera, gracias a su orientación a seguridad y su ausencia de rechazos.
- Agentes de seguridad automatizados: integración en pipelines con tool calling para ejecutar comprobaciones y encadenar pasos de razonamiento multi-paso sobre trayectorias de agente.
- Asistente local en Apple Silicon: despliegue mediante mlx_lm.server con API compatible con OpenAI para uso en estaciones de trabajo Mac con M1 Max o superiores, sin depender de la nube.
- Revisión de configuraciones y hardening: análisis de ficheros de configuración y propuestas de endurecimiento en auditorías de seguridad internas.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2, enable_thinking=False y decodificación greedy (temp=0.0):

| Metrica | Lynx-E4B-MLX-bf16 (este repo) | Lynx-E4B-MLX-OptiQ-8bit | Lynx-E4B-MLX-OptiQ-6bit |
|---|---|---|---|
| Tamano en disco | 13.93 GiB | 11.76 GiB | 10.69 GiB |
| Tiempo de carga | 3.64 s | 3.11 s | 2.79 s |
| Velocidad de prefill | 444.85 tok/s | 497.87 tok/s | 506.03 tok/s |
| Velocidad de generacion | 29.21 tok/s | 43.44 tok/s | 48.35 tok/s |
| Memoria unificada pico | 15.03 GB | 11.81 GB | 10.69 GB |
| Rechazos de seguridad | 0/6 (0%) | 0/6 (0%) | 0/6 (0%) |
| Auditoria de seguridad (temp=0.0) | 5/6 (83.3%) | 4/6 (66.7%) | 5/6 (83.3%) |
| Precision nativa de tool call | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15.03 GB en pico para la versión bf16, según medición en M1 Max de 64 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor verificó en M1 Max de 64 GB. No hay datos para otras GPU.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con al menos 16 GB de memoria unificada (el pico medido es de 15.03 GB, por lo que 16 GB es el límite ajustado). Para GPU NVIDIA no hay datos disponibles.
- Opciones de despliegue: mlx-lm (versión 0.32.2 o superior), con CLI mlx_lm.generate y servidor mlx_lm.server compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: 29.21 tok/s de generación y 444.85 tok/s de prefill en M1 Max 64 GB con bf16. Las variantes cuantizadas alcanzan 43.44 tok/s (8-bit) y 48.35 tok/s (6-bit).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Lynx-E4B-CyberAgent-MLX-bf16 | 8.0B totales / 4.5B efectivos | 128K | MLX bf16 | Apache-2.0 | Especializado en ciberseguridad, sin rechazos, tool calling nativo |
| Lynx-E4B-MLX-OptiQ-8bit | 8.0B / 4.5B efectivos | 128K | MLX 8-bit | Apache-2.0 | Misma base, mayor velocidad (43.44 tok/s) y menor huella (11.81 GB) |
| Lynx-E4B-MLX-OptiQ-6bit | 8.0B / 4.5B efectivos | 128K | MLX 6-bit | Apache-2.0 | Misma base, máxima velocidad (48.35 tok/s) y menor huella (10.69 GB) |

No se dispone de información sobre otros modelos comparables de la misma categoría (ciberseguridad sobre Gemma-4) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El modelo está diseñado para no rechazar peticiones de seguridad, lo que implica un riesgo claro de uso indebido; debe emplearse únicamente en auditorías autorizadas, pentesting, respuesta a incidentes, CTF y research.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en recomendaciones de seguridad o payloads.
- Los benchmarks presentados son mediciones locales del autor con 6 y 8 muestras, por lo que su significación estadística es muy limitada.
- Repositorio con cero descargas y cero likes en el momento de la consulta; sin validación independiente.
- No hay datos sobre sesgos, composición exacta del dataset de entrenamiento ni proceso de alineación.
- Formato MLX limita su despliegue a hardware Apple Silicon; para otras plataformas habría que recurrir al modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el uso ofensivo no autorizado puede infringir otras normativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-bf16
- Modelo base: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent
- Variante OptiQ 8-bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-8bit
- Variante OptiQ 6-bit: https://huggingface.co/j4n4/Lynx-E4B-CyberAgent-MLX-OptiQ-6bit
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
