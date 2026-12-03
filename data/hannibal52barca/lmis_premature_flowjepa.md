# Hannibal52Barca/LMIS_premature_FlowJEPA

## Resumen

LMIS_premature_FlowJEPA es una familia de modelos del mundo (world models) en espacio latente publicada por el usuario Hannibal52Barca bajo el paraguas del proyecto LMIS (Learned Model Implicit Search). Se trata de predictores de dinámica latente entrenados entre octubre y noviembre de 2026 que siguen el enfoque Flow-JEPA: dado el latente actual de un codificador congelado (y, opcionalmente, un historial y un chunk de acciones), muestrean la distribución de los siguientes H latentes mediante flow matching con predicción de velocidad (v-prediction) y muestreo de Euler a 8 pasos.

El modelo no genera texto ni código: es un componente de robótica y control predictivo que opera sobre representaciones latentes de observaciones (LeWM en Push-T, DINOv3 ViT-S/16 en OCBench, DINOv3 ViT-L/16 en el robot real YOR). Su relevancia es doble: por un lado, documenta con métricas detalladas el comportamiento de arquitecturas Flow-JEPA con y sin condicionamiento por acción, distintos horizontes e historiales; por otro, el autor lo publica explícitamente como material "prematuro" y superado por modelos posteriores basados en tokenizador, sin reentrenamiento ni limpieza.

El repositorio ocupa 3,4 GB y contiene múltiples checkpoints organizados por testbed (Push-T, OCBench, robot real), cada uno con pesos en safetensors, configuración de entrenamiento, métricas de evaluación y estadísticas de normalización. La licencia es MIT y la librería de referencia es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor flow-matching con cross-attention (estilo Flow-JEPA `FlowTrajectoryPredictor`), v-prediction, muestreo Euler a 8 pasos |
| Parametros totales | no disponible (el autor indica que el recuento coincide con el log de entrenamiento, pero no se publica la cifra) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; horizontes de predicción H de 1, 5, 8 y 16 latentes e historiales de 1 a 32 pasos |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo no linguistico, opera sobre latentes visuales y propiocepcion) |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas con `model.safetensors`, `config.json`, `metrics.json` y `stats.json`) |

## Arquitectura y entrenamiento

El núcleo es un predictor de trayectorias flow-matching que sigue la implementación `FlowTrajectoryPredictor` de Flow-JEPA (Lucas Maes, MIT). El modelo recibe el latente actual, opcionalmente un historial de latentes y, cuando está condicionado por acción, un chunk de acciones; a partir de ahí aprende un campo de velocidad que permite muestrear los siguientes H latentes con integración de Euler en 8 pasos. El condicionamiento "none" corresponde a una acción nula aprendida. En los runs de OCBench y robot real se usa self-attention bidireccional sobre el futuro con anchura 384. En los runs de Push-T de la etapa B se añade RoPE sobre el índice temporal del historial (la variante NoPE elimina ese RoPE para comparar), mientras que el paper original emplea sinusoides aditivas.

Los datos de entrenamiento varían por testbed. Push-T usa el codificador LeWM de 192 dimensiones con un token por frame, paso de 5 pasos de entorno y acciones de 10 dimensiones, con distribución fuente N(z_t, 0,5²). OCBench usa DINOv3 ViT-S/16 sobre cámara frontal con la rejilla completa de 14x14 parches (384 dimensiones) más propiocepción del efector final de 7 dimensiones, paso de 0,1 s y acciones de 35 dimensiones, con 1.000 episodios de entrenamiento por cada una de cuatro tareas (block-single-task1, hanoi-single-task1, block-double-task1, chamber-easy-task2). El robot real YOR bimanual usa DINOv3 ViT-L/16 sobre cámara de cabeza (1024 dimensiones) más propiocepción de 20 dimensiones, a 4 fps, con acciones de 160 dimensiones (8 x 20) y los datasets ICL, ICL-demo, Oopsie y Sofia's-world combinados. En Push-T se entrenaron 20 épocas (263.179 pasos) con batch 128, AdamW con lr 5e-5 y weight decay 1e-3; en OCBench y robot real se aplicó early stopping sobre el MSE latente de validación con paciencia de 5 evaluaciones.

## Capacidades

- Predicción de dinámica latente futura en robótica: muestrea la distribución de los siguientes H latentes a partir del estado actual y, opcionalmente, de una secuencia de acciones.
- Condicionamiento por acción (action chunking) en tres formatos: 10-d en Push-T, 35-d en OCBench y 160-d en el robot bimanual YOR.
- Condicionamiento nulo aprendido: permite modelar la distribución marginal sin acción, útil para comparar la contribución de la acción en la predicción.
- Manejo de historial temporal de hasta 32 pasos, con RoPE sobre el índice temporal en la etapa B y variante sin RoPE (NoPE) para ablación.
- Horizontes de predicción configurables: H=1, H=5, H=8 y H=16 entrenados explícitamente; H=32 no se ejecutó por falta de episodios suficientemente largos (solo 2.727 de 18.685).
- Integración con codificadores congelados heterogéneos: LeWM (Push-T) y DINOv3 ViT-S/16 y ViT-L/16 (OCBench y robot real).
- Soporte de propiocepción del efector final parametrizada como rotación 6D más xyz y comandos de pinza.
- No soporta tool calling, function calling, agentes basados en lenguaje, generación de texto, código, matemáticas ni visión entendida como VLM.

## Casos de uso

- Planificación de control robótico por muestreo: el modelo predice la distribución de latentes futuros bajo distintos chunks de acción, lo que permite evaluar candidatos de acción en el espacio latente antes de ejecutar el mejor en el robot real, evitando despliegues costosos en hardware.
- Modelado de dinámica en Push-T para investigación en model-based RL: con H=5 y condicionamiento por acción alcanza un error de posición de bloque de 4,69 px y 1,84° en el paso H, suficiente para entrenar políticas en el simulador sin interacción real.
- Benchmarking de manipulaciones en OCBench: los checkpoints por tarea (block-single, hanoi-single, block-double, chamber-easy) permiten evaluar planificadores sobre cuatro tareas con 1.000 episodios cada una y comparar variantes de horizonte e historial.
- Predicción de trayectorias bimanuales en el robot YOR: con latentes DINOv3 ViT-L/16 y acciones de 160 dimensiones a 4 fps, el modelo puede usarse como rollout interno para detectar desviaciones antes de que ocurran y activar correcciones.
- Ablación de componentes arquitectónicos: la familia incluye variantes con y sin historial, con y sin acciones pasadas, con RoPE y sin RoPE (NoPE), lo que la hace útil como banco de pruebas reproducible para estudiar qué aporta cada pieza en un world model latente.
- Filtrado y aumento de datos de demostraciones: dado que predice latentes futuros condicionados por acción, puede generar rollouts sintéticos sobre los datasets ICL, Oopsie o Sofia's-world para aumentar la cobertura de estados durante el entrenamiento de políticas downstream.
- Detección de anomalías en ejecución: comparar el latente predicho con el observado en el siguiente paso permite puntuar la sorpresa y disparar paradas de seguridad en el robot bimanual.

## Benchmarks y rendimiento

Resultados publicados en la model card para Push-T (métricas sobre ventanas de validación en los pasos 1 y H; MSE latente, error del probe de posición de bloque en px y ángulo en grados en el paso H, y NLL en nats/dim con 64 pasos de ODE):

| Run | Cond | Historial | H | MSE @1 | MSE @H | Bloque px @H | Ángulo ° @H | NLL |
|---|---|---|---|---|---|---|---|---|
| A_flow_action_s0 | acción | 1 | 5 | 0,0095 | 0,0580 | 4,69 | 1,84 | -1,996 |
| A_flow_none_s0 | ninguna | 1 | 5 | 0,0518 | 0,2804 | 8,51 | 3,65 | -1,839 |
| H_flow_action_H1_s0 | acción | 1 | 1 | 0,0066 | 0,0066 | 2,50 | 0,89 | -2,261 |
| H_flow_action_H8_s0 | acción | 1 | 8 | 0,0124 | 0,1590 | 7,17 | 2,85 | -1,980 |
| H_flow_action_H16_s0 | acción | 1 | 16 | 0,0149 | 0,3953 | 9,89 | 4,03 | -2,060 |
| H_flow_none_H8_s0 | ninguna | 1 | 8 | 0,0598 | 0,4343 | 12,01 | 4,86 | -1,788 |
| B_flow_action_h1_s0 | acción | 1 | 5 | 0,0092 | 0,0616 | 4,42 | 1,85 | -2,072 |
| B_flow_action_h32_s0 | acción | 32 | 5 | 0,0111 | 0,0745 | 4,56 | 1,90 | -2,061 |
| B_flow_action_h12_pa_s0 | acción + acciones pasadas | 12 | 5 | 0,0093 | 0,0567 | 4,18 | 1,73 | -2,071 |
| NOPE_flow_action_h12_pa_s0 | acción + acciones pasadas, sin RoPE | 12 | 5 | 0,0101 | 0,0620 | 4,39 | 1,82 | -2,028 |

Lectura de los datos: el condicionamiento por acción reduce el MSE @H aproximadamente un factor de 4,8 frente a la acción nula (0,0580 vs 0,2804 con H=5); añadir acciones pasadas mejora ligeramente (0,0567 con h12_pa frente a 0,0616 con h1); eliminar el RoPE del historial degrada el resultado (0,0620 en NoPE frente a 0,0567 con RoPE). El horizonte H=16 degrada el error de posición a 9,89 px. No hay benchmarks de OCBench ni del robot real en la información disponible (la model card se corta en esa sección).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 3,4 GB e incluye muchos checkpoints; un único checkpoint es una fracción de ese tamaño, pero el autor no publica el recuento de parámetros por run.
- GPU recomendadas: no disponibles. Por el tamaño del repo y el uso de DINOv3 ViT-L/16 en el run de robot real, se requiere al menos una GPU con memoria suficiente para el codificador congelado y el predictor; una RTX 4090 o A100 son opciones razonables, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumidor? Probablemente sí para los runs de Push-T y OCBench (codificadores ViT-S/16 y LeWM), pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el autor proporciona `load.py` (requiere torch, safetensors y einops) y el código en `code/lmis` y `code/lmis_stageB`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMIS_premature_FlowJEPA | Flow-JEPA latente, action-conditioned | no disponible | H=1 a 16; historial hasta 32 | MIT | Hugging Face |
| Flow-JEPA (Lucas Maes, MIT) | Flow-JEPA original | no disponible | no disponible | no disponible | código en `third_party/Flow-JEPA` |
| LMIS_premature_Dreamer | World model estilo Dreamer | no disponible | no disponible | MIT (presumible, mismo autor) | Hugging Face |
| DINOv3 ViT-S/16 y ViT-L/16 | Codificadores visuales congelados usados como encoder | no disponible | no aplica | no disponible | no disponible |

La comparación con Dreamer y con el Flow-JEPA original es la más pertinente: el autor indica explícitamente que los modelos Dreamer-style están en el repo hermano y que esta familia queda superada por los modelos posteriores basados en tokenizador del propio LMIS. No se dispone de cifras de parámetros ni de benchmarks cruzados entre estas alternativas.

## Limitaciones y advertencias

- El autor califica la familia como "prematura" y superada por modelos posteriores de LMIS basados en tokenizador; no debe tratarse como el estado del arte del proyecto.
- Publicada "tal como se entrenó": sin reentrenamiento ni limpieza, lo que implica posibles inconsistencias entre runs y ausencia de garantías de reproducibilidad más allá de la recarga estricta con `load.py`.
- No es un modelo de lenguaje: no genera texto, código ni razona en lenguaje natural; cualquier uso como VLM o LLM es inadecuado.
- El horizonte H=32 no se entrenó por falta de episodios suficientemente largos (solo 2.727 de 18.685), lo que limita la predicción a largo plazo.
- El error de posición crece con el horizonte (2,50 px con H=1 frente a 9,89 px con H=16 en Push-T), por lo que los rollouts largos acumulan deriva.
- El condicionamiento nulo pierde aproximadamente un factor de 4,8 en MSE @H frente al condicionamiento por acción, de modo que el modelo no es útil para planificación sin acciones.
- Depende de codificadores congelados concretos (LeWM, DINOv3 ViT-S/16, DINOv3 ViT-L/16); cambiar de encoder invalida los pesos.
- No hay métricas publicadas de OCBench ni del robot real en la información disponible, ni cifras de sesgo, alucinación o robustez fuera de distribución.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia de los codificadores DINOv3 y LeWM por separado antes de producción.
- El repositorio incluye pesos sin estado del optimizador, lo que impide reanudar el entrenamiento desde estos checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/Hannibal52Barca/LMIS_premature_FlowJEPA
- Repo hermano Dreamer: https://huggingface.co/Hannibal52Barca/LMIS_premature_Dreamer
- OCBench (dataset y benchmark): https://github.com/seohongpark/ocbench
- Flow-JEPA (implementación de referencia citada, `code/*/third_party/Flow-JEPA/module.py`): no disponible como enlace directo en la información proporcionada
