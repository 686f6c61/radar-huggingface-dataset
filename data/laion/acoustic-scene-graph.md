# laion/acoustic-scene-graph

## Resumen

`laion/acoustic-scene-graph` es un modelo de grafos de escena acústica en audio mono, con pesos abiertos y 9.053.460.912 parámetros, desarrollado por LAION. Su tarea es la extracción de features sobre audio: a partir de audio crudo a 32 kHz predice eventos con marcas de tiempo, cuatro regímenes acústicos observables (`close`, `room`, `distant`, `non_diegetic`), movimiento radial (`stationary`, `approaching`, `receding`, `passing_by`, `n/a`) y relaciones dirigidas semánticas, causales y de sonoridad relativa (de `-3` a `+3`). Cada llamada devuelve un diccionario estructurado con las claves `events` y `relations`.

El modelo se apoya en un codificador preentrenado de 32 capas al que añade una rama nativa de 1,1 M de parámetros denominada `SpatialCueBranch` (`spatial_cue_dim = 24`) que opera a 12,5 Hz (hop de 80 ms) sobre bandas de 20 Hz a 16 kHz. Esta rama preserva información que los codificadores estándar a 16 kHz descartan: niveles de banda sin normalizar, ratios de inclinación espectral, pistas de DRR y reverberación, derivadas de trayectoria y tres canales auxiliares reservados para futuras extensiones multicanal.

Su relevancia actual radica en que separa el problema de la captación espacial 3D (físicamente mal planteado en mono) y lo reformula en términos de regímenes acústicos radiales y de producción verificables. Se mantiene como repositorio independiente de `laion/timestamped-audio-captioning`, que sigue sin cambios para flujos de captioning con marcas de tiempo planas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `moss_audio` con codificador preentrenado de 32 capas y rama nativa `SpatialCueBranch` (1,1 M de parámetros, `spatial_cue_dim = 24`, 12,5 Hz) |
| Parametros totales | 9.053.460.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de un codificador de audio preentrenado de 32 capas (etiqueta `moss_audio`, pipeline `audio-text-to-text`) al que se superpone una rama de adaptación previa de 1,1 M de parámetros, `SpatialCueBranch`, que se ejecuta a 12,5 Hz (hop de 80 ms) sin reemplazar el codificador. Esta rama alimenta 24 dimensiones organizadas en cinco bloques: 8 niveles de banda logarítmica sin normalizar en dBFS (de 20-80 Hz a 12-16 kHz), 4 ratios de inclinación espectral (sub-bajo, calidez de proximidad, medios-agudos y roll-off 8-16 kHz / 1-8 kHz), 4 pistas de DRR y reverberación (factor de cresta, CV de modulación de envolvente, flujo de onset espectral y pendiente de decaimiento a +240 ms), 5 derivadas de trayectoria (dB relativo al clip, pendientes RMS multiescala de ±0,4 s, ±1,2 s y ±2,4 s, y pendiente del centroide espectral) y 3 canales auxiliares rellenados con ceros en entradas mono.

La motivación técnica es explícita en la model card: los codificadores a 16 kHz descartan frecuencias por encima de 8 kHz y normalizan la amplitud por clip. En grabaciones de sala no vista con sonoridad igualada a -19 dBFS, la banda de 4-8 kHz cae menos de 0,1 dB entre posiciones de sala y campo lejano, mientras que la banda de 8-16 kHz cae -14,6 dB por absorción atmosférica (ISO 9613-1). El modelo se entrena con el dataset `laion/High-Quality-Soundscapes`; no se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de grafos de escena acústica estructurados con eventos (`event_id`, `start_time`, `end_time`, `category`, `acoustic_regime`, `motion`, `caption`) y relaciones (`event_a`, `event_b`, `relative_loudness`, `relationship_caption`).
- Clasificación de cuatro regímenes acústicos observables: `close`, `room`, `distant` y `non_diegetic`.
- Predicción de movimiento radial: `stationary`, `approaching`, `receding`, `passing_by` y `n/a`.
- Predicción de relaciones dirigidas semánticas, causales y de sonoridad relativa en una escala de `-3` a `+3`.
- Cuatro modos de inferencia unificados: `scene_graph` (por defecto), `pair_query` (consulta por pares entre dos eventos), `hierarchical` (resumen de clips largos, perfiles de hablante, eventos y relaciones) y `holistic` (formato legado de captioning con marcas de tiempo).
- Soporte de ASR opcional mediante el parámetro `include_asr`.
- Procesamiento de audio crudo a 32 kHz, preservando el rango completo de 8-16 kHz.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de paisajes sonoros urbanos y naturales: el modelo puede generar grafos de escena con eventos temporizados y relaciones de sonoridad relativa a partir de grabaciones de campo, lo que permite inventariar fuentes sonoras y su jerarquía sin etiquetado manual.
- Postproducción de audio y doblaje: la predicción de regímenes acústicos (`close`, `room`, `distant`, `non_diegetic`) permite clasificar automáticamente tomas y detectar inconsistencias de espacio acústico entre planos antes de la mezcla.
- Etiquetado de datasets de audio a gran escala: el modelo sirve como anotador automático de eventos con marcas de tiempo y relaciones causales, reduciendo el coste de construir corpus como `laion/High-Quality-Soundscapes`.
- Detección de eventos sonoros en vigilancia y monitorización: la salida estructurada con `start_time`, `end_time`, `category` y `motion` facilita la integración en sistemas de alerta que necesitan distinguir, por ejemplo, un sonido `approaching` de uno `stationary`.
- Análisis de trayectorias y Doppler en escenas mono: las derivadas de trayectoria multiescala (±0,4 s, ±1,2 s, ±2,4 s) permiten caracterizar el acercamiento o alejamiento de fuentes sin requerir arrays multicanal.
- Accesibilidad y descripción automática de contenido audiovisual: el modo `hierarchical` produce resúmenes de clips largos con perfiles de hablante, eventos y relaciones, útil para generar descripciones textuales de material grabado.
- Investigación en acústica de salas: la rama `SpatialCueBranch` expone pistas de DRR, decaimiento a +240 ms y roll-off de 8-16 kHz que pueden emplearse para estimar propiedades de reverberación en grabaciones mono.

## Benchmarks y rendimiento

Evaluación zero-overlap sobre 2.000 clips no vistos de `laion/High-Quality-Soundscapes` a partir de audio crudo a 32 kHz:

| Modelo | 4-Way Regime Acc | Regime Macro-F1 | `close` / `room` / `distant` / `non_diegetic` F1 | Close-Distant Inv (menor es mejor) | Motion 4-Way Macro-F1 | Scene / Pair Loudness ±1 | Event On1 / Seg@0.5 |
|---|---|---|---|---|---|---|---|
| Legacy 10-Band Model (remapped a 4 regímenes) | 59,37 % | 53,37 % | 69,1 % / 58,2 % / 58,2 % / 27,9 % | 3,22 % | 38,28 % | 79,97 % / 90,04 % | 64,48 % / 51,51 % |
| **LAION Acoustic Scene Graph** | **65,61 %** | **65,02 %** | **71,5 % / 63,7 % / 59,0 % / 65,8 %** | **2,53 %** | **38,06 %** | **80,73 % / 93,08 %** | **68,16 % / 51,99 %** |

La model card menciona además un benchmark `Acoustic-Physics-Bench` de 300 clips contrafactuales (180 tríos de régimen con LUFS igualado a -19 dBFS y 120 trayectorias Doppler de retardo fraccional), pero los resultados de esa tabla no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9,05 B parámetros, en bfloat16 los pesos ocupan aproximadamente 18,1 GB (coincide con el tamaño del repositorio), por lo que se requiere una GPU con al menos ~20 GB de VRAM para cargar el modelo completo en bfloat16; en cuantizaciones de 8 o 4 bits el requisito sería menor, pero no se publican cuantizaciones.
- GPU recomendadas: no disponible. Por tamaño, encajan A100 (40/80 GB), H100 (80 GB) y GPUs de consumo con 24 GB (RTX 3090, RTX 4090) en bfloat16 ajustado.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) con bfloat16 y `attn_implementation="sdpa"`, aunque no está confirmado en la información disponible.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `pipeline(task="timestamped-audio-captioning")`; se usa `dtype=torch.bfloat16`, `device="cuda"` y `attn_implementation="sdpa"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (4-Way Regime Acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laion/acoustic-scene-graph` | 9,05 B | no disponible | 65,61 % | apache-2.0 | Hugging Face |
| Legacy 10-Band Model (remapped a 4 regímenes) | no disponible | no disponible | 59,37 % | no disponible | no disponible |
| `laion/timestamped-audio-captioning` | no disponible | no disponible | no disponible | no disponible | Hugging Face |

`laion/timestamped-audio-captioning` se mantiene como repositorio independiente para captioning con marcas de tiempo planas; no se publican métricas comparables en la información disponible.

## Limitaciones y advertencias

- El modelo es mono: descarta las diferencias interaurales de tiempo y nivel, por lo que no puede estimar azimut izquierda-derecha. La model card reconoce explícitamente que la estimación precisa de distancia en metros es físicamente mal planteada con ganancia de reproducción arbitraria.
- Solo soporta inglés (`language: en`); no hay evidencia de capacidades multilingües.
- La salida de relaciones de sonoridad relativa es discreta en una escala de -3 a +3; la métrica de acierto ±1 es del 80,73 % en escena y 93,08 % en pares, lo que implica un margen de error no despreciable.
- El rendimiento en movimiento radial (Motion 4-Way Macro-F1 de 38,06 %) es bajo y ligeramente inferior al del modelo legacy (38,28 %); no debe asumirse fiabilidad alta en clasificación de movimiento.
- La segmentación de eventos (Seg@0.5 de 51,99 %) indica que los límites temporales de los eventos tienen precisión moderada.
- Riesgo de alucinación en las descripciones textuales (`caption` y `relationship_caption`) generadas por el componente de lenguaje; no se documentan mecanismos de mitigación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; no se documentan restricciones adicionales.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; debe revisarse antes de desplegar en producción.
- El modelo tiene 60 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/acoustic-scene-graph
- Repositorio relacionado (captioning con marcas de tiempo): https://huggingface.co/laion/timestamped-audio-captioning
- Dataset de entrenamiento: https://huggingface.co/datasets/laion/High-Quality-Soundscapes
