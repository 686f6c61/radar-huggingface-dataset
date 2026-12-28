# chomeed/mimicgen_square_d0

## Resumen

DVD: Square-D0 es un paquete de artefactos de investigación publicado por el usuario chomeed en Hugging Face asociado al artículo «Online Robot Policy Refinement via Dynamics–Value Decomposition» (ICLR 2027). El repositorio no contiene un modelo de lenguaje, sino el conjunto completo de pesos y datos de una tarea concreta de robótica de manipulación (Square-D0 del benchmark MimicGen): demonstraciones, una política base de imitación, rollouts, un modelo de dinámica, un modelo de valor y políticas refinadas mediante aprendizaje por refuerzo online.

El método DVD refina una política de imitación congelada con RL online sin emplear una función Q. En su lugar, puntúa un bloque de acciones prediciendo el estado latente siguiente con un modelo de dinámica y evaluándolo con un modelo de valor. El modelo de dinámica es un Transformer que opera sobre características de parche congeladas de DINOv2-S/14 de dos cámaras; la política base es un DiT multi-tarea de flow-matching que propone bloques de 8 acciones.

El interés del repositorio es reproducibilidad: agrupa en 15,1 GB todos los componentes necesarios para replicar los resultados principales con DICE-RL+DVD y DSRL+DVD, incluyendo un RoboMeter-4B ajustado con LoRA para etiquetar el progreso de cada frame de rollout.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política base: DiT multi-tarea con flow-matching (bloques de 8 acciones). Modelo de dinámica: Transformer sobre características de parche de DINOv2-S/14. Modelo de valor: ensamble de 3 redes con readout de atención de 4 queries por cámara |
| Parametros totales | No disponible (pesos distribuidos en varios componentes; RoboMeter-4B es el mayor con aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (toma secuencias de observaciones de 2 cámaras de 224×224 a 20 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Safetensors en carpetas LeRobot `pretrained_model`, ficheros `.pt` para dinámica, valor y políticas DICE-RL, `.zip` + `_svg.pt` para DSRL, LoRA y modelo fusionado para RoboMeter |

Desglose de tamaño por componente:

| Carpeta | Contenido | Formato | Tamano |
|---|---|---|---|
| `demos/` | 1.000 demonstraciones, 153.477 frames a 20 Hz, dos cámaras de 224×224 | LeRobot dataset v3.0 | 0,71 GB |
| `base_policy/` | Política de flow-matching congelada, entrenada 40k pasos por imitación | Carpeta `pretrained_model` de LeRobot | 1,00 GB |
| `rollouts/` | 100 episodios exitosos y 100 fallidos de la política base | Dos datasets LeRobot v3.0 | 0,23 GB |
| `dynamics/` | Modelo de dinámica previo al refinamiento | `.pt` + `.json` | 0,12 GB |
| `value/` | Modelos de valor previos al refinamiento | `weights/`, `mqattn_pool.pt`, `config.json` | 0,03 GB |
| `robometer/` | RoboMeter-4B ajustado con LoRA durante 1.000 pasos | Adaptador LoRA y modelo fusionado | 9,44 GB |
| `refined_policies/` | Políticas tras refinamiento online (por método, evaluador y semilla) | `.pt`, `.zip` + `_svg.pt` | 3,60 GB |

## Arquitectura y entrenamiento

La política base es un DiT multi-tarea entrenado por imitación durante 40.000 pasos sobre las 1.000 demonstraciones de `demos/`. Genera bloques de 8 acciones mediante flow-matching y permanece congelada durante el refinamiento online. El modelo de dinámica es un Transformer que consume características de parche congeladas de DINOv2-S/14 de dos cámaras y, dada un bloque de acciones, predice las características y la propiocepción 8 pasos hacia delante. El modelo de valor es un ensamble de 3 redes con un readout de atención de 4 queries por cámara; existe en dos inicializaciones: `mc_return` (retornos Monte Carlo de los rollouts de la política base, usada en la ablación de inicialización de valor) y `robometer_progress` (etiquetas de progreso de RoboMeter, que es la inicialización empleada en el artículo).

Para obtener las etiquetas de progreso se ajustó RoboMeter-4B con LoRA durante 1.000 pasos sobre la tarea; la variante `failure_cut` recorta los rollouts fallidos en el punto en que el fallo se vuelve irreversible antes del ajuste fino. En los configs de los resultados principales, tanto DICE-RL+DVD como DSRL+DVD cargan el modelo de dinámica `wm_dinov2s14_ph_conv_150k_cont150k`, el modelo de valor `robometer_progress` y el RoboMeter `failure_cut`. El modelo `wm_dinov2s14_ph_conv_150k` es el estado previo al entrenamiento continuado y ningún run del artículo lo carga. Los baselines Direct-Q usan solo la política base. Las políticas refinadas se identifican por `<metodo>_<evaluador>/seed<N>/`; `dvd` es el evaluador propio y `q` el baseline Direct-Q. Las semillas 43 y 44 son los checkpoints a 600k pasos de entorno (el paso reportado en el artículo) y la semilla 45 se entrenó hasta 1M pasos conservando solo ese checkpoint.

## Capacidades

- Predicción de dinámica: dado un bloque de acciones, predice características visuales y propiocepción 8 pasos hacia delante.
- Evaluación de bloques de acciones mediante modelo de valor entrenado sobre etiquetas de progreso de tarea o retornos Monte Carlo.
- Propuesta de bloques de acciones de 8 pasos con una política DiT de flow-matching.
- Refinamiento de políticas online con RL sin función Q (DICE-RL+DVD y DSRL+DVD).
- Etiquetado de progreso de tarea por frame mediante RoboMeter-4B ajustado con LoRA.
- Datos de manipulación robótica en formato LeRobot v3.0 con dos vistas de cámara a 20 Hz.
- No soporta generación de texto, visión general, tool calling ni capacidades multilingües: es un conjunto de modelos específicos para una tarea de robótica.

## Casos de uso

- Reproducción del artículo: descargar el repositorio con `bash scripts/fetch_assets.sh --task square_d0 --with refined` y ejecutar los scripts del repositorio de código para repetir los resultados de DICE-RL+DVD y DSRL+DVD con las semillas 43, 44 y 45.
- Refinamiento de una política de imitación existente en una tarea de manipulación: usar `base_policy/` como política congelada y entrenar un nuevo modelo de dinámica y de valor sobre rollouts propios, sustituyendo la dependencia de una función Q.
- Aprendizaje de modelos de dinámica en espacio latente: entrenar el Transformer predictor sobre características de DINOv2-S/14 congeladas a partir de los datasets de `rollouts/` o de rollouts nuevos.
- Etiquetado automático de progreso en trayectorias robóticas: reutilizar el adaptador LoRA de RoboMeter-4B y sus cabezas personalizadas para asignar una puntuación de progreso por frame a nuevos rollouts.
- Estudio de fallos en políticas de imitación: analizar los 100 episodios fallidos de `rollouts/failure/` y la variante `failure_cut` de RoboMeter para caracterizar el punto en que un fallo se vuelve irreversible.
- Línea base para comparar métodos de RL offline/online en robótica: los checkpoints de `refined_policies/` con evaluadores `dvd` y `q` sirven como referencia frente a Direct-Q y frente a otras variantes de DICE-RL y DSRL.
- Investigación sobre evaluación con modelos de valor basados en progreso: comparar la inicialización `robometer_progress` frente a `mc_return` usando la ablación descrita en el artículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de tasas de éxito ni métricas numéricas de los métodos; solo remite al artículo ICLR 2027 y a los checkpoints reportados a 600k pasos de entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el componente mayor (RoboMeter-4B fusionado) implica del orden de 8 GB en precisión de 16 bits y aproximadamente 16 GB en fp32, si bien no se especifica la precisión de los pesos distribuidos.
- GPU recomendadas: no disponible. No se indica hardware de entrenamiento ni de inferencia.
- Encaje en GPU de consumo: no disponible. El ajuste de RoboMeter-4B con LoRA es el componente con mayores requisitos, pero no se documentan.
- Opciones de despliegue: el flujo previsto es el repositorio de código `github.com/chomeed/dvd` y la descarga con `huggingface_hub.snapshot_download` o `scripts/fetch_assets.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros conjuntos de modelos de robótica comparables ni métricas que permitan contrastar este repositorio con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no hay una licencia explicitada en la model card ni en los metadatos, por lo que no se puede asumir permiso de uso comercial.
- El repositorio está diseñado para una única tarea (Square-D0 de MimicGen); no es un modelo generalizable sin reentrenamiento.
- El repositorio no incluye buffers de replay ni checkpoints intermedios, de modo que no se puede reanudar el entrenamiento desde estados intermedios del artículo.
- No incluye los encoders congelados DINOv2-S/14 y CLIP ViT-B/16 ni el modelo base RoboMeter-4B, que se obtienen de sus publicaciones originales; sin ellos el repositorio está incompleto.
- Algunos ficheros son interdependientes: las políticas DSRL son un `.zip` y un `_svg.pt` que deben usarse juntos; los nombres de carpeta determinan el método, el evaluador y la semilla.
- La model card advierte de que `wm_dinov2s14_ph_conv_150k` no lo carga ningún run del artículo; usar el fichero equivocado produce resultados no reproducibles.
- El tamaño total (15,1 GB) y el componente RoboMeter (9,44 GB por incluir adaptador y modelo fusionado) implican un coste de almacenamiento y descarga considerable.
- Los idiomas no aplican, pero el repositorio no contiene documentación en castellano, y los enlaces y códigos de descarga dependen de red y de versiones de `huggingface_hub`.
- Fiabilidad de las etiquetas: los modelos de valor se entrenan sobre etiquetas de RoboMeter, por lo que sus errores se propagan al refinamiento online.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/chomeed/mimicgen_square_d0
- Código del artículo: https://github.com/chomeed/dvd
- Colección DVD con el resto de tareas: https://huggingface.co/collections/chomeed/dvd-6acf4093c7708d288bf0c223
- Artículo DVD (ICLR 2027): no disponible (la model card lo menciona sin enlace)
- DINOv2-S/14 y CLIP ViT-B/16: no disponible (se remite a sus publicaciones originales sin enlace)
- RoboMeter-4B: no disponible (se remite a su publicación original sin enlace)
