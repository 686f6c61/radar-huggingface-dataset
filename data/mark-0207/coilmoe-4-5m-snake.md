# mark-0207/coilmoe-4.5m-snake

## Resumen

CoilMoE-4.5M v1.0 (variante Snake AI) es un agente de aprendizaje por refuerzo de 4.490.493 parámetros en FP32 (17,13 MB) entrenado con PPO vectorizado para jugar al juego Snake. Lo publica el usuario mark-0207 en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: su dominio es exclusivamente la política de decisión sobre una rejilla 12×12 (ampliable a 16×16) con 4 acciones (arriba, abajo, izquierda, derecha) y enmascaramiento de acciones inválidas.

La arquitectura combina un tronco convolucional con convoluciones separables en profundidad (DSConvResBlock), agregación de características por pooling global y local, una entrada adicional de 14 dimensiones calculada con flood-fill y BFS (reachability de la cola, máscara segura, ratio de ocupación, ratio de hambre) y una capa MoE de tipo Sparse Top-2 con 4 expertos que alimenta las cabezas de política y valor. Es relevante como ejemplo compacto y reproducible de agente RL con MoE y razonamiento explícito de tablero, con checkpoint, código de entorno, entrenador y scripts de inferencia incluidos en el propio repositorio.

El checkpoint publicado (`checkpoint/best.pt`) reporta una puntuación media de 97,63 y máxima de 130 en entrenamiento (update 3775); en evaluación determinista con lookahead de 2 pasos sobre 20 semillas (42–61) obtiene una media de 89,3, máximo 141 (tablero completo) y una tasa de victoria del 5%. El uso del router MoE es equilibrado (`[0.23, 0.29, 0.23, 0.25]`) con una pérdida de load-balance de 1,02.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv stem → 4× DSConvResBlock + 2× ConvResBlock → features agregadas (mean global, max global, head-local) + vector BFS de 14 dimensiones → MoE Sparse Top-2 (4 expertos) → cabezas de política y valor |
| Parametros totales | 4.490.493 |
| Parametros activos | No es MoE de escala de modelo; router Top-2 sobre 4 expertos con uso `[0.23, 0.29, 0.23, 0.25]` |
| Longitud de contexto | No aplica (agente RL sobre rejilla de observación; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32) |
| Idiomas soportados | vi, en (etiquetas de la model card; el modelo no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint/best.pt`) |
| Tamaño del repositorio | 0,1 GB |
| Rejilla de juego | 12×12 por defecto (puntuación máxima 141); 16×16 soportada con `--grid 16` |
| Acciones | 4 (arriba, abajo, izquierda, derecha) con enmascaramiento a -1e4 |
| Observación | Rejilla de 8 canales + vector de razonamiento de 14 dimensiones (flood-fill, tail-reachability, safe mask, fill ratio, hunger ratio) |
| Normalización | GroupNorm(8) en el tronco; LayerNorm en features fusionadas (determinista con batch=1) |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El tronco procesa la observación de 8 canales con un stem convolucional seguido de cuatro bloques residuales con convoluciones separables en profundidad y dos bloques residuales convolucionales convencionales. Las características se agregan mediante pooling global medio, pooling global máximo y pooling local a la cabeza de la serpiente, y se concatenan con un vector de 14 dimensiones calculado con BFS y flood-fill que codifica capacidad de alcance de la cola, ocupación del tablero y estado de hambre. Sobre esa representación fusionada actúa una capa MoE Sparse Top-2 con cuatro expertos, seguida de las cabezas de política y valor. La inferencia es determinista y admite un lookahead seguro opcional de 2 pasos; las acciones inválidas se enmascaran a -1e4 antes de la softmax.

El entrenamiento se realiza con PPO vectorizado (`train_coilmoe.py`, 128 entornos por defecto, 32 pasos de rollout y 250 updates como ejemplo de comando), con registro de la pérdida de load-balance del router MoE. El checkpoint publicado corresponde al update 3775, con media de 97,63 y máximo 130 durante el entrenamiento. No se detallan en la información disponible el número total de pasos de entorno, la composición del dataset (en RL no aplica un corpus textual) ni si hubo fases adicionales de ajuste más allá del bucle PPO; tampoco se especifica la implementación exacta del lookahead más allá de su carácter seguro de 2 pasos.

## Capacidades

- Política de juego de Snake sobre rejillas de 12×12 (por defecto) y 16×16 (`--grid 16`).
- Enmascaramiento de acciones inválidas para no ejecutar movimientos ilegales.
- Inferencia determinista con lookahead seguro opcional de 2 pasos.
- Router MoE Top-2 con cuatro expertos y balanceo documentado.
- Codificación explícita de razonamiento de tablero: flood-fill, reachability de la cola, máscara de casillas seguras, ratio de ocupación y ratio de hambre.
- Exportación de partidas a visor HTML (`run_inference.py`) y a vídeo MP4 (`record_video.py`).
- No dispone de generación de texto, tool calling, capacidades de agente conversacional, visión sobre imágenes naturales, audio ni capacidades multilingües más allá de las etiquetas declaradas.

## Casos de uso

- Investigación en RL aplicado a juegos de rejilla: el repositorio incluye entorno vectorizado (`coilmoe_env.py`), arquitectura (`coilmoe_model.py`) y entrenador PPO (`train_coilmoe.py`), lo que permite reproducir el entrenamiento y comparar variantes de MoE o de lookahead.
- Estudio de routing MoE en modelos pequeños: el checkpoint expone el uso del router (`[0.23, 0.29, 0.23, 0.25]`) y la pérdida de load-balance (1,02), útil para analizar especialización de expertos en tareas de control.
- Generación de demostraciones visuales: `record_video.py` graba partidas deterministas a 30 FPS; el ejemplo publicado alcanza 140/141 con 99,3 % de ocupación y colisión en el paso 2138 (72,8 s).
- Inspección cualitativa de políticas: `run_inference.py` genera un visor HTML de réplicas (`coilmoe_replay.html`) para revisar decisiones paso a paso con o sin lookahead.
- Análisis de razonamiento de tablero: el vector de 14 dimensiones (flood-fill, reachability, seguridad, hambre) sirve como caso de estudio sobre cómo características algorítmicas estructuradas complementan a las convoluciones.
- Base para extensiones a rejillas mayores: el modo `--grid 16` permite evaluar generalización de tamaño sin reentrenar desde cero, como punto de partida para experimentos de transferencia por resolución.

## Benchmarks y rendimiento

| Metrica | Valor | Entorno |
|---|---|---|
| Update de entrenamiento | 3775 | Checkpoint `best.pt` |
| Mejor puntuación media (entrenamiento) | 97,63 | Registro de entrenamiento |
| Puntuación máxima (entrenamiento) | 130 | Registro de entrenamiento |
| Uso del router MoE | `[0.23, 0.29, 0.23, 0.25]` | Checkpoint `best.pt` |
| Pérdida de load-balance | 1,02 | Checkpoint `best.pt` |
| Puntuación media (evaluación) | 89,3 | Inferencia determinista + lookahead de 2 pasos, 12×12, semillas 42–61 (20 semillas) |
| Puntuación máxima (evaluación) | 141 (tablero completo) | Misma configuración de evaluación |
| Tasa de victoria | 5 % | Misma configuración de evaluación |
| Demo grabada | 140/141, 99,3 % de ocupación, colisión en el paso 2138 (72,8 s) | Semilla 4, 12×12, lookahead activado, `checkpoint/best.pt` |

No hay resultados comparativos frente a otros agentes de Snake en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en FP32 ocupa 17,13 MB de pesos; con buffers de activación y el entorno vectorizado de 128 instancias, el consumo es del orden de centenas de MB o pocos GB, aunque no se publica una cifra exacta.
- GPU recomendadas: no disponibles en la información; por tamaño (4,5 M de parámetros) y arquitectura convolucional pequeña, cabe en cualquier GPU con al menos 1 GB de VRAM.
- GPU consumer: cabe en tarjetas de gama baja y media (cualquier RTX o GTX con soporte CUDA), así como en CPU para inferencia de una sola partida, dado el reducido tamaño de pesos.
- Opciones de despliegue: inferencia con PyTorch mediante `run_inference.py` y `record_video.py`; entrenamiento con `train_coilmoe.py`. No se mencionan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a un agente RL de este tipo).
- Latencia y throughput: la demo publicada procesa 2138 pasos en 72,8 s (aproximadamente 29,4 pasos por segundo) con lookahead activado en GPU, aunque no se detalla el hardware usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilMoE-4.5M v1.0 Snake (este modelo) | 4.490.493 | Rejilla 12×12 (16×16 opcional); observación 8 canales + vector de 14 dim | Media 89,3 y máximo 141 en 20 semillas; 5 % de victorias | MIT | Hugging Face, repo de 0,1 GB |
| Agentes RL de Snake comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría y tamaño.

## Limitaciones y advertencias

- Es un agente RL específico para Snake; no es un modelo de lenguaje ni generaliza fuera de su dominio (rejilla y 4 acciones).
- La tasa de victoria en evaluación es del 5 %, por lo que la mayoría de partidas terminan en colisión antes de completar el tablero.
- El rendimiento evaluado (media 89,3) es inferior al mejor puntuado en entrenamiento (97,63); existe brecha entre métricas de entrenamiento y de evaluación determinista.
- El lookahead seguro de 2 pasos añade coste por decisión: la demo tarda unos 72,8 s para 2138 pasos con lookahead activado.
- Los idiomas declarados (vi, en) son etiquetas de la model card y no implican capacidades de procesamiento de lenguaje.
- No se incluye evaluación en rejillas de 16×16 en la información disponible, por lo que la generalización a ese tamaño no está cuantificada.
- La licencia MIT permite uso comercial, pero el modelo depende del código de evaluación y del entorno incluidos en el repositorio; cualquier uso en producción hereda la necesidad de revisar esos archivos.
- Los datos de VRAM y de hardware de referencia no se publican, por lo que las cifras de latencia deben reproducirse localmente.
- Al ser un modelo de aprendizaje por refuerzo, sus sesgos y fallos se manifiestan como comportamiento subóptimo en estados de tablero poco representados, no como sesgos sociales o lingüísticos.

## Enlaces

- Hugging Face: https://huggingface.co/mark-0207/coilmoe-4.5m-snake
- Vídeo de demostración: https://huggingface.co/mark-0207/coilmoe-4.5m-snake/resolve/main/assets/coilmoe_demo.mp4
- No se han encontrado papers, blogs ni repositorios adicionales en la búsqueda web disponible.
