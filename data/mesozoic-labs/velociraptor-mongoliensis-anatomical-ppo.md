# mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo

## Resumen

Velociraptor mongoliensis · Anatomical PPO es una política de aprendizaje por refuerzo (RL) entrenada con Stable-Baselines3 2.9.0 y Python 3.12.16 por mesozoic-labs. No es un modelo de lenguaje: es un controlador entrenado para una simulación física de un velociraptor con anatomía ("plant" de física r7, interfaz de política r17, visual r8). Su tarea registrada, denominada "Hold", consiste en intentar mantenerse de pie en el sitio.

El artefacto publicado incluye dos semillas de entrenamiento (42 y 60), ambas con resultado 40/40 en el test original de orientaciones (heading tests), y archivos de política (`model.zip`) más normalización de observaciones (`vecnormalize.pkl`). La documentación indica que la semilla 42 termina a 1,40 cm de su posición inicial, alcanza una altura de raíz final de 0,442 m y agota el límite de tiempo de la simulación a los 10,00 s.

Es relevante como ejemplo de publicación reproducible de políticas RL: el autor etiqueta el estado como "Preview" sin certificación actual y ofrece manifiesto con checksums SHA-256, configuraciones de etapa y trazas de evaluación por episodio. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política PPO de Stable-Baselines3 (red neuronal; topología concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; episodio de simulación de 10,00 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ZIP de Stable-Baselines3 (`model.zip`) y `vecnormalize.pkl` (pickle) |
| Libreria | stable-baselines3 2.9.0 |
| Pipeline | reinforcement-learning |
| Entorno de simulacion | Physics r7 · Policy interface r17 · Visual r8 |
| Semillas publicadas | 42 y 60 |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es una política de Proximal Policy Optimization (PPO) implementada con Stable-Baselines3 2.9.0 sobre Python 3.12.16. La model card no detalla el número de capas, neuronas, función de activación ni hiperparámetros de PPO; tampoco especifica el número de pasos de entrenamiento ni el presupuesto de cómputo. El código de entrenamiento enlazado corresponde al commit `23a4bf2f` del repositorio de mesozoic-labs.

La política se acompaña de un archivo `vecnormalize.pkl` que debe emparejarse con la misma fila (misma semilla) que el `model.zip`. Para inferencia, la documentación indica congelar la normalización con `training = False` y `norm_reward = False`. El ZIP de la política omite ajustes de máquina y de registro. Los datos de evaluación incluyen configuraciones de etapa, resultados por semilla, episodios seleccionados y paneles de test de orientaciones. No se menciona RLHF, DPO ni datos textuales, ya que no se trata de un modelo de lenguaje.

## Capacidades

- Control de postura en simulación: la tarea "Hold" intenta mantener una posición erguida estática durante hasta 10,00 s.
- Robustez frente a orientaciones: el test original evalúa 40 orientaciones (heading tests) y ambas semillas obtienen 40/40.
- Reproducibilidad por semilla: se publican dos políticas independientes (semillas 42 y 60) con puntuación idéntica en el test original.
- Emparejamiento estricto con entorno: requiere el entorno y la "plant" física del commit de entrenamiento enlazado.
- Registro audiovisual: replay en vídeo (limpio y con dashboard) y JSON de detalles del replay.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión por computador ni tool calling.
- No soporta agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos RL: cargar `model.zip` y `vecnormalize.pkl` de la misma semilla y ejecutar la tarea Hold con la plant física r7 y la interfaz de política r17 para verificar los resultados 40/40 publicados.
- Validación de entornos de simulación: usar la política como referencia base al comprobar que un cambios en la física o en la interfaz degrada o mantiene el rendimiento de una política ya entrenada.
- Estudio de normalización de observaciones: comparar el comportamiento con y sin `vecnormalize.pkl` o con la normalización congelada para entender su efecto en la política.
- Análisis de robustez por orientación: ejecutar el panel de heading tests para medir deriva y altura de raíz en distintas orientaciones iniciales.
- Material docente de RL: ilustrar el ciclo completo de PPO con Stable-Baselines3, incluidos artefactos de evaluación, manifiestos y checksums.
- Integración en pipelines de control biomecánico simulado: emplear la política como controlador de referencia en un bucle de simulación que use exactamente el mismo contrato de observaciones y acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido de MMLU, HumanEval o GSM8K, porque no es un modelo de lenguaje. Los únicos datos de evaluación son los de la tarea Hold:

| Semilla | Test original | Metrica | Valor |
|---|---|---|---|
| 42 | Passed | Orientaciones superadas | 40/40 |
| 60 | Passed | Orientaciones superadas | 40/40 |
| 42 (registro) | Preview | Deriva maxima | 1,40 cm |
| 42 (registro) | Preview | Altura de raiz final | 0,442 m |
| 42 (registro) | Preview | Duracion del episodio | 10,00 s (limite de tiempo) |

El resumen indica que 2 de 2 semillas de entrenamiento superaron el test original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de la política no se publica y el repositorio ocupa 0,0 GB, lo que sugiere un modelo pequeño.
- GPU recomendadas: no disponible; una política PPO de este tipo suele ejecutarse en CPU, pero no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga con Stable-Baselines3 2.9.0 en Python 3.12.16; no se documentan exportaciones a ONNX, TorchScript ni otros formatos.
- Latencia y throughput: no disponibles; la duración del episodio es de 10,00 s de tiempo de simulación, no de tiempo de reloj.
- Advertencia de seguridad: los archivos `model.zip` y `vecnormalize.pkl` usan pickle, por lo que solo deben cargarse desde revisiones de confianza y con un commit completo fijado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada (no se citan otras políticas de RL ni otros modelos de mesozoic-labs). Por tanto, la comparativa no está disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| velociraptor-mongoliensis-anatomical-ppo | no disponible | no disponible | 40/40 heading tests (semillas 42 y 60) | no disponible | Hugging Face, 0 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: la propia model card indica que estas políticas no tienen certificación actual y las etiqueta como "Preview".
- Alcance muy reducido: solo se documenta la tarea Hold (mantenerse de pie); no hay evidencia de locomoción, agarre u otras habilidades.
- Dependencia estricta del entorno: la política solo es válida con la plant física r7, la interfaz de política r17 y la visual r8 del commit de entrenamiento `23a4bf2f`; cualquier cambio puede invalidar el comportamiento.
- Riesgo de deserialización: `model.zip` y `vecnormalize.pkl` emplean pickle; cargar archivos de revisiones no confiables puede ejecutar código arbitrario.
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial y la redistribución quedan sin marco legal explícito.
- Sin idiomas ni texto: no es un modelo de lenguaje, por lo que no aplica evaluación de sesgos lingüísticos ni de alucinación textual.
- Evaluación limitada: los resultados publicados se reducen a 2 semillas y al test de orientaciones; no hay datos de varianza entre episodios más allá de la deriva máxima registrada.
- Checksums: la documentación advierte de que los checksums de los CSV se refieren a los checkpoints originales y que el manifiesto lista tanto los originales como los publicados; conviene verificar ambos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo
- Ficha de la especie en Mesozoic Labs: https://mesozoiclabs.com/animals/velociraptor_mongoliensis?version=anatomical
- Codigo de entrenamiento (commit 23a4bf2f): https://github.com/mesozoic-labs/mesozoic-labs/tree/23a4bf2ffba24a79afe7cee1c5774847e6e88f94
- Manifiesto y checksums SHA-256: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/manifest.json
- Replay destacado: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/replay.mp4
- Politica semilla 42: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/resolve/main/hold/preview/42/model.zip
- VecNormalize semilla 42: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/resolve/main/hold/preview/42/vecnormalize.pkl
- Config semilla 42: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/42/stage_config.json
- Resultados semilla 42: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/42/evaluation.json
- Episodios semilla 42: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/42/evaluation_selected.csv
- Heading tests semilla 42: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/42/hold_heading_panel_selected.csv
- Politica semilla 60: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/resolve/main/hold/preview/60/model.zip
- VecNormalize semilla 60: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/resolve/main/hold/preview/60/vecnormalize.pkl
- Config semilla 60: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/60/stage_config.json
- Resultados semilla 60: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/60/evaluation.json
- Episodios semilla 60: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/60/evaluation_selected.csv
- Heading tests semilla 60: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/preview/60/hold_heading_panel_selected.csv
- Replay details: https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/replay.json
- Video limpio (semilla 42): https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/149d071c4d668dfeb3632dd614ec029f15576a13da7e35168f1789652ed87e27/clean.mp4
- Video dashboard (semilla 42): https://huggingface.co/mesozoic-labs/velociraptor-mongoliensis-anatomical-ppo/blob/main/hold/149d071c4d668dfeb3632dd614ec029f15576a13da7e35168f1789652ed87e27/dashboard.mp4
