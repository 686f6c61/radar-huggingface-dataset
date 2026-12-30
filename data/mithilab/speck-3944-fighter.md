# mithilab/speck-3944-fighter

## Resumen

Speck es un agente de juego (fighter) extremadamente pequeno desarrollado por mithilab para la Openweight League, una competicion de combate entre modelos de IA. El modelo se distribuye como un unico fichero JSON de unos 33 KB con 3.944 numeros (parametros) y se ejecuta con una pagina de Python puro, sin dependencias externas ni GPU. Su tarea es decidir, en cada turno de combate, cual de ocho movimientos ejecutar a partir de un vector de entrada de 43 caracteristicas (distancias, energias, estado del rival y poderes disponibles).

A pesar de su tamano, Speck gana el 99,52 por ciento de 10.000 rondas contra DeepSeek V4 Pro (1,6 billones de parametros) y el 99,99 por ciento contra gpt-oss 120B en la Openweight League. El propio autor advierte que esta ventaja no demuestra que un modelo pequeno sea mas inteligente: Speck recibio entrenamiento especifico sobre exactamente este juego, mientras que los modelos grandes solo dispusieron de las reglas. Es relevante ahora como ejemplo didactico de que una politica estrecha, entrenada con calculo exacto de respuestas optimas, puede superar a modelos generalistas en un dominio acotado con un coste computacional marginal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward de 3 capas (43 -> 48 -> 32 -> 8) con activacion tanh |
| Parametros totales | 3.944 numeros (pesos y sesgos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el estado de entrada es un vector fijo de 43 caracteristicas; no maneja secuencias) |
| Tipos de cuantizacion | no disponible (numeros en JSON redondeados a cinco decimales) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | JSON (speck.json) con codigo Python puro (speck.py) |

## Arquitectura y entrenamiento

Speck es un perceptron multicapa con tres capas densas de dimensiones 43, 48, 32 y 8, con activacion tanh entre capas. La entrada son 43 caracteristicas numericas del estado del combate: distancia entre combatientes, energia de ambos, estado del rival y los dos poderes disponibles. La salida son 8 valores que representan la probabilidad o preferencia por cada uno de los ocho movimientos posibles. El modelo se ejecuta con Python estandar, sin paquetes adicionales y sin necesidad de tarjeta grafica.

El entrenamiento consistio en un calculo exacto de las respuestas optimas para este juego concreto, no en aprendizaje por imitacion de otro modelo de IA ni en refuerzo a partir de interacciones con modelos rivales. El conjunto de datos asociado es mithilab/openweight-league-fights. Segun el autor, los ficheros publicados, con los numeros redondeados a cinco decimales, eligen el mismo movimiento favorito que la copia original de la liga en 2.347 de los 2.352 momentos evaluados, lo que indica una fidelidad de aproximadamente el 99,79 por ciento tras el redondeo.

## Capacidades

- Seleccion de movimientos en un juego de combate 1 contra 1 a partir de un estado numerico fijo de 43 caracteristicas.
- Inferencia en Python puro sin dependencias, sin GPU y con un fichero JSON de unos 33 KB.
- Salida de 8 valores que permiten ranking o muestreo sobre ocho acciones posibles.
- Entrenamiento sobre respuestas exactas del propio juego, sin alineamiento conversacional ni RLHF.
- No tiene capacidad de generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No soporta conversacion multi-turno ni memoria fuera del vector de estado que le pasa el entorno del juego.
- No tiene capacidades multilingues en sentido linguoistico, porque no procesa lenguaje.

## Casos de uso

- Agente de referencia para juegos de combate por turnos: se integra como politica de decision que recibe el estado numerico y devuelve el indice del movimiento, util como baseline en entornos de investigacion de IA para juegos.
- Ensenanza de redes neuronales minimas: por su tamano (3.944 parametros, 3 capas, codigo de una pagina) permite inspeccionar manualmente los pesos y explicar el funcionamiento de un MLP en clase o en un articulo divulgativo.
- Pruebas de integracion de entornos de juego: sirve para validar que un simulador de combate, el formato JSON del estado y el bucle de turnos funcionan antes de conectar modelos grandes.
- Benchmark ligero de latencia en entornos embebidos: al ejecutarse en Python puro sin GPU, puede desplegarse en Raspberry Pi o en microcontroladores capaces de correr Python para probar el ciclo de inferencia.
- Generacion de oponentes por defecto en demos web: el fichero uniforma la distribucion y evita exponer pesos grandes en una demo publica; se carga en cliente o servidor sin infraestructura.
- Estudio comparativo de especializacion frente a generalidad: permite reproducir experimentos donde un modelo diminuto entrenado en un dominio supera a modelos masivos que solo conocen las reglas, tal como se documenta en la Openweight League.
- Validacion de redondeo de pesos: la comprobacion de coincidencia de movimiento en 2.347 de 2.352 estados ofrece un caso de prueba concreto para evaluar perdida de precision al serializar pesos en JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de resultados en la Openweight League contra modelos rivales, que se reproduce a continuacion por ser el unico dato cuantitativo aportado por el autor.

| Speck contra | Parametros del rival | Victorias de Speck en 10.000 rondas |
|---|---|---|
| DeepSeek V4 Pro | 1,6 billones | 9.952 |
| Kimi K2.6 | 1 billon | 9.929 |
| Qwen3.5 397B | 397.000 millones | 9.902 |
| gpt-oss 120B | 117.000 millones | 9.999 |
| Gemma 4 31B | 31.000 millones | 9.790 |
| Ministral 3 3B | 3.400 millones | 9.980 |
| Una pagina de reglas escritas a mano | ninguno | 9.425 |
| Lanzar una moneda a cara o cruz | ninguno | 9.997 |
| Pip (SmolLM2-135M, tambien entrenado) | 135 millones | 4.576 |

Advertencia del autor: Speck recibio clases especificas sobre exactamente este juego, mientras que los modelos grandes solo leyeron las reglas; los resultados miden el valor de una leccion estrecha y no la superioridad de un modelo pequeno frente a uno grande.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB, no requiere GPU; los pesos ocupan unos 33 KB en JSON y el codigo una pagina de Python puro.
- GPU recomendadas: ninguna; funciona en CPU y en cualquier dispositivo capaz de ejecutar Python 3.
- Cabe en consumer GPU y tambien en dispositivos sin GPU, como Raspberry Pi o portatiles basicos.
- Opciones de despliegue: interpretacion directa con Python 3 (`python speck.py`) o embebido del fichero `speck.json` en una aplicacion Python propia; no aplican vLLM, llama.cpp, Ollama ni TGI al no tratar pesos de un transformer.
- Latencia y throughput estimados: no disponible en la informacion publicada, aunque por el tamano de la red (3 capas densas de hasta 48 neuronas) el coste de calculo por paso es marginal frente a cualquier modelo transformer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speck (mithilab) | 3.944 numeros | no disponible (vector fijo de 43 caracteristicas) | 9.952/10.000 contra DeepSeek V4 Pro en la Openweight League | MIT | Hugging Face, ficheros JSON y Python |
| Pip (SmolLM2-135M entrenado para la liga) | 135 millones | no disponible | 4.576/10.000 contra Speck | no disponible | no disponible en la informacion proporcionada |
| Una pagina de reglas escritas a mano | ninguno | no disponible | 9.425/10.000 contra Speck | no disponible | no disponible |
| DeepSeek V4 Pro (rival generalista) | 1,6 billones | no disponible | 48/10.000 contra Speck en la liga | no disponible | no disponible |

No se dispone de especificaciones detalladas del resto de rivales (contexto, licencia o formatos) en la informacion proporcionada. La comparativa muestra tan solo el resultado en el escenario concreto de la Openweight League y no permite extrapolar rendimiento en tareas generales.

## Limitaciones y advertencias

- Sesgo de dominio extremo: el modelo esta especializado en un unico juego; fuera de las 43 caracteristicas de entrada y los 8 movimientos no es aplicable.
- Sobreajuste a la liga: el autor reconoce que Speck dispuso de entrenamiento especifico en este juego mientras los rivales solo leyeron las reglas; las cifras de victoria no demuestran superioridad general del modelo.
- Riesgo de alucinacion no aplica en el sentido habitual porque no genera lenguaje, pero la salida probabilistica de las 8 acciones puede ser poco fiable fuera de la distribucion de estados vista en entrenamiento.
- Limitacion de contexto: no tiene ventana de contexto secuencial; todo lo que no este en el vector de 43 caracteristicas se pierde.
- Idiomas: no disponible; el modelo no procesa texto.
- Restricciones de licencia: MIT, permite uso comercial y por derivados siempre que se conserve la atribucion y el aviso de copyright; conviene revisar la licencia de los ficheros originales del autor.
- Redondeo de pesos: los pesos publicados estan redondeados a cinco decimales, lo que produce una coincidencia del movimiento favorito del 99,79 por ciento (2.347 de 2.352 momentos) frente a la copia original de la liga; en decisiones marginales puede haber discrepancias.
- Advertencia de atribucion: cualquier cita publica del resultado 9.952/10.000 debe acompanarse del contexto del autor (leccion estrecha frente a reglas leidas) para no inducir a error.

## Enlaces

- [Hugging Face: mithilab/speck-3944-fighter](https://huggingface.co/mithilab/speck-3944-fighter)
- [Openweight League](https://openweightleague.com)
- [Ver a Speck luchar en 3D](https://openweightleague.com/fight/speck/abyss)
- [Unirse a la Openweight League](https://openweightleague.com/join)
- [Dataset mithilab/openweight-league-fights](https://huggingface.co/datasets/mithilab/openweight-league-fights)
