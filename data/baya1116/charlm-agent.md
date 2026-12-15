# baya1116/charlm-agent

## Resumen

`charlm-agent` es un modelo de lenguaje de nivel de carácter muy pequeño (52,6 millones de parámetros) desarrollado por el usuario `baya1116`, orientado a dos tareas concretas en el ámbito de la inteligencia artificial para videojuegos: mantener conversaciones con personajes no jugables (NPC) siguiendo una tarjeta de personaje y elegir acciones dentro de un juego a partir de un objetivo, un estado y un conjunto de operaciones disponibles.

El modelo se publica en varias carpetas que corresponden a iteraciones sucesivas de entrenamiento (`base/`, `npc4/`, `agent6/`, `agent11/`, `agent12a/`, `agent13b/` y `agent14/`), siendo `agent14/` la versión más reciente y recomendada por el autor. Cada carpeta incluye una versión estándar de 210 MB y una versión cuantizada a 4 bits de 33 MB, pensada para ejecutarse íntegramente en CPU.

Su relevancia radica en que demuestra que un modelo de 52,6 M de parámetros y arquitectura Transformer de 16 capas con contexto de 4096 caracteres puede resolver tareas estructuradas de decisión y conversación de personaje con tasas de acierto superiores al 90 % en escenarios sencillos, a un coste de cómputo mínimo y sin necesidad de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 16 capas, anchura 512, tokenización a nivel de carácter (100 caracteres distintos) |
| Parametros totales | 52,6 M (52,6 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 caracteres |
| Tipos de cuantizacion | 4 bits (versión `model_4bit.pt`, 33 MB) y precisión completa (versión `model_final.pt`, 210 MB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`) en el repositorio; el repo declara `safetensors` entre sus etiquetas, pero la model card describe pesos `.pt` |
| Libreria | PyTorch |
| Tamano del repositorio | 22,4 GB |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only de 16 capas y anchura 512, con tokenización a nivel de carácter sobre un vocabulario de 100 caracteres y una ventana de contexto de 4096 caracteres. La carpeta `base/` se entrenó sobre 6300 millones de caracteres procedentes de WikiText-103 y FineWeb-Edu.

Sobre esa base se aplicaron varias fases de ajuste supervisado. La carpeta `npc4/` incorpora datos de conversación de SmolTalk y SODA (conversaciones con tarjeta de personaje), junto con datos de conversación de NPC y de orientación generados con Qwen3.5/3.6. La carpeta `agent6/` añade conversaciones de consecución de objetivos generadas por reglas, con trazas de razonamiento, mezcladas al 50 % con conversación general. Las carpetas posteriores (`agent11/`, `agent12a/`, `agent13b/` y `agent14/`) aplican entrenamiento adicional iterativo con datos filtrados por un evaluador automático: en `agent14/`, `agent13b` generó seis respuestas para cada uno de 3821 escenarios nuevos, el evaluador puntuó las 22 920 respuestas y solo se usaron las 2982 mejores (con puntuación de "encanto 2" y "interpretación del personaje 2") para el ajuste final. No se menciona el uso de RLHF ni de DPO.

La innovación técnica destacable no está en la arquitectura, sino en el formato de interacción para la tarea de selección de acciones: el modelo recibe bloques `GOAL`, `OPS` y `STATE`, y devuelve una traza de razonamiento entre llaves seguida de una etiqueta `<nombre_de_operacion>` o `<none>` cuando el objetivo ya se cumple. El autor señala que el modelo generaliza a nombres de operaciones no vistos durante el entrenamiento.

## Capacidades

- Generación de texto a nivel de carácter en inglés, con respuestas cortas y controladas por una tarjeta de personaje.
- Interpretación de personaje (roleplay) a partir de una descripción breve: tono, oficio y rasgos de personalidad.
- Conversación multi-turno mediante una lista de turnos alternos usuario/modelo.
- Selección de acciones en juegos: dado un objetivo, un conjunto de operaciones con precondiciones y un estado numérico, devuelve la operación que acerca al objetivo.
- Razonamiento de un paso y de dos pasos (cumplir una precondición antes de ejecutar la operación objetivo), con trazas de razonamiento explícitas.
- Manejo de objetivos compuestos (hasta dos condiciones unidas con `and`) y de restricciones para no romper una condición ya satisfecha.
- Capacidad de devolver `<none>` cuando el objetivo ya se cumple.
- No dispone de tool calling en el sentido habitual (APIs externas), ni de visión, audio, modo de pensamiento extendido ni capacidades de agente autónomo fuera del bucle de juego que lo invoca.
- Multilingüismo: solo inglés.

## Casos de uso

- **NPC conversacional en videojuegos indie**: el modelo recibe una tarjeta de personaje de una o dos frases y responde a saludos, preguntas sobre el tiempo, horarios de tienda o reacciones a regalos. Es adecuado porque cabe en 33 MB en CPU y no requiere GPU en el cliente, lo que permite ejecutarlo en el propio dispositivo del jugador.
- **Selección de acciones de NPC en simulación de aldeas**: el bucle de juego envía `GOAL`, `OPS` y `STATE` en cada turno y ejecuta la etiqueta devuelta. El autor reporta una simulación de 4 días y 48 decisiones con cero acciones rechazadas por el juego y todos los aldeanos aumentando su dinero, lo que valida el uso en bucles de decisión de corta duración.
- **Prototipado rápido de mecánicas de agente**: al ser un modelo de 52,6 M de parámetros entrenable en CPU, sirve para iterar sobre el formato de objetivos y operaciones antes de invertir en un modelo mayor. La generalización a nombres de operaciones no vistos permite cambiar el vocabulario del juego sin reentrenar.
- **Generación de diálogo de relleno (barks) para multitudes**: para NPC secundarios que solo necesitan respuestas cortas y coherentes con su arquetipo, el modelo ofrece latencia muy baja y un coste de memoria de 33 MB, evitando el coste de un LLM grande por personaje.
- **Filtrado y validación de diálogo en pipelines de contenido**: el autor menciona `talk_rules.py` (en GitHub) para descartar respuestas rotas; el modelo puede integrarse en un pipeline que genere varias respuestas y seleccione las que pasan las reglas, elevando la tasa de respuestas utilizables por encima del 91 % reportado.
- **Investigación educativa sobre modelos de caracteres**: el repositorio incluye la base preentrenada (`base/`) y todas las iteraciones intermedias, lo que permite reproducir el proceso de ajuste supervisado iterativo con evaluador automático y estudiar el efecto del filtrado de datos en un modelo pequeño.
- **Evaluación de robustez de formatos estructurados**: los niveles 1 a 4 del benchmark de selección de acciones (objetivo único, operaciones irrelevantes y precondiciones, dos pasos, dos objetivos) sirven como banco de pruebas para estudiar cómo degrada un modelo pequeño al aumentar la complejidad de la tarea.

## Benchmarks y rendimiento

Selección de acciones con `agent14` en versión de 4 bits, con nombres de operaciones no vistos en entrenamiento (100 preguntas por nivel; primer valor con la variable del objetivo al principio del estado, segundo valor con el orden mezclado):

| Nivel | Descripcion | agent14 (variable primero / orden mezclado) |
|---|---|---|
| 1 | Un solo objetivo | 99 % / 100 % |
| 2 | Operaciones irrelevantes y precondiciones mezcladas | 96 % / 94 % |
| 3 | Cumplir una precondición antes de la operación (dos pasos) | 84 % / 82 % |
| 4 | Dos objetivos, sin romper uno al cumplir el otro | 83 % / 74 % |

Prueba de habitantes (128 habitantes de 3 tipos de juego, configuraciones no vistas, 1544 preguntas), evaluadas por Qwen3.5-4B:

| Metrica | Resultado |
|---|---|
| Respuestas consideradas utilizables | 91 % (93,5 % en las 1152 preguntas de charla) |
| Encanto (escala 0-2) | 1,62 / 2 |
| Correccion en hechos (nombres, horarios de tienda) | 88 % (agent13b: 85 %; agent12a: 80 %) |
| Sin violaciones de reglas | 97,4 % |
| Correccion en hechos, estilo juego de amistad | 93 % |
| Correccion en hechos, estilo fantasia oscura | 60 % |
| Reaccion a regalos que no gustan | 49 % (agent13b: 69 %) |

Error de prediccion de conversacion (por caracter, 4 bits, menor es mejor): charla cotidiana 0,847; NPC 0,749; orientacion 0,928; habitantes 1,092 (practicamente igual que `agent13b`).

Nota de variabilidad reportada por el autor: al evaluar dos veces los mismos pesos, la correccion en hechos varia ±8 puntos y el encanto ±0,01.

## Requisitos de hardware

- **VRAM estimada**: la versión de 4 bits ocupa 33 MB en disco y la versión completa 210 MB; ambas caben holgadamente en cualquier GPU consumer y en memoria RAM de CPU.
- **GPU recomendadas**: no se requiere GPU. El autor indica que funciona solo con CPU y que usa GPU si esta disponible. Cualquier GPU con al menos 1 GB de VRAM es suficiente.
- **GPU consumer**: cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con memoria compartida.
- **Opciones de despliegue**: el autor proporciona `charlm_run.py` y `charlm_fold.py`, que solo requieren PyTorch. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato de pesos `.pt` y la tokenización a nivel de carácter no son compatibles directamente con esos motores.
- **Latencia y throughput**: no se han publicado cifras de latencia ni de throughput en la informacion disponible. El tamaño (52,6 M de parametros, 33 MB en 4 bits) sugiere inferencia en milisegundos por respuesta en CPU moderna, pero no hay mediciones reportadas.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de nivel de carácter y 52,6 M de parámetros orientados a NPC y selección de acciones. Como referencia de categoria (modelos muy pequeños para juegos), el autor solo menciona Qwen3.5-4B como evaluador externo, no como alternativa. Datos comparativos: no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| charlm-agent | 52,6 M | 4096 caracteres | no disponible | Hugging Face, carpetas `base/` a `agent14/` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no declarada**: la model card no indica licencia. Los datos de entrenamiento tienen licencias conocidas (WikiText-103 CC BY-SA, FineWeb-Edu ODC-By, SmolTalk Apache 2.0, SODA CC BY 4.0, datos generados con Qwen3.5/3.6 Apache 2.0), pero la licencia de los pesos no se especifica, lo que impide confirmar si el uso comercial esta permitido. Es un riesgo a resolver antes de produccion.
- **Riesgo de alucinacion en hechos**: el 12 % de las respuestas factuales son incorrectas en la prueba de habitantes, y la correccion baja al 60 % en el estilo de fantasia oscura, donde los personajes olvidan el nombre que ellos mismos declararon.
- **Degradacion con la complejidad**: la tasa de exito cae del 99-100 % en objetivos simples al 74-83 % en objetivos dobles; el autor reporta errores en planes de tres o mas pasos, en la lectura de que variable afecta cada operacion y en comparaciones numericas.
- **Solo ingles**: no se ha entrenado ni evaluado en otros idiomas; la tokenizacion a nivel de caracter con vocabulario de 100 caracteres limita el alfabeto.
- **Respuestas largas**: el modelo pierde coherencia en respuestas extensas y en preguntas abiertas del tipo "aconsejarme", para las que no fue entrenado.
- **Regresion en un caso concreto**: la reaccion a regalos que no gustan empeoro de 69 % en `agent13b` a 49 % en `agent14`, por lo que el autor recomienda usar `agent13b` si ese caso es critico.
- **Variabilidad de evaluacion**: la evaluacion con evaluador automatico tiene ±8 puntos de variacion en correccion de hechos y ±0,01 en encanto al repetir la misma medida.
- **Formato de entrada fragil**: el estado debe colocar primero la variable del objetivo (obligatorio en `agent14`, recomendado aunque no estricto en `agent11`); el autor recomienda retirar de la lista las operaciones no disponibles y reintentar si la etiqueta devuelta es invalida.
- **Sin soporte de tool calling ni agentes**: el modelo no dispone de function calling, vision, audio ni razonamiento multi-paso autonomo; la orquestacion debe implementarla el bucle de juego.

## Enlaces

- Hugging Face: https://huggingface.co/baya1116/charlm-agent
- Repositorio GitHub de `talk_rules.py`: mencionado en la model card, sin URL concreta en la informacion disponible
- Paper, blog y demo: no disponibles en la informacion proporcionada
