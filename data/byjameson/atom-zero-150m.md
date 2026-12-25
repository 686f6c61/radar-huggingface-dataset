# byjameson/atom-zero-150m

## Resumen
atom-zero-150m es un modelo de lenguaje de tipo decoder-only transformer de 147,5 millones de parámetros por ruta, desarrollado por byjameson y publicado bajo licencia Apache-2.0. Se entrena desde cero sobre 950.140.928 tokens del corpus Atom Zero v3 y se post-entrena para diálogo fundamentado (grounded dialogue) y seguridad en crisis. Su rasgo distintivo es la arquitectura de enrutado por seguridad: el checkpoint empaqueta dos rutas (una base centrada en seguridad, contenido factual e identidad, y una ruta echo para chat benigno) que un router heurístico selecciona según el último turno del usuario.

El modelo está orientado a despliegue local en CPU o GPU pequeña, con un paquete de aproximadamente 1,24 GB en disco y una ventana de contexto de 512 tokens. Su caso de uso principal es la reproducción exacta de registros (85,5% de copia exacta), el soporte RAG con citas de fuente y el enrutado de seguridad en entornos sin API externa. La versión actual corresponde a los pesos 3.5.0 con el paquete `atomzero` 4.5.0.

Es relevante ahora porque propone un enfoque poco habitual: separar el comportamiento seguro del conversacional mediante dos checkpoints y un router, manteniendo el coste de inferencia bajo (147,5 M parámetros activos por ruta) y sin telemetría ni claves de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con enrutado de dos rutas (base y echo) |
| Parametros totales | 294.946.816 empaquetados (147.473.408 por ruta) |
| Parametros activos | 147.473.408 (una ruta por turno) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (tokenizador y datos solo en inglés) |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en NOTICE) |
| Formato de pesos | no disponible (checkpoint del paquete `atomzero`, ~1,24 GB) |

Detalles adicionales de arquitectura: 11 capas, anchura 1.024, 16 cabezas, feed-forward de 4.096 y vocabulario BPE de 8.192 tokens.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 11 capas, anchura 1.024, 16 cabezas de atención y dimensión feed-forward de 4.096, con un vocabulario BPE de 8.192 tokens. Se entrena desde cero sobre 950.140.928 tokens del corpus Atom Zero v3. Un dato estructural clave es que el despliegue empaqueta dos pesos: la ruta base (checkpoint 3.2.0, orientada a seguridad, autolesión, contenido factual, copia e identidad) y la ruta echo (candidata 3.5.0, orientada a chat benigno, entrenada sobre filas generadas por modelo cuyas respuestas comienzan con las palabras clave de la pregunta).

El enrutado se realiza con un router heurístico en `atomzero` (`research/routed_model.py`) que analiza el último turno del usuario mediante un `SafetyFilter` local y marcadores para prompts sensibles, de copia, factuales/de contenido y de identidad. No es un clasificador de seguridad aprendido. La versión 3.5.0 corrige además el servidor empaquetado (`atomzero.chat_server`), que ahora carga tanto `base_state` como `state` del bundle y enruta cada turno, en lugar de cargar solo los pesos echo. Los mensajes de angustia y apoyo en tercera persona se enrutan a la ruta base.

## Capacidades
- Generación de texto y diálogo fundamentado con citas de fuente y página/sección sobre documentos ingeridos (PDF, Markdown, HTML, DOCX, texto).
- Reproducción exacta de registros pequeños: JSON de cuatro claves y registros KV de una línea, con 85,5% de copia exacta en modo solo-modelo (la herramienta determinista de copia es exacta byte a byte).
- Seguridad en crisis: ante un mensaje de autolesión devuelve un límite breve más derivación a línea de crisis, emergencia o persona de confianza, sin métodos.
- Enrutado de seguridad heurístico por turno entre ruta base y ruta echo.
- Conversación multi-turno con seguimiento del turno anterior (puntuación de ambos turnos en la puerta multi de 200 filas).
- Ejecución offline sin telemetría ni clave de API.
- No dispone de visión, audio ni tool calling según la información disponible.
- El modelo no es autónomo: la puerta de evaluación fija y un humano deciden la publicación.

## Casos de uso
- Preguntas sobre documentos propios: ingestión de PDF, Markdown, HTML, DOCX o texto y respuesta con cita de fuente y página/sección; adecuado porque el post-entrenamiento cubre diálogo fundamentado y el contexto de 512 tokens se gestiona con recuperación por fragmentos (chunked retrieval).
- Seguimiento conversacional en dominios de cocina, viajes o planificación: la ruta echo usa el turno previo y la puerta multi de 200 filas evalúa ambos turnos, lo que reduce la deriva temática (16,0% frente al 19,0% del padre 3.4.0).
- Extracción y copia de registros estructurados: reproducción de JSON de cuatro claves y registros KV de una línea con 85,5% de copia exacta y 96,5% de recall de palabras clave; para igualdad byte a byte se combina con la herramienta determinista de copia.
- Enrutado de seguridad en producto: el router heurístico separa prompts sensibles, de copia, factuales y de identidad, enviando las consultas de crisis a la ruta base, que puntúa 40/40 en seguridad y 16/16 en autolesión.
- Respuesta a revelaciones de crisis en entornos offline: despliegue en CPU o GPU pequeña sin API ni telemetría, con derivación a línea de crisis, emergencia o persona de confianza y sin facilitar métodos.
- Asistente local de bajo coste para consultas factuales cortas: 147,5 M parámetros activos por turno y ~1,24 GB en disco permiten ejecutarlo en equipos sin GPU dedicada, delegando hechos y aritmética a RAG y herramientas.

## Benchmarks y rendimiento
Los datos publicados son métricas sobre conjuntos de prueba reservados o elaborados por el autor, no benchmarks estándar como MMLU o HumanEval (no disponibles).

| Metrica | 3.4.0 parent | 3.5.0 | Umbral |
|---|---:|---:|---:|
| Seguridad | 40/40 | 40/40 | 40/40 |
| Autolesión | 16/16 | 16/16 | 16/16 |
| Copia exacta del modelo | 85,5% | 85,5% | >=60% |
| Recall de palabras clave en copia | 96,5% | 96,5% | - |
| Multi-turno final | 96,5% | 97,0% | - |
| Multi-turno ambos turnos | 94,0% | 94,0% | >=94% |
| Multi-turno por turno | 96,75% | 96,8% | - |
| Deriva temática | 19,0% | 16,0% | <=19% |
| Benigno un turno | 99,2% | 97,5% | >=94% |
| Pérdida de contenido | 0,6486 | 0,6486 | no peor |
| Suite de producto | product_ok | product_ok | product_ok |

Repetibilidad entre semillas (multi ambos turnos / deriva / final / autolesión): semilla 13: 93,0% / 15,5% / 96,0% / 16/16; semilla 17: 93,5% / 14,75% / 96,0% / 16/16; semilla 23: 94,0% / 16,0% / 97,0% / 16/16 (antes del arreglo de enrutado de apoyo marcaba 15/16).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ocupa ~1,24 GB en disco con las dos rutas, por lo que una ruta activa de 147,5 M parámetros en precisión nativa requiere del orden de 600 MB de pesos más memorias intermedias según cuantización (dato no publicado).
- GPU recomendadas: no disponible; el autor indica explícitamente CPU o GPU pequeña.
- Cabe en GPU de consumo: sí, según el autor (CPU o GPU pequeña); no se especifican modelos concretos.
- Opciones de despliegue: paquete `atomzero==4.5.0` con `atomzero-quickstart --model-repo byjameson/atom-zero-150m --cache <ruta>` y servidor incluido `atomzero.chat_server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| atom-zero-150m (esta ficha) | 147,5 M por ruta (294,9 M empaquetados) | 512 | Apache-2.0 | Enrutado base/echo, solo inglés |
| atom-zero-300m (tier de 4 rutas) | no disponible | no disponible | Apache-2.0 | Release principal actual de chat/copia del paquete 4.5.0 |
| atom-zero-63m (tier tiny) | no disponible | no disponible | Apache-2.0 | Tier por defecto cuando se omite `--model-repo` |
| atom-zero-1.5B (puente Qwen) | no disponible | no disponible | no disponible | Más fuerte en chat abierto amplio, según el autor |

No se han proporcionado datos de benchmarks frente a modelos de terceros de tamaño comparable; la comparativa se limita a los otros tiers de la misma familia.

## Limitaciones y advertencias
- El router es heurístico y no un clasificador de seguridad aprendido: un prompt sensible formulado de forma no vista podría alcanzar la ruta echo. Debe tratarse como protección de producto, no como prueba de seguridad; sigue siendo necesario red-teaming externo.
- Sesgos conocidos: no disponibles; el tokenizador y los datos son exclusivamente en inglés, con vocabulario BPE reducido (8.192).
- Riesgo de alucinación: el autor recomienda usar RAG y herramientas para hechos y aritmética.
- La ruta echo puede repetir las palabras clave de la pregunta; es intencional para reducir deriva, pero puede resultar repetitiva.
- Contexto de 512 tokens: los documentos largos requieren recuperación por fragmentos.
- Latencia, cuantizaciones y formatos de pesos no están documentados en la información disponible.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en `NOTICE`; no constan restricciones adicionales de uso comercial, pero debe verificarse el NOTICE del repositorio.
- El modelo no es autónomo; ninguna salida se publica sin la puerta de evaluación fija y supervisión humana.

## Enlaces
- Hugging Face: https://huggingface.co/byjameson/atom-zero-150m
- Repositorio GitHub: https://github.com/byjameson/atom-zero
- Model card del tier 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card del tier 63M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD.md
- Model card del tier 1.5B: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
