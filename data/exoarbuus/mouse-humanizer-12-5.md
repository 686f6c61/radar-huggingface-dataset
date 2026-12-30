# exoarbuus/Mouse-humanizer-12.5

## Resumen
Mouse-humanizer-12.5 es un generador de movimiento de ratón para simular trazadas y clics con un comportamiento más parecido al humano que las curvas Bezier, WindMouse o pyclick. Lo publica el usuario exoarbuus en Hugging Face con licencia MIT y está orientado a la evasión de detección de bots en entornos de interfaz gráfica. No es un modelo de lenguaje ni un transformer: el autor describe el modelo como 501 números en un fichero de texto de 4 KB, con generación de movimiento en unos 27 microsegundos por núcleo de CPU y sin necesidad de GPU.

La relevancia de esta ficha es acotada: el artefacto se presenta como una librería/ejecutable en Rust y no como pesos de una red neuronal convencional, por lo que no aplican cuantización, ventana de contexto ni idiomas de un LLM. El autor reporta que su detector propio, Detector 7, no detectó al modelo en 2.000 movimientos simulados, frente a tasas del 86-100% para bots basados en curvas y líneas rectas.

La fecha de creación y actualización del repositorio es 2026-12-30, el tamaño reportado del repo es 0,0 GB, no tiene descargas ni likes registrados, y la model card no declara idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; el autor lo describe como 501 números almacenados en un fichero de texto de 4 KB |
| Parametros totales | 501 números (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Fichero de texto plano (`models/humanizer_12.5.txt`) |

## Arquitectura y entrenamiento
El autor no publica una descripción formal de arquitectura, capas, datos de entrenamiento, número de tokens ni proceso de optimización. Solo indica que el modelo "was trained to get past this detector", en referencia a Detector 7, y que se compone de 501 números en un fichero de texto de 4 KB. No hay información sobre si se trata de una red neuronal pequeña, una función paramétrica de trayectorias o un sistema híbrido; el dato de 27 microsegundos por movimiento en un núcleo de CPU sugiere una inferencia extremadamente barata, compatible con un modelo muy pequeño o una función analítica.

El ejecutable se compila con `cargo build --release` y el binario resultante es `target/release/humanizer_12_5`. La model card muestra dos modos de uso principales: `chain` para generar una ronda de círculos y emitir posiciones JSON, y `same` para reproducir una grabación y comparar frente a Detector 7.

## Capacidades
- Generación de trayectorias de ratón entre un punto de origen y un objetivo, con sobrepaso y corrección posteriores.
- Clic en el objetivo tras un tiempo de reacción añadido.
- Control opcional del tiempo límite por movimiento en milisegundos, sin reentrenar.
- Selección automática de ritmo cuando el límite se fija en `0`.
- Salida de posiciones del ratón en formato JSON.
- Comparación de grabaciones frente a un detector binario (`detector-7.bin`).
- Generación de GIFs mediante `tools/make_gifs.py` con Python y Pillow.
- No consta soporte de tool calling, agentes, multilingüe, visión ni modo de razonamiento, por no ser un modelo de texto.

## Casos de uso
- Pruebas de robustez de detectores anti-bot: usar el binario para generar movimientos controlados y medir la tasa de detección de un sistema propio.
- Evaluación comparativa de generadores de trayectorias: reproducir una misma ronda de círculos con el modelo y con alternativas como WindMouse o pyclick para comparar tasas de detección.
- Automatización de pruebas de interfaz: generar interacciones de ratón realistas en pruebas E2E donde una trayectoria demasiado lineal pueda invalidar el test.
- Investigación sobre biometría del ratón: disponer de un generador con sobregiro y tiempo de reacción calibrados para estudiar clasificadores de humanidad.
- Reproducción de sesiones interactivas: grabar una partida humana en `game/play.html` y reproducirla con el modelo para comparar puntuaciones frente a Detector 7.
- Simulación de usuarios a escala: generar rondas de 149 círculos y 128 movimientos por usuario para analizar falsos positivos de un detector.
- Generación de material visual de validación: producir GIFs con `make_gifs.py` para documentar diferencias de trayectoria frente a humanos.

## Benchmarks y rendimiento
No hay benchmarks de LLM (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos presentados por el autor son los de Detector 7 y temporización:

| Quien mueve el raton | Detectado por Detector 7 |
|---|---|
| Straight line bot | 100% |
| WindMouse | 98% |
| pyclick | 91% |
| Bezier curves | 86% |
| Mouse-humanizer-12.5 | 0 de 2.000 |
| Simulated people | 1 de 2.000 |

| Limite de tiempo | Raton a 110 Hz o mas | Raton mas lento |
|---|---|---|
| 200 ms | 100% | 99-100% |
| 100 ms | 99% | 95-96% |
| 50 ms | 96-97% | 82-85% |

Otras cifras declaradas: 27 microsegundos por movimiento en un núcleo de CPU; en una ronda de 149 círculos, la persona humano tarda 640 ms por círculo de media y el modelo 728 ms; con límite de 300 ms por movimiento el modelo baja a 514 ms.

## Requisitos de hardware
- No requiere GPU: el autor indica que la generación de un movimiento cuesta unos 27 microsegundos en un núcleo de CPU.
- VRAM: 0, al no ejecutarse sobre GPU según la model card.
- CPU: cualquier CPU capaz de compilar y ejecutar un binario Rust; no se especifican mínimos.
- GPU recomendadas: no aplica.
- Cabida en GPU de consumo: no aplica.
- Opciones de despliegue: binario Rust compilado con `cargo build --release`; scripts auxiliares en Python con Pillow para generar GIFs.
- Latencia y throughput: ~27 µs por movimiento en un núcleo; tiempos de trayectoria simulados entre 50 ms y 300 ms según el límite configurado.
- Advertencia del autor: por debajo de 100 ms el ratón informa de muy pocas posiciones y la trayectoria resulta escalonada.

## Comparativa con modelos similares

| Modelo | Naturaleza | Detectado por Detector 7 | Licencia | Notas |
|---|---|---|---|---|
| Mouse-humanizer-12.5 | Generador de movimiento en Rust | 0 de 2.000 | MIT | 501 números, 4 KB, sin GPU |
| WindMouse | Algoritmo de trayectoria | 98% | no disponible en la información | Referencia en bots de ratón |
| pyclick | Generador de clicks/curvas humano | 91% | no disponible en la información | Librería Python |
| Bezier curves | Trayectorias interpoladas | 86% | no disponible en la información | Enfoque genérico |

## Limitaciones y advertencias
- Entrenado específicamente para superar Detector 7; el autor reconoce que no lo ha probado contra otros detectores, por lo que la transferencia a sistemas anti-bot distintos no está verificada.
- El autor observa que los giros del modelo son más bruscos que los de una persona real, lo que podría ser explotado por clasificadores más finos.
- A límites de 50 ms la trayectoria se vuelve irregular y la detección puede aumentar; el autor recomienda no bajar de 100 ms.
- La muestra de comparación es muy reducida (2.000 movimientos y un único detector propio), sin validación externa ni paper asociado.
- Uso dual: la finalidad declarada es evadir detección de bots, lo que puede entrar en conflicto con términos de servicio de plataformas o con legislación sobre acceso automatizado; la licencia MIT permite uso comercial sin restricciones formales, pero no exime de esas obligaciones.
- No hay información sobre sesgos, idiomas, robustez ante distintas resoluciones de pantalla, frecuencias de muestreo o sistemas operativos más allá de lo descrito en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento ni comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/exoarbuus/Mouse-humanizer-12.5
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
