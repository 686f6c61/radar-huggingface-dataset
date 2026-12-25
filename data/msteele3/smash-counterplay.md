# msteele3/smash-counterplay

## Resumen
Counterplay Mario (pass21) es una política de aprendizaje por refuerzo para el juego Super Smash Bros. Ultimate en modo offline, desarrollada por Matt Steele y publicada bajo el identificador `msteele3/smash-counterplay`. No es un modelo de lenguaje: se trata de un conjunto de redes neuronales pequeñas acompañadas de tablas de decisión ajustadas y reglas escritas a mano, empaquetadas en 14 ficheros NPZ de arrays NumPy con inferencia offline sin conexión al juego.

El modelo resuelve la selección y temporización de acciones de Mario en partidas de una sola vida contra CPU de nivel 9 en el escenario Battlefield. Según la documentación del autor, logró 36 victorias de 39 partidas completas con rivales y semillas emparejadas, y 19 de 39 cuando se añadieron seis ticks de retardo. El repositorio no contiene datos de entrenamiento ni grabaciones crudas; solo incluye la implementación de inferencia, los pesos y el inventario tensorial.

Es relevante para desarrolladores de agentes de juego y aprendizaje por refuerzo interesados en ejemplos compactos y reproducibles de inferencia puramente NumPy, con entradas de observación de 227 características y ensamblajes de tres redes para predicción de mundo y tres para puntuación de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblaje de 3 redes de mundo (52 salidas) y 3 redes de acción (16 movimientos x 6 salidas), anchuras ocultas 192, 192, 96, más estimadores aprendidos y reglas manuales |
| Parametros totales | no disponible (los pesos se distribuyen en 14 ficheros NPZ; ver architecture.json del repositorio) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; observación por fotograma de 227 características |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (política de control de juego; la metadata declara `en`) |
| Licencia | MIT |
| Formato de pesos | NPZ (arrays NumPy con `pickle` desactivado) |

## Arquitectura y entrenamiento
Cada observación se transforma en un vector de 227 características. Sobre ese vector operan dos ensamblajes paralelos: tres redes de mundo que pronostican movimiento y eventos de combate con 52 salidas cada una, y tres redes de acción que puntúan 16 movimientos con seis salidas por movimiento. Ambos ensamblajes utilizan anchuras ocultas de 192, 192 y 96 neuronas. La selección y temporización final de acciones combina las puntuaciones aprendidas con estimaciones adicionales y reglas escritas a mano; una de ellas enmascara la porción temporal de características en el ensamblaje de acción, mientras el ensamblaje de mundo ve la ventana completa.

La política utiliza señales aprendidas de juego previo y demostraciones, pero el archivo de entrenamiento histórico no se publica. El repositorio incluye únicamente la implementación de inferencia en `bot/counterplay`, los 14 NPZ de pesos y un inventario tensorial con formas, tipos y digests. No se mencionan técnicas como decodificación especulativa ni mecanismos de atención; el modelo no es un transformer.

## Capacidades
- Control de acciones de Mario en Super Smash Bros. Ultimate offline (Battlefield, una vida, velocidad normal, sin objetos aleatorios), con rival asignado a P2 y control en P1.
- Inferencia offline en Python con NumPy, sin dependencia de frameworks de aprendizaje profundo.
- Verificación sintética integrada (`python -B -m bot verify`) que comprueba comportamiento de apertura y aislamiento de entradas manipulando campos privados del controlador rival.
- Reproducción de comandos sobre registros FMAP v121 mediante `python -B -m bot replay`.
- Ejecución en vivo a través de un puente local `libultimate` (`python -B -m bot play`), con muestreo opcional de semilla que controla únicamente la aleatoriedad de la política.
- Aplicación de retardo artificial opcional (el autor informa de variantes con seis ticks añadidos).
- Producción de solicitudes de botones y palanca de mando que el autor declara reproducidas en su totalidad (5.316 solicitudes en tres partidas cerradas).
- No está documentada capacidad de visión, audio, generación de texto, razonamiento simbólico, llamada a herramientas ni agentes multi-paso.

## Casos de uso
- **Evaluación comparativa de políticas en tareas de juego offline:** el modelo sirve como referencia reproducible de política de control en un único personaje y escenario; su conjunto de pesos NPZ y el comando `verify` permiten validar la integración sin conectar con el juego.
- **Investigación en agrupación de redes para predicción de dinámicas:** los tres ensamblajes de mundo con 52 salidas son un ejemplo documentado de combinación de predicciones de movimiento y eventos de combate con observaciones de 227 características.
- **Estudio de robustez frente a retardo de observación:** el autor publica comparativas con y sin seis ticks de retardo (36/39 frente a 19/39), lo que permite reproducir análisis de sensibilidad temporal en agentes de juego.
- **Reproducción de registros de partida:** el comando `replay` permite simular comandos sobre observaciones fijas contenidas en un fichero `frame-map.bin`, útil para auditorías de fidelidad de implementación.
- **Integración en banco de pruebas local con puente libultimate:** para quien tiene una instalación autorizada offline de Ultimate 1.0.0 y un puente de controlador local, el bot ejecuta partidas de una vida contra CPU de nivel 9.
- **Comparación entre variantes publicadas:** el autor manifiesta que esta versión es la más fuerte sin retardo añadido y que la variante `smash-counterplay-tuned` es la recomendada con 100 ms de retardo, lo que permite usar ambas en experimentos de selección de política.

## Benchmarks y rendimiento
Los datos de evaluación provienen de partidas completas de una vida contra CPU de nivel 9 en Battlefield, con bloques emparejados por rival y semilla.

| Evaluación | Victoria / partidas | Porcentaje |
|---|---|---|
| pass21 sin retardo añadido | 36 / 39 | 92,3 % |
| pass21 con seis ticks de retardo | 19 / 39 | 48,7 % |
| Variante tuned con retardo de 100 ms | 31 / 41 | 75,6 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- El modelo no es un modelo de lenguaje: la VRAM y el cómputo de inferencia no se publican. Su inferencia se ejecuta en CPU sobre NumPy y sobre 14 ficheros NPZ.
- No se detalla requisito de GPU; no hay datos sobre latencia ni throughput numéricos.
- El tamaño del repositorio es de 0,0 GB, coherente con pesos de un ensamblaje pequeño, aunque el número exacto de parámetros no está disponible.
- Requisitos de software documentados: Python 3.12, instalación mediante `requirements.txt`, y en ejecución en vivo un puente local `libultimate` junto a una instalación autorizada offline de Ultimate 1.0.0 con registro continuo FMAP v121.
- Opciones de despliegue: solo el paquete Python del propio repositorio (`bot`), sin soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares
No hay datos de otros modelos comparables publicados en esta información más allá de las variantes del propio autor (Counterplay Mario pass21, Counterplay Tuned y otras tres políticas de la colección Smash RL Counterplay). El autor indica que las fracciones de victoria de estudios distintos no son una clasificación directa, pues usan muestras diferentes.

| Política | Retardo | Victoria / partidas | Licencia | Enlace |
|---|---|---|---|---|
| Counterplay Mario (pass21) | Sin retardo añadido | 36 / 39 (92,3 %) | MIT | Este repositorio |
| Counterplay Tuned | 100 ms | 31 / 41 (75,6 %) | no disponible | huggingface.co/msteele3/smash-counterplay-tuned |
| Otras tres políticas de la colección | no disponible | no disponible | no disponible | Colección Smash RL Counterplay |

## Limitaciones y advertencias
- Los resultados se refieren a partidas de una vida contra CPU de nivel 9 en Battlefield y no establecen rendimiento frente a humanos.
- Los armarios de estudio comparten semillas de rival y de política dentro de cada bloque, y las fracciones de victoria de estudios distintos no son comparables como si fueran un ranking.
- La adición de seis ticks de retardo reduce la tasa de victoria de 36/39 a 19/39, por lo que la política es sensible a retrasos en la observación.
- La inferencia en vivo depende de un puente `libultimate` operativo y de un registro continuo actualizado en `current-run.bin`; un único escritor.
- Si el puente deja de responder pueden quedar entradas de botones o palanca retenidas; el autor recomienda detener la sesión y comprobar el estado.
- Está pensado solo para uso offline; el autor no ofrece soporte para juego en línea.
- Las partidas con cuerpos ausentes o cambios de personaje pueden interrumpir la inferencia.
- La licencia MIT cubre código, pesos y parámetros ajustados, pero no el software del juego ni derechos de terceros. El proyecto declara no tener afiliación con Nintendo.
- No se incluyen grabaciones crudas, conjuntos de datos de entrenamiento ni el archivo histórico de entrenamiento.
- No hay información sobre sesgos, riesgo de alucinación ni soporte de idiomas aplicable al tratarse de una política de control.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/msteele3/smash-counterplay
- Variante Tuned: https://huggingface.co/msteele3/smash-counterplay-tuned
- Colección Smash RL Counterplay: https://huggingface.co/collections/msteele3/smash-rl-counterplay-6b2d8a7770350b9df5cc33e0
- Inventario tensorial: https://huggingface.co/msteele3/smash-counterplay/blob/main/architecture.json
- Implementación de inferencia: https://huggingface.co/msteele3/smash-counterplay/tree/main/bot/counterplay
- Licencia: https://huggingface.co/msteele3/smash-counterplay/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/msteele3/smash-counterplay/blob/main/THIRD_PARTY_NOTICES.md
