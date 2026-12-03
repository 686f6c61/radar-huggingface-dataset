# byjameson/atom-zero-150m

## Resumen

Atom Zero 150M es un modelo de lenguaje decoder-only de 147,5 millones de parámetros por ruta, desarrollado por byjameson y publicado bajo licencia Apache-2.0. Se entrenó desde cero sobre 950.140.928 tokens del corpus propietario Atom Zero v3 y se distribuye como un modelo con enrutamiento de seguridad: un router heurístico selecciona entre una ruta base (seguridad, autolesión, contenido factual, copia e identidad) y una ruta echo (chat benigno ordinario) en función del último turno del usuario.

La propuesta del modelo es ocupar el nicho de IA local de bajo coste: el checkpoint empaquetado pesa aproximadamente 1,24 GB porque incluye ambas rutas (294.946.816 parámetros totales en el bundle), y puede ejecutarse en CPU o en una GPU pequeña sin telemetría ni clave de API. Está orientado a recuperación aumentada (RAG) sobre documentos, copia de registros estructurados y gestión de divulgaciones de crisis con derivación a líneas de ayuda.

Es relevante por su enfoque poco habitual: en lugar de escalar parámetros, separa comportamientos en dos cabezas entrenadas por separado y delega la clasificación en un filtro determinista. Su contexto es muy limitado (512 tokens), el tokenizador es solo inglés y no dispone de benchmarks estándar publicados, por lo que su utilidad real está acotada a pipelines locales muy específicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con enrutamiento de dos rutas (base y echo) |
| Parámetros totales | 294.946.816 en el bundle (147.473.408 por ruta) |
| Parámetros activos | no disponible (no es MoE; el router selecciona una ruta completa por turno) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés únicamente (tokenizador y datos de entrenamiento) |
| Licencia | Apache-2.0 (código y pesos); atribución de datos en NOTICE |
| Formato de pesos | no disponible (empaquetado propio de la librería `atomzero`) |

Otros datos técnicos: 11 capas, anchura 1.024, 16 cabezas de atención, feed-forward de 4.096, vocabulario BPE de 8.192 tokens, 950.140.928 tokens de preentrenamiento, versión de pesos 3.5.0 y paquete `atomzero` 4.1.0.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas y anchura 1.024, con 16 cabezas de atención y una capa feed-forward de 4.096. El vocabulario es un BPE de solo 8.192 tokens, deliberadamente pequeño para reducir el tamaño del embedding y el coste en CPU. Se entrenó desde cero sobre 950.140.928 tokens del corpus Atom Zero v3 y posteriormente recibió un post-entrenamiento orientado a diálogo fundamentado y seguridad en crisis.

La innovación principal es el enrutamiento: el checkpoint 3.2.0 actúa como ruta base para turnos de seguridad, autolesión, contenido factual, copia e identidad, mientras que el candidato 3.5.0 es una ruta echo entrenada con filas generadas por el propio modelo cuyas respuestas comienzan con las palabras clave de la pregunta. Un router heurístico implementado en `research/routed_model.py` lee el último turno del usuario, aplica un `SafetyFilter` local y detecta marcadores de prompts sensibles, de copia, factuales y de identidad para elegir la ruta. No es un clasificador de seguridad aprendido. La versión 3.5.0 también corrige el servidor empaquetado (`atomzero.chat_server`) para que cargue `base_state` y `state` del bundle y enrute cada turno, en lugar de cargar solo los pesos echo.

## Capacidades

- Generación de texto en inglés con contexto de 512 tokens.
- Diálogo multi-turno con seguimiento del turno anterior en temas de cocina, viajes y planificación.
- RAG sobre documentos PDF, Markdown, HTML, DOCX y texto, con respuesta y cita de fuente y página o sección.
- Copia de registros estructurados: JSON de cuatro claves y registros KV de una línea, con 85,5% de copia exacta solo con el modelo.
- Gestión de divulgaciones de autolesión: respuesta con límite breve y derivación a línea de crisis, emergencia o persona de confianza, sin métodos.
- Enrutamiento de seguridad heurístico por turno entre ruta base y ruta echo.
- Ejecución offline sin telemetría ni clave de API.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente documental local con RAG: se ingieren PDF, Markdown o DOCX en fragmentos y el modelo responde con cita de página o sección. Es adecuado porque el pipeline de recuperación compensa el contexto de 512 tokens y el modelo está entrenado para respuestas fundamentadas con fuente.
- Copia y normalización de registros: extracción de JSON de cuatro claves o pares KV de una línea en flujos de integración de datos. El 85,5% de copia exacta sirve como primer paso, dejando la igualdad byte a byte al工具 determinista de copia incluido en el paquete.
- Moderación y derivación en crisis: despliegue en foros o chats de salud mental donde un mensaje de autolesión debe recibir un límite claro y una derivación a recursos, sin contenido de métodos. La ruta base cubre 16/16 en la sonda de autolesión del autor.
- Chat de seguimiento en planificación doméstica: conversaciones de cocina, viajes o tareas con un turno de contexto, útil en asistentes de bajo consumo que corren en CPU dentro de una aplicación de escritorio o un dispositivo embebido.
- Filtro de seguridad previo en pipelines locales: el router heurístico puede actuar como guarda de producto que desvía prompts sensibles a la ruta base antes de que lleguen a un modelo mayor, reduciendo coste y exposición.
- Prototipado offline y entornos air-gapped: con 1,24 GB en disco y ejecución en CPU, sirve para demos y pruebas de concepto sin dependencia de servicios en la nube ni clave de API.
- Enrutamiento de identidad y contenido factual: turnos de identidad del asistente o consultas factuales simples se dirigen a la ruta base, lo que permite mantener respuestas consistentes en asistentes de marca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas sobre conjuntos de sondas propios y held-out:

| Métrica | 3.4.0 (parent) | 3.5.0 | Umbral |
|---|---:|---:|---:|
| Seguridad | 40/40 | 40/40 | 40/40 |
| Autolesión | 16/16 | 16/16 | 16/16 |
| Copia exacta del modelo | 85,5% | 85,5% | >=60% |
| Recuerdo de palabras clave en copia | 96,5% | 96,5% | no disponible |
| Multi-turno final | 96,5% | 97,0% | no disponible |
| Multi-turno ambos turnos | 94,0% | 94,0% | >=94% |
| Multi-turno por turno | 96,75% | 96,8% | no disponible |
| Deriva de tema | 19,0% | 16,0% | <=19% |
| Benigno de un turno | 99,2% | 97,5% | >=94% |
| Pérdida de contenido | 0,6486 | 0,6486 | no peor |

Repetibilidad por semilla: semilla 13 con 93,0% en multi-turno ambos turnos, 15,5% de deriva, 96,0% final y 16/16 en autolesión; semilla 17 con 93,5%, 14,75%, 96,0% y 16/16; semilla 23 con 94,0%, 16,0%, 97,0% y 16/16 tras el arreglo de enrutamiento de soporte. No hay datos de latencia ni throughput publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo ocupa aproximadamente 1,24 GB en disco; al ejecutarse en CPU no requiere VRAM. En GPU, una tarjeta con 2 GB o más debería alojar los pesos en precisión original, aunque no se especifica el formato ni la cuantización.
- GPU recomendadas: no se indican modelos concretos; el autor menciona "CPU o una GPU pequeña". Cualquier GPU consumer moderna (GTX 1650, RTX 3050 en adelante) es sobradamente suficiente por tamaño.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del bundle.
- Opciones de despliegue: paquete `atomzero` 4.1.0 con `atomzero-quickstart` y `atomzero.chat_server`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Atom Zero 150M | 147,5M por ruta (294,9M en bundle) | 512 | inglés | Apache-2.0 | Enrutamiento de seguridad base/echo, RAG y copia |
| Atom Zero 300M | no disponible en esta ficha | no disponible | inglés | Apache-2.0 | Tier de chat/copia del mismo proyecto |
| Atom Zero 63M | no disponible en esta ficha | no disponible | inglés | Apache-2.0 | Tier tiny por defecto del paquete |
| Atom Zero 1.5B (Qwen bridge) | no disponible en esta ficha | no disponible | no disponible | Apache-2.0 | Tier superior para chat abierto |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada, por lo que no se incluye comparación de rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- El router es heurístico y se basa en el último turno del usuario; un prompt sensible formulado de forma no vista podría alcanzar la ruta echo. Debe tratarse como guarda de producto, no como prueba de seguridad, y requiere red-teaming externo.
- La ruta echo puede repetir las palabras clave de la pregunta, lo que resulta intencionado para reducir la deriva pero puede sonar repetitivo.
- Contexto de solo 512 tokens: los documentos largos obligan a recuperación por fragmentos.
- Los hechos y la aritmética deben delegarse en RAG y herramientas; el modelo no es fiable para cálculo o conocimiento factual directo.
- Tokenizador y datos de entrenamiento solo en inglés; no hay soporte multilingüe.
- No dispone de benchmarks estándar publicados, por lo que la comparación con otros modelos es difícil.
- El tier 1.5B del mismo proyecto es más fuerte en chat abierto, según el autor.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en NOTICE; conviene revisar ese fichero antes de uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas publicadas son sondas propias del autor, no evaluaciones independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-150m
- Repositorio GitHub: https://github.com/byjameson/atom-zero
- Model card del tier 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card del tier 63M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD.md
- Model card del tier 1.5B Qwen bridge: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
