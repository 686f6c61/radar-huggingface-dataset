# huiwon/vwam_robodojo_c1_hist2_fred21_deepstack_qwen3vl_c3init_fmax04_full_b64_60k

## Resumen

El modelo `vwam_robodojo_c1_hist2_fred21_deepstack_qwen3vl_c3init_fmax04_full_b64_60k` es un world-action model (VWAM) desarrollado por el usuario huiwon, orientado a robótica y publicado bajo la etiqueta de pipeline `robotics`. Se trata de un ActionDiT (Diffusion Transformer para acciones) construido sobre un backbone de vídeo Qwen3-VL, que combina difusión de vídeo con generación de acciones motrices. La nomenclatura del repositorio codifica la configuración exacta de entrenamiento: historial de 2 latentes, FRED en capa 21, deepstack con merger Qwen3-VL, inicialización C3, factor fmax 0.04, batch global 64 y 60 000 iteraciones.

La innovación principal es la incorporación del esquema DeepStack de Qwen3-VL: el backbone de vídeo actúa como codificador hasta la capa 21, y las salidas de las capas 6, 11, 16 y 21 se inyectan como filas de contexto dentro del ActionDiT, que consta de 30 bloques. Las filas de contexto atienden únicamente entre sí, y las filas de acción de cada bloque leen las claves y valores que dicho bloque genera a partir de ellas. Los niveles están desacoplados, de modo que la pérdida de acción no propaga gradiente al backbone.

El modelo se entrenó sobre el dataset RoboDojo con 4 GPU H200, batch global 64 (16 clips por rango) y 60 000 iteraciones. El repositorio ocupa 95,9 GB e incluye únicamente el checkpoint final en formato DistributedCheckpoint de PyTorch (4 rangos), sin estado del optimizador. Es relevante como ejemplo de integración de modelos visión-lenguaje en pipelines de control robótico mediante difusión de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ActionDiT (Diffusion Transformer) de 30 bloques sobre backbone de vídeo Qwen3-VL con DeepStack |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 160 tokens de filas de contexto (dos latentes ruidosos del horizonte de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | torch DistributedCheckpoint (4 rangos), carpetas `model/` (net + net_ema), `scheduler/`, `trainer/` |

## Arquitectura y entrenamiento

La arquitectura combina un backbone de vídeo Qwen3-VL, que actúa como codificador hasta la capa 21, con un ActionDiT de 30 bloques. El mecanismo DeepStack inyecta las salidas de las capas 6, 11, 16 y 21 como filas de contexto dentro del ActionDiT tras los bloques 0, 1 y 2; la salida de la capa 21 constituye las filas de contexto iniciales (filas limpias en t = 0 sobre los position ids del backbone). Las filas de contexto solo atienden entre sí y las filas de acción de cada bloque leen las claves y valores que ese bloque produce a partir de ellas, manteniendo las claves y valores de texto de la capa correspondiente del backbone. Los niveles están desacoplados: la pérdida de acción no alcanza al backbone.

Sobre la receta de referencia se añaden tres elementos: dos latentes de historial limpios delante del clip (History 2), autodestilación de FRED en su forma de dos pasadas únicamente sobre la capa 21, y filas de contexto limitadas a los dos latentes ruidosos del horizonte de acción (160 tokens, con `deepstack_skip_latents: 3`, sin filas de latentes de historial ni de condicionamiento). El merger emplea un patch merger de Qwen3-VL por nivel (LayerNorm, Linear, GELU, Linear; sin fusión de tokens) con 83,9 M de parámetros. El entrenamiento se realizó en 4 GPU H200 con batch global 64 y 60 000 iteraciones.

## Capacidades

- Generación de acciones motrices mediante difusión condicionada por vídeo, texto y latentes de historial.
- Modelado de mundo (world-action model): predicción conjunta de dinámica visual y acciones.
- Procesamiento de contexto multimodal: vídeo, texto e historial de latentes.
- Soporte de historial temporal de dos latentes para condicionamiento multi-paso.
- Integración con backbone visión-lenguaje Qwen3-VL para comprensión de escenas.
- Evaluación mediante servidor con configuración `C3_VIDEO_THEN_ACTION=2:10` y latentes de historial del cliente.
- Soporte de reanudación y evaluación apuntando el launcher al árbol `checkpoints/`.

## Casos de uso

- Manipulación robótica aprendida por imitación: el modelo genera trayectorias de acción condicionadas por observaciones de vídeo e historial, adecuado para políticas de control en entornos RoboDojo.
- Investigación en world models: permite estudiar la predicción conjunta de dinámica visual y acciones con un backbone Qwen3-VL, útil para analizar el efecto del DeepStack en la representación de contexto.
- Evaluación de esquemas de difusión de acciones: el checkpoint final permite reproducir el esquema de entrenamiento 2026-11 y comparar variantes (History 2, FRED, deepstack) sobre el mismo dataset.
- Benchmarking de políticas robóticas: sirve como referencia para comparar ActionDiT con y sin inyección de capas intermedias del backbone de vídeo.
- Investigación sobre desacoplamiento de gradientes: el diseño de niveles desacoplados permite estudiar el entrenamiento de cabezas de acción sin ajustar el backbone.
- Reproducción de recetas de entrenamiento: la inclusión de `config.yaml` resuelto y `launch_info.yaml` facilita la réplica del pipeline en clústeres con GPU H200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 95,9 GB y contiene net y net_ema, por lo que la inferencia requiere al menos un checkpoint completo en memoria.
- GPU recomendadas: el entrenamiento se realizó en 4 x H200; para evaluación se recomienda hardware de clase H200 o superior.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del checkpoint (95,9 GB) y el backbone Qwen3-VL sugieren que no cabe en GPU de consumo sin cuantización, y no se documentan opciones de cuantización.
- Opciones de despliegue: servidor propio del branch `huiwon/20261120` con configuración `release_2026_11_fred_robodojo.yaml` y variable `C3_VIDEO_THEN_ACTION=2:10`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (world-action models sobre RoboDojo o ActionDiT con backbone Qwen3-VL).

## Limitaciones y advertencias

- Licencia "other": no se especifican los términos exactos de uso comercial; es necesario consultar el repositorio del autor antes de cualquier despliegue en producción.
- El repositorio contiene únicamente el checkpoint final en formato DistributedCheckpoint de 4 rangos; no incluye estado del optimizador, lo que impide reanudar el entrenamiento desde el punto exacto sin reinicializar el optimizador.
- No se documentan idiomas soportados ni capacidades multilingües.
- No se publican benchmarks ni métricas de rendimiento, por lo que no es posible evaluar su calidad frente a alternativas.
- El modelo está especializado en robótica y el dataset RoboDojo; su generalización fuera de ese dominio no está documentada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La evaluación requiere el código del branch específico y la configuración exacta; usar otra configuración puede producir resultados no válidos.
- El tamaño del repositorio (95,9 GB) y la dependencia de 4 rangos para el checkpoint dificultan su uso en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/huiwon/vwam_robodojo_c1_hist2_fred21_deepstack_qwen3vl_c3init_fmax04_full_b64_60k
