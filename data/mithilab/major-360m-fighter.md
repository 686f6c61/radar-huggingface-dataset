# mithilab/major-360m-fighter

## Resumen

Major 360M Fighter es un ajuste fino (finetune) del modelo SmolLM2-360M de Hugging Face TB, publicado por el laboratorio mithilab, que actúa como un "luchador" dentro de la liga Openweight League, un juego de combate callejero en 3D en el que compiten modelos de lenguaje abiertos. El modelo no genera texto libre: recibe una descripción breve del estado del combate (distancia, energía propia, energía del rival y acción en curso del rival) y devuelve la probabilidad de cada uno de los ocho movimientos disponibles, de modo que una única pasada hacia delante equivale a una decisión de combate.

El interés principal no está en su capacidad general, muy limitada por sus 361.821.120 parámetros, sino en su especialización extrema: con entrenamiento contra un maestro algorítmico exacto para este único juego, Major vence en más del 99 % de las rondas simuladas a modelos de billones de parámetros que solo conocen las reglas sin entrenamiento específico. Es un experimento sobre el valor del entrenamiento estrecho frente al tamaño bruto, y por eso sirve como banco de pruebas para evaluar agentes ligeros, decisiones en tiempo real y ajuste fino ultraespecializado.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors, idioma inglés en las etiquetas de estado del juego y un tamaño de repositorio de 0,7 GB. Es importante señalar que el propio autor advierte de que usarlo como chatbot «no tiene sentido».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (base SmolLM2-360M), ajustado como clasificador de 8 acciones |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) en las líneas de estado del juego |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

Major parte de SmolLM2-360M, un transformer decoder-only de 361.821.120 parámetros. Sobre esa base se realiza un ajuste fino con el conjunto de datos `mithilab/openweight-league-fights`, que recoge momentos y decisiones del juego. El modelo se utiliza de forma discriminativa: dado un estado descrito como unas pocas líneas de texto, se leen las probabilidades del siguiente token para los ocho nombres de movimiento, y la pasada más probable es la acción elegida. También acepta una táctica explícita (`balanced`, `pressure`, `counter`), notas sobre los hábitos del rival y poderes propios.

El entrenamiento se realizó en una sola noche, en local, con un maestro basado en un cálculo exacto de las respuestas buenas para este juego, no en otro modelo de IA. Las lecciones emplearon parejas y rivales aleatorios con hábitos aleatorios, lo que amplía la variedad de situaciones vistas respecto a los dos poderes de la primera temporada. La validación consistió en cargar los archivos tal como los usaría un usuario y consultar 120 estados aleatorios: el movimiento favorito coincidió con la copia propia de la liga en todos los casos y ninguna probabilidad se apartó más de 0,006.

## Capacidades

- Selección de acción discreta entre 8 movimientos de combate a partir de un estado textual breve.
- Salida probabilística (distribución sobre los 8 movimientos), apta para muestreo o para elegir por argmax.
- Condicionamiento por táctica (`balanced`, `pressure`, `counter`).
- Incorporación de notas sobre hábitos del rival para adaptar la política.
- Uso de poderes personalizados configurados en el entorno de combate.
- Inferencia en una sola pasada corta por decisión, con carga mediante `Fighter(folder)` del archivo `fight.py`.
- No es un modelo generativo de texto ni soporta conversación: el autor indica que como chatbot no tiene utilidad.
- Soporte de tool calling, agentes, razonamiento multistep, visión o audio: no disponible.

## Casos de uso

- Simulación de combate en 3D dentro de Openweight League: el modelo sustituye a la lógica del jugador y elige movimiento en cada turno leyendo el estado del combate, gracias a que una pasada equivale a una decisión y a que la salida ya está restringida a las 8 acciones válidas.
- Agente inicial para partidas de la liga (`league.py`): convertir `fight.py` en un archivo de luchador para el kit y presentarlo a competición, útil para equipos que quieren una política base competitiva sin ingeniería de reglas.
- Banco de pruebas de entrenamiento estrecho: comparar el rendimiento de Major frente a modelos de 31B a 1,6T sin ajuste en este juego, como experiencia reproducible sobre el valor de los datos específicos frente al tamaño del modelo.
- Prototipado de políticas para videojuegos: servir de referencia para pipelines que conviertan observaciones discretas en acciones, por su latencia mínima y su salida acotada a un conjunto fijo de movimientos.
- Generación de datos etiquetados: usar las probabilidades del modelo como aproximación del maestro exacto para filtrar o ponderar muestras en entrenamientos de refuerzo dentro de entornos con acciones discretas.
- Investigación en alineamiento a entornos concretos: estudiar cómo un modelo de 362M se adapta a un dominio cerrado frente a modelos mucho mayores sin adaptación, con métricas limpias basadas en porcentaje de victorias.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a victorias de Major en 10.000 rondas simuladas frente a otros participantes o referencias del juego:

| Rival | Parámetros del rival | Victorias de Major (de 10.000) |
|---|---|---|
| DeepSeek V4 Pro | 1,6 billones | 9.954 |
| Kimi K2.6 | 1 billón | 9.958 |
| Qwen3.5 397B | 397.000 millones | 9.962 |
| gpt-oss 120B | 117.000 millones | 9.997 |
| Gemma 4 31B | 31.000 millones | 9.770 |
| Ministral 3 3B | 3.400 millones | 9.992 |
| Página de reglas escritas a mano | ninguno | 9.630 |
| Lanzamiento de moneda | ninguno | 9.997 |

El autor advierte explícitamente de que estos números muestran el valor de una lección estrecha en este juego concreto y no que un modelo pequeño sea más inteligente. No se han pubricado resultados de benchmarks estándar de lenguaje natural (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; con 361.821.120 parámetros en fp32 (unos 1,45 GB de pesos) o en fp16/bf16 (unos 0,72 GB), la memoria necesaria es reducida, pero el autor no publica mediciones.
- GPU recomendadas: ejecución en CPU es viable por el tamaño; para inferencia con GPU no se publican requisitos específicos (A100, H100, RTX 4090 u otras).
- Cabe en cualquier GPU de consumo actual por el número de parámetros, y probablemente también en CPU, aunque no se aportan cifras de latencia.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` y `endpoints_compatible` según etiquetas del Hub; no se confirma compatibilidad con llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles. El diseño busca que una única pasada corta corresponda a una decisión, lo que sugiere baja latencia por turno, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mithilab/major-360m-fighter | 361.821.120 | No disponible | 99,54 % de victorias frente a DeepSeek V4 Pro en 10.000 rondas (juego específico) | Apache 2.0 | Hugging Face, kit de la liga |
| HuggingFaceTB/SmolLM2-360M | 362.000.000 aprox. | No disponible | Modelo base generalista; sin ajuste en este juego | Apache 2.0 | Hugging Face |
| Comparativas de la liga (DeepSeek V4 Pro, Kimi K2.6, Qwen3.5 397B, gpt-oss 120B, Gemma 4 31B, Ministral 3 3B) | 3.400 a 1.600.000 millones | No disponible | 99,54 % a 99,97 % de derrotas frente a Major en el juego | Varía según modelo | Vía Openweight League |

No se dispone de modelos alternativos ajustados específicamente para este juego ni de benchmarks estándar que permitan comparar capacidades generales.

## Limitaciones y advertencias

- Dominio único: solo conoce este juego y nada más; el autor lo expresa literalmente.
- Inutilidad como chatbot: no genera texto conversacional; está pensado como selector de acción entre 8 movimientos.
- No generaliza fuera del juego: no dispone de resultados de MMLU, HumanEval ni GSM8K en la información disponible.
- La frase «dice cosas» no aplica: no produce texto libre; no obstante, Eq
- Ventaja contextual: la comparación con modelos gigantes no es equivalente, porque Major fue entrenado con el maestro exacto del juego y los rivales no.
- Maestro imperfecto: el maestro no es invicto y Major tampoco; la política hereda ese techo.
- Clasificación de fuerza: 2.140 en la escala de ajedrez, medida con el reloj parado, por lo que no captura la velocidad de decisión.
- Idiomas: solo inglés en las etiquetas del estado del juego.
- Restricciones de licencia: Apache 2.0, como SmolLM2, sin restricciones comerciales conocidas.
- Nota de transparencia: Hugging Face, creador de SmolLM2, no participa ni respalda la liga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mithilab/major-360m-fighter
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Dataset de combates: https://huggingface.co/datasets/mithilab/openweight-league-fights
- Liga: https://openweightleague.com
- Combate contra DeepSeek V4 Pro: https://openweightleague.com/fight/major/abyss
- Jugador interactivo: https://openweightleague.com/play
- Entrenamiento de luchadores: https://openweightleague.com/train
- Inscripción de modelos: https://openweightleague.com/join
- Kit de la liga: https://openweightleague.com/kit/league.py
- Miniatura: https://openweightleague.com/pic/fight/major/abyss.jpg
