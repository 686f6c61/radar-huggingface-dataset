# msteele3/smash-counterplay-tuned

## Resumen

Counterplay Tuned (id `msteele3/smash-counterplay-tuned`) es un agente de refuerzo para el juego de lucha Super Smash Bros. Ultimate en modo offline, desarrollado por Matt Steele bajo el proyecto Smash RL Counterplay. El preset "tuned-buttons" sustituye por completo los dos ensamblados originales (world y attack) por versiones afinadas con entradas temporales, combinando un observador Pose con ensembles de predicción de movimiento/combate y una red de política de acciones de 16 movimientos.

El modelo está diseñado específicamente para jugar con un retardo de observación de seis frames (unos 100 ms a 60 Hz), un escenario realista cuando hay latencia entre la captura de pantalla y la emisión de entradas. No es un LLM: es una política de aprendizaje por refuerzo con inferencia en NumPy puro, empaquetada en 16 ficheros NPZ y entrenada con partidas CPU offline Mario versus CPU de nivel 9.

Es relevante ahora porque demuestra un enfoque de "IA de juego offline" riguroso: arquitectura de observación-parche independiente del hardware (227 características), inferencia determinista sin GPU, y evaluación estadística con bloques emparejados (31 victorias en 41 bloques completos, 75,6 %). Su utilidad fuera del ámbito de Smash es limitada, pero sirve como caso de estudio de modelado híbrido (redes aprendidas + reglas escritas a mano) para agentes de control en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política RL híbrida: observador Pose + dos ensembles (world y attack) con MLPs de anchos ocultos 192, 192, 96; planificador de botones con reglas aprendidas y escritas a mano |
| Parametros totales | No disponible (16 ficheros NPZ; no se publica el total de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica a LLM; ventana temporal de 6 frames (100 ms a 60 Hz) sobre la observación |
| Tipos de cuantizacion | No aplica; los pesos son arrays NumPy en NPZ (sin cuantización estructurada) |
| Idiomas soportados | Inglés (metadatos del repositorio y documentación) |
| Licencia | MIT (Copyright © 2026 Matt Steele); software de Nintendo y derechos de terceros fuera de la licencia |
| Formato de pesos | 16 ficheros NPZ con arrays numéricos y pickle deshabilitado; inventario de tensores en `architecture.json` |

## Arquitectura y entrenamiento

Cada observación se transforma en 227 características. Tres redes "world" predicen movimiento y eventos de combate con 52 salidas cada una, y tres redes "action" puntúan 16 movimientos con 6 salidas por movimiento. Ambos ensembles tienen anchos ocultos 192, 192, 96. A estas salidas se añaden estimaciones aprendidas y reglas escritas a mano que eligen y temporizan las acciones. La inferencia se ejecuta íntegramente en NumPy (implementación en `bot/counterplay`) a partir de los 16 NPZ.

El preset combina un observador Pose con ensembles world y attack afinados (fine-tuning). Las entradas temporales se usan en ambos ensembles; los objetivos de la red world son relativos a geometría proyectada, y el planificador de botones usa la última máscara de botón solicitada para temporizar pulsos, esperando feedback diferido del salto. Las primeras seis peticiones son neutrales: las decisiones usan el tick t−6, equivalente a 100 ms a 60 Hz (sin contar latencia de controlador, pantalla u otra).

El entrenamiento y el fine-tuning usaron el mismo conjunto: 1.200 partidas CPU de entrenamiento, 144 de desarrollo, 144 de test y 144 de transferencia. El entrenamiento adicional utilizó partidas automatizadas Mario contra CPU; las divisiones se separaron por sesión de grabación dentro de cada ajuste. Las variantes comparten componentes originales de pass21 y pueden compartir partidas de entrenamiento. No se publican los datos brutos ni las grabaciones de entrenamiento del paquete.

## Capacidades

- Control de un personaje (Mario como P1) en Super Smash Bros. Ultimate en modo offline con un único stock.
- Toma de decisiones en tiempo real con ventana de observación diferida de 6 frames (100 ms).
- Predicción de movimiento propio y de oponentes con 52 salidas por red world.
- Puntuación de 16 movimientos con 6 salidas por movimiento mediante las redes action.
- Temporización de pulsos de botón con scheduler basado en la última máscara solicitada y espera de feedback de salto.
- Inferencia en CPU con la biblioteca NumPy, sin dependencias de GPU.
- Reproducibilidad mediante semilla (el seed controla solo la aleatoriedad de la política).
- Verificación sintética (`bot verify`) que comprueba apertura y aislamiento de entradas sin conexión al juego.
- Replay determinista sobre journals continuos (`bot replay`).
- Modo de juego en vivo opcional mediante puente `libultimate` en puerto configurable (`bot play`).

## Casos de uso

- Investigación en IA de juegos de lucha: usar el preset como política base en experimentos de competición offline (Battlefield, un stock, velocidad normal, sin objetos) para comparar arquitecturas de observación y ventanas temporales.
- Evaluación de robustez frente a retardo: medir degradación de rendimiento cuando la observación tiene 100 ms de retraso, sirviendo como banco de pruebas para políticas con latencia realista.
- Desarrollo de agentes con observación parcial: reutilizar el pipeline Pose → 227 características → ensembles world/action como esquema para otros juegos con estado no directamente accesible.
- Replay offline de journals FMAP v121: ejecutar `bot replay` sobre grabaciones continuas para auditar decisiones sin emulador ni puente de control.
- Validación de fidelidad de implementación: ejecutar `bot verify` en integración continua para comprobar cambios en el código contra las 10.658 peticiones de botón y stick registradas.
- Educación y análisis de RL: estudiar el diseño híbrido redes + reglas escritas a mano en la combinación de observador Pose y ensembles temporales.
- Banchmark de robustez con semilla: medir varianza de resultados repetidos con el mismo oponente y la misma semilla de policy en bloques emparejados.
- Tests de suelo de bots en Smash offline: comparar este preset (75,6 % con retardo) con el bot base pass21 (92,3 % sin retardo) para caracterizar el coste de la latencia.
- Prototipado de controladores de bajo coste: desplegar la política en máquinas sin GPU (solo NumPy) dentro de un laboratorio offline con el puente `libultimate` funcionando.
- Auditoría de seguridad de entradas: usar las comprobaciones de aislamiento (cambios en campos privados del oponente) como test de contaminación de entradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no evalúa tareas de lenguaje o código.

| Evaluación | Resultado | Condiciones |
|---|---|---|
| Tuned (este preset) vs CPU nivel 9 | 31/41 (75,6 %) | Battlefield, un stock, CPU nivel 9, retardo de observación de 100 ms |
| Counterplay Mario (pass21) vs CPU nivel 9 | 36/39 (92,3 %) | Battlefield, un stock, CPU nivel 9, sin retardo añadido |
| Estudio de seguimiento de bloques | 31/41 | 41 bloques completos de tres ramas (arms: tuned 31, residual 24, control congelado de 6 ticks 21); 42 bloque programados |
| Fidelidad de implementación | 10.658/10.658 peticiones de botón y stick replicadas en 3 stocks cerrados | Comprobación sobre entradas muestreadas |

Nota del autor: los estudios usan muestras distintas y no constituyen una clasificación comparable; los resultados no miden rendimiento frente a humanos.

## Requisitos de hardware

- VRAM: no aplica; inferencia exclusivamente en CPU con NumPy (no se reportan requisitos de GPU).
- GPU recomendadas: ninguna requerida; el proyecto no menciona GPU (ni A100, ni H100, ni RTX 4090).
- Cabe en consumer GPU: sí, aunque no es necesario; las redes son de anchos 192, 192, 96 y el almacenamiento del repo es de 0,0 GB.
- Entorno: Python 3.12, `pip install -r requirements.txt`; dependencias mínimas (`libultimate` para el puente de control en vivo).
- Opciones de despliegue: ejecución directa con módulos `bot verify`, `bot replay` y `bot play`; no se menciona vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no se publican métricas de latencia ni de rendimiento; el diseño asume un presupuesto de 6 frames (100 ms a 60 Hz) por decisión, sin incluir latencia de controlador ni de pantalla.
- Puente de control en vivo: `python -B -m bot play path/to/libultimate --port 1`, requiere un único escritor y `current-run.bin` en la carpeta.
- Aislamiento: no se requiere conexión con el juego para `verify` ni para `replay`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Observación / contexto | Rendimiento vs CPU nivel 9 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| smasher-counterplay-tuned (este) | RL híbrido (ensembles + reglas) | No disponible (16 NPZ) | 6 frames (100 ms) | 31/41 (75,6 %) | MIT | HF |
| smash-counterplay (pass21) | RL híbrido (mismo linaje) | No disponible | Sin retardo añadido | 36/39 (92,3 %) | MIT | HF |
| Counterplay residual (variante del estudio) | RL híbrido | No disponible | 6 frames | 24/41 | MIT | HF (colección) |
| Control congelado de 6 ticks | Baseline | No disponible | 6 frames congelados | 21/41 | MIT | HF (colección) |

No se dispone de otros modelos comparables fuera de la colección Smash RL Counterplay del mismo autor; el autor indica que los resultados no forman un ranking porque las muestras difieren entre estudios.

## Limitaciones y advertencias

- El modelo solo gestiona Mario como P1 contra oponentes de una sola entidad; cambios de personaje y cuerpos ausentes pueden interrumpir la inferencia diferida.
- Entorno exclusivamente offline y con Super Smash Bros. Ultimate 1.0.0, FMAP v121, plugin de grabación, emulador, claves, partidas y grabaciones provistos por el usuario; no se incluyen en el repositorio.
- Requiere un journal continuo FMAP v121; una ventana de emulador o un JSONL compacto no basta.
- Los resultados publicados son solo contra CPU de nivel 9 y no establecen rendimiento contra humanos.
- Diferentes estudios usan muestras distintas y comparten partidas de entrenamiento entre variantes; las fracciones de victoria no son comparables entre estudios ni forman un ranking.
- No hay benchmarks estándar ni conjuntos de entrenamiento publicados; la reproducibilidad de cifras fuera del propio pipeline es limitada.
- No se han reportado sesgos ni alucinaciones en el sentido de LLM, pero el sistema puede heredar sesgos de las partidas de entrenamiento (no documentados).
- La licencia MIT cubre código, pesos y parámetros ajustados; el software del juego y derechos de terceros quedan fuera de la licencia y son responsabilidad del usuario.
- Las imágenes o marcas de Nintendo no están afiliadas al proyecto (aviso del autor).
- El seed de la política solo controla la aleatoriedad de la política; no garantiza reproducibilidad global si cambian puente, tick o entorno.
- El uso en vivo requiere un único escritor en el puente `libultimate`; si el puente deja de responder hay que detener la sesión y comprobar entradas mantenidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/msteele3/smash-counterplay-tuned
- Modelo base Counterplay Mario (pass21): https://huggingface.co/msteele3/smash-counterplay
- Colección Smash RL Counterplay: https://huggingface.co/collections/msteele3/smash-rl-counterplay-6b2d8a7770350b9df5cc33e0
- Código de inferencia incluido: `./bot/counterplay`
- Inventario de tensores: `./architecture.json`
- Licencia: `./LICENSE`
- Avisos de terceros: `./THIRD_PARTY_NOTICES.md`
- Requisitos de ejecución: `./requirements.txt`
