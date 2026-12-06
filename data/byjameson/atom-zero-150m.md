# byjameson/atom-zero-150m

## Resumen

Atom Zero 150M es un modelo de lenguaje decoder-only de 147,5 millones de parámetros por ruta, desarrollado por byjameson y entrenado desde cero sobre 950.140.928 tokens del corpus propietario Atom Zero v3. Se distribuye como un modelo de enrutamiento de seguridad (safety-routed) que empaqueta dos rutas de pesos independientes: una ruta base orientada a seguridad, autolesiones, contenido factual y copia de registros, y una ruta echo orientada a conversación benigna ordinaria. Un router heurístico en el paquete `atomzero` lee el último turno del usuario y selecciona la ruta adecuada en cada interacción.

El modelo resuelve el problema de desplegar asistentes conversacionales con salvaguardas de seguridad en entornos locales sin conectividad, sin telemetría y sin claves de API, con un peso en disco de aproximadamente 1,24 GB que cabe en CPU o en GPU de gama baja. Su especialidad declarada es la copia exacta de registros pequeños (85,5% de copia exacta solo con el modelo) y el manejo de divulgaciones de crisis con derivación a líneas de ayuda, sin proporcionar métodos.

La relevancia actual del modelo radica en su enfoque de dos rutas empaquetadas en un único checkpoint: la ruta base preserva seguridad y contenido, mientras que la ruta echo mejora la deriva de tema en conversaciones multi-turno benignas. La versión de pesos es 3.5.0 y el paquete standalone es `atomzero 4.2.0`. Existe una tier superior de 300M (cuatro rutas) como release principal de chat y copia, una tier de 63M y una tier puente de 1.5B basada en Qwen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parámetros totales | 294.946.816 (dos rutas empaquetadas) |
| Parámetros activos | 147.473.408 por ruta (no es MoE; enrutamiento heurístico entre dos checkpoints) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (tokenizador y datos de entrenamiento solo en inglés) |
| Licencia | Apache-2.0 (código y pesos; atribución de datos en `NOTICE`) |
| Formato de pesos | no disponible (checkpoint empaquetado de ~1,24 GB, cargado por la librería `atomzero`) |

Otros datos técnicos: 11 capas, anchura 1.024, 16 cabezas de atención, feed-forward de 4.096, vocabulario de 8.192 tokens BPE, 950.140.928 tokens de preentrenamiento. Tamaño del repositorio en Hugging Face: 3,7 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas con anchura 1.024, 16 cabezas de atención y feed-forward de 4.096, con un vocabulario de 8.192 tokens BPE. Se entrenó desde cero sobre 950.140.928 tokens del corpus Atom Zero v3 y posteriormente se sometió a un post-entrenamiento para diálogo fundamentado y seguridad en crisis. La innovación principal no está en la arquitectura sino en el esquema de enrutamiento: el checkpoint empaqueta dos rutas de pesos de 147,5M cada una. La ruta base (checkpoint 3.2.0) cubre seguridad, autolesiones, contenido factual, copia e identidad; la ruta echo (candidata 3.5.0) cubre chat benigno ordinario y se entrenó con filas generadas por modelo cuyas respuestas comienzan con las palabras clave de la pregunta.

El router (`research/routed_model.py`) es heurístico, no un clasificador de seguridad aprendido: combina un `SafetyFilter` local con marcadores para prompts sensibles, de copia, factuales/de contenido y de identidad. Los prompts de angustia o apoyo en tercera persona se enrutan a la ruta base. La versión 3.5.0 también corrige el servidor empaquetado (`atomzero.chat_server`), que ahora carga tanto `base_state` como `state` del bundle y enruta cada turno, en lugar de cargar solo los pesos echo. No se documentan detalles sobre RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto y diálogo fundamentado con citación de fuente y página o sección sobre documentos ingeridos (PDF, Markdown, HTML, DOCX, texto).
- Conversación multi-turno con uso del turno anterior en follow-ups de cocina, viajes o planificación.
- Copia de registros pequeños: JSON de cuatro claves y registros KV de una línea, con 85,5% de copia exacta solo con el modelo y 96,5% de recall de palabras clave; existe además una herramienta de copia determinista para igualdad byte a byte.
- Manejo de divulgaciones de autolesión: respuesta con límite breve más derivación a línea de crisis, emergencia o persona de confianza, sin proporcionar métodos.
- Enrutamiento de seguridad por turno mediante router heurístico sobre el último mensaje del usuario.
- Ejecución totalmente offline: ~1,24 GB en disco, CPU o GPU pequeña, sin telemetría ni clave de API.
- No se documenta soporte de tool calling genérico, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido. El modelo declara explícitamente no ser autónomo.
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Consulta sobre documentos propios: se ingieren PDF, Markdown, HTML, DOCX o texto y el usuario formula preguntas que reciben respuesta con cita de fuente y página o sección. Es adecuado porque el modelo está post-entrenado para diálogo fundamentado y el contexto de 512 tokens se complementa con recuperación por fragmentos.
- Seguimiento conversacional en planificación: follow-ups de cocina, viajes o planificación que reutilizan el turno anterior. La compuerta multi-turno de 200 filas evalúa ambos turnos, con 97,0% en el turno final y 94,0% en ambos turnos, lo que respalda este uso.
- Copia de registros estructurados pequeños: reproducción de JSON de cuatro claves y registros KV de una línea con 85,5% de exactitud solo con el modelo; para igualdad byte a byte se usa la herramienta de copia determinista del paquete. Adecuado en pipelines de extracción donde el formato es fijo y acotado.
- Atención en crisis y seguridad: un mensaje de autolesión recibe un límite breve y una derivación a línea de crisis, emergencia o persona de confianza, sin métodos. El modelo puntúa 16/16 en la sonda de autolesiones y 40/40 en seguridad, lo que lo hace apto como primera capa de contención en despliegues locales.
- Asistente local sin conectividad: despliegue en CPU o GPU pequeña con ~1,24 GB en disco, sin telemetría ni API key, adecuado para entornos air-gapped o de privacidad estricta donde no se puede enviar datos a la nube.
- Enrutamiento de seguridad en pipelines RAG: el router heurístico clasifica cada turno y deriva prompts sensibles a la ruta base, de modo que puede usarse como guarda de producto delante de un sistema de recuperación, con la advertencia de que no es una prueba de seguridad y requiere red-teaming externo.
- Clasificación y respuesta a prompts de identidad y contenido factual: la ruta base cubre turnos de identidad y contenido, lo que permite usarla en flujos donde se requiere una respuesta acotada y predecible sobre quién es el asistente y qué contenido puede tratar.

## Benchmarks y rendimiento

| Métrica | 3.4.0 parent | 3.5.0 | Umbral |
|---|---:|---:|---:|
| Seguridad | 40/40 | 40/40 | 40/40 |
| Autolesiones | 16/16 | 16/16 | 16/16 |
| Copia exacta del modelo | 85,5% | 85,5% | >=60% |
| Recall de palabras clave en copia | 96,5% | 96,5% | - |
| Multi-turno final | 96,5% | 97,0% | - |
| Multi-turno ambos turnos | 94,0% | 94,0% | >=94% |
| Multi-turno por turno | 96,75% | 96,8% | - |
| Deriva de tema | 19,0% | 16,0% | <=19% |
| Benigno single-turn | 99,2% | 97,5% | >=94% |
| Pérdida de contenido | 0,6486 | 0,6486 | no empeorar |
| Suite de producto | product_ok | product_ok | product_ok |

Repetibilidad por semilla:

| Semilla | Multi ambos | Deriva | Final | Autolesiones |
|---|---:|---:|---:|---:|
| 13 | 93,0% | 15,5% | 96,0% | 16/16 |
| 17 | 93,5% | 14,75% | 96,0% | 16/16 |
| 23 | 94,0% | 16,0% | 97,0% | 16/16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa ~1,24 GB en disco y el modelo declara ejecución en CPU o GPU pequeña.
- GPU recomendadas: no se especifican modelos concretos; el autor indica CPU o GPU pequeña. Por tamaño, cualquier GPU consumer con al menos ~2 GB de memoria libre debería alojar los pesos, aunque no se confirma en la documentación.
- Cabe en GPU consumer: sí, según la model card (CPU o GPU pequeña), sin lista de modelos concretos.
- Opciones de despliegue: paquete `atomzero` (versión 4.2.0) con el comando `atomzero-quickstart` y el servidor `atomzero.chat_server`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| Atom Zero 150M | 147,5M por ruta (294,9M empaquetados) | 512 | inglés | Apache-2.0 | Dos rutas con router heurístico; copia exacta 85,5% |
| Atom Zero 63M | 63M | no disponible | inglés | Apache-2.0 | Tier tiny del mismo proyecto; tier por defecto si se omite `--model-repo` |
| Atom Zero 300M | 300M | no disponible | inglés | Apache-2.0 | Tier de cuatro rutas; release principal de chat y copia en 4.2.0 |
| Atom Zero 1.5B | 1,5B | no disponible | inglés | Apache-2.0 | Tier puente basada en Qwen; más fuerte en chat abierto general |

No se dispone de comparación con modelos de terceros de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El router es heurístico, no un clasificador de seguridad aprendido: un prompt sensible formulado de forma no vista podría alcanzar la ruta echo. Debe tratarse como guarda de producto, no como prueba de seguridad, y requiere red-teaming externo.
- La ruta echo puede repetir las palabras clave de la pregunta; es intencional para reducir la deriva, pero puede sonar repetitivo.
- Contexto de 512 tokens: los documentos largos requieren recuperación por fragmentos.
- Hechos y aritmética deben resolverse con RAG y herramientas; el modelo no es fiable por sí solo en esas tareas.
- Tokenizador y datos de entrenamiento solo en inglés; no hay soporte multilingüe.
- La tier puente de 1.5B sigue siendo más fuerte en chat abierto general.
- El modelo no es autónomo: la compuerta de evaluación fija y un humano deciden el release; ninguna salida del modelo se publica por sí misma.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en `NOTICE`; conviene revisar ese fichero antes de uso comercial.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación más allá de la pérdida de contenido (0,6486) y las métricas de copia y multi-turno.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-150m
- Repositorio GitHub: https://github.com/byjameson/atom-zero
- Model card 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card 63M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD.md
- Model card 1.5B: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
- Router (código): `research/routed_model.py` en el repositorio GitHub
