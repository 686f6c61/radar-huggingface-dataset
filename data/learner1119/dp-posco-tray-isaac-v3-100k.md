# learner1119/dp-posco-tray-isaac-v3-100k

## Resumen

`dp-posco-tray-isaac-v3-100k` es una política de imitación basada en Diffusion Policy, entrenada por el usuario de Hugging Face `learner1119` para una tarea concreta de manipulación robótica bimanual: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda (tareas POSCO tray, variante FFW SH5). No es un modelo de lenguaje: es un checkpoint de control motor que mapea observaciones visuales y propioceptivas a comandos articulares absolutos.

El modelo se construye sobre la implementación de referencia de LeRobot 0.4.4 (`DiffusionPolicy` con tamaños por defecto y codificador visual ResNet-18), con 2 observaciones, horizonte de predicción de 32 pasos y 10 pasos de muestreo DDIM. Se entrenó durante 100.000 pasos con AdamW a 1e-4 con warm-up y decaimiento coseno sobre un dataset de 100 episodios a 10 fps generado con movimientos MP ejecutados en física PhysX e imágenes renderizadas en Isaac Sim.

Su relevancia es acotada pero clara para quien trabaja en robótica de imitación: sirve como ejemplo reproducible de un pipeline completo (generación de datos sintéticos en Isaac Sim, entrenamiento de Diffusion Policy en LeRobot, evaluación con episodios retenidos) y como baseline para tareas de pick-and-place bimanual con dos cámaras de muñeca y una cámara de cabeza. El repositorio ocupa 2,2 GB e incluye checkpoints cada 10.000 pasos junto con métricas de validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4 `DiffusionPolicy`, tamaños por defecto, codificador ResNet-18) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de predicción de 32 pasos de acción |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `model.pt` en coma flotante) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje; no acepta instrucciones en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`); checkpoints en `checkpoint-<step>/model.pt` |
| Entradas | `cam_head`, `cam_wrist_left`, `cam_wrist_right` redimensionadas a 192 x 336; 57 articulaciones como estado |
| Salidas | 57 articulaciones, objetivos absolutos a 10 Hz |
| Frecuencia de control | 10 Hz |
| Pasos de muestreo | DDIM, 10 pasos |
| Pasos de entrenamiento | 100.000, batch 32, semilla 42, checkpoint cada 10.000 pasos |

## Arquitectura y entrenamiento

La política sigue el esquema de Diffusion Policy: un modelo generativo de difusión que predice secuencias de acciones (chunks) condicionadas en las observaciones, en lugar de regresar una única acción de forma determinista. La implementación corresponde a LeRobot 0.4.4 con los tamaños por defecto y un codificador visual ResNet-18 para cada una de las tres cámaras (cabeza y dos muñecas), con imágenes redimensionadas a 192 x 336. El estado de entrada son las 57 articulaciones del robot; la tarea se codifica de forma implícita mediante un valor +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la posición 55 del estado normalizado (índice correspondiente a `head_joint2`), una articulación que nunca se mueve en los datos. El modelo no acepta lenguaje: la selección de tarea se hace por esa señal numérica.

El entrenamiento usó AdamW con tasa 1e-4, warm-up y decaimiento coseno, durante 100.000 pasos con batch 32 y semilla 42, en una única NVIDIA B200 mediante el script `posco_act_train.py`. Los datos provienen del dataset `learner1119/posco_square_cylinder_tray_mp_isaac` (revisión `v2.1` / main), con 100 episodios a 10 fps: movimientos MP ejecutados con física PhysX e imágenes renderizadas en Isaac Sim. Se retuvieron 4 episodios de saggar cuadrado y 4 de cilindro como validación (`val_episodes` en cada checkpoint), y el error de acción se registra en `val_mse.json` en unidades normalizadas. La construcción de la política se hace con `posco_act_common.make_act_policy` / `make_dp_policy`.

## Capacidades

- Generación de trayectorias de acción de 57 articulaciones a 10 Hz como objetivos absolutos, condicionadas en tres vistas de cámara y el estado propioceptivo.
- Manipulación bimanual coordinada: una mano coloca el saggar cuadrado en la bandeja derecha y la otra el cilindro gris en la bandeja izquierda.
- Selección de tarea mediante una señal escalar (+1 / -1) en el estado normalizado, no mediante lenguaje natural.
- Predicción por chunks con horizonte de 32 pasos y muestreo DDIM de 10 pasos, lo que permite ejecutar acciones de forma relativamente suave sin replanificar en cada tick.
- Aprendizaje por imitación a partir de demostraciones sintéticas (movimientos MP en Isaac Sim), sin refuerzo ni RLHF.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política de control motor.
- No tiene capacidades multilingües ni de visión general: las cámaras se usan exclusivamente como entrada de la política para esta tarea.

## Casos de uso

- Pick-and-place bimanual en línea de montaje: el modelo coloca piezas cuadradas y cilíndricas en bandejas separadas con cada mano, adecuado para celdas donde la tarea está fija y las posiciones iniciales varían poco.
- Baseline para investigación en Diffusion Policy: sirve como referencia reproducible para comparar variantes de arquitectura, número de pasos DDIM o resolución de cámara en una tarea de manipulación concreta.
- Generación de datos sintéticos y validación de pipelines: el par dataset Isaac Sim + checkpoint permite probar herramientas de entrenamiento (LeRobot 0.4.4) y de evaluación con episodios retenidos antes de pasar a datos reales.
- Prototipado de control a 10 Hz en robots con 57 articulaciones: útil para verificar latencias de inferencia y comportamiento de chunks de 32 pasos en hardware real o simulado.
- Docencia y demostraciones de imitación: el repo incluye checkpoints intermedios cada 10.000 pasos y métricas de validación, lo que facilita ilustrar curvas de aprendizaje y sobreajuste.
- Evaluación de robustez ante cambios de iluminación o cámara: al depender de tres vistas renderizadas, permite estudiar la sensibilidad de la política a variaciones visuales en un entorno controlado.
- Integración en bucles de simulación a realidad: el checkpoint se puede cargar con `make_dp_policy` y ejecutar en un simulador compatible para comparar el rendimiento sim-to-real antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a una política de control motor. El único dato de rendimiento es `val_mse.json`, que recoge el error de acción en unidades normalizadas sobre 4 episodios de saggar cuadrado y 4 de cilindro retenidos, pero su valor numérico no está disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 2,2 GB e incluye múltiples checkpoints, por lo que un único `model.pt` es previsiblemente menor, pero no se especifica.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se desconoce el mínimo, aunque una política con ResNet-18 y difusión de tamaño por defecto suele caber en GPUs de gama media.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño típico de Diffusion Policy con ResNet-18 es plausible en RTX 3060/4060 o superiores, pero no hay dato oficial.
- Opciones de despliegue: carga mediante `posco_act_common.make_dp_policy` en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el control se ejecuta a 10 Hz y el muestreo usa 10 pasos DDIM, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dp-posco-tray-isaac-v3-100k` | Diffusion Policy (LeRobot 0.4.4, ResNet-18) | no disponible | horizonte 32, DDIM 10 | no disponible | Hugging Face, repo de 2,2 GB |
| Diffusion Policy original (Chi et al.) | Diffusion Policy | no disponible | horizonte configurable | código de referencia público | Repositorio académico |
| ACT (Action Chunking Transformer) | Transformer de imitación | no disponible | chunk configurable | código de referencia público | Repositorio académico / LeRobot |
| VQ-BeT | Transformer con cuantización vectorial | no disponible | horizonte configurable | código de referencia público | Repositorio académico |

La comparación cuantitativa no está disponible: no se han publicado métricas comparables de este checkpoint frente a las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 100 episodios sintéticos de una única tarea, la política puede sobreajustarse a las condiciones de Isaac Sim y fallar ante cambios de iluminación, texturas u oclusiones.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la difusión puede generar trayectorias plausibles pero incorrectas si la observación se sale de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no acepta instrucciones en lenguaje natural; la tarea se selecciona con un escalar +1 / -1 en el índice 55 del estado, lo que limita su generalización a otras tareas sin reentrenar.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Caveat de producción: el modelo se entrenó en una única B200 y con datos exclusivamente sintéticos; no hay evidencia de rendimiento sim-to-real ni de robustez ante variaciones de hardware.
- Dependencia de la implementación: requiere LeRobot 0.4.4 y las funciones `make_act_policy` / `make_dp_policy` de `posco_act_common`; cambios de versión pueden romper la carga del checkpoint.
- Reproducibilidad: el dataset referenciado (`learner1119/posco_square_cylinder_tray_mp_isaac`, revisión `v2.1`) debe estar disponible para reentrenar; no se documenta su licencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-tray-isaac-v3-100k
- Dataset: https://huggingface.co/datasets/learner1119/posco_square_cylinder_tray_mp_isaac
- LeRobot (implementación de referencia): https://github.com/huggingface/lerobot
- Diffusion Policy (paper original): https://arxiv.org/abs/2303.04137
- Isaac Sim (NVIDIA): https://developer.nvidia.com/isaac-sim
