# montero858/microduck-tiptoe

## Resumen

Microduck TipToe es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de sobremesa microduck de Pollen Robotics. El modelo permite que el robot se eleve sobre las puntas de los pies (talones a unos 30° del suelo), estire las rodillas hasta casi la extensión completa y mantenga el equilibrio en esa postura hasta recibir la orden de bajar.

Se trata de una política perpetua (sin condición de terminación explícita) que mapea observaciones de 65 dimensiones a 15 acciones a 50 Hz, distribuida en formato ONNX con el normalizador de observaciones ya integrado en el grafo. Su relevancia radica en que demuestra el control de una postura inestable con soporte mínimo (solo una línea en el borde delantero de cada pie) usando pasos cortos de equilibrio, y en que se integra directamente en el daemon `robotctl` del robot mediante un manifiesto de política estándar.

El modelo fue publicado el 24 de diciembre de 2026 por el usuario montero858, cuenta con 41 descargas y todavía no ha sido validado sobre hardware físico: todos los resultados proceden de simulación (MuJoCo y el entorno de entrenamiento).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (65 → 15), librería `microduck`; topología interna no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control continuo a 50 Hz, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible (se distribuye un único `policy.onnx`; no se indican cuantizaciones alternativas) |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones embebido |

## Arquitectura y entrenamiento

La política sigue el esquema de las políticas de locomoción de microduck: observación de 65 dimensiones y 15 acciones a 50 Hz, con el layout de observaciones `mouth-v1`, en el que el ángulo de la boca (en radianes, desde HOME: −0.087 cerrada a 0.524 abierta) ocupa la última columna. El entrenamiento se realizó por aprendizaje por refuerzo en un fork del repositorio `pollen-robotics/microduck_rl`, con inicialización cálida (warm start) a partir de una política de marcha que ya leía el mismo slot `vx` como velocidad de avance. Por ese motivo el flag de postura se fija en 0.1 y no en 1.0: con 1.0 la política heredada aceleraba hasta caer, mientras que 0.1 se interpreta como paso tranquilo sobre el sitio.

La evaluación en el entorno de entrenamiento cubrió 32 episodios por modelo de servo (8.2 V, 7.2 V y 6.5 V; holgura mecánica *sag* de 0 a 0.2; empujones de 0 o 0.1 m/s) y tres configuraciones de engranajes: metálicos, metálicos con 1° de juego y todos de plástico. El modelo no ha recibido ajuste por preferencias humanas (RLHF/DPO) ni dispone de mecanismos de decodificación especulativa, al no ser un modelo generativo de texto.

## Capacidades

- Control de locomoción bípeda sobre las puntas de los pies en el robot microduck, con elevación del tronco de 115 mm a 122 mm y reducción de la separación entre pies de 88 mm a 66 mm.
- Mantenimiento de equilibrio mediante pasos cortos sobre los dedos (entre 4.4 y 6.9 pasos por segundo según la configuración de engranajes), con el tronco inclinado unos 3,5° y las rodillas a unos 11°.
- Control de la altura y la postura a partir de un flag en el slot `vx` del twist (0.1 = de puntillas, 0 = talones abajo).
- Retorno automático a la postura normal tras el tiempo de mantenimiento configurado: el daemon ejecuta un twist inactivo (0, 0, 0) durante `unwind_s` = 1.5 s antes de devolver el control a la marcha.
- Gestión del servo de la boca: el daemon controla la boca directamente (`mouth: robot`), de modo que la política no la actúa.
- Integración con el daemon `robotctl` mediante manifiesto de política en esquema 2 (`kind: perpetual`, `unwind_s: 1.5`) y asignación a botones de mando (`robotctl pad bind`).
- Ejecución en simulación MuJoCo con `scripts/infer_policy.py` y la opción `--new-cmd-obs`, con conmutación mediante la tecla `U`.
- No soporta visión, audio, generación de texto, tool calling ni razonamiento multi-paso: es un controlador de bajo nivel puro.

## Casos de uso

- Demostración de investigación en robótica blanda: la política permite reproducir en el microduck real o simulado una postura de equilibrio marginal (soporte en una línea del borde delantero de cada pie) para estudiar estrategias de balanceo con pasos cortos a 4.4–6.9 Hz.
- Validación de modelos de servo y engranajes: el propio autor usa la política como banco de pruebas para comparar engranajes metálicos, metálicos con juego de 1° y de plástico, midiendo número de pasos y deriva en cada configuración.
- Integración en el daemon `robotctl` para habilidades puntuales: con `robotctl policy add tiptoe montero858/microduck-tiptoe --hold 10 --command 0.1,0,0` se puede mostrar la habilidad durante 10 s y volver automáticamente a la marcha, lo que resulta adecuado para demostraciones y vídeos de producto.
- Control por mando o gamepad: al poder asignarse a un botón (`robotctl pad bind x tiptoe`), la habilidad se activa bajo demanda durante una sesión de operación manual, con retorno automático tras el tiempo de mantenimiento.
- Experimentos de conmutación entre políticas: al estar warm-started desde una política de marcha que lee el mismo slot `vx`, sirve como caso de estudio de intercambio de habilidades perpetuas en un mismo robot sin reentrenar el resto del stack.
- Pruebas en banco con el simulador MuJoCo: `scripts/infer_policy.py` permite ensayar la habilidad en CPU antes de llevarla al robot, con voltajes de 6.8 V, 7.4 V y 8.2 V, útil para predecir deriva y giro antes de la puesta en marcha física.
- Investigación sobre dominio sim-to-real en robótica de bajo coste: el modelo documenta explícitamente la discrepancia de deriva entre dos simuladores (3–5 cm/s en el entrenamiento frente a 6–9 cm/s en el ensayo en CPU), lo que lo convierte en un caso práctico para estudiar variabilidad de entornos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de una política de control robótico. Sí se publican métricas de evaluación en simulación:

| Prueba | Resultado |
|---|---|
| Entorno de entrenamiento, 32 episodios por modelo de servo (8.2 / 7.2 / 6.5 V; sag 0–0.2; empujones de 0 o 0.1 m/s) | Caídas: engranajes metálicos 0/32 · metálicos con 1° de juego 0/32 · todos de plástico 0/32 · inclinación del tronco 2–5° |
| Pasos de puntillas | Metálicos 4.6–5.4 · con juego 4.4–5.1 · plástico hasta 6.9 pasos por segundo |
| Postura (ensayo en CPU, 7.4 V) | Tronco a 122 mm sobre el suelo (115 mm en postura normal) · inclinación 3.5° · pies a 66 mm (88 mm) · rodillas a unos 11° |
| Ensayo en CPU (`infer_policy.py`, 15 s de puntillas, 6.8 / 7.4 / 8.2 V) | Sin caídas · giro de 2 / 6 / 8°/s · deriva de 6–9 cm/s hacia atrás |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB y la política es una red de 65 entradas y 15 salidas, por lo que la huella de memoria es mínima; el autor ejecuta los ensayos en CPU.
- GPU recomendada: no disponible. No se documenta ninguna GPU concreta; el flujo de trabajo publicado se apoya en ejecución en CPU con MuJoCo.
- Inferencia en GPU de consumo: no disponible. Por el tamaño del modelo y la ejecución documentada en CPU, no requiere GPU, pero no se publican mediciones de latencia ni de throughput por hardware.
- Opciones de despliegue: runtime ONNX en CPU para simulación (`scripts/infer_policy.py` del repositorio `pollen-robotics/microduck_rl`) y despliegue en el robot físico mediante el daemon `robotctl` con manifiesto de política en esquema 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible de forma explícita; la política opera a 50 Hz (periodo de 20 ms), que es el requisito de tiempo real del controlador.

## Comparativa con modelos similares

| Modelo | Tipo | Observación → acción | Frecuencia | Postura / comportamiento | Licencia | Estado |
|---|---|---|---|---|---|---|
| microduck-tiptoe `main` (v3) | Política RL perpetua | 65 → 15 | 50 Hz | Tronco a 122 mm, inclinación 3.5°, pies a 66 mm, rodillas ~11° | No disponible | Simulación; no probado en robot real |
| microduck-tiptoe `v2` | Política RL perpetua | 65 → 15 | 50 Hz | Postura agachada, menor giro (0–3°/s en ensayo en CPU) | No disponible | Simulación |
| microduck-tiptoe `v1` | Política RL perpetua | 65 → 15 | 50 Hz | Primera versión de la habilidad | No disponible | Simulación |
| Políticas de marcha de microduck (`microduck_rl`) | Política RL de locomoción | 65 → 15 | 50 Hz | Marcha y postura normal, con flag `vx` como velocidad de avance | Repositorio upstream de Pollen Robotics; no se detalla licencia en la información disponible | Usadas como política de base para el warm start |

No se dispone de datos públicos de licencia ni de benchmarks comparativos frente a políticas de terceros para el robot microduck en la información proporcionada.

## Limitaciones y advertencias

- No ha sido probada en un robot real: todas las métricas proceden de simulación (entorno de entrenamiento y ensayo en CPU con MuJoCo).
- Nunca permanece completamente quieto: en puntillas el soporte es solo una línea en el borde delantero de cada planta (a partir de unos 2° de elevación del talón), sin margen de equilibrio hacia delante, por lo que se mantiene con pasos cortos y rápidos (unos 5 por segundo).
- Deriva lenta: 3–5 cm/s en el entorno de entrenamiento y hasta 9 cm/s en el ensayo en CPU. Hay que dejar espacio libre alrededor del robot y mantener `--hold` corto.
- Gira más que la versión v2: hasta 8°/s con la batería cargada, frente a 0–3°/s de v2 en el ensayo en CPU. Si priman el giro reducido frente a la altura, conviene usar `@v2`.
- Solo terreno plano: no se entrenó en pendientes ni terreno irregular.
- Los engranajes de plástico son el caso más débil: no hubo caídas en las pruebas, pero requieren más pasos (hasta 6.9 por segundo) y presentan la mayor deriva (hasta 9 cm/s).
- Los dos simuladores discrepan en la magnitud de la deriva (la ejecución en CPU muestra aproximadamente el doble que el entorno de entrenamiento); no se sabe cuál se aproxima más al robot real.
- El reflejo anticaldas del daemon no está activo mientras se ejecuta una habilidad: se recomienda mantener una mano cerca del robot en los primeros intentos.
- `--command 0.1,0,0` es obligatorio: sin él, el daemon alimenta ceros y el robot permanece con los talones en el suelo.
- La opción `--tiptoe` del simulador no está aún en el repositorio upstream; procede del fork con el que se entrenó la política.
- Licencia no especificada en la model card ni en los metadatos de Hugging Face: no se puede confirmar el uso comercial sin consultar al autor.
- No se especifican los términos de uso del robot físico ni requisitos adicionales del daemon para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/montero858/microduck-tiptoe
- Vídeo de previsualización: https://huggingface.co/montero858/microduck-tiptoe/resolve/main/media/preview.mp4
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: pollen-robotics/microduck_rl (repositorio del que procede el script `scripts/infer_policy.py`; URL no disponible en la información proporcionada)
- Documentación del manifiesto de políticas, esquema 2: `docs/policy-manifest.md` en el repositorio del daemon (URL no disponible en la información proporcionada)
