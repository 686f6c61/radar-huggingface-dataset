# huiwon/vwam_robodojo_c1_hist2_vlmviews_ego_c3init_fmax04_full_b64_60k

## Resumen

VWAM (Video World-Action Model) es un modelo de difusión de vídeo orientado a robótica que combina un backbone de vídeo de tipo Qwen3-VL con un ActionDiT que genera acciones motoras condicionadas por el contexto visual. Lo desarrolla el usuario `huiwon` y se publica bajo el paraguas del proyecto RLDX-2-VWAM, con un esquema de entrenamiento fechado en noviembre de 2026 sobre el conjunto de datos RoboDojo. El modelo resuelve el problema de aprender políticas de acción a partir de vídeo y observaciones multimodales, empleando una arquitectura DeepStack en la que el backbone de vídeo actúa como codificador hasta la capa 21.

La innovación principal es el acoplamiento entre el flujo de generación de vídeo y el flujo de acción: las salidas de las capas 6, 11, 16 y 21 del backbone se inyectan como filas de contexto dentro del ActionDiT, que consta de 30 bloques y cuyas filas de acción leen las claves y valores generados por esos bloques. Se añaden dos latentes de historial limpio (History 2) y se aplica autodestilación FRED sobre la capa 21. El resultado es un modelo de 98,6 GB de pesos que se distribuye únicamente como checkpoint final de entrenamiento, sin estados del optimizador.

Es relevante ahora porque representa una de las primeras implementaciones públicas de un world-action model que unifica difusión de vídeo y predicción de acciones con inyección multi-nivel de contexto, un patrón que está ganando tracción en robótica de manipulación. No obstante, su naturaleza de checkpoint de investigación, la licencia restrictiva y la ausencia de documentación de inferencia lo sitúan como material para investigadores, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: backbone de vídeo Qwen3-VL (encoder hasta capa 21) + ActionDiT de 30 bloques con inyección DeepStack multi-nivel |
| Parametros totales | no disponible (repo de 98,6 GB; merger de 83,9 M de parámetros por nivel) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (contexto de acción de 160 tokens para los dos latentes ruidosos del horizonte) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (restrictiva, sin términos comerciales explícitos) |
| Formato de pesos | torch DistributedCheckpoint (4 ranks); carpetas `model/` (net + net_ema), `scheduler/`, `trainer/` |

## Arquitectura y entrenamiento

El modelo sigue un diseño DeepStack inspirado en Qwen3-VL. El backbone de vídeo, hasta la capa 21, funciona como codificador: la salida del flujo de generación de la capa 21 se convierte en filas de contexto dentro del ActionDiT (filas limpias en t=0 sobre los position ids del backbone). Las salidas de las capas 6, 11 y 16 se suman a esas filas tras los bloques 0, 1 y 2 respectivamente. Las filas recorren los mismos 30 bloques y solo se atienden entre sí; las filas de acción del bloque j leen las claves y valores que ese bloque genera a partir de ellas, manteniendo las K/V de texto de la capa j del backbone. Los niveles están desacoplados, de modo que la pérdida de acción no propaga gradiente al backbone.

Sobre la receta de release se añaden dos latentes de historial limpio (History 2) delante del clip, autodestilación FRED en su forma de dos pasadas solo sobre la capa 21, y filas de contexto de los dos latentes ruidosos del horizonte de acción únicamente (160 tokens, con `deepstack_skip_latents: 3`). El merger emplea un patch merger de Qwen3-VL por nivel (LayerNorm, Linear, GELU, Linear, sin fusión de tokens) con 83,9 M de parámetros. El entrenamiento se realizó en 4 GPU H200 con batch global de 64 (16 clips por rango) durante 60 000 iteraciones. No se documenta el volumen de tokens ni la composición del dataset más allá de RoboDojo.

## Capacidades

- Generación de acciones motoras condicionadas por vídeo y observaciones multimodales (pipeline `robotics`).
- Modelado de mundo: difusión de vídeo como representación intermedia para la predicción de acciones.
- Condicionamiento por historial: dos latentes de historial limpio permiten usar contexto temporal previo al clip.
- Razonamiento multi-paso implícito vía los 30 bloques del ActionDiT y la inyección multi-nivel del backbone.
- Procesamiento de vistas VLM y ego (según el nombre del checkpoint: `vlmviews_ego`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte multilingüe.
- No se documenta modo de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en world-action models: servir como referencia reproducible para estudiar la inyección DeepStack entre un backbone de vídeo y un ActionDiT, usando el código de la rama `huiwon/20261120` y el config resuelto incluido.
- Manipulación robótica en simulación: evaluar políticas de acción sobre entornos RoboDojo con el checkpoint final, siguiendo el modo de servicio `C3_VIDEO_THEN_ACTION=2:10` y los dos latentes de historial del cliente.
- Estudio de autodestilación FRED: el checkpoint permite analizar el efecto de la autodestilación en dos pasadas sobre la capa 21 en tareas de predicción de acción.
- Ablación de contexto de historial: comparar el rendimiento con y sin los dos latentes de historial limpio para medir su contribución en tareas de horizonte corto.
- Reentrenamiento y ajuste fino: el árbol `checkpoints/` con `scheduler/` y `trainer/` permite reanudar el entrenamiento apuntando la raíz de salida del launcher a ese directorio.
- Evaluación de mergers multimodales: el merger de 83,9 M de parámetros por nivel puede aislarse para estudiar la fusión de características visuales y de texto en el flujo de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo de 98,6 GB sugiere que el checkpoint completo no cabe en GPU de consumo sin cuantización, que no está documentada.
- GPU de entrenamiento: 4 x H200 (según la model card).
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint se requiere hardware de centro de datos (H100/H200 o A100 de 80 GB en configuraciones multi-GPU).
- ¿Cabe en GPU de consumo? No disponible; sin cuantizaciones publicadas, improbable en RTX 4090 (24 GB) o similares.
- Opciones de despliegue: el código de la rama `huiwon/20261120` con el modo `C3_VIDEO_THEN_ACTION=2:10`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoint de investigación: solo se publica el checkpoint final (`iter_000060000`) sin estado del optimizador, lo que limita reanudar el entrenamiento de forma exacta.
- Licencia `other`: no se especifican términos de uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento que permita comparar con alternativas.
- Idiomas no documentados: no se puede asumir soporte multilingüe.
- Dependencia de código específico: la evaluación requiere la rama concreta del repositorio y el config `release_2026_11_fred_robodojo.yaml`; no es un modelo plug-and-play.
- Riesgo de alucinación y sesgos: no documentados; al ser un modelo de acción sobre simulación, la transferencia a entornos reales no está validada.
- Formato de pesos no estándar (DistributedCheckpoint de 4 rangos): complica la carga en frameworks de inferencia convencionales.
- Tamaño de 98,6 GB: inviable en hardware de consumo sin cuantización, que no se proporciona.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_vlmviews_ego_c3init_fmax04_full_b64_60k
- Config de entrenamiento resuelto: `config.yaml` dentro del repo
- Información de lanzamiento: `launch_info.yaml` dentro del repo
- Config de referencia de release: `release_2026_11_fred_robodojo.yaml` (rama `huiwon/20261120`)
- Config de entrenamiento: `vwam/configs/deepstack_fred_robodojo.yaml`
