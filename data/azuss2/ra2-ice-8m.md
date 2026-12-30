# azuss2/ra2-ice-8m

## Resumen

`ra2-ice-8m` es un checkpoint de entrenamiento de un agente de refuerzo (RL) para jugar partidas de estrategia en tiempo real en el motor de Command & Conquer: Yuri's Revenge, concretamente en el mapa Ice, en modo local y sin interfaz gráfica (headless). Lo publica el usuario azuss2 con el código de entrenamiento RA2 (Lapotron/ra2training) y el entorno RA Arena, y corresponde a la ronda de self-play 47 de una liga propia (v0047), con 1.504 partidas verificadas y 1.044 actualizaciones del optimizador acumuladas.

El modelo resuelve el problema de control de un jugador híbrido de estrategia: recibe observaciones visibles para el jugador (features escalares, entidades agrupadas por pooling y dos mapas espaciales) y emite decisiones a través de cuatro cabezas de estrategia enmascaradas más una estimación de valor, que consume un controlador en C++. Los scripts del propio entrenamiento gestionan los comandos de unidad.

Es relevante para investigadores de IA en videojuegos porque documenta un pipeline completo y reproducible de self-play PPO sobre un RTS clásico, con book de aperturas y verificación de checksums, aunque su alcance es muy acotado: un único mapa, un único bando (Iraq) y sin métricas de tasa de victoria publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red híbrida: features escalares, pooling de embeddings de entidades, dos convoluciones espaciales y una GRU de 1.536 unidades ocultas; 4 cabezas de estrategia enmascaradas + cabeza de valor |
| Parametros totales | 7.847.173 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (memoria recurrente vía GRU de 1.536 unidades; sin ventana de contexto de tipo LLM) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, con pesos, estado de Adam, RNG y contador de actualizaciones) más archivo de libro de aperturas `.book` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La red tiene 7.847.173 parámetros y combina tres tipos de entrada: características escalares del estado de juego, embeddings de entidades agregados mediante pooling y dos capas convolucionales sobre representaciones espaciales del mapa. La secuencia de decisiones la mantiene una GRU con 1.536 unidades ocultas. Sobre esa representación se aplican cuatro cabezas de estrategia con enmascaramiento (para restringir acciones no válidas) y una cabeza de valor que alimenta al controlador en C++ encargado de ejecutar los comandos; los scripts auxiliares resuelven las órdenes de unidad. El agente solo utiliza observaciones visibles para un jugador humano, con niebla de guerra (shroud), tecnología y superarmas activadas, en el mapa estándar Ice.

El entrenamiento emplea PPO en self-play emparejado. En el momento del guardado se habían completado 47 rondas y 1.504 partidas verificadas en la liga, con 1.044 actualizaciones del optimizador incluyendo el entrenamiento heredado. El checkpoint incluye el estado del optimizador Adam, el estado del generador aleatorio, la semilla de entrenamiento y el contador de actualizaciones, lo que permite reanudar. El repositorio no incluye los oponentes congelados, las builds del controlador ni los registros de partidas necesarios para reproducir la liga original, y excluye los datos del juego comercial.

## Capacidades

- Jugar partidas completas de Yuri's Revenge en modo headless como bando Iraq sobre el mapa Ice, emitiendo decisiones de estrategia a través de cuatro cabezas enmascaradas.
- Aperturas guiadas por libro: el archivo `ice-8m.book` cubre seis contextos iniciales.
- Memoria temporal de decisiones mediante GRU de 1.536 unidades, apta para fases de macrogestión y respuesta a eventos secuenciales.
- Gestión de comandos de unidad delegada a scripts del pipeline de entrenamiento.
- Verificación integrada: el script `ice_start.py --check` juega 512 frames contra un oponente Brutal nativo, verifica la repetición y compara las decisiones del controlador con la salida de la red PyTorch.
- Capacidad de continuación de entrenamiento mediante `--resume` o inicio de experimentos PPO nuevos a partir del checkpoint.
- No soporta generación de texto, visión general, tool calling, agentes multi-paso ni multilingüismo: es exclusivamente un agente de control.

## Casos de uso

- Investigación en self-play PPO para RTS: partir de este checkpoint para reproducir o extender la liga con `ice_start.py --resume`, manteniendo el estado del optimizador y el contador de actualizaciones.
- Benchmarking de agentes de estrategia en Ice: usar la comprobación de 512 frames contra Brutal como test de regresión determinista tras cambios en el controlador C++.
- Desarrollo de controladores híbridos red + script: integrar las cuatro cabezas enmascaradas con el controlador C++ existente para estudiar cómo cambia el comportamiento al modificar el mapeo de acciones.
- Estudio de arquitecturas híbridas CNN + GRU para observaciones espaciales dispersas: la combinación de pooling de entidades, dos convoluciones espaciales y GRU de 1.536 unidades es un punto de partida concreto para ablaciones de arquitectura.
- Evaluación de libros de aperturas: analizar el efecto de los seis contextos iniciales de `ice-8m.book` sobre la varianza de resultados en las primeras fases de la partida.
- Formación en pipelines de RL industrial: el repositorio sirve como ejemplo documentado de gestión de checkpoints con checksums SHA-256, carga restringida de pesos (`weights_only`) y verificación de repeticiones.
- Experimentos comparativos de reanudación frente a reinicio: el README documenta que el entrenador independiente conserva red y optimizador pero reinicia el historial de partidas, lo que permite medir el impacto de esa decisión en curvas de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README advierte explícitamente de que el número de rondas mide actividad de entrenamiento y no establece una tasa de victoria frente a Brutal ni generalización a mapas o posiciones iniciales no vistas.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Con 7.847.173 parámetros, el peso en precisión de entrenamiento ocupa decenas de MB; el repositorio completo ocupa 0,7 GB. El cuello de botella real no es la inferencia sino el motor del juego y la generación de partidas.
- GPU recomendadas: no disponibles. El README usa `--device cuda` en sus ejemplos, por lo que se asume GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de red (unos 31 MB en fp32 solo en pesos), aunque no se documenta ni el requisito de VRAM ni el consumo real del proceso de entrenamiento.
- Opciones de despliegue: no procede vLLM, llama.cpp, Ollama ni TGI. El despliegue se hace con el repositorio `Lapotron/ra2training` (Python + PyTorch + controlador C++), mediante `ice_start.py` o `Start-Checkpoint.cmd` en Windows.
- Latencia y throughput: no disponibles. Se mencionan ejemplos de configuración de entrenamiento (`--workers 32 --minutes 480`, `--rounds 1 --minutes 90`) sin datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `azuss2/ra2-ice-8m` | 7,85 M | Yuri's Revenge (mapa Ice, bando Iraq) | no disponible | Hugging Face, repo 0,7 GB |
| Checkpoint previo incluido en `azuss2/ra2-training-data` | no disponible | mismo dominio | no disponible | Hugging Face (dataset) |
| Alternativas comparables publicadas | no disponible | no disponible | no disponible | no disponible |

No se conocen otros agentes RA2 publicados comparables con los que contrastar parámetros, contexto o rendimiento; la única referencia dentro de la propia documentación es el checkpoint más antiguo empaquetado en el bundle de entrenamiento para Windows.

## Limitaciones y advertencias

- El entrenamiento se hizo en un único mapa (Ice) con un único bando (Iraq); no hay evidencia de generalización a mapas o posiciones iniciales no vistas.
- El recuento de rondas (47) y de partidas (1.504) mide actividad de entrenamiento, no calidad: no hay tasa de victoria publicada frente a Brutal.
- Reproducir la liga original exige oponentes congelados, builds del controlador y registros de partidas que no están en el repositorio.
- El repo excluye los datos del juego comercial y las repeticiones personales; el usuario debe aportar sus propios archivos de juego, con las implicaciones legales que ello conlleva.
- La licencia no está declarada, por lo que no puede asumirse permiso de uso comercial ni redistribución de los pesos.
- El formato `.pt` contiene estado del optimizador y RNG, no solo pesos; el autor recomienda la carga restringida (`weights_only`) de PyTorch, lo que implica riesgo de ejecución arbitraria si se carga sin esa precaución.
- Los archivos `.pt` y `.book` deben mantenerse juntos y verificarse contra `SHA256SUMS` antes de cargar.
- Sesgos específicos: al derivar de self-play sobre un mapa y facción fijos, el agente reproducirá las regularidades de esa liga en lugar de estrategias generales; no disponible más detalle sobre sesgos.
- Riesgo de alucinación no aplica, pero sí el riesgo de sobreajuste al entorno de entrenamiento y a los scripts del controlador C++.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azuss2/ra2-ice-8m
- Datos de entrenamiento (bundle Windows): https://huggingface.co/datasets/azuss2/ra2-training-data
- Repositorio de entrenamiento RA2: https://github.com/Lapotron/ra2training
- Instrucciones de instalación en Windows: https://github.com/Lapotron/ra2training/tree/main#install-on-a-windows-training-machine
- Cargador de checkpoints (`learner.py`): https://github.com/Lapotron/ra2training/blob/30309ecbd4cbbddcf6ebbbc7056ff9a9c3d76a63/superai/learner.py
- Descarga directa del checkpoint: https://huggingface.co/azuss2/ra2-ice-8m/resolve/main/ice-8m.pt
- Descarga directa del libro de aperturas: https://huggingface.co/azuss2/ra2-ice-8m/resolve/main/ice-8m.book
