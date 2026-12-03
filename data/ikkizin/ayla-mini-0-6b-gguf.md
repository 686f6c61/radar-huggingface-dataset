# ikkizin/ayla-mini-0.6b-GGUF

## Resumen

Ayla Mini 0.6B es un ajuste fino mediante LoRA del modelo Qwen3-0.6B de Alibaba, desarrollado por el usuario ikkizin para funcionar como asistente local del app Ilha en Windows. Su propósito es interpretar peticiones en portugués y emitir llamadas a herramientas (function calling) para controlar funciones del sistema como reproducir música, ajustar el volumen, gestionar recordatorios y notas, abrir aplicaciones o juegos, y realizar búsquedas. El modelo está pensado para ejecutarse completamente en el PC del usuario, sin conexión a internet ni claves de API.

Con 596.049.920 parámetros totales (aproximadamente 0,6B), hereda la arquitectura transformer densa de Qwen3-0.6B y se distribuye exclusivamente en formato GGUF cuantizado Q8_0 para llama.cpp. La ventana de contexto recomendada en el comando de uso es de 6144 tokens. Es relevante para desarrolladores que necesitan un asistente de sistema ligero y de baja latencia que quepa en hardware de consumo modesto.

El modelo se centra en una única tarea: la selección correcta de herramientas a partir de descripciones en portugués con el formato específico de Ilha. No está orientado a generación de texto general, razonamiento complejo ni otras capacidades del modelo base, y su entrenamiento se realizó con 2.249 ejemplos sintéticos generados específicamente para ese propósito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 6144 tokens (según comando de uso recomendado) |
| Tipos de cuantización | GGUF Q8_0 |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de Alibaba con licencia Apache 2.0. Sobre esa base se aplicó un ajuste fino con LoRA de rango r=16 durante 2 épocas, utilizando 2.249 ejemplos generados para el entrenamiento que combinan peticiones, llamadas de herramienta y conversaciones cortas. El autor indica explícitamente que no se incluyó ninguna conversación personal en el conjunto de datos. El entrenamiento se llevó a cabo en una única GPU RTX 3050 con 6 GB de VRAM, lo que subraya la ligereza del procedimiento.

No se detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal no reside en la arquitectura, sino en la especialización: el modelo aprende el formato de herramientas y las reglas del app Ilha (nombre de herramienta, una frase de descripción y parámetros). Fuera de ese ecosistema, el autor señala que funciona mejor si las herramientas se describen de la misma manera. El comando de uso recomendado incluye `--reasoning-budget 0`, lo que sugiere que se desactiva el modo de razonamiento extendido del modelo base para priorizar respuestas rápidas.

## Capacidades

- Generación de llamadas a funciones (function calling) en portugués para herramientas del sistema operativo.
- Control de reproducción de música, ajuste de volumen, gestión de recordatorios y notas.
- Apertura de aplicaciones y juegos, y ejecución de búsquedas.
- Comprensión de peticiones en lenguaje natural en portugués y mapeo a la herramienta adecuada.
- Conversación corta de soporte en el contexto de asistente.
- Ejecución local sin conexión ni claves de API.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante `llama-server`.
- No dispone de visión: según la model card, 3 de los 4 fallos en su evaluación corresponden a peticiones que requieren ver la pantalla.
- No se documentan capacidades de agentes multi-paso, matemáticas avanzadas ni generación de código.

## Casos de uso

- Asistente de escritorio integrado en Windows: el modelo recibe la petición del usuario en portugués y emite la llamada de herramienta correspondiente para que la app Ilha la ejecute, con una latencia de aproximadamente 0,4 s en GPU y 1,9 s en CPU.
- Control por voz o texto de reproducción musical y volumen: gracias a su entrenamiento específico con herramientas de audio, selecciona la función correcta sin necesidad de reglas manuales.
- Gestión de recordatorios y notas: interpreta peticiones como crear, listar o modificar recordatorios y las traduce en llamadas estructuradas.
- Lanzador de aplicaciones y juegos: mapea nombres o descripciones informales a la herramienta de apertura adecuada, útil en entornos de escritorio donde el usuario no recuerda el nombre exacto.
- Búsquedas locales: emite la llamada de búsqueda con los parámetros extraídos de la petición del usuario.
- Asistente offline en hardware de consumo: al caber en 0,6 GB en Q8_0 y ejecutarse en CPU, es adecuado para equipos sin GPU dedicada o con conectividad limitada.
- Prototipado de asistentes de sistema especializados: sirve como plantilla para ajustar un modelo pequeño a un conjunto cerrado de herramientas con un dataset sintético reducido.

## Benchmarks y rendimiento

El autor publica una evaluación propia denominada "examen de Ilha", compuesta por 68 peticiones reales con las herramientas de Ayla:

| Modelo | Aciertos |
|---|---|
| Ayla Mini 0.6B | 64 de 68 |
| Qwen3-1.7B (sin ajuste) | 44 de 68 |
| Qwen3-0.6B (sin ajuste) | 15 de 68 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los tiempos de respuesta reportados son de aproximadamente 0,4 s por respuesta en una RTX 3050 con Vulkan y de aproximadamente 1,9 s solo en CPU.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB para el archivo Q8_0, más el overhead del contexto; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor lo probó en una RTX 3050 de 6 GB.
- Cabe en GPU de consumo: sí, en modelos como RTX 3050, RTX 3060, GTX 1650 o superiores.
- Ejecución en CPU: viable, con latencia de aproximadamente 1,9 s por respuesta según el autor.
- Opciones de despliegue: llama.cpp mediante `llama-server` con los parámetros `--jinja -c 6144 --reasoning-budget 0 -ngl 99`; también es compatible con endpoints según los tags del repositorio.
- Latencia y throughput: aproximadamente 0,4 s por respuesta en RTX 3050 con Vulkan; no se proporcionan datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Evaluación Ilha | Licencia | Formato |
|---|---|---|---|---|---|
| Ayla Mini 0.6B | 0,6B | 6144 | 64/68 | Apache 2.0 | GGUF Q8_0 |
| Qwen3-0.6B (base) | 0,6B | no disponible en la información | 15/68 | Apache 2.0 | safetensors, GGUF |
| Qwen3-1.7B (base) | 1,7B | no disponible en la información | 44/68 | Apache 2.0 | safetensors, GGUF |

La comparación se limita a los modelos incluidos en la evaluación del propio autor. No se dispone de datos frente a otros asistentes especializados en function calling de tamaño similar.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado con las reglas y el formato de herramientas de Ilha; fuera de ese ecosistema su rendimiento puede degradarse si las herramientas no se describen de forma similar.
- Sin capacidades de visión: los fallos documentados incluyen peticiones que requieren ver la pantalla.
- Idiomas: solo se declara portugués; no hay evidencia de soporte para castellano u otros idiomas.
- Riesgo de alucinación en la selección de herramientas: puede emitir llamadas con parámetros incorrectos o elegir una herramienta inadecuada ante peticiones ambiguas.
- Dataset de entrenamiento sintético y reducido (2.249 ejemplos), lo que limita la cobertura de casos límite.
- Contexto limitado a 6144 tokens en la configuración recomendada; no apto para conversaciones o documentos largos.
- El modo de razonamiento extendido se desactiva con `--reasoning-budget 0`, por lo que no se aprovechan capacidades de razonamiento del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y verificar las obligaciones heredadas de Qwen3-0.6B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikkizin/ayla-mini-0.6b-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
