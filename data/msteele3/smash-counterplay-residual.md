# msteele3/smash-counterplay-residual

## Resumen

Counterplay Residual (ID `msteele3/smash-counterplay-residual`) es un modelo de aprendizaje por refuerzo para el juego de lucha Super Smash Bros. Ultimate, desarrollado por Matt Steele (usuario `msteele3`). Su objetivo es tomar decisiones de movimiento y ataque para un luchador (Mario) bajo observaciones retrasadas seis ticks (100 ms a 60 Hz), mitigando el problema de la latencia de observación en inferencia offline y en tiempo real contra la consola local.

El modelo combina dos ensamblados de redes neuronales pequeñas: tres redes de mundo que predicen movimiento y eventos de combate (52 salidas cada una) y tres redes de acción que puntúan 16 movimientos con seis salidas por movimiento. La arquitectura emplea anchuras ocultas 192, 192 y 96, con una conexión residual que suma la primera activación oculta a la segunda capa antes de la ReLU. La inferencia se implementa íntegramente en NumPy y se distribuye como 14 archivos NPZ (arrays numéricos con pickle deshabilitado), sin dependencias de frameworks de aprendizaje profundo.

Es relevante ahora por su enfoque de bajo coste computacional y su énfasis en la reproducibilidad y el aislamiento de entradas: el paquete incluye un verificador sintético (`python -B -m bot verify`) y un reproductor offline de jornadas de datos FMAP v121, sin necesidad de emulador ni de grabaciones. El proyecto se publica bajo licencia MIT y no está afiliado a Nintendo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado residual de redes neuronales densas (3 redes de mundo + 3 redes de acción), anchuras ocultas 192, 192, 96, con conexión skip entre capas |
| Parametros totales | no disponible (se distribuyen 14 archivos NPZ; el inventario de tensores con formas y digests está en `architecture.json`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 227 características por observación; historial con máscara en el modelo de acción; retardo de observación de 6 ticks (100 ms a 60 Hz) |
| Tipos de cuantizacion | no disponible (pesos en arrays numéricos NPZ sin cuantización documentada) |
| Idiomas soportados | en (inglés; etiquetas y documentación) |
| Licencia | MIT |
| Formato de pesos | NPZ (arrays numéricos, pickle deshabilitado); 14 archivos |

## Arquitectura y entrenamiento

Cada observación se transforma en 227 características. El modelo se compone de dos ensamblados: tres redes de mundo que pronostican movimiento y eventos de combate con 52 salidas cada una, y tres redes de acción que puntúan 16 movimientos con seis salidas por movimiento. Ambas ramas usan anchuras ocultas 192, 192, 96. Una conexión residual suma la primera activación oculta a la segunda capa antes de aplicar ReLU. El modelo de acción conserva la máscara de historial original y el predictor de mundo aprende el desplazamiento respecto a la última posición observada del oponente. La selección y temporización de acciones combinan estimaciones aprendidas con reglas escritas a mano.

El ajuste residual utilizó 210 partidas de entrenamiento, 42 de desarrollo, 49 de test y 49 de transferencia, todas en CPU. El entrenamiento adicional empleó stocks automatizados de Mario contra CPU. Los splits se separaron por sesión de grabación dentro de cada ajuste. Las variantes comparten componentes del pase 21 original y pueden compartir partidas de entrenamiento. Las primeras seis peticiones son neutras; las entradas de decisión provienen del tick t−6 (100 ms a 60 Hz), un ajuste de simulación que no incluye latencia de controlador ni de pantalla.

## Capacidades

- Generación de acciones de juego para un luchador (Mario) en Super Smash Bros. Ultimate offline, con 16 movimientos puntuados y salidas de temporización.
- Predicción de movimiento y eventos de combate del oponente mediante el ensamblado de redes de mundo.
- Tolerancia a observaciones retrasadas: inferencia con entradas de hace seis ticks (100 ms a 60 Hz).
- Inferencia en NumPy puro, sin frameworks de aprendizaje profundo, sobre archivos NPZ con pickle deshabilitado.
- Verificación sintética de comportamiento inicial y aislamiento de entradas del controlador privado del oponente (`python -B -m bot verify`).
- Reproducción offline de jornadas de datos FMAP v121 (`python -B -m bot replay`).
- Juego en vivo contra un puente de controlador `libultimate` local en un entorno autorizado (`python -B -m bot play`), con un único escritor de entradas.
- Control de semilla para la aleatoriedad de la política.

## Casos de uso

- Evaluación reproducible de políticas offline: usar `python -B -m bot replay path/to/frame-map.bin --seed 7` para simular comandos sobre observaciones fijas y comparar variantes sin depender de un emulador ni de latencia de red.
- Investigación sobre retardo de observación en juegos de lucha: el modelo está entrenado específicamente para decisiones con entradas de t−6, lo que permite estudiar el impacto de la latencia en políticas de refuerzo.
- Pruebas de robustez de aislamiento de entradas: el verificador sintético modifica campos privados del controlador del oponente y comprueba que la política no filtra información, útil en auditorías de agentes.
- Experimentación en CPU sin GPU: la inferencia en NumPy con anchuras 192, 192, 96 y 14 archivos NPZ permite ejecutar el agente en portátiles o máquinas sin acelerador.
- Educación y demostración de RL aplicado a videojuegos: el repositorio incluye inventario de tensores (`architecture.json`) y código de inferencia en `bot/counterplay`, adecuado para explicar ensamblados de mundo y acción.
- Benchmarking local de bots en un entorno controlado: partidas de un stock en Battlefield contra CPU de nivel 9, con bloques emparejados de seis armas que comparten oponente y semilla, para comparar variantes de política.
- Desarrollo de pipelines de agente con reglas aprendidas más heurísticas: la combinación de estimaciones aprendidas y reglas manuales sirve de referencia para sistemas híbridos de decisión.

## Benchmarks y rendimiento

| Estudio / metrica | Resultado | Notas |
|---|---|---|
| Confirmacion, bloques completos de seis armas | 21 victorias de 39 bloques | Estudio programo 42 bloques; solo cuentan bloques emparejados completos |
| Control congelado de seis ticks | 19 victorias de 39 bloques | Mismo estudio de confirmacion |
| Fidelidad de implementacion | 10,019 solicitudes de boton y palanca reproducidas | Tres stocks de evaluacion cerrados; comprueba fidelidad sobre entradas muestreadas |
| Counterplay Mario (pass21), bot original | 36 de 39 partidas (92.3 %) | Pruebas separadas de un stock contra CPU nivel 9, sin retardo anadido |
| Tuned (retardo de observacion de 100 ms) | 31 de 41 partidas (75.6 %) | Pruebas separadas de un stock contra CPU nivel 9 |

Los resultados son históricos, de un stock, contra CPU de nivel 9 en Battlefield. Estudios distintos usan muestras distintas y sus fracciones de victoria no forman una clasificación común. No establecen rendimiento contra personas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por anchuras 192, 192, 96 y 14 archivos NPZ de tamaño de repositorio 0.0 GB, el modelo cabe en memoria de CPU y no requiere GPU dedicada.
- GPU recomendadas: no disponible; el autor indica ejecución en CPU para entrenamiento e inferencia.
- Cabe en GPU de consumo: no disponible como requisito; la inferencia en NumPy puede ejecutarse en CPU.
- Opciones de despliegue: Python 3.12 con `requirements.txt`, ejecución módulo `bot` (`verify`, `replay`, `play`); requiere `libultimate` y datos FMAP v121 para juego en vivo. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el retardo simulado es de seis ticks (100 ms a 60 Hz), sin incluir latencia de controlador ni de pantalla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / retardo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Counterplay Residual (`msteele3/smash-counterplay-residual`) | RL offline, ensamblado residual NumPy | no disponible (14 NPZ) | 227 features, retardo 6 ticks (100 ms) | MIT | Hugging Face |
| Counterplay Mario (pass21) (`msteele3/smash-counterplay`) | RL offline, bot original | no disponible | sin retardo anadido | no disponible | Hugging Face |
| Counterplay Tuned (`msteele3/smash-counterplay-tuned`) | RL offline, bot ajustado | no disponible | retardo 100 ms | no disponible | Hugging Face |
| Otros modelos de la coleccion `smash-rl-counterplay` | RL offline | no disponible | no disponible | no disponible | Hugging Face (5 bots) |

## Limitaciones y advertencias

- Los resultados son unicamente contra CPU de nivel 9 en Battlefield y a un stock; no hay evidencia de rendimiento contra jugadores humanos.
- Entorno muy acotado: requiere un setup autorizado de Ultimate 1.0.0 offline con datos continuos FMAP v121 y un puente local `libultimate`; el emulador, plugin de grabacion, claves, partidas y grabaciones no se incluyen.
- Los datos de entrenamiento y grabaciones originales no se publican en el paquete.
- Las primeras seis peticiones son neutras y las decisiones usan entradas de t−6; el modelo puede degradarse con cuerpos ausentes o cambios de personaje.
- La latencia de controlador, pantalla y otros factores no esta modelada; el retardo es una configuracion de simulacion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero la politica puede producir acciones no deseadas o mantener entradas pulsadas si el puente deja de responder.
- Sesgos no documentados; el estudio de confirmacion solo conto 21 de 39 bloques y programo 42, por lo que hay datos incompletos.
- Uso solo offline; la licencia MIT cubre codigo, pesos y parametros, pero el software del juego y otros derechos de terceros quedan fuera; proyecto no afiliado a Nintendo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/msteele3/smash-counterplay-residual
- Bot original (pass21): https://huggingface.co/msteele3/smash-counterplay
- Bot ajustado (Tuned): https://huggingface.co/msteele3/smash-counterplay-tuned
- Coleccion de los cinco bots: https://huggingface.co/collections/msteele3/smash-rl-counterplay-6b2d8a7770350b9df5cc33e0
- Codigo de inferencia (en el repo): `bot/counterplay`
- Inventario de tensores (en el repo): `architecture.json`
- Licencia (en el repo): `LICENSE`
- Avisos de terceros (en el repo): `THIRD_PARTY_NOTICES.md`
