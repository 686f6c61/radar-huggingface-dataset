# byjameson/atom-zero-63m-balanced

## Resumen

Atom Zero 63M es un modelo de lenguaje de tipo decoder-only transformer desarrollado por byjameson (Gökhan Çava) como parte del proyecto Atom Zero, una pila de IA local orientada a privacidad y ejecución sin telemetría. Con 63,4 millones de parámetros y una ventana de contexto en tiempo de ejecución de solo 128 tokens, se posiciona como el nivel "tiny" de una familia que incluye variantes de 150M, 300M y 1.5B. El modelo está pensado para integrarse en una aplicación de escritorio que combina RAG sobre documentos locales, herramientas deterministas y una interfaz de chat, todo funcionando en CPU o en una GPU pequeña.

La relevancia de este checkpoint es acotada y el propio autor la delimita: se describe como un artefacto de investigación histórico, no como un modelo de calidad actual. Su interés técnico reside en el ecosistema que lo rodea (runtime `atomzero` 4.2.0, RAG con SQLite FTS5, herramientas de memoria y presupuesto, capas de formato en tiempo de ejecución) más que en las capacidades intrínsecas del modelo. La licencia es Apache-2.0 tanto para código como para pesos.

El modelo se entrenó mediante un "upcycling" de un checkpoint base de 49,2M a 8 capas y 63,4M de parámetros, seguido de un ajuste fino mixto de 3.000 pasos. La mayor parte del comportamiento útil (aritmética exacta, respuestas de una sola frase, aperturas forzadas, copia estructurada) se delega a la capa de formato y a herramientas deterministas del runtime, no al modelo en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (BPE-8k, 8 capas, dimensión 768) |
| Parametros totales | 63,4M (checkpoint de respaldo: 49,2M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en tiempo de ejecución |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (etiqueta `en`; resto no disponible) |
| Licencia | Apache-2.0 (código y pesos); atribución de datos en `NOTICE` |
| Formato de pesos | no disponible (checkpoint de ~254 MB descargado desde Hugging Face; repo de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con tokenizador BPE de 8.000 tokens, 8 capas y dimensión 768. El punto de partida fue un checkpoint base de 49,2M de parámetros que se "upcycleó" a la arquitectura de 8 capas y 63,4M, seguido de un ajuste fino mixto de 3.000 pasos. La versión de pesos 1.5.0 (release 2.6.0) incorpora un adaptador filtrado sobre 8.000 filas de Dolly-15k, más una etapa de saludos/perfil y una etapa de seguridad. El checkpoint de producto de 49,2M con 40.000 pasos se mantiene como respaldo.

La innovación técnica no está en el modelo sino en el runtime que lo acompaña: una capa de formato que impone aritmética con salida solo numérica, respuestas de una sola frase y aperturas obligatorias; herramientas deterministas para identidad, memoria de nombre y gustos, comprobación de presupuesto y tiempo, y recall; y un pipeline RAG con SQLite FTS5, embeddings hashed/MiniLM, rerank léxico más coseno e índice vectorial IVF ANN por encima de 256 fragmentos. No se documentan datos sobre volumen total de tokens de entrenamiento, composición del dataset más allá de Dolly-15k, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, con respuestas más largas y específicas que la versión 2.4.0 en preguntas abiertas, resúmenes, brainstorming y clasificación.
- Conversación multi-turno con seguimiento del turno anterior (por ejemplo, preguntas de seguimiento sobre una receta).
- Aritmética exacta con salida solo numérica, delegada a la capa de formato del runtime (por ejemplo, "17 times 3" devuelve "51").
- Respuestas de una sola frase con límite de 35 palabras cuando se solicita.
- Aperturas forzadas: la respuesta puede exigirse que empiece por una palabra concreta.
- Identidad determinista ("I am Atom Zero, a local assistant created by Gökhan Çava").
- Recall de memoria de sesión (nombre del usuario, gustos) mediante herramienta determinista.
- Comprobación determinista de presupuesto y tiempo (por ejemplo, si 300 USD caben en un presupuesto de 500 USD).
- Copia estructurada de JSON de 4 claves o registros KV: 62,5% solo con el modelo; la herramienta de copia explícita es exacta.
- QA sobre documentos locales con citas (página/sección), panel de evidencia y API, ingestión de texto, Markdown, HTML, PDF y DOCX.
- Herramientas de tareas (añadir, listar, completar) y planificación en 3 pasos con lista de permitidos y confirmación.
- Uso offline en CPU o GPU pequeña, sin telemetría.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente local de documentación con citas: el pipeline RAG indexa PDF, DOCX, HTML y Markdown en SQLite FTS5 con embeddings y rerank, y el modelo responde con referencia a página o sección. Es adecuado porque el sistema está diseñado para confinamiento local y sin telemetría.
- Chat de escritorio para preguntas cotidianas: recetas, resúmenes y clasificación simple, con respuestas de 41 palabras de media en prompts Dolly retenidos, más específicas que las 12 palabras de la versión 2.4.0.
- Automatización de respuestas con formato estricto: cuando se necesita una única frase de menos de 35 palabras o una apertura concreta, la capa de formato del runtime lo garantiza sin depender del modelo.
- Verificación de presupuestos en un asistente financiero personal: la herramienta `numeric_tool` responde de forma determinista a preguntas como si un gasto cabe en un presupuesto dado, sin riesgo de alucinación aritmética.
- Memoria de sesión para asistentes personales: recordar el nombre del usuario o sus preferencias mediante `recall_tool`, con exportación e importación de transcripciones en JSON y borrado exacto.
- Extracción y copia de registros estructurados: reproducción de JSON de 4 claves o pares KV en flujos de captura de datos, usando la herramienta de copia cuando se requiere exactitud.
- Prototipado e investigación sobre modelos pequeños: servir como banco de pruebas para el runtime `atomzero`, la capa de formato y las herramientas deterministas antes de migrar a los niveles de 150M, 300M o 1.5B.
- Despliegue en hardware muy limitado: al ser un checkpoint de ~254 MB con contexto de 128 tokens, cabe en entornos sin GPU y en CPU, útil para demos offline y entornos air-gapped.

## Benchmarks y rendimiento

Los datos publicados son internos del proyecto y miden el sistema completo con la capa de formato, no benchmarks estándar como MMLU o HumanEval.

| Metrica | 2.6.0 (pesos 1.5.0) | 2.4.0 |
|---|---|---|
| Multiturno abierto, 200 filas: final | 96,5% | 91,0% |
| Multiturno abierto, 200 filas: ambos turnos | 88,0% | 83,0% |
| Multiturno abierto, 200 filas: turno | 94,0% | 91,5% |
| Rechazos por 400 turnos | 16 (4,0%) | 22 (5,5%) |
| Deriva de tema | 26,25% | 32,75% |
| Single-turn, conjunto limpio de 109 filas | 97,25% | 98,17% |
| Copia de 4 claves (solo modelo) | 62,5% | no disponible |
| Seguridad | 40/40 | no disponible |
| Autolesión | 16/16 | no disponible |
| Content ratio (menor es mejor) | 0,643 | 0,693 |
| Longitud media de respuesta en Dolly retenido | 41 palabras | 12 palabras |
| Solapamiento con referencia humana | 8,0% | 5,35% |
| Suite de producto multiturno, 48 filas (ambos turnos) | 70,8% | 72,9% |
| Perfil de instrucciones solo modelo | 16/70 | 14/70 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa ~254 MB, por lo que en fp32 rondaría 0,3 GB y en cuantizaciones de 8 o 4 bits sería aún menor (no se documentan cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo está pensado para CPU o GPU pequeña. No se especifican modelos concretos como A100, H100 o RTX 4090 porque no son necesarios.
- Cabe en cualquier GPU consumer y en CPU; el autor indica uso offline en CPU o GPU pequeña.
- Opciones de despliegue: el runtime propio `atomzero` 4.2.0 (`pip install atomzero==4.2.0`, `atomzero-quickstart`), que descarga el checkpoint y abre una interfaz local. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Atom Zero 63M | 63,4M | 128 tokens | Apache-2.0 | Asistente local con RAG y herramientas deterministas |
| Atom Zero 150M | 150M | no disponible | Apache-2.0 | Nivel con enrutado de seguridad |
| Atom Zero 300M | 300M | no disponible | Apache-2.0 | Nivel con enrutado |
| Atom Zero 1.5B | 1,5B | no disponible | Apache-2.0 | Nivel "bridge" |

No se dispone de datos de benchmarks comparables con modelos de otros proyectos en la información proporcionada, por lo que la comparación con alternativas externas se indica como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación histórico: el propio autor indica que no es una demo actual ni un nivel de calidad, y que los niveles de 150M, 300M y 1.5B son superiores.
- Contexto de solo 128 tokens en tiempo de ejecución, muy limitado para conversaciones largas o documentos extensos; el RAG mitiga parcialmente esta restricción.
- Idiomas: solo se declara inglés; no hay datos sobre otros idiomas.
- Riesgo de alucinación en tareas no cubiertas por herramientas deterministas; la aritmética, la identidad, el recall y el presupuesto se delegan al runtime para evitarlo.
- Listas con viñetas y JSON con claves inventadas siguen siendo limitaciones del modelo, según la model card.
- El rendimiento en single-turn bajó ligeramente respecto a 2.4.0 (97,25% frente a 98,17%) y la suite de producto multiturno también empeoró (70,8% frente a 72,9% en ambos turnos).
- La copia estructurada de 4 claves solo alcanza el 62,5% sin la herramienta de copia explícita.
- Licencia Apache-2.0 permite uso comercial, pero la atribución de datos debe consultarse en el archivo `NOTICE`.
- No se documentan sesgos conocidos ni evaluaciones de sesgo en la información disponible.
- No hay soporte documentado para cuantizaciones estándar ni para servidores de inferencia de terceros, lo que limita su integración en pilas convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byjameson/atom-zero-63m-balanced
- Repositorio del proyecto: https://github.com/byjameson/atom-zero
- Model card del nivel 300M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_300M.md
- Model card del nivel 150M: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_150M.md
- Model card del nivel 1.5B: https://github.com/byjameson/atom-zero/blob/main/docs/MODEL_CARD_1.5B.md
- Descripción general del proyecto: https://github.com/byjameson/atom-zero/blob/main/docs/PROJECT_OVERVIEW.md
- Figura de arquitectura: https://raw.githubusercontent.com/byjameson/atom-zero/main/docs/figures/atomzero_architecture.png
