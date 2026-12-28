# chomeed/mimicgen_hammer_cleanup_d1

## Resumen

Repositorio de artefactos de investigación para la tarea **HammerCleanup-D1** del entorno MimicGen, asociado al artículo *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027. DVD refina una política de imitación congelada mediante aprendizaje por refuerzo en línea: en lugar de una función Q, puntúa un chunk de acciones prediciendo el siguiente estado latente con un modelo de dinámica y evaluándolo con un modelo de valor.

El paquete incluye 1.000 demostraciones (286.847 frames a 20 Hz), una política base de flow matching (DiT multitarea) que propone chunks de 8 acciones, 100 episodios exitosos y 100 fallidos de esa política, los modelos de dinámica y valor previos al refinamiento, un adaptador LoRA de RoboMeter-4B y las políticas refinadas de los distintos métodos y semillas.

Es relevante porque publica conjuntamente datos, pesos y checkpoints suficientes para reproducir el pipeline completo de refinamiento online sobre una tarea robótica concreta, algo poco habitual en código abierto. El repositorio ocupa 16,0 GB y está etiquetado como `reinforcement-learning`, aunque no se declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política base: DiT (flow matching, multi-task) con chunks de 8 acciones; modelo de dinámica: Transformer sobre features de parche congeladas de DINOv2-S/14 de dos cámaras; modelo de valor: ensamblado de 3 redes con readout de atención de 4 queries por cámara; RoboMeter: RoboMeter-4B con LoRA y cabezas personalizadas |
| Parametros totales | no disponible (el repositorio publica tamaños en disco, no recuento de parámetros; RoboMeter-4B es un modelo de 4B como base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las predicciones del modelo de dinámica alcanzan 8 pasos de acción hacia adelante) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en precisión de entrenamiento: `.pt`, `safetensors`, adaptadores LoRA) |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.safetensors`, `.pt` con `.json` de configuración, adaptadores LoRA y datasets LeRobot v3.0 (`*.parquet` y `predictions.parquet`) |

## Arquitectura y entrenamiento

La política base es una **DiT de flow matching multitarea** congelada durante el refinamiento, entrenada por imitación sobre `demos/` durante 35.000 pasos y que emite chunks de 8 acciones. El **modelo de dinámica** es un Transformer predictor que opera sobre features de parche congeladas de DINOv2-S/14 extraídas de dos cámaras (224×224): dado un chunk de acciones, predice las features y la propiocepción 8 pasos en el futuro. El **modelo de valor** es un ensamblado de tres redes con un readout de atención de 4 queries por cámara, inicializado con etiquetas de progreso de RoboMeter.

El flujo de entrenamiento en DVD combina: demostraciones (LeRobot v3.0), rollouts de éxito y fracaso de la política base (100 y 100 episodios), etiquetado de progreso por frame mediante **RoboMeter-4B ajustado con LoRA durante 1.000 pasos** (cabezas personalizadas y modelo fusionado incluidos), y refinamiento online con DICE-RL o DSRL evaluados con DVD frente a la línea base Direct-Q. La variante `failure_cut` recorta los rollouts fallidos en el punto de irreversibilidad previo al ajuste.

## Capacidades

- Control robótico de la tarea HammerCleanup-D1 a partir de observaciones de dos cámaras de 224×224 y propiocepción.
- Predicción de dinámica: anticipación de features visuales y propiocepción a 8 pasos dado un chunk de acciones.
- Estimación de valor sobre estados latentes mediante ensamblado de 3 redes.
- Etiquetado automático de progreso por frame con RoboMeter-4B + LoRA.
- Refinamiento de política online con DICE-RL y DSRL, con checkpoints de 600k y 1M pasos de entorno.
- Evaluación de líneas base Direct-Q (que usan solo la política base).
- No dispone de capacidades de generación de texto, diálogo, tool calling ni multilingüismo: es un conjunto de artefactos de robótica y RL.

## Casos de uso

- **Reproducción del artículo**: usar los configs de cada método (`dicerl_dvd`, `dsrl_dvd`) con los checkpoints de semillas 43 y 44 a 600k pasos para verificar los resultados reportados en DVD.
- **Investigación en refinamiento online de políticas**: partir de `base_policy/` (1,00 GB) y los modelos de `dynamics/` y `value/` para experimentar con nuevas funciones de valor o recompensa sobre una política congelada.
- **Entrenamiento de modelos de dinámica**: los 200 rollouts (éxito y fracaso) permiten entrenar y ajustar predictores de estado latente a 8 pasos sin necesidad de simulación adicional.
- **Investigación en recompensas por progreso**: el adaptador RoboMeter-4B y las predicciones por frame (`predictions.parquet`) sirven para estudiar la calidad del etiquetado de progreso y su efecto en la inicialización del modelo de valor.
- **Ablaciones de inicialización del crítico**: comparar la inicialización `mc_return` frente a `robometer_progress` para medir el impacto en el refinamiento.
- **Integración en un pipeline de simulación robótica**: usar los datasets LeRobot v3.0 (`demos/`, 286.847 frames a 20 Hz) como benchmark offline para nuevos métodos de imitación.
- **Evaluación de líneas base**: reproducir las políticas Direct-Q incluidos en `refined_policies/` como referencia de que la mejora proviene de DVD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los pasos de entrenamiento (35.000 pasos de imitación para la política base; 600k y 1M pasos de entorno para los checkpoints refinados) y la existencia de 100 episodios exitosos y 100 fallidos, pero no reporta tasas de éxito ni métricas numéricas por método.

## Requisitos de hardware

- **Inferencia de la política base**: el paquete completo de política base ocupa 1,00 GB; el modelo de dinámica 0,12 GB y el de valor 0,03 GB, por lo que el refinamiento y la inferencia caben holgadamente en una GPU de consumo (por ejemplo, RTX 4090 o RTX 3090) con la política cargada en memoria.
- **Conjunto completo en disco**: 16,0 GB; el componente más pesado es `robometer/` (9,44 GB), porque incluye el modelo fusionado junto al adaptador.
- **RoboMeter-4B**: al ser un modelo base de 4B, el ajuste LoRA y la inferencia de etiquetado requieren una GPU de clase A100 o H100 para funcionar con comodidad; una RTX 4090 de 24 GB puede cargarlo en precisión reducida, aunque no se publican cifras de VRAM exacta.
- **GPU recomendadas**: A100/H100 para el flujo de entrenamiento del modelo de dinámica y RoboMeter; RTX 3090/4090 para inferencia de la política y del modelo de valor.
- **Opciones de despliegue**: el repositorio no publica configuraciones para vLLM, llama.cpp, Ollama ni TGI; el código y las instrucciones están en `github.com/chomeed/dvd`, con descarga mediante `snapshot_download` (patrones como `base_policy/*`) o el script `scripts/fetch_assets.sh --task hammer_cleanup_d1 --with refined`.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Descripcion | Tamano en repositorio | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chomeed/mimicgen_hammer_cleanup_d1 | Tarea HammerCleanup-D1 de DVD (política DiT + dinámica + valor + RoboMeter LoRA + políticas refinadas) | 16,0 GB | no disponible | no disponible | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| Otras tareas de la colección DVD (`chomeed/dvd-*`) | Mismo pipeline aplicado a otras tareas MimicGen | no disponible | no disponible | no disponible | colección pública en Hugging Face |
| Modelos comparables de robótica con RL offline | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia no declarada**: el repositorio no indica licencia, por lo que el uso comercial de los pesos, datos y checkpoints queda sin autorización explícita.
- **Sin datos de idioma ni de modelos de lenguaje**: no es un modelo de texto; cualquier uso fuera del control robótico descrito no está respaldado por la documentación.
- **Ausencia de métricas publicadas en el repositorio**: no se reportan tasas de éxito ni resultados de benchmarks; cualquier afirmación de rendimiento requiere consultar el artículo ICLR 2027.
- **Artefactos ausentes**: no se publican replay buffers ni checkpoints intermedios; los encoders congelados DINOv2-S/14 y CLIP ViT-B/16, así como el modelo base RoboMeter-4B, deben obtenerse de sus lanzamientos originales y pueden arrastrar sus propias licencias.
- **Alcance de tarea único**: todos los datos, modelos de valor y modelos de dinámica están específicos de HammerCleanup-D1; no hay evidencia de generalización a otras tareas.
- **Coste de almacenamiento y descarga**: 16,0 GB, con `robometer/` duplicando el modelo fusionado y el adaptador (9,44 GB).
- **Reproducción dependiente de código externo**: la carga de los pesos y la ubicación de cada parte dependen de las rutas esperadas por `github.com/chomeed/dvd`.
- **Riesgo de alucinación**: no aplica en el sentido de texto generado, pero los modelos de dinámica y valor pueden producir predicciones erróneas de estado o progreso, lo que puede degradar el refinamiento si se usan sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/mimicgen_hammer_cleanup_d1
- Código del proyecto DVD: https://github.com/chomeed/dvd
- Colección DVD (otras tareas): https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
- Artículo asociado: *Online Robot Policy Refinement via Dynamics–Value Decomposition* (DVD), ICLR 2027; no se proporciona enlace directo.
