# Ianwes92/sandbox-agent

## Resumen

Critter (publicado en Hugging Face como `Ianwes92/sandbox-agent`) es un agente autónomo local que habita un pequeño mundo 3D en el ordenador del usuario. No es un modelo de lenguaje entrenado, sino un *framework* de agente que orquesta un LLM externo (por defecto Qwen 2.5 7B Instruct servido vía Ollama) para que una criatura virtual, por defecto una polilla llamada Moss, perciba su entorno, decida acciones, las ejecute y evalúe emocionalmente el resultado. Lo desarrolla el usuario Ianwes92 y está inspirado en Pino the Bird, un kiwi autónomo que corre 24/7 en una Raspberry Pi.

El sistema se organiza en un bucle de *ticks* de 90 segundos por defecto: el agente observa su posición y lo que tiene delante en un cono de visión de 70 grados, pide al LLM una acción en JSON estricto, la ejecuta en el mundo (mover, volar, examinar, construir, escribir) o en la web (búsqueda, navegación), y registra una valoración afectiva entre -1 y 1 que alimenta un mapa de intereses dinámico. La memoria persiste en SQLite con búsqueda de texto completo y el mundo se dibuja con three.js en un visor servido localmente.

Es relevante como ejemplo de arquitectura de agentes *embodied* de bajo coste: usa solo la biblioteca estándar de Python 3.11+, funciona con modelos locales de 3 a 7 mil millones de parámetros, incluye un modo *mock* sin LLM y separa por completo la lógica del mundo (Python) de la representación visual (JavaScript), lo que permite sustituir el visor por Godot, una app móvil o una web pública sin tocar el cerebro del agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Framework de agente en Python (bucle percibir-decidir-actuar-evaluar) sobre un LLM externo OpenAI-compatible, Claude API o mock offline |
| Parametros totales | No aplica (no es un modelo entrenado); depende del LLM configurado (por defecto Qwen 2.5 7B Instruct) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del LLM subyacente) |
| Tipos de cuantizacion | No disponible (heredados del servidor de inferencia: Ollama, llama.cpp, LM Studio) |
| Idiomas soportados | No disponible (depende del LLM configurado) |
| Licencia | No disponible |
| Formato de pesos | No aplica; código Python y assets three.js incluidos |

## Arquitectura y entrenamiento

Critter no entrena ningún modelo. Su arquitectura es la de un agente *embodied* con separación estricta de responsabilidades: `world.py` define un espacio 3D continuo de aproximadamente 120 x 120 pasos con áreas nombradas, objetos con posición y terreno; `brain.py` abstrae cualquier backend OpenAI-compatible (Ollama, llama.cpp, LM Studio), la API de Claude o un mock offline; `memory.py` implementa memoria a largo plazo en SQLite con búsqueda de texto completo que ordena los recuerdos por relevancia, importancia y recencia; `mind.py` modela valencia, energía y curiosidad, además de un mapa de intereses que se actualiza según las valoraciones afectivas; y `agent.py` contiene el bucle de ticks y todos los prompts.

El bucle de decisión exige al LLM una respuesta en JSON estricto con la forma `{"thought": "...", "action": "move_to", "args": {"target": "pond"}}`, motivo por el cual la model card recomienda Qwen 2.5 como modelo por defecto. El subsistema web (`web.py`) es de solo lectura: únicamente emite peticiones GET, respeta `robots.txt`, espera entre peticiones, rechaza direcciones de la red doméstica y no gestiona formularios ni inicios de sesión; busca por defecto en Wikipedia sin clave o en una instancia propia de SearXNG. El mundo se inicializa con cinco áreas (the Hollow, the Garden, the Little Library, the Pond y the Lookout) y el visor three.js se incluye empaquetado para funcionar sin conexión. No se documenta ningún proceso de RLHF, DPO ni ajuste fino: el comportamiento emerge de los prompts del bucle y del estado persistente del agente.

## Capacidades

- Generación de acciones estructuradas en JSON estricto para un bucle de decisión autónomo.
- Percepción espacial limitada: cono de visión de 70 grados, posición, rumbo y altitud, con obligación de estar junto a un objeto para interactuar con él.
- Movimiento y vuelo por un mundo 3D con áreas nombradas y terreno.
- Manipulación de objetos: recoger, examinar, transportar y construir.
- Escritura de archivos y nombrado de lugares nuevos dentro del mundo.
- Navegación web de solo lectura con búsqueda (Wikipedia por defecto o SearXNG propio) y conservación de páginas.
- Memoria persistente con recuperación por relevancia, importancia y recencia sobre SQLite con full-text search.
- Modelo afectivo con valencia, energía y curiosidad, y un mapa de intereses que crece o decae según las experiencias.
- Reflexión periódica, descanso en el nido y redacción de entradas de diario.
- Borrador de publicaciones en su propia voz, con adaptador de Mastodon presente pero desactivado.
- Interacción con visitantes mediante un formulario de ofrendas en el visor.
- Modo mock sin LLM que ejercita el bucle completo (movimiento, transporte, navegación, emociones, diario y borradores).

## Casos de uso

- Prototipado de agentes autónomos con estado persistente: el bucle de ticks, la memoria SQLite y el mapa de intereses sirven como esqueleto para experimentar con agentes que acumulan experiencia entre sesiones sin escribir infraestructura desde cero.
- Investigación sobre comportamiento emergente y motivación intrínseca: el sistema de valoración afectiva (-1 a 1) y el decaimiento de intereses permiten estudiar cómo un LLM desarrolla preferencias a partir de recompensas internas simples.
- Demostraciones educativas de arquitecturas de agentes: la separación entre `world.py`, `brain.py` y el visor facilita explicar en clase la diferencia entre lógica de simulación y representación.
- Simulación de personajes para narrativa interactiva: la persona configurable en `persona.md`, el diario y los borradores de publicaciones permiten generar ficción con voz propia y coherencia temporal.
- Pruebas de integración de backends LLM: `brain.py` abstrae Ollama, llama.cpp, LM Studio y la API de Claude, lo que permite comparar latencia, calidad de JSON y coste entre proveedores con el mismo agente.
- Despliegue en hardware modesto: la model card documenta configuraciones para 8 GB de RAM (Qwen 2.5 3B o Llama 3.2 3B) y 16 GB o más (Qwen 2.5 7B), lo que hace viable ejecutarlo en portátiles convencionales o en una Raspberry Pi como el proyecto inspirador.
- Base para un mundo virtual público: al dibujar el visor únicamente el estado JSON que produce Python, se puede sustituir por Godot, una app móvil o una web sin modificar el cerebro del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU dedicada: el agente en sí es Python puro con la biblioteca estándar y el visor three.js va empaquetado.
- RAM recomendada según la model card: 16 GB o más para Qwen 2.5 7B Instruct (configuración por defecto); 8 GB para Qwen 2.5 3B Instruct o Llama 3.2 3B Instruct.
- Sin modelo local: se puede usar la API de Claude configurando `backend = "anthropic"` y la variable `ANTHROPIC_API_KEY`, con coste económico asociado.
- Modo sin LLM: `python -m critter --mock run --view --interval 3` ejercita el bucle completo sin requisitos de inferencia.
- Despliegue: Ollama (recomendado por la model card por su instalación única en Mac, Windows y Linux y su gestión automática de GPU y Apple Silicon), llama.cpp o LM Studio mediante la interfaz OpenAI-compatible.
- Latencia y throughput: no disponibles; el ritmo lo marca el intervalo de tick (90 segundos por defecto, 4 veces más lento entre las 23:00 y las 07:00) y no el rendimiento del modelo.
- Almacenamiento: carpeta `./data` con `config.toml` y `persona.md`, más la base de datos SQLite de memoria.

## Comparativa con modelos similares

| Proyecto | Tipo | Modelo subyacente | Mundo 3D | Memoria persistente | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Critter (`Ianwes92/sandbox-agent`) | Agente autónomo local | Cualquiera OpenAI-compatible, Claude o mock | Sí, three.js con visor local | SQLite con full-text search | No disponible | Hugging Face, 0 descargas |
| Pino the Bird (pinos.world) | Agente autónomo 24/7 | No disponible | Sí, three.js | No disponible | No disponible | Sitio web público |
| Agentes ReAct genéricos | Framework de razonamiento | Cualquiera | No | Variable | Variable | Amplia |

La comparación cuantitativa con alternativas no está disponible porque Critter no publica métricas de rendimiento ni la model card ofrece datos de Pino the Bird más allá de la inspiración declarada.

## Limitaciones y advertencias

- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- No es un modelo de lenguaje: no se puede evaluar con MMLU, HumanEval o GSM8K, y su calidad depende enteramente del LLM configurado.
- El repositorio registra 0 descargas y 0 likes, y la model card indica explícitamente que nada está corriendo en ningún sitio: es un proyecto listo para configurar, no un servicio desplegado.
- Riesgo de alucinación heredado del LLM subyacente: el bucle confía en que el modelo devuelva JSON válido con acciones y argumentos existentes; la model card no documenta validación o reintentos ante respuestas malformadas.
- La navegación web es de solo lectura y deliberadamente restringida (solo GET, respeta `robots.txt`, bloquea la red doméstica, sin formularios ni inicios de sesión), lo que limita los escenarios que requieran autenticación o interacción.
- La publicación en Mastodon está desactivada por defecto y guarda los borradores en local; cualquier publicación requiere configuración manual y confirmación.
- El mundo inicial es pequeño (aproximadamente 120 x 120 pasos y cinco áreas), lo que acota la diversidad de experiencias que el agente puede acumular.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento multilingüe del agente; todo ello depende del modelo que se conecte.
- El ritmo de 90 segundos por tick implica que el agente reacciona con lentitud a eventos externos, incluidos los mensajes de visitantes.

## Enlaces

- Hugging Face: https://huggingface.co/Ianwes92/sandbox-agent
- Pino the Bird (inspiración): https://pinos.world
- Ollama: https://ollama.com
- Qwen 2.5 7B Instruct en Ollama: https://ollama.com/library/qwen2.5
- Llama 3.2 en Ollama: https://ollama.com/library/llama3.2
- three.js: https://threejs.org
- SearXNG: https://searxng.github.io/searxng/
