# bottowork/bipedal-duck-policy

## Resumen

`bottowork/bipedal-duck-policy` es una política de control para locomoción bípeda entrenada mediante aprendizaje por refuerzo (PPO) y distribuida como grafo ONNX. La desarrolla el usuario `bottowork` y está pensada para el robot Bipedal Duck (Open Duck Mini v2, con 14 grados de libertad en piernas y cuello más una cabeza sensorial de diseño propio). El modelo recibe una observación portable de 41 dimensiones a 50 Hz y produce 10 objetivos residuales de articulaciones de pierna en el rango [-1, 1].

Su relevancia es acotada pero técnica: no es un modelo de lenguaje, sino un artefacto de control que valida una ruta de despliegue completa (ONNX + SimHAL + retención de orden cero a 50 Hz) y que publica métricas de evaluación, pruebas de estrés y paridad numérica. La paridad máxima entre la salida ONNX y la implementación en NumPy es de 2.980e-07, lo que permite ejecutar la política sin el runtime de entrenamiento.

El entrenamiento consta de 880.640 pasos con 32 entornos y semilla 0, con una tasa de 2.442 pasos por segundo. El repositorio ocupa 0.0 GB y contiene únicamente artefactos estáticos (ONNX y JSON), sin checkpoints basados en pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política entrenada con PPO; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 41 dimensiones a 50 Hz |
| Tipos de cuantizacion | no disponible (exportación en float32) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`, float32) y `policy_weights.json` en NumPy |

## Arquitectura y entrenamiento

El modelo es una política de actor para aprendizaje por refuerzo con PPO, exportada a ONNX como función de 41 entradas y 10 salidas. Las 10 salidas son objetivos residuales de las articulaciones de las piernas, recortadas a [-1, 1] antes de aplicarse. El entrenamiento se ejecutó en MuJoCo con 32 entornos en paralelo, 880.640 pasos totales, semilla 0 y una duración de 360,6 segundos, lo que da 2.442 pasos por segundo. El checkpoint promovido corresponde a `best_eval_update=135`.

La evaluación se hizo en MuJoCo "Mode B" con rigidez proporcional `kp=15`, derivativa `kv=0.6`, par de bloqueo de ±1,86 N·m estimado, latencia de actuador no modelada, holgura de engranajes y caída de par por velocidad. Se añadieron ruido sintético de estrés, un retardo de un tick y perturbaciones de carga de +100 g y de la cabeza CAD. El autor advierte explícitamente de que esto valida la ruta de despliegue ONNX + SimHAL a 50 Hz, pero no constituye una prueba de transferencia sim-to-sim entre motores ni una garantía sobre hardware físico antes de una identificación de sistema en banco (SysID). La paridad máxima ONNX frente a NumPy es de 2.980e-07.

## Capacidades

- Generación de acciones de locomoción bípeda a 50 Hz: 10 salidas residuales de articulaciones de pierna a partir de 41 observaciones.
- Mantenimiento de postura de pie durante 8,00 s en el escenario de evaluación `stand +0g`.
- Marcha hacia delante a velocidad de consigna `vx=0.1` m/s, con 0,133 m de desplazamiento en 8,00 s en el escenario sin perturbaciones.
- Resiliencia parcial a empujones laterales y frontales en la batería de estrés (pasa `walk push +y`, falla `walk push -x` con caída a 3,73 s).
- Ejecución sin dependencias de entrenamiento mediante ONNX Runtime (`CPUExecutionProvider`) o mediante los pesos en JSON con NumPy puro.
- No incluye generación de texto, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Validación de rutas de despliegue: ejecutar `policy.onnx` con ONNX Runtime en CPU y comparar contra `policy_weights.json` para comprobar la paridad numérica de 2.980e-07 antes de portar la política a un runtime embebido.
- Prototipado de control bípedo en simulación: usar el modelo como línea base de referencia para políticas de locomoción en MuJoCo a 50 Hz, con observación de 41 dimensiones y 10 salidas residuales.
- Integración en bucle de control con retención de orden cero: emplear el artefacto como bloque de actor en un pipeline SimHAL que refresca la acción cada 20 ms, que es precisamente el camino de despliegue que el autor dice haber validado.
- Pruebas de regresión de controladores: las métricas publicadas (seguimiento durante 8,00 s, desplazamiento en X, pico y RMS de porcentaje de par) permiten definir umbrales de aceptación automatizados para futuras revisiones del modelo.
- Investigación sobre sensibilidad a ruido y latencia: la batería de estrés documentada (que falla con retardo de actuador de un tick, con ruido y con empujón en -x) sirve para medir cuánto margen tiene el controlador antes de degradarse.
- Benchmark de entrenamiento PPO en robótica: el registro de 880.640 pasos, 32 entornos y 2.442 pasos por segundo permite comparar coste de entrenamiento frente a otras políticas bípedas reproducibles.
- No es adecuado para despliegue en hardware físico sin SysID en banco, según la propia advertencia del autor.

## Benchmarks y rendimiento

Evaluación de la ruta de despliegue (`make rl_eval`, 3 de 3 escenarios exigidos aprobados):

| Escenario | Estado | Vertical (s) | Distancia X (m) | Pico % | RMS % | Notas |
|---|---|---:|---:|---:|---:|---|
| stand +0g | PASS | 8,00 | -0,005 | 28,7 | 18,4 | — |
| walk vx=0.1 +0g | PASS | 8,00 | 0,133 | 45,6 | 23,8 | — |
| walk +0g + empujones | PASS | 8,00 | 0,128 | 48,6 | 23,6 | — |
| walk +100g | FAIL | 8,00 | 0,174 | 68,5 | 32,0 | pico en left_knee, no exigido |

Sensibilidad a estrés (`make rl_stress`, 2 de 9 aprobados, solo informativo):

| Escenario | Estado | Vertical (s) | Distancia X (m) | Pico % | RMS % | Notas |
|---|---|---:|---:|---:|---:|---|
| stand imu+1t | PASS | 8,00 | -0,005 | 29,4 | 18,5 | sin exigencia |
| stand act+1t | FAIL | 8,00 | -0,013 | 100,0 | 81,6 | pico en left_knee |
| stand noise | FAIL | 8,00 | 0,002 | 100,0 | 59,3 | pico en left_hip_roll |
| walk noise | FAIL | 8,00 | 0,067 | 100,0 | 53,5 | pico en left_hip_roll |
| walk +76,6g CAD | FAIL | 8,00 | 0,168 | 56,4 | 29,1 | pico en left_knee |
| walk push +x | FAIL | 8,00 | 0,126 | 52,2 | 24,0 | pico en left_ankle |
| walk push -x | FAIL | 3,73 | -0,128 | 66,8 | 23,6 | caída, pico en right_knee |
| walk push +y | PASS | 8,00 | 0,123 | 49,3 | 23,6 | sin exigencia |
| walk push -y | FAIL | 8,00 | 0,132 | 50,6 | 24,1 | pico en right_knee |

Comparación de ejecuciones de entrenamiento:

| Ejecución | Perfil | Pasos | Resumen |
|---|---|---:|---|
| 20261230-165130-stress-s0 | stress (reanudada desde 9a) | 5.836.800 | best_eval=0; última/ckpt.pt reduce da/d(gravedad) 11,3 veces (39,47 a 3,48); stand act+1t PASS (26,2 %/18,3 %); margen de estrés 93,77 a 72,76; walk_peak 86,5 % (1/3 exigidos) |
| 20261230-174321-polish-s0 | polish pre-tune (no reproducible desde el perfil confirmado) | 3.358.720 | upd=720 reduce el margen de estrés con semilla 0 un 45 % (93,77 a 51,66); walk noise RMS 27,8 %; walk_peak 59,6 % (1/3 exigidos, 1/9 estrés) |
| 20261230-175546-polish-s0 | polish confirmada (reanudada desde 9a) | 2.523.136 | best_eval=0 (se mantiene el suelo de 9a); best_stress=20 con 3/3 exigidos en semilla 1 (margen 92,25) pero walk noise empeora con semilla 0; última walk_dx=+0,160 m, walk_peak 57,2 % (1/3 exigidos) |

No hay datos de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K); no aplican a este artefacto.

## Requisitos de hardware

- Inferencia en CPU mediante `onnxruntime` con `CPUExecutionProvider`: el tamaño de entrada es 41 flotantes y el de salida 10 flotantes por paso a 50 Hz, por lo que la carga es mínima; no se detalla el número de parámetros.
- VRAM estimada: no disponible (el repositorio ocupa 0.0 GB y el artefacto principal es un ONNX float32; el número de parámetros no se publica).
- GPU recomendadas: no disponible; no se especifican requisitos de aceleración. Un acelerador no es necesario dado el tamaño de la entrada y la frecuencia de 50 Hz.
- Cabe en cualquier GPU de consumo y en CPU convencional; no hay umbral publicado de VRAM.
- Opciones de despliegue: ONNX Runtime (probado, CPU), NumPy puro con `policy_weights.json`, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no publicados para inferencia. Como dato de referencia de entrenamiento, 2.442 pasos por segundo con 32 entornos en MuJoCo; el bucle de control en despliegue opera a 50 Hz con retención de orden cero.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Disponibilidad | Valoración |
|---|---|---|---|---|---|
| `bottowork/bipedal-duck-policy` | Política PPO bípeda (14 DoF) | Apache-2.0 | ONNX + JSON | Hugging Face | 3/3 escenarios exigidos aprobados; 2/9 estrés; sin SysID físico |
| Otras políticas bípedas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos en la información proporcionada, por lo que no es posible comparar parámetros, contexto, rendimiento ni disponibilidad frente a otras políticas bípedas.

## Limitaciones y advertencias

- La evaluación es en MuJoCo Mode B con parámetros estimados (`kp=15`, `kv=0.6`, par de bloqueo ±1,86 N·m, latencia de actuador no modelada, holgura de engranajes y caída de par por velocidad). No es una prueba de transferencia sim-to-sim entre motores ni una garantía sobre hardware físico.
- Riesgo de fallo en despliegue real: se requiere identificación de sistema (SysID) en banco antes de cualquier uso físico. El propio autor lo indica como "Pre-SysID Deployment-Path Disclaimer".
- Sensibilidad a retardo de un tick: `stand act+1t` falla con pico de 100,0 % y RMS de 81,6 %, lo que indica que un retardo de actuación degrada el control hasta límites de saturación.
- Sensibilidad al ruido: `stand noise` y `walk noise` fallan con picos del 100,0 % en `left_hip_roll`; el modelo no es robusto a ruido de observación como el probado.
- Asimetría frente a perturbaciones: `walk push +y` pasa, mientras que `walk push -x` provoca caída a los 3,73 s y `walk push -y` falla por pico en `right_knee`.
- Carga útil limitada: con +76,6 g de cabeza CAD el escenario no pasa; con +100 g tampoco, aunque el fallo no está en la batería exigida.
- Alcance de acción restringido: solo controla articulaciones de pierna (10 salidas residuales); cuello y cabeza no reciben acción del modelo, pese a que el robot tiene 14 DoF en piernas y cuello.
- No hay información sobre sesgos ni sobre uso comercial más allá de la licencia Apache-2.0; esta permite uso comercial con atribución y avisos de cambios.
- La model card advierte de que la ejecución "polish pre-tune" no es reproducible desde el perfil confirmado en el repositorio.
- No se publican ni la arquitectura interna de la red ni el número de parámetros, lo que impide estimar coste computacional de forma independiente.
- Los checkpoints basados en pickle (`ckpt.pt`, `*.pt`, `*.pkl`) no se suben al repositorio; solo hay artefactos estáticos ONNX y JSON, lo que es una buena práctica de seguridad pero también limita la reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bottowork/bipedal-duck-policy
- Ejecución W&B 1: https://forge.coreweave.com/wandb/dev272-dv-uts/bipedal-duck/runs/d0cfb2b3
- Ejecución W&B 2: https://forge.coreweave.com/wandb/dev272-dv-uts/bipedal-duck/runs/zdq6qeo6
- Ejecución W&B 3: https://forge.coreweave.com/wandb/dev272-dv-uts/bipedal-duck/runs/l4anw2xx
- Vídeo de demostración (incluido en el repo): `media/showcase.mp4`
- Render de portada (incluido en el repo): `media/hero.png`
- Metadatos y métricas (incluidos en el repo): `metrics.json`, `train_log.json`, `policy_weights.json`
