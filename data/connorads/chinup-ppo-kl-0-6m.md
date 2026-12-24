# connorads/ChinUp-PPO-KL-0.6M

## Resumen

ChinUp-PPO-KL-0.6M es una política de aprendizaje por refuerzo de 570.624 parámetros entrenada con PPO y un anclaje KL móvil para completar los 318 niveles del juego de navegador Chin Up, ejecutándose en JavaScript en el propio navegador. Lo desarrolla connorads (Connor Adams) y se publica bajo licencia MIT en formato safetensors y un binario empaquetado en float16 para inferencia en el cliente.

El modelo no es un modelo de lenguaje: es un agente especializado de tamaño muy reducido (0,57 M de parámetros) con arquitectura ResMLP-GRU, pensado para inferencia en CPU dentro del navegador a unos 0,4 ms por paso a 30 Hz. Su relevancia radica en demostrar que un agente de RL entrenado en C99 sobre el motor de física WebAssembly del juego puede generalizar a los 318 niveles con una tasa de victoria del 75 % en modo estocástico, sin necesidad de servidor ni GPU.

El contexto de entrenamiento son 53,9 millones de pasos de entorno a 30 Hz, con observaciones egocéntricas de 222 flotantes y 6 acciones discretas. La licencia MIT y la inclusión del código de inferencia en JavaScript facilitan su reutilización como referencia para agentes ligeros en entornos web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResMLP-GRU (LayerNorm, proyección lineal a 256 unidades, dos bloques residuales SiLU y GRU de 128 unidades) |
| Parámetros totales | 570.624 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de RL con observación fija de 222 flotantes por paso, no basada en secuencias de texto) |
| Tipos de cuantización | Float32 (safetensors) y float16 empaquetado (policy_fp16.bin), con paridad de logits frente a PyTorch FP16 dentro de 3,6e-3 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Safetensors (model.safetensors, float32) y binario empaquetado float16 (policy_fp16.bin) con metadatos en policy_meta.json |

## Arquitectura y entrenamiento

La entrada es un vector de 222 flotantes egocéntricos que cubren 24 valores cinemáticos del jugador y 11 slots relativos de plataforma anclados a `min(current_level, floor(py / 3.92))`, con 18 flotantes por slot (desplazamiento, dimensiones, pendiente, velocidad en forma cerrada, deslizamiento, banderas de plataforma y fase de válvula). La normalización usa media y varianza móviles congeladas, recortadas a [-10, 10]. El backbone aplica LayerNorm, una proyección lineal a 256 unidades, dos bloques residuales SiLU y una GRU de 128 unidades. La cabeza actor emite 6 acciones discretas (Idle, Left, Right, Jump, Left+Jump, Right+Jump) y la crítica un valor escalar V(s) entrenado con entradas extra puestas a cero para que los valores del HUD en el navegador coincidan con el entrenamiento.

El entrenamiento se realizó con PPO-GRU en C99 puro sobre el motor de física WebAssembly compilado del juego, durante 53,9 millones de pasos a 30 Hz; el registro de evaluación completo abarca 54,7 millones de pasos. Se empleó un anclaje KL móvil (divergencia de Kullback-Leibler) para estabilizar la actualización de la política. La verificación end-to-end se hizo en Node contra el módulo `up.bin` sin modificar, usando `inference.js` y `policy_fp16.bin`, con una paridad de observaciones C frente a JS de 1,53e-6 de error absoluto máximo sobre 2,42 millones de flotantes.

## Capacidades

- Política de control discreta con 6 acciones para el juego Chin Up.
- Inferencia en CPU dentro del navegador a aproximadamente 0,4 ms por paso a 30 Hz.
- Generalización a los 318 niveles del juego con un 98,4 % de tasa de superación por nivel (niveles 2-317, con GRU caliente).
- Rollout greedy en navegador que completa Floor-0 con 318/318 victorias en 285,0 s.
- Tasa de victoria estocástica del 75,0 % en Floor-0 sin jitter (16 episodios) y del 68,8 % con jitter de +1 tick al 15 %.
- Crítica con valor V(s) utilizable como disparador de pánico (`dV < -0,60`), con 83,3 % de recall de caída y 0,73 % de falsos positivos.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni visión.

## Casos de uso

- Inferencia de agentes en el navegador: el modelo se ejecuta íntegramente en JavaScript con `policy_fp16.bin` a unos 0,4 ms por paso, lo que permite integrar una política entrenada sin backend ni GPU.
- Referencia para RL ligero: sirve como ejemplo reproducible de entrenamiento PPO-GRU en C99 sobre un motor WebAssembly, útil para equipos que quieran entrenar agentes pequeños para juegos web.
- Investigación en estabilidad de PPO: el anclaje KL móvil y el registro de 54,7 millones de pasos permiten estudiar la deriva de política en entornos de control continuo de alta frecuencia.
- Automatización de pruebas de juego: la política puede ejecutar rollouts deterministas (greedy) para validar la física y la progresión de niveles de forma end-to-end.
- Detección de estados de riesgo: la crítica V(s) y el umbral `dV < -0,60` pueden reutilizarse como disparador de pánico con 83,3 % de recall para sistemas de supervisión.
- Demostración de inferencia en el cliente para portafolios o demos interactivas: el modelo y su código de inferencia caben en unos 1,14 MB en float16, lo que facilita su distribución en páginas web.
- Análisis de robustez ante ruido: las métricas con jitter de +1 tick al 15 % (68,8 % de victorias) permiten evaluar la tolerancia de la política a perturbaciones temporales.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Rollout greedy en navegador (Floor-0, `up.bin` + `inference.js`) | 318 / 318 victorias (285,0 s, de Ritual a The End) |
| Tasa de victoria estocástica en Floor-0 (0 % jitter, 16 episodios) | 75,0 % (mejor nivel medio 290,4; victoria media 286,2 s) |
| Tasa de victoria estocástica en Floor-0 (15 % jitter de +1 tick, 16 episodios) | 68,8 % (mejor nivel medio 304,0) |
| Tasa de superación por nivel (niveles 2-317, GRU caliente) | 98,4 % |
| Paridad de observaciones C frente a JS (2,42 M de flotantes) | 1,53e-6 de error absoluto máximo |
| Disparador de pánico de la crítica (`dV < -0,60`) | 83,3 % de recall de caída, 0,73 % de falsos positivos |
| Paridad de logits de `inference.js` frente a PyTorch FP16 | Dentro de 3,6e-3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 1,14 MB (1,09 MiB) en float16 y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU de navegador es suficiente.
- Cabe en GPU de consumo: sí, aunque no es necesario; también cabe en CPU de móvil y en entornos WASM.
- Opciones de despliegue: JavaScript en navegador (`inference.js` + `policy_fp16.bin`), Node.js para verificación, y PyTorch con `model.safetensors` en float32.
- Latencia y throughput: aproximadamente 0,4 ms por paso a 30 Hz en CPU de navegador según el autor; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChinUp-PPO-KL-0.6M | 570.624 | No aplica (observación fija de 222 flotantes) | 318/318 en Floor-0 greedy; 75 % estocástico | MIT | Hugging Face y GitHub |
| Agentes RL para juegos web (genéricos) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Políticas PPO-GRU para control continuo (genéricas) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría; los modelos comparables de la misma tarea y tamaño no están identificados.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en el juego Chin Up; no es transferible a otras tareas sin reentrenamiento.
- La tasa de victoria estocástica en Floor-0 es del 75,0 % sin jitter y baja al 68,8 % con jitter de +1 tick al 15 %, por lo que no es determinista fuera del modo greedy.
- La tasa de superación del 98,4 % por nivel se midió con la GRU caliente en los niveles 2-317; no se reportan métricas equivalentes para arranques en frío.
- El disparador de pánico de la crítica tiene un 0,73 % de falsos positivos y un 83,3 % de recall, insuficiente para aplicaciones críticas sin supervisión adicional.
- No hay información sobre sesgos, alucinación o comportamiento multilingüe porque el modelo no procesa texto.
- La licencia MIT permite uso comercial, pero el juego original Chin Up tiene autoría propia (@Gsimone en Anomaly) y su uso puede estar sujeto a condiciones adicionales no cubiertas por la licencia del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- La paridad de logits de `inference.js` frente a PyTorch FP16 tiene un margen de 3,6e-3, que puede acumular diferencias en rollouts largos.

## Enlaces

- Hugging Face: https://huggingface.co/connorads/ChinUp-PPO-KL-0.6M
- Demo en navegador: https://chinup.connoradams.co.uk
- Código y entrenamiento en C99: https://github.com/connorads/chinup-ppo-kl
- Juego original Chin Up: https://www.chinupgame.app/
