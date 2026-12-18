# astrangepotato/csbot

## Resumen

csbot es un bot experimental para Counter-Strike 2 desarrollado por el usuario astrangepotato que aprende por imitación (behavior cloning) a partir de grabaciones de jugadores profesionales. El modelo es una red recurrente de aproximadamente 30 millones de parámetros que procesa cada 100 ms un fotograma de juego a 720p junto con el estado del HUD y una señal de movimiento visual derivada de los dos fotogramas anteriores, y predice pulsaciones de teclas, movimiento del ratón y disparo.

El proyecto está pensado exclusivamente para partidas offline contra bots; el propio autor advierte de que usarlo en partidas online constituye trampa y puede provocar el baneo de la cuenta. Los pesos se entrenaron sobre el dataset CounterStrike-1K de Anirudhh Ramesh (Dust II, licencia CC BY-NC 4.0), por lo que su uso queda restringido a fines no comerciales. El autor reconoce que el bot juega mal en partida real: choca contra paredes, se congela cuando la imagen deja de cambiar y dispara de forma errática.

Es relevante ahora como ejemplo reproducible de un pipeline completo de imitation learning aplicado a un videojuego en primera persona: incluye entrenamiento, evaluación contra líneas base sin habilidad, inferencia en vivo a 10 Hz y control real de teclado y ratón mediante XTEST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal recurrente: encoder ResNet34 preentrenado con recorte de mira (crosshair crop), capa GRU, cabeza de movimiento de dos ejes, bins geométricos de apuntado y chunk de acción de 4 pasos |
| Parametros totales | Aproximadamente 30 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa fotogramas individuales con estado recurrente GRU) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible para el código; los pesos se entrenaron con datos CC BY-NC 4.0, por lo que se consideran de uso no comercial |
| Formato de pesos | Checkpoint PyTorch (`.pt`), según `weights/csbot-dust2.pt` |

## Arquitectura y entrenamiento

La red (`LocalController`) combina un encoder ResNet34 preentrenado con un recorte centrado en la mira, una capa recurrente GRU que mantiene estado entre pasos, una cabeza de movimiento de dos ejes, bins geométricos para el apuntado y un chunk de acción de cuatro pasos. La entrada por paso incluye el fotograma a 720p, el vector de estado del HUD (salud, munición, armas, etc.) y una señal de movimiento visual calculada a partir de los dos fotogramas anteriores. La salida son pulsaciones de botones, giros de ratón y decisión de disparo, decodificada a 10 Hz.

El entrenamiento se realizó por behavior cloning sobre aproximadamente 4,1 millones de decisiones de 100 ms extraídas de partidas profesionales de Dust II (excluyendo armas con mira telescópica), en algo más de dos horas sobre una única GPU H100 con la primera etapa de ResNet congelada. El repositorio incluye utilidades de entrenamiento (chunks ordenados en carriles recurrentes independientes), una comprobación previa de capacidad de aprendizaje (`gate.py`), un benchmark de velocidad de GPU y pipeline de datos (`speed.py`) y un evaluador (`evaluate.py`) que puntúa checkpoints sobre metraje profesional reservado frente a líneas base sin habilidad.

## Capacidades

- Predicción de acciones de juego a 10 Hz: pulsaciones de teclas, movimiento del ratón en dos ejes y disparo.
- Control real de teclado y ratón en Linux con X11 mediante XTEST (`input.py`), con liberación de teclas al salir y límite de 10 minutos por ejecución.
- Integración con Game State Integration de Counter-Strike 2 (`gsi.py`) para leer salud, munición y armas en vivo.
- Modo de ejecución en seco (`--send-input` desactivado) que no pulsa nada.
- Ayuda heurística `--unstick` (escrita a mano, no aprendida) para desatascarse cuando la vista se congela.
- Evaluación automática de checkpoints sobre metraje profesional reservado con métricas de ranking (AUC) y error angular.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni visión general fuera del dominio del juego.

## Casos de uso

- Investigación en imitation learning para videojuegos: el repositorio ofrece un pipeline completo (dataset, entrenamiento, evaluación, inferencia en vivo) reproducible sobre una GPU H100 en unas dos horas, útil como banco de pruebas para estudiar behavior cloning en entornos de primera persona.
- Estudio de evaluación de agentes frente a líneas base sin habilidad: `evaluate.py` puntúa checkpoints sobre metraje profesional reservado con métricas de AUC de disparo y error de giro, lo que permite comparar variantes de arquitectura o de datos de forma objetiva.
- Prácticas de partidas offline contra bots en Dust II: el bot puede ejecutarse en una partida privada (`sv_lan 1; map de_dust2`) a 1280x720 con sensibilidad 1.5 para observar su comportamiento y depurar el pipeline de control.
- Análisis de brecha entre predicción y juego real: los resultados publicados (AUC de disparo 0.93, error de giro 2,73 grados) frente al comportamiento errático en partida sirven para estudiar el problema de distribución desplazada (covariate shift) en behavior cloning.
- Desarrollo de entornos de simulación y control: los módulos de estado del HUD, señal de movimiento visual y decodificación de acciones pueden reutilizarse como base para otros agentes de control en juegos con interfaz similar.
- Docencia sobre seguridad y ética en IA aplicada a videojuegos: el aviso explícito del autor sobre trampas en partidas online y el uso no comercial de los pesos constituyen un caso práctico para discutir restricciones de uso y responsabilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre partidas profesionales reservadas (4.435 decisiones; el profesional conduce, el modelo solo predice):

| Medida | Modelo | Línea base sin habilidad |
|---|---:|---:|
| Ranking de disparo (AUC) | 0,93 | 0,50 |
| Primer disparo de una ráfaga, ranking (AUC) | 0,81 | 0,50 |
| Error de giro (yaw) por paso | 2,73 grados | 3,29 grados (nunca girar) |
| Tamaño mediano de giros grandes (profesional: 10,5 grados) | 6,5 grados | 0 |
| F1 de movimiento | 0,65 | 0 (sin teclas) |

El umbral de disparo almacenado (0,5) alcanzó el 40 % de los primeros disparos de los profesionales con un 5 % de falsos inicios. El autor advierte de que estas métricas miden la predicción sobre situaciones creadas por profesionales y no la capacidad de jugar: en partida real el bot choca contra paredes, se congela cuando la imagen deja de cambiar y dispara de forma errática.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 30 millones de parámetros en precisión completa el peso de los parámetros ronda los 120 MB, más el coste de activaciones del encoder ResNet34 a 720p.
- GPU recomendadas: el entrenamiento documentado se realizó en una H100; el lanzador `deploy/controller_modal.py` permite seleccionar GPU en Modal (el ejemplo usa H100 con un límite de 25 USD). Para inferencia en vivo el autor exige Linux con escritorio X11 y GPU NVIDIA.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño de pesos (unos 120 MB en fp32) sugiere que sí, pero el autor no publica requisitos mínimos.
- Opciones de despliegue: ejecución local con `python -m csbot.controller_run` (Linux, X11, NVIDIA) y lanzamiento acotado en Modal mediante `deploy/controller_modal.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: inferencia en vivo a 10 Hz (una decisión cada 100 ms); no se publican cifras de latencia por paso ni throughput de entrenamiento más allá de "algo más de dos horas" para 4,1 millones de decisiones en una H100.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. csbot es un bot de imitación específico para Counter-Strike 2 y el autor no referencia alternativas ni publica comparaciones con otros agentes.

## Limitaciones y advertencias

- El propio autor califica el modelo de experimental y afirma que juega mal: choca contra paredes, se congela cuando la imagen deja de cambiar y dispara de forma errática.
- Uso exclusivamente offline: el código no distingue partidas offline de online, y emplearlo en multijugador constituye trampa según las reglas de Counter-Strike 2 y puede provocar el baneo de la cuenta.
- Sesgo de distribución: las métricas se midieron sobre situaciones creadas por profesionales; el rendimiento en partida real es mucho peor por el desplazamiento de distribución típico del behavior cloning.
- Licencia de los pesos: entrenados con datos CC BY-NC 4.0 (CounterStrike-Dataset de Anirudhh Ramesh), por lo que deben tratarse como no comerciales.
- Licencia del código: el autor no concede licencia alguna para el código, salvo la lista de nombres de teclas prestada descrita en `NOTICE`.
- Dependencia de plataforma: la inferencia en vivo requiere Linux con escritorio X11 y GPU NVIDIA, y el envío de entrada solo ocurre mientras CS2 es la ventana enfocada.
- Riesgo operativo: si el proceso se mata con `kill -9`, una tecla puede quedar pulsada; el autor recomienda pulsarla para liberarla.
- Configuración sensible: el bot espera una ventana de 1280x720 y sensibilidad 1.5, y para acercarse a las condiciones de entrenamiento conviene ocultar el HUD (`sv_cheats 1; cl_drawhud 0`).
- Dependencia de datos externos: requiere el archivo `gamestate_integration_csbot.cfg` en la carpeta de configuración de CS2 para recibir salud y munición.
- Sin datos de cuantización ni de despliegue en entornos de producción estándar de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/astrangepotato/csbot
- Dataset de entrenamiento: https://huggingface.co/datasets/ArnieRamesh/CounterStrike-Dataset
