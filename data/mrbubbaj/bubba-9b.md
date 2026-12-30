# MrBubbaJ/Bubba-9B

## Resumen

Bubba 9B es el componente "coding sidecar" del conjunto BubbaAI, un asistente de IA local que se ejecuta en un único PC Windows. A diferencia de un modelo entrenado desde cero, Bubba 9B es un renombrado del modelo upstream Ornith-1.5-9B de ornith-ai (con copyright de deepreinforce.ai), distribuido en formato GGUF con cuantización Q4_K_M (5,78 GB) y sin modificación alguna de los pesos, la arquitectura o el tokenizador por parte del proyecto BubbaAI.

El modelo se publica en el repositorio `MrBubbaJ/Bubba-9B` con 9.197.093.888 parámetros según los metadatos del Hub, y se integra en el ecosistema BubbaAI junto a otros siete ficheros GGUF (Qwen3.5-4B como modelo principal, Qwen3.5-0.8B y Qwen3.5-2B como drafters, y Qwen3-Embedding/Reranker-0.6B para memoria). Su relevancia radica en el papel que ocupa: asistencia de código dentro de flujos locales con llama.cpp y llama-swap, con licencia MIT declarada para el upstream. La model card del repositorio destaca explícitamente que no existe ninguna medición de calidad ni benchmark público completado para los modelos Bubba.

Al tratarse de un distribución de un modelo upstream sin cambios en los pesos, las capacidades arquitectónicas y de entrenamiento descritas en la ficha corresponden a las declaradas por el autor del modelo original en su card, y no a una evaluación propia del proyecto BubbaAI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 9.197.093.888 (metadatos del Hub) |
| Parámetros activos | no aplica (no hay indicio de MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo upstream Ornith-1.5-9B); el repositorio no incluye fichero LICENSE propio |
| Formato de pesos | GGUF |

Nota: el tamaño del repositorio es de 5,8 GB y el fichero GGUF ocupa exactamente 5.780.090.816 bytes con el nombre `Ornith-1.5-9B-Q4_K_M.gguf`.

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna (tipo de transformer, atención, capas, dimensiones) ni sobre el proceso de entrenamiento de Ornith-1.5-9B en la información proporcionada. La model card de BubbaAI solo indica que el fichero GGUF es el publicado por el upstream y que no se han modificado pesos, arquitectura ni tokenizador.

La única referencia al origen del modelo es la propia card del upstream, que señala que Ornith-1.0 se desarrolló sobre Qwen3.5 y Gemma 4 (ambos Apache-2.0), aunque el propio autor del proyecto BubbaAI advierte de que esta atribución está pendiente de confirmación con el editor de Ornith. No hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas como decodificación especulativa en este componente concreto; el proyecto BubbaAI usa un MTP head y drafters, pero pertenecen al modelo principal Qwen3.5-4B, no a este sidecar de código.

## Capacidades

- Generación de texto y código en un asistente local, en su rol declarado de "coding sidecar".
- Integración en el entorno BubbaAI como modelo secundario dentro de llama-swap, servido en `http://127.0.0.1:8080`.
- Ejecución local en un único PC Windows mediante llama.cpp (probado con llama.cpp b13435).
- Compatible con endpoints OpenAI-style (`endpoints_compatible`), lo que permite integrarlo en clientes y herramientas que hablen ese protocolo.
- Modos de chat definidos por el proyecto BubbaAI (modos A a D), aunque la definición concreta de cada modo no está en la información disponible.
- Flujo conversacional multiturno, según el tag `conversational` del repositorio.
- Capacidades de tool calling, agentes, razonamiento, matemáticas, visión o multilingüismo: no confirmadas en la información disponible para este modelo.
- Estrategias de cuantización adicional: solo se distribuye Q4_K_M; el proyecto usa imatrix para optimizar esta cuantización (tag `imatrix`).

## Casos de uso

- Asistencia de programación en local: el modelo se sirve vía llama-swap en `http://127.0.0.1:8080` como modelo "sidecar" dedicado a código, mientras Qwen3.5-4B actúa como cabeza principal del asistente. Adecuado para entornos en los que el código no debe salir de la máquina.
- Autocompletado y generación de código en el editor: con un GGUF Q4_K_M de 5,78 GB cabe en GPUs de consumo de 8–12 GB y puede levantarse con llama.cpp, integrándose como backend local de extensiones de editor.
- Revisión y explicación de fragmentos de código: el tag `conversational` permite diálogos multi-turno para discutir un fichero concreto; útil para revisión de pull requests en el propio ordenador.
- Entorno de desarrollo sin conectividad: al funcionar íntegramente offline a través de llama-swap y el proyecto Bubba-Ultra-Hybrid, sirve para poner a punto un asistente de código en máquinas aisladas o con requisitos de privacidad.
- Laboratorio y experimentación con cuantizaciones imatrix: al ser un GGUF Q4_K_M generado con imatrix, es un buen objeto de estudio para medir el efecto de esa cuantización en modelos de ~9B en GPUs de 12 GB.
- Prototipado de servicios compatibles con API OpenAI: el tag `endpoints_compatible` permite levantar un endpoint local y conectar herramientas que esperan esa interfaz, sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del autor es explícita: "Not measured for quality. No quality benchmark score exists for the Bubba models" y "This card gives no quality scores on purpose". Tampoco existen comparaciones frente al modelo base ni números de calidad de los modelos upstream citados.

Sí se midieron velocidades de inferencia en un único PC de pruebas (Windows 10, Intel i5-6600K, 32 GB RAM, NVIDIA RTX 3060 12 GB, llama.cpp b13435, Q4_K_M, KV cache q8_0, media de 3 ejecuciones), pero esas cifras corresponden a **Bubba 4B**, no a Bubba 9B:

| Contexto | Tokens/s (Bubba 4B, referencia en la card) |
|---|---|
| 4k | 74,73 |
| 32k | 57,90 |
| 128k | 32,18 |
| 256k (plain) | 19,95 |
| 256k (con MTP) | 24,22 |

Para Bubba 9B no hay datos de throughput ni de latencia publicados.

## Requisitos de hardware

- VRAM para inferencia: para un Q4_K_M de 5,78 GB, se estima una huella mínima en torno a 6,5–7 GB incluyendo contexto y KV cache; no hay medición oficial del proyecto.
- GPU recomendadas: no proporcionadas por el autor. Por tamaño, las GPUs de 8–12 GB (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 3080) son el rango natural; en 16 GB o más hay holgura.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más con KV cache reducida; en 6 GB sería necesario bajar la longitud de contexto o cuantizar más agresivamente.
- Opciones de despliegue: llama.cpp (probado por el autor con b13435) y llama-swap como gestor de modelos; el proyecto BubbaAI añade `download-bubba.sh`/`download-bubba.cmd` y `Start-Bubba.cmd`. Compatibilidad con vLLM, Ollama o TGI no está documentada.
- Plataforma: probado únicamente en Windows; los scripts de arranque en Linux y macOS existen pero no se han probado, según la card.
- Latencia y throughput: no disponibles para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bubba 9B (este repo) | 9,20 B | no disponible | Q4_K_M (GGUF) | MIT (upstream) | Hugging Face |
| Ornith-1.5-9B (upstream) | 9,20 B (idénticos pesos) | no disponible | original + GGUF | MIT | Hugging Face (`ornith-ai/Ornith-1.5-9B`) |
| Bubba 4B (Qwen3.5-4B) | 4 B aprox. | no disponible | Q4_K_M + MTP + mmproj | Apache-2.0 | Hugging Face (`MrBubbaJ/Bubba-4B`) |
| Modelos GGUF ~8–9B de la familia Qwen | no disponible | no disponible | varias | Apache-2.0 | Hugging Face |

Dado que Bubba 9B es un reempaquetado hexadecimal idéntico del Ornith-1.5-9B upstream, la elección entre ambos se reduce a qué repo y conjunto de licencias se prefiera, no a capacidades distintas. No hay datos comparativos de rendimiento publicados.

## Limitaciones y advertencias

- Sin benchmarks de calidad: el autor declara explícitamente que no se ha medido ninguna métrica de calidad para los modelos Bubba.
- Metadatos incompletos: el Hub no declara licencia, idiomas ni pipeline en el repositorio; la licencia MIT procede de la model card y del upstream, pero el repo no tiene un fichero `LICENSE` propio.
- Origen y atribución pendientes: el autor admite que está sin confirmar qué avisos de Qwen3.5 y Gemma 4 aplican a Ornith-1.5-9B, y la cadena de licencias (Ornith sobre Qwen3.5 y Gemma 4) no está cerrada.
- Revenue cap no definido: según `MODEL-LICENCES.md`, el propietario debe fijar las condiciones de revenue cap antes de publicar; actualmente no hay ninguna.
- Ficheros no incluidos: la card advierte de que cualquier otro `.gguf` local distinto de los ocho listados no forma parte del conjunto descargado ni de la lista de licencias.
- Plataforma: solo probado en Windows; Linux y macOS no están verificados.
- Idiomas soportados: no disponibles; la ficha no puede confirmar comportamiento multilingüe.
- Riesgo de alucinación: no evaluado; al tratarse de un modelo de ~9B sin benchmarks, en producción conviene aplicar validación de salidas, especialmente en generación de código.
- Nombre comercial vs modelo real: "Bubba 9B" es una etiqueta de proyecto; en documentación técnica conviene referirse a Ornith-1.5-9B para no generar confusión con licencias y atribuciones.
- Licencias de terceros en la cadena: al haber sido entrenado el upstream sobre Qwen3.5 y Gemma 4, deben revisarse las condiciones de esos modelos antes de un uso comercial intensivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrBubbaJ/Bubba-9B
- Modelo upstream Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Modelo principal Bubba 4B (Qwen3.5-4B): https://huggingface.co/MrBubbaJ/Bubba-4B
- Modelo upstream Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelos drafter (Qwen3.5-0.8B y Qwen3.5-2B): https://huggingface.co/Qwen/Qwen3.5-0.8B, https://huggingface.co/Qwen/Qwen3.5-2B
- Modelos de memoria (Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B): https://huggingface.co/Qwen/Qwen3-Embedding-0.6B, https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio del proyecto BubbaAI: https://github.com/RNGBubba/Bubba-Ultra-Hybrid
