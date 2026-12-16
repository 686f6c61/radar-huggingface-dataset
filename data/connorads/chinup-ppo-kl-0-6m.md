# connorads/ChinUp-PPO-KL-0.6M

## Resumen

ChinUp-PPO-KL-0.6M es una política de aprendizaje por refuerzo de 570.179 parámetros desarrollada por el usuario connorads, entrenada mediante PPO con un ancla KL móvil para jugar al juego de navegador Chin Up. A diferencia de los modelos de lenguaje, no es un transformer generativo sino una red neuronal pequeña (ResMLP con GRU) que consume 222 flotantes de observación del estado del juego y emite una de seis acciones discretas.

El modelo resuelve un problema de control secuencial en tiempo real: completar los 318 pisos del juego a 30 Hz de frecuencia de actualización, con inferencia en JavaScript puro en el navegador a unos 0,4 ms por paso en CPU. Se entrenó con 53,9 millones de pasos sobre el motor de física WebAssembly compilado del juego, y se distribuye empaquetado en float16 (1,14 MB) junto con un archivo `inference.js` que reproduce la pasada forward de PyTorch.

Su relevancia radica en su tamaño extremadamente reducido y su despliegue completamente cliente-side: demuestra que una política RL de menos de 600k parámetros puede alcanzar un 75% de tasa de victoria estocástica y un 98,4% de tasa de paso por piso, corriendo en el navegador sin backend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP con GRU (LayerNorm, proyeccion lineal a 256 unidades, dos bloques residuales SiLU, GRU de 128 unidades) |
| Parametros totales | 570.179 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (observacion fija de 222 flotantes por paso, sin ventana de contexto variable) |
| Tipos de cuantizacion | Float16 empaquetado (`policy_fp16.bin`); checkpoint PyTorch `policy.pt` |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Binario float16 propio (`policy_fp16.bin`) y PyTorch (`policy.pt`) |

## Arquitectura y entrenamiento

La red es una ResMLP-GRU de 570.179 parámetros. La entrada son 222 flotantes egocéntricos: 24 valores cinemáticos del jugador y 11 slots de piso relativos anclados a `min(current_level, floor(py / 3.92))`, con 18 flotantes por slot (offset, dimensiones, pendiente, velocidad cerrada exacta, deslizamiento, flags de plataforma y fase de válvula). La entrada se normaliza con media y varianza móviles congeladas y se recorta a `[-10, 10]`. El backbone aplica LayerNorm, proyección lineal a 256 unidades, dos bloques residuales con activación SiLU y una GRU de 128 unidades. La cabeza actor emite 6 acciones discretas (`Idle`, `Left`, `Right`, `Jump`, `Left+Jump`, `Right+Jump`) y la cabeza crítico emite un valor escalar `V(s)`.

El entrenamiento se realizó con PPO en C99 puro sobre el motor de física WebAssembly compilado del juego, durante 53,9 millones de pasos de entorno a 30 Hz (el log de evaluación cubre 54,7 millones de pasos). Se empleó un ancla KL móvil (de ahí "KL" en el nombre, que el autor bromea que significa "Kullback-Leibler divergence, or Kit Langton"). La normalización de observaciones usa estadísticas congeladas para garantizar paridad entre entrenamiento e inferencia en navegador. La paridad numérica entre la observación en C y en JavaScript se verificó sobre 2,42 millones de flotantes con un error absoluto máximo de `1,53e-6`, y la pasada forward en JS coincide con los logits FP16 de PyTorch dentro de `3,6e-3`.

## Capacidades

- Control de juego en tiempo real: selecciona una de 6 acciones discretas a partir de 222 flotantes de observación.
- Inferencia en navegador mediante JavaScript puro (`inference.js`) sobre pesos float16, sin backend ni WebGPU.
- Inferencia en PyTorch mediante el checkpoint `policy.pt`.
- Salida de probabilidades por acción y valor `V(s)` del crítico en cada paso.
- Detección de "panic trigger" del crítico (`dV < -0.60`) con 83,3% de recall de caídas y 0,73% de falsos positivos.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües: es una política RL específica de un dominio.

## Casos de uso

- Inferencia de política en navegador para el juego Chin Up: el modelo se carga junto con `policy_meta.json` y `policy_fp16.bin` y ejecuta `policy.step(obs)` a 30 Hz con ~0,4 ms por paso en CPU, permitiendo jugar contra la IA sin servidor.
- Demostración de RL de bajo presupuesto: sirve como referencia reproducible de entrenamiento PPO en C99 sobre un entorno WebAssembly, con código fuente en GitHub.
- Integración en pipelines de evaluación de agentes: la paridad C-vs-JS (`1.53e-6`) permite usar `inference.js` en Node para verificar end-to-end contra el módulo `up.bin` sin modificar el juego.
- Detección temprana de fallos mediante el crítico: el umbral `dV < -0.60` con 83,3% de recall y 0,73% de falsos positivos puede usarse como señal de "panic" para abortar o reiniciar episodios.
- Investigación en compresión de políticas: con 570k parámetros y 1,14 MB en float16, es un caso de estudio de destilación de políticas RL a tamaños aptos para cliente.
- Benchmark de robustez estocástica: las métricas con jitter de 0% y 15% (+1 tick) permiten evaluar la sensibilidad de la política a perturbaciones temporales en entornos de control.
- Educación en RL aplicado: el repositorio incluye curvas de entrenamiento, log de 54,7M pasos y código de entrenamiento, útil para enseñar PPO con ancla KL.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rollout greedy en navegador (Floor-0, `up.bin` + `inference.js`) | 318 / 318 WIN (285,0 s, Ritual -> The End) |
| Tasa de victoria estocástica Floor-0 (0% jitter, 16 episodios) | 75,0% (mejor piso medio 290,4; victoria media 286,2 s) |
| Tasa de victoria estocástica Floor-0 (15% +1-tick jitter, 16 episodios) | 68,8% (mejor piso medio 304,0) |
| Tasa de paso por piso (pisos 2-317, GRU caliente) | 98,4% |
| Paridad de observación C-vs-JS (2,42M flotantes) | error absoluto máximo `1,53e-6` |
| Paridad de logits JS-vs-PyTorch FP16 | dentro de `3,6e-3` |
| Critic panic trigger (`dV < -0.60`) | 83,3% recall de caídas, 0,73% falsos positivos |
| Pasos de entrenamiento | 53,9M (30 Hz); log de evaluación de 54,7M pasos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB (pesos float16 de 1,14 MB más buffers de activación de la GRU de 128 unidades y la proyección de 256).
- GPU recomendadas: no requiere GPU; el modelo está diseñado para CPU en navegador (~0,4 ms por paso a 30 Hz).
- Cabe en cualquier GPU consumer y en cualquier CPU moderna; también en entornos embebidos.
- Opciones de despliegue: `inference.js` en navegador (JavaScript puro) o Node; PyTorch con `policy.pt`; el código de entrenamiento en C99 del repositorio de GitHub.
- Latencia y throughput estimados: ~0,4 ms por paso de 30 Hz en CPU en navegador, según la model card.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de política RL para el mismo juego u otros dominios con métricas publicadas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dominio muy restringido: la política solo funciona en el juego Chin Up y depende de la geometría exacta de niveles (`level_table.json`) y del motor de física `up.bin`; no es transferible a otras tareas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni capacidades multilingües, de visión o de audio.
- Dependencia de la observación normalizada con estadísticas congeladas: cambiar la distribución de entrada o el motor de física puede degradar el rendimiento.
- Robustez estocástica limitada: la tasa de victoria baja del 75,0% al 68,8% con un jitter de +1 tick del 15%, lo que indica sensibilidad a perturbaciones temporales.
- Riesgo de alucinación no aplica, pero sí de fallos de control: el 1,6% de los pisos (2-317) no se superan en evaluación con GRU caliente.
- Licencia MIT: permite uso comercial y modificación con atribución, sin restricciones adicionales conocidas.
- Tamaño del repo en Hugging Face de 0,0 GB y 0 descargas: los artefactos pueden no estar completos o la métrica estar sin actualizar; conviene verificar los archivos antes de usarlo en producción.
- El checkpoint `policy.pt` contiene `model`, `rms`, `args`, `global_step` y `meta`; no se documenta compatibilidad con versiones concretas de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/connorads/ChinUp-PPO-KL-0.6M
- Demo en navegador: https://chinup.connoradams.co.uk
- Juego Chin Up: https://www.chinupgame.app/
- Código fuente y entrenamiento C99: https://github.com/connorads/chinup-ppo-kl
