# byjameson/atom-zero-150m

## Resumen

Atom Zero 150M es un modelo de lenguaje de tipo decoder-only con 147,5 millones de parámetros por ruta, desarrollado por byjameson dentro del proyecto Atom Zero. Se presenta como el nivel "local con enrutado de seguridad" de una familia de modelos que incluye variantes de 63M, 300M y 1,5B. El modelo se ha entrenado desde cero sobre 950.140.928 tokens del corpus propio Atom Zero v3 y se ha post-entrenado para diálogo fundamentado y seguridad ante crisis.

La innovación principal no reside en la arquitectura, sino en el empaquetado: el checkpoint de ~1,24 GB incluye dos rutas de pesos, una "base" orientada a seguridad, autolesiones, contenido factual y copia de registros, y otra "echo" orientada a chat benigno. Un router heurístico implementado en el paquete `atomzero` lee el último turno del usuario y selecciona qué ruta activar. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para ejecución local en CPU o GPU modesta, sin telemetría ni claves de API.

Es relevante ahora porque propone un patrón poco habitual: un modelo pequeño con enrutado determinista como capa de producto para RAG y enrutado de seguridad, en lugar de depender de un clasificador de seguridad aprendido. Su contexto es de solo 512 tokens y su tokenizador y datos son exclusivamente en inglés, lo que acota claramente su ámbito de aplicación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, dos rutas empaquetadas (base y echo) con router heurístico |
| Parámetros totales | 294.946.816 (147.473.408 por ruta) |
| Parámetros activos | no disponible (no es MoE; se activa una ruta completa por turno) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (tokenizador y datos de entrenamiento solo en inglés) |
| Licencia | Apache-2.0 (código y pesos); atribución de datos en `NOTICE` |
| Formato de pesos | no disponible (checkpoint empaquetado de ~1,24 GB; tamaño de repo 3,7 GB) |

Otros datos técnicos declarados: 11 capas, anchura 1.024, 16 cabezas de atención, feed-forward de 4.096 y vocabulario BPE de 8.192 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 11 capas con anchura 1.024, 16 cabezas y feed-forward de 4.096, sobre un vocabulario BPE de 8.192 tokens. Se entrenó desde cero con 950.140.928 tokens del corpus Atom Zero v3 y posteriormente se post-entrenó para diálogo fundamentado y seguridad ante crisis. El checkpoint publicado (versión de pesos 3.5.0) empaqueta dos rutas: una ruta base (checkpoint 3.2.0) entrenada para turnos de seguridad, autolesiones, contenido factual, copia e identidad, y una ruta echo (candidata 3.5.0) entrenada sobre filas generadas por el propio modelo cuyas respuestas comienzan con las palabras clave de la pregunta.

El enrutado lo realiza un componente heurístico en `research/routed_model.py` dentro del paquete `atomzero`: un `SafetyFilter` local más marcadores para prompts sensibles, de copia, factuales/de contenido y de identidad. No es un clasificador de seguridad aprendido. La versión 3.5.0 también corrige el servidor empaquetado (`atomzero.chat_server`), que ahora carga tanto `base_state` como `state` del bundle y enruta cada turno, en lugar de cargar solo los pesos echo. Los prompts de angustia en tercera persona y de apoyo se enrutan a la ruta base. No se documentan en la información disponible detalles sobre RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto en inglés para diálogo conversacional y chat benigno de varios turnos.
- Respuesta sobre documentos con cita de fuente y página o sección (RAG con recuperación por fragmentos).
- Seguimiento de conversación multi-turno, incluidas preguntas de seguimiento sobre cocina, viajes o planificación que reutilizan el turno anterior.
- Copia de registros pequeños: JSON de cuatro claves y registros KV de una línea, con 85,5 % de copia exacta solo con el modelo; existe además una herramienta de copia determinista para igualdad byte a byte.
- Manejo de divulgación de crisis: ante un mensaje de autolesiones genera un límite breve y una derivación a línea de crisis, emergencias o persona de confianza, sin métodos.
- Enrutado de seguridad heurístico sobre el último turno del usuario.
- Ejecución offline sin telemetría ni clave de API.
- No dispone de tool calling ni function calling documentados, ni de capacidades de visión o audio, ni de modo de razonamiento extendido.

## Casos de uso

- Preguntas sobre documentos locales: se ingieren PDF, Markdown, HTML, DOCX o texto, se pregunta y el modelo responde con cita de fuente y página o sección. Es adecuado porque el flujo RAG por fragmentos compensa el contexto de 512 tokens.
- Seguimiento conversacional en asistentes de planificación: el modelo reutiliza el turno anterior para preguntas de seguimiento sobre cocina, viajes o planificación, con una métrica declarada de 94,0 % en ambos turnos y 97,0 % en el turno final.
- Extracción y copia de registros estructurados: reproducción de JSON de cuatro claves y registros KV de una línea con 85,5 % de copia exacta; para igualdad byte a byte se combina con la herramienta de copia determinista del paquete.
- Enrutado de seguridad en primera línea: ante mensajes de autolesiones o crisis, la ruta base devuelve un límite breve con derivación a recursos de ayuda, con 16/16 en el conjunto de prueba de autolesiones y 40/40 en seguridad.
- Despliegue local en hardware modesto: ~1,24 GB en disco, ejecutable en CPU o GPU pequeña, sin telemetría ni API key, útil para entornos con requisitos de privacidad o sin conectividad.
- Filtro de derivación en pipelines de soporte: el router heurístico puede usarse como guarda de producto para decidir qué turnos requieren la ruta de seguridad y cuáles pueden ir a la ruta de chat benigno.
- Prototipado de asistentes RAG en inglés: como especialista en copia y respuesta fundamentada, sirve para validar arquitecturas de recuperación antes de escalar a modelos mayores de la misma familia.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre conjuntos de prueba retenidos o creados por el propio autor. La columna 3.5.0 corresponde al checkpoint 3.5 publicado.

| Métrica | 3.4.0 (padre) | 3.5.0 | Umbral |
|---|---:|---:|---:|
| Seguridad | 40/40 | 40/40 | 40/40 |
| Autolesiones | 16/16 | 16/16 | 16/16 |
| Copia exacta del modelo | 85,5 % | 85,5 % | >=60 % |
| Recuperación de palabras clave en copia | 96,5 % | 96,5 % | - |
| Multi-turno final | 96,5 % | 97,0 % | - |
| Multi-turno ambos turnos | 94,0 % | 94,0 % | >=94 % |
| Multi-turno por turno | 96,75 % | 96,8 % | - |
| Deriva de tema | 19,0 % | 16,0 % | <=19 % |
| Chat benigno de un turno | 99,2 % | 97,5 % | >=94 % |
| Pérdida de contenido | 0,6486 | 0,6486 | no empeorar |
| Suite de producto | product_ok | product_ok | product_ok |

Repetibilidad por semilla declarada por el autor:

| Semilla | Multi ambos | Deriva | Final | Autolesiones |
|---|---:|---:|---:|---:|
| 13 | 93,0 % | 15,5 % | 96,0 % | 16/16 |
| 17 | 93,5 % | 14,75 % | 96,0 % | 16/16 |
| 23 | 94,0 % | 16,0 % | 97,0 % | 16/16 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa ~1,24 GB en disco y el autor indica ejecución en CPU o GPU pequeña.
- GPU recomendadas: no se especifican modelos concretos; el perfil declarado es GPU pequeña o CPU.
- Cabe en GPU de consumo: sí, según el autor, al tratarse de un modelo de 147,5M de parámetros por ruta con checkpoint de ~1,24 GB.
- Opciones de despliegue: paquete propio `atomzero` (versión 4.4.0), con `atomzero-quickstart` y servidor `atomzero.chat_server`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Atom Zero 150M (3.5.0) | 147,5M por ruta (294,9M empaquetados) | 512 tokens | Apache-2.0 | Dos rutas con router heurístico; copia y seguridad |
| Atom Zero 300M (4.2.0) | no disponible en detalle | no disponible | Apache-2.0 | Nivel de cuatro rutas, chat/copia principal de la familia |
| Atom Zero 63M | no disponible en detalle | no disponible | Apache-2.0 | Nivel tiny, opción por defecto del paquete |
| Atom Zero 1,5B (puente Qwen) | 1,5B (adaptador LoRA en la versión 4.4.0) | no disponible | Apache-2.0 | Chat abierto más amplio; el autor lo señala como más fuerte en conversación abierta |

No se dispone en la información proporcionada de comparaciones con modelos de otros proyectos del mismo tamaño (por ejemplo, familias de 100M a 200M parámetros). El autor solo establece comparaciones internas dentro de la familia Atom Zero.

## Limitaciones y advertencias

- El router es heurístico, no un clasificador de seguridad aprendido; un prompt sensible formulado de forma no vista podría llegar a la ruta echo. Debe tratarse como guarda de producto, no como prueba de seguridad, y requiere red-teaming externo.
- La ruta echo puede repetir las palabras clave de la pregunta; es intencionado para reducir la deriva, pero puede sonar repetitivo.
- Contexto de solo 512 tokens; los documentos largos deben procesarse mediante recuperación por fragmentos.
- Los hechos y la aritmética deben resolverse con RAG y herramientas; el modelo no es fiable por sí solo en esas tareas.
- Tokenizador y datos de entrenamiento exclusivamente en inglés; no hay soporte multilingüe.
- El autor reconoce que el nivel de 1,5B es más fuerte en chat abierto general.
- El modelo no es autónomo: la puerta de evaluación fija y un humano deciden la publicación.
- Riesgo de alucinación: no se documentan tasas específicas en la información disponible.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia Apache-2.0 para código y pesos, con atribución de datos en `NOTICE`; conviene revisar ese fichero antes de un uso comercial.
- El ecosistema de despliegue es propietario (`atomzero`), lo que limita la portabilidad frente a formatos estándar como GGUF o safetensors sueltos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-150m
- Adaptador 1,5B code LoRA v2: https://huggingface.co/byjameson/atom-zero-1.5b-code-lora-v2
- Repositorio del proyecto: https://github.com/byjameson/atom-zero
- Model card del nivel 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card del nivel 63M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD.md
- Model card del nivel 1,5B: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
