# ansarbuilds/hermione-models

## Resumen
Hermione AI 2B es un ajuste fino de Qwen3.5-2B desarrollado por ansarbuilds para dar soporte al asistente local de Hermione, un espacio de trabajo de gestión de proyectos para macOS (incidencias, tablero, sprints y manual interno). El modelo traduce lenguaje natural a llamadas de herramienta propias de la aplicación: el usuario escribe "crea un bug para @priya para el viernes" o "planifica el próximo sprint con 20 puntos" y el modelo emite la llamada `create_issue` o `plan_sprint` con los argumentos correctos. Su valor está en que se ejecuta íntegramente en la máquina del usuario mediante llama.cpp, sin enviar datos del espacio de trabajo a ningún servidor.

Técnicamente es un transformer denso de 1.942.653.248 parámetros (aproximadamente 1,94 mil millones), afinado con QLoRA sobre Qwen3.5-2B y cuantizado a 4 bits en formato GGUF `Q4_K_M`, con un archivo de 1,32 GB. Se distribuye en dos variantes: una con las 54 herramientas del espacio de trabajo y otra que añade `web_search` y `read_web_page`. La licencia es Apache-2.0, igual que el modelo base y la aplicación.

Es relevante ahora porque demuestra que un modelo de menos de 2B parámetros, cuantizado a 4 bits y ejecutable en un portátil, puede alcanzar un 95,8 % de coincidencia exacta en llamadas de herramienta dentro de un dominio estrecho, muy por encima del 42,5 % del Qwen3.5-2B sin ajustar. No es un modelo de chat general: está entrenado para una forma concreta de prompt y una lista de herramientas concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-2B) |
| Parámetros totales | 1.942.653.248 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en el ejemplo de despliegue; entrenado con contexto de 8.704 tokens |
| Tipos de cuantización | GGUF `Q4_K_M` (4 bits) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen3.5-2B`, un transformer denso de aproximadamente 1,94 mil millones de parámetros. El ajuste se realizó con QLoRA usando Unsloth y TRL: rango 32, alpha 32, tasa de aprendizaje 2e-4, schedule coseno, 16 ejemplos por paso, una época, contexto de 8.704 tokens y empaquetado de secuencias. Posteriormente se fusionaron los adaptadores y se cuantizó a `Q4_K_M`.

Los datos de entrenamiento son 12.000 conversaciones sintéticas por modelo, generadas con `ml/generate_dataset.py`. Cada conversación simula proyectos aleatorios (personas, flujos de trabajo, sprints, incidencias) e incluye peticiones escritas como las teclea la gente, seguimientos y correcciones, lecturas previas a la respuesta, peticiones vagas que deben devolver una pregunta, rechazos y conversación que no requiere herramienta. La innovación principal no es arquitectónica sino de dominio: el modelo se entrena exactamente con la forma de prompt y las listas de herramientas que envía la aplicación, incluyendo la regla de enviar 7 herramientas nucleares más los grupos cuyas palabras aparecen en la conversación.

## Capacidades
- Generación de llamadas de herramienta (tool calling) para 54 herramientas del espacio de trabajo: incidencias (crear, actualizar, clonar, ordenar, enlazar, triar, registrar trabajo, vigilar, votar, archivar, borrar y restaurar), comentarios, sprints, releases, objetivos, páginas, etiquetas, vistas guardadas, incidencias recurrentes, límites WIP y apariencia de la aplicación.
- Variante con web: añade `web_search` y `read_web_page` a las 54 herramientas anteriores.
- Manejo de peticiones multi-paso: el modelo puede emitir varias llamadas en una misma respuesta, que la aplicación presenta como un plan desmarcable antes de ejecutar.
- Detección de ambigüedad: ante peticiones vagas, devuelve una pregunta en lugar de una llamada inventada.
- Rechazos y conversación sin herramienta: distingue cuándo no debe llamar a ninguna herramienta.
- Lectura previa a la respuesta: consulta detalles antes de modificar (look-before-you-answer).
- No soporta visión, audio ni modo de razonamiento extendido. No es un modelo de chat general.

## Casos de uso
- Asistente de gestión de proyectos en local: el usuario dicta en lenguaje natural "crea un bug para @noah de prioridad alta para el viernes" y el modelo emite `create_issue` con `summary`, `type`, `priority`, `assignee` y `due` correctos. Adecuado porque está entrenado con la forma exacta del prompt y el catálogo de herramientas de Hermione.
- Planificación de sprints: "planifica el próximo sprint con 20 puntos" se traduce en llamadas de creación y asignación de incidencias al sprint, con validación previa mediante el plan desmarcable de la aplicación.
- Triaje y clasificación de incidencias: el modelo puede aplicar etiquetas, prioridades y asignaciones en lote a partir de descripciones libres, usando `update_issues` y `triage`.
- Automatización de comentarios y seguimiento: registrar trabajo, comentar y vigilar incidencias desde instrucciones conversacionales, con el texto del comentario como campo libre y solo la ubicación evaluada.
- Despliegue en escritorio sin conexión: al ser un GGUF de 1,32 GB ejecutable con llama.cpp, encaja en un portátil macOS para uso totalmente offline, sin que el espacio de trabajo salga de la máquina.
- Integración en pipelines internos vía API compatible con OpenAI: `llama-server` expone un endpoint que acepta el esquema de herramientas de Hermione, lo que permite automatizar la creación de incidencias desde scripts o CI.
- Búsqueda web asistida (variante web): consultar y leer páginas para enriquecer una incidencia o un documento del manual interno, manteniendo el resto del flujo en local.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados de forma independiente), sobre 240 peticiones retenidas que el modelo no vio en entrenamiento, generadas con proyectos, personas, flujos e identificadores de incidencia distintos. Una petición cuenta solo si las llamadas y los argumentos coinciden exactamente.

| Modelo | Coincidencia exacta | Herramientas correctas |
|---|---|---|
| Qwen3.5-2B, tal cual | 42,5 % | 71,2 % |
| Hermione AI 2B | 95,8 % | 100 % |
| Qwen3.5-2B, tal cual (variante web) | 52,1 % | 76,7 % |
| Hermione AI + Web 2B | 96,7 % | 99,2 % |

La versión 1 obtuvo 92,6 % y 91,2 % sobre un conjunto anterior de 500 peticiones que cubría solo 19 herramientas, por lo que no es directamente comparable. El autor señala como puntos débiles las fechas relativas ("en dos semanas" con desviación de uno o dos días), la apertura de páginas por nombre y la interpretación de "mover a backlog" como sprint backlog en lugar de estado.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,3 GB de pesos en `Q4_K_M`; con overhead de contexto de 8.192 tokens, el consumo real ronda 2-3 GB.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, Apple Silicon con memoria unificada). También funciona en CPU.
- GPU de datacenter (A100, H100) no son necesarias; el modelo está pensado para ejecución en dispositivo.
- Despliegue: llama.cpp (`llama-server`), Ollama y LM Studio cargan el mismo GGUF. La aplicación Hermione incluye su propio runtime de llama.cpp y verifica el SHA-256 del archivo contra una lista firmada con Ed25519.
- Comando de referencia: `llama-server -m hermione-2b-v2-Q4_K_M.gguf --jinja -c 8192 --port 8080`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Coincidencia exacta (tool calling) | Licencia | Formato |
|---|---|---|---|---|---|
| Hermione AI 2B | 1,94 B | 8.192 | 95,8 % (conjunto propio) | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.5-2B (base) | ~2 B | no disponible | 42,5 % (mismo conjunto) | Apache-2.0 | safetensors, GGUF |
| Hermione AI + Web 2B | 1,94 B | 8.192 | 96,7 % (conjunto propio) | Apache-2.0 | GGUF Q4_K_M |

La comparación con otros ajustes de tool calling de tamaño similar no está disponible en la información proporcionada. Los porcentajes del conjunto propio no son comparables con benchmarks públicos como MMLU o HumanEval, que no se han publicado para este modelo.

## Limitaciones y advertencias
- No es un modelo de chat general: está entrenado para la forma exacta del prompt y las listas de herramientas de Hermione. Fuera de ese esquema el rendimiento cae.
- Solo inglés. No se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Riesgo de alucinación en argumentos: fechas relativas con desviación de uno o dos días, apertura de páginas por nombre y ambigüedad entre "backlog" como sprint y como estado.
- Los benchmarks son declarados por el autor y no verificados de forma independiente; el conjunto de evaluación es propio y generado sintéticamente.
- El conjunto de evaluación es pequeño (240 peticiones) y sintético, lo que limita la generalización de las cifras a tráfico real.
- Dependencia del prompt del sistema y del esquema de herramientas: cambios en `tools.ts` o en el prompt requieren reentrenamiento o ajuste.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe cumplir sus propios términos.
- La variante web realiza llamadas de red, lo que rompe la garantía de que el espacio de trabajo no sale de la máquina si se usa esa función.
- Modelo pequeño (1,94 B): no apto para razonamiento complejo, matemáticas avanzadas ni generación de código de propósito general.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ansarbuilds/hermione-models
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Aplicación Hermione: https://ansarbuilds.dev/hermione/
- Repositorio GitHub: https://github.com/ansarbuilds/Hermione
- Esquema de herramientas: https://github.com/ansarbuilds/Hermione/blob/main/ml/tools.json
- Prompt del sistema: https://github.com/ansarbuilds/Hermione/blob/main/packages/core/src/assistant/prompt.ts
- Generador de dataset: https://github.com/ansarbuilds/Hermione/blob/main/ml/generate_dataset.py
