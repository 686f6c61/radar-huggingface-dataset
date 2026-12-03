# Hannibal52Barca/LMIS_premature_Dreamer

## Resumen

LMIS_premature_Dreamer es una colección de modelos del mundo (world models) latentes de estilo Dreamer 4, publicados por el autor Hannibal52Barca bajo el paraguas del proyecto LMIS (Learned Model Implicit Search). Estos modelos no generan texto ni código: predicen latentes futuros de un codificador congelado a partir de observaciones y acciones, lo que los sitúa en el ámbito de la robótica y el control predictivo basado en aprendizaje. Se entrenaron entre octubre y noviembre de 2026 y se publican tal cual, sin reentrenamiento ni limpieza posterior, como versiones preliminares superadas por los modelos posteriores basados en tokenizador del mismo proyecto.

La arquitectura es un transformer decoder-only denominado `DreamerChunkPredictor`, con atención bloque-causal sobre el historial y bidireccional dentro del bloque predicho. Cada paso temporal se representa como un bloque de tokens de ruido, acción y latente. El entrenamiento emplea la técnica de shortcut forcing de Dreamer 4 con predicción x y k_max 8, y la inferencia muestrea en 4 pasos. El repositorio ocupa 2,6 GB y contiene múltiples checkpoints organizados por banco de pruebas: Push-T, OCBench y un robot real bimanual YOR.

El modelo resulta relevante para investigadores en model-based reinforcement learning y robótica que quieran reproducir o comparar dinámicas latentes con entrenamiento por difusión de atajos. Su licencia MIT y la inclusión del código de carga (`load.py`) y del código LMIS facilitan la experimentación, aunque su carácter preliminar y la ausencia de benchmarks estandarizados limitan su uso en producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`DreamerChunkPredictor`), atención bloque-causal con factorización espacio-tiempo en OCBench y robot real |
| Parametros totales | no disponible (varía por checkpoint; el repo incluye múltiples runs) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible explícitamente; historial configurable de 1 a 32 pasos en Push-T, h=1 en OCBench y robot real |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de dinámica latente, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos únicamente, sin estado del optimizador) |

## Arquitectura y entrenamiento

El núcleo es un transformer decoder-only que opera sobre bloques temporales. Cada timestep se compone de un token de ruido, un token de acción y uno o varios tokens latentes. La atención es bloque-causal sobre el historial y bidireccional dentro del chunk que se predice. En OCBench y en el robot real, la atención se factoriza siguiendo la sección 3.4 de Dreamer 4: capas solo espaciales dentro de un bloque temporal y una capa solo temporal cada cuatro capas, con RoPE sobre el índice de timestep y logits con soft-cap. El entrenamiento usa shortcut forcing con predicción x y k_max 8, y el muestreo se realiza en 4 pasos de ODE.

Los datos varían por banco de pruebas. Push-T usa latentes de 192 dimensiones del codificador LeWM Push-T, un token por frame, paso de 5 steps de entorno y acciones de 10 dimensiones. OCBench usa DINOv3 ViT-S/16 de cámara frontal con rejilla completa de 14x14 parches (384 dimensiones) más propiocepción de efector final de 7 dimensiones, paso de 0,1 s y acciones de 35 dimensiones; se entrenó con 1.000 episodios por tarea (block-single-task1, hanoi-single-task1, block-double-task1 y chamber-easy-task2). El robot real usa DINOv3 ViT-L/16 de cámara de cabeza con rejilla completa (1024 dimensiones) más propiocepción de 20 dimensiones, paso de 0,25 s (4 fps) y acciones de 160 dimensiones, combinando los datasets ICL, ICL-demo, Oopsie y Sofia's-world del robot bimanual YOR. El estado del efector final se parametriza como rotación 6D más xyz por brazo y dos comandos de pinza.

## Capacidades

- Predicción de latentes futuros de un codificador congelado a partir de observaciones y acciones, en horizontes de 1 a 16 pasos en Push-T.
- Condicionamiento por acción explícito, con opción de acción nula aprendida ("none") para modelar dinámica sin control.
- Soporte de historial variable (h de 1 a 32 pasos) y de acciones pasadas a través del codificador de acciones.
- Modelado de dinámica espacio-temporal con rejillas completas de parches en OCBench y robot real.
- Muestreo por difusión de atajos en 4 pasos, lo que reduce el coste de inferencia frente a esquemas de muchos pasos.
- No soporta generación de texto, código, matemáticas, visión general, tool calling ni razonamiento multi-paso lingüístico.
- No dispone de capacidades multilingües ni de modo de pensamiento.

## Casos de uso

- Planificación en robótica de manipulación: el modelo predice latentes futuros condicionados por acciones, lo que permite evaluar trayectorias candidatas antes de ejecutarlas en el robot YOR o en entornos tipo Push-T.
- Simulación de dinámica para entrenamiento de políticas: al actuar como modelo del mundo latente, puede sustituir o complementar al simulador físico en bucles de model-based RL, reduciendo el coste de interacción real.
- Evaluación de controladores en OCBench: con pasos de 0,1 s y acciones de 35 dimensiones, sirve para comparar políticas sobre las cuatro tareas de manipulación incluidas en el dataset.
- Investigación en difusión de atajos: los checkpoints permiten reproducir y analizar el efecto de k_max y del número de pasos de muestreo en la calidad de la predicción latente.
- Estudio de representaciones congeladas: al predecir latentes de DINOv3 o de LeWM, el modelo facilita analizar qué información dinámica capturan esos codificadores.
- Prototipado de control predictivo en laboratorio: con licencia MIT y código de carga incluido, un equipo puede integrar el modelo en un pipeline de investigación sin fricción legal.
- Análisis de sensibilidad a la historia y a las acciones pasadas: los runs B con h de 1 a 32 permiten estudiar cuánto historial necesita la dinámica latente para tareas de contacto.

## Benchmarks y rendimiento

Los resultados publicados son métricas internas de validación sobre Push-T (MSE latente, error de posición del bloque en píxeles, error de ángulo en grados y NLL en nats/dim con 8 pasos de ODE). No son comparables con benchmarks estándar de NLP.

| Run | Cond | Historial | H | MSE @1 | MSE @H | Bloque px @H | Ángulo ° @H | NLL |
|---|---|---|---|---|---|---|---|---|
| `A_dreamer_action_s0` | acción | 1 | 5 | 0,0573 | 0,2204 | 9,93 | 4,09 | -0,991 |
| `A_dreamer_none_s0` | ninguna | 1 | 5 | 0,1343 | 0,4908 | 15,86 | 7,03 | -0,915 |
| `H_dreamer_action_H1_s0` | acción | 1 | 1 | 0,0580 | 0,0580 | 5,71 | 2,28 | -0,892 |
| `H_dreamer_action_H8_s0` | acción | 1 | 8 | 0,0544 | 0,3547 | 11,28 | 4,29 | -1,051 |
| `H_dreamer_action_H16_s0` | acción | 1 | 16 | 0,0598 | 0,5758 | 13,02 | 5,19 | -1,093 |
| `B_dreamer_action_h1_s0` | acción | 1 | 5 | 0,0545 | 0,2089 | 9,79 | 3,66 | -1,007 |
| `B_dreamer_action_h12_s0` | acción | 12 | 5 | 0,0429 | 0,1870 | 6,93 | 2,84 | -1,076 |
| `B_dreamer_action_h32_s0` | acción | 32 | 5 | 0,0466 | 0,1962 | 7,25 | 3,00 | -1,075 |
| `B_dreamer_action_h12_pa_s0` | acción + acciones pasadas | 12 | 5 | 0,0354 | 0,1616 | 6,14 | 2,59 | -1,085 |
| `B_dreamer_action_h32_pa_s0` | acción + acciones pasadas | 32 | 5 | 0,0354 | 0,1687 | 6,60 | 2,51 | -1,082 |

Los mejores resultados en Push-T se obtienen con historial de 12 pasos y acciones pasadas (MSE @H de 0,1616, error de bloque de 6,14 px y 2,59°). Para OCBench y robot real la model card describe métricas de MSE latente y error de posición del efector final en cm, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 2,6 GB e incluye varios checkpoints; un checkpoint individual en fp32 podría ocupar varios cientos de MB, pero no se especifica el número de parámetros por run.
- GPU recomendadas: no disponible. Por el tamaño del repo y la naturaleza de los latentes (hasta 1024 dimensiones con rejilla completa), se requiere una GPU con memoria suficiente para el codificador congelado y el transformer, pero no se dan cifras.
- Cabe en GPU de consumo: no disponible con certeza; probablemente sí para los checkpoints de Push-T y OCBench, pero no hay datos publicados.
- Opciones de despliegue: el autor proporciona `load.py` que requiere torch, safetensors y einops. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El muestreo se realiza en 4 pasos de ODE, lo que sugiere una latencia baja en comparación con esquemas de decenas de pasos, pero no hay mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LMIS_premature_Dreamer | World model latente Dreamer 4 | no disponible | historial 1-32 pasos | MIT | Hugging Face |
| LMIS_premature_FlowJEPA | World model estilo Flow-JEPA | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| Dreamer 4 (referencia) | World model latente | no disponible | no disponible | no disponible | paper |

La comparación con Dreamer 4 original se basa en que este modelo adopta su arquitectura y su esquema de shortcut forcing, pero no se dispone de métricas comparables publicadas. El modelo hermano Flow-JEPA usa NLL con 64 pasos de ODE, no comparable con los 8 pasos de este modelo. No se conocen otros modelos comparables con datos verificables en la información disponible.

## Limitaciones y advertencias

- Modelo preliminar y superado: el autor indica explícitamente que estos checkpoints son versiones tempranas reemplazadas por los modelos basados en tokenizador del proyecto LMIS.
- Sin benchmarks estándar: las métricas son internas de validación sobre Push-T y no permiten comparación directa con otros world models.
- Dependencia de codificadores congelados: el rendimiento está acotado por la calidad de los latentes de LeWM y DINOv3; un cambio de codificador invalida los pesos.
- Riesgo de alucinación de dinámica: al ser un modelo generativo de latentes, puede producir predicciones plausibles pero físicamente incorrectas, especialmente en horizontes largos (el MSE @H crece de forma marcada con H).
- Sesgos de dataset: los datos de OCBench y del robot YOR cubren tareas y entornos concretos; la generalización a otras morfologías o cámaras no está demostrada.
- Sin soporte lingüístico ni multilingüe: no es aplicable a tareas de texto, código o visión general.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías y el estado preliminar desaconseja producción sin validación propia.
- Caveat de producción: no se proporcionan cifras de latencia, VRAM ni throughput, por lo que el dimensionamiento debe hacerse empíricamente.

## Enlaces

- [Hugging Face: Hannibal52Barca/LMIS_premature_Dreamer](https://huggingface.co/Hannibal52Barca/LMIS_premature_Dreamer)
- [Hugging Face: Hannibal52Barca/LMIS_premature_FlowJEPA](https://huggingface.co/Hannibal52Barca/LMIS_premature_FlowJEPA)
- [OCBench (repositorio)](https://github.com/seohongpark/ocbench)
