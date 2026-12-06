# ainsyeet/anima-tagger

## Resumen

Anima Tagger es un etiquetador multi-etiqueta de imagenes de anime disenado para producir leyendas estilo booru en el formato exacto con el que se entreno el modelo de difusion Anima: rating, recuento de personas, personajes, copyrights y etiquetas generales. Lo desarrolla el usuario ainsyeet y se apoya en el backbone `animetimm/caformer_b36.dbv4-full` (134 M parametros, 384 px, 12.476 etiquetas de Danbooru, timm), sobre el que anade una proyeccion de vocabulario y una cabeza lineal propia.

El modelo resuelve un problema concreto en pipelines de generacion de imagenes anime: generar automaticamente leyendas de entrenamiento (autotagging de datasets) y etiquetas de inferencia coherentes con el vocabulario de Anima. Es la pieza de etiquetado detras de las herramientas `anime_tools` y del pipeline de entrenamiento `anima_lora`, y puede usarse de forma independiente.

La relevancia actual radica en su enfoque hibrido: reutiliza un backbone ya entrenado sobre todo Danbooru y solo entrena una cabeza lineal de unos 3 MB para cubrir las 350 etiquetas que el backbone no puede expresar. El repositorio contiene unicamente esa mitad del checkpoint (unos pocos MB); los pesos del backbone se descargan en tiempo de carga bajo la licencia GPL-3.0 del repositorio original, que esta restringido por acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone CaFormer B36 (timm) + proyeccion de vocabulario + cabeza lineal sidecar sobre feature MLP de 3.072 dimensiones |
| Parametros totales | 134 M en el backbone; cabeza sidecar de ~3 MB (total no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 384 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las etiquetas son terminos en ingles estilo booru) |
| Licencia | MIT para la parte propia (vocab, rules, groups, thresholds, sidecar); backbone GPL-3.0 con acceso restringido, no incluido en el repo |
| Formato de pesos | safetensors (`thresholds.safetensors`, `sidecar.safetensors`) mas JSON/YAML de configuracion |

## Arquitectura y entrenamiento

El sistema tiene tres componentes. Primero, el backbone `animetimm/caformer_b36.dbv4-full`, un CaFormer de 134 M parametros que opera a 384 px y cubre 12.476 etiquetas de Danbooru, entrenado sobre el conjunto completo de Danbooru. Segundo, una proyeccion de vocabulario que une los nombres snake_case de dbv4 con el vocabulario de 2.532 etiquetas de Anima: 2.182 etiquetas coinciden, con renombrados recuperados via `rules.yaml`, y los umbrales por etiqueta provienen del `best_threshold` de la model card de dbv4 (mediana 0,32). De las 350 etiquetas que dbv4 no puede expresar, 223 las cubre la cabeza sidecar y 127 quedan deshabilitadas con un umbral que nunca dispara.

Tercero, la cabeza sidecar (unos 3 MB, entrenada por el autor): una cabeza lineal sobre la feature oculta MLP de 3.072 dimensiones del backbone que emite solo aquello para lo que dbv4 carece de etiquetas: 118 etiquetas de copyright, 23 personajes que dbv4 no tiene, 82 generales renombradas y un bucket de recuento de personas de 8 clases. Todo el post-procesamiento posterior al vector de puntuaciones es compartido: filtrado por umbral, grupos softmax (como color de ojos o de pelo, donde el ganador debe superar su propio umbral), deduplicacion de etiquetas de recuento y tope de personajes, suelo de confianza de personaje con fallback a `original`, colapso top-1 de copyright y ordenacion de slots con guiones bajos convertidos en espacios.

Se excluyen deliberadamente dos tipos de etiqueta de la cabeza: los personajes originales de artistas (cuyo calificador final es un alias de artista, sin significado fuera de su dataset) y los nombres retirados de booru (cuyos positivos son identicos a la etiqueta viva, con macro-F1 de 0,18; `rules.yaml` los pliega sobre su nombre vivo mediante alias). No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO, dado que es un modelo discriminativo de clasificacion, no generativo.

## Capacidades

- Clasificacion multi-etiqueta de imagenes de anime: emite rating, recuento de personas, personajes, copyrights y etiquetas generales en formato booru.
- Generacion de leyendas de texto a partir de imagen (`image-to-text`) en el formato exacto de entrenamiento de Anima.
- Prediccion estructurada: devuelve `rating` y `rating_scores`, `people_count` con su origen, `scores` y `thresholds` sobre todo el vocabulario, `kept` con los positivos emitidos y `groups` con el ganador por grupo.
- Agrupacion softmax para atributos mutuamente excluyentes (color de ojos, color de pelo), donde el ganador debe superar su propio umbral.
- Recuento de personas mediante regla de etiqueta de recuento (autoritativa, 0,943) frente al softmax propio de la cabeza sidecar (0,927, expuesto solo como `people_count_scores`).
- Procesamiento por lotes: `predict_batch` y `predict_caption_batch` ejecutan una sola pasada del backbone sobre una lista de imagenes.
- Seleccion de dispositivo y precision: parametros `device` y `dtype` (por defecto CUDA si esta disponible con bf16; float32 en CPU y MPS).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vision general; es un clasificador de vision especializado.

## Casos de uso

- Autotagging de datasets de anime: el modelo recorre un directorio de imagenes y genera leyendas en el formato de Anima, lo que permite construir datasets de entrenamiento de LoRAs sin etiquetado manual.
- Entrenamiento de LoRAs con anima_lora: el pipeline de entrenamiento depende de esta clase `AnimaTagger` para generar las leyendas con clausulas de posicion que alimentan el ajuste fino.
- Curacion de datasets: la GUI de curacion de `anime_tools` usa las puntuaciones por etiqueta y los umbrales para que el usuario revise y corrija etiquetas dudosas antes de entrenar.
- Filtrado y organizacion de bibliotecas de imagenes: la salida estructurada (`rating`, `people_count`, `groups`) permite clasificar por contenido, numero de personajes o atributos como color de pelo de forma programatica.
- Generacion de metadatos para buscadores o galerias: las etiquetas estilo booru emitidas pueden indexarse directamente para busqueda por personaje, copyright o atributos visuales.
- Preprocesamiento en pipelines de difusion: las leyendas generadas alimentan la inferencia de Anima con el vocabulario exacto con el que se entreno, reduciendo desajustes entre prompt y modelo.
- Analisis por lotes de grandes colecciones: `predict_batch` ejecuta una sola pasada del backbone por lote, lo que hace viable etiquetar miles de imagenes en una GPU consumer.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un split de validacion interno de 791 imagenes, con vocabulario de interseccion, frente al etiquetador interno anterior con backbone PE (fecha 2026-08-26):

| Metrica | caformer_b36 dbv4 | Cabeza interna anterior |
|---|---|---|
| mAP (todas las etiquetas) | 0,633 | 0,297 |
| Personajes | 0,964 | 0,619 |
| Etiquetas de cola (frecuencia < 200) | 0,630 | 0,285 |
| Rating (precision 4 clases) | 0,905 | 0,833 |

Cabeza sidecar enviada sobre el mismo split (fecha 2026-09-13): macro-F1 de copyright 0,81, personajes 0,86, generales renombradas 0,42. Para el recuento de personas, la regla de etiqueta de recuento es autoritativa (0,943) frente al softmax de la sidecar (0,927). El autor atribuye la diferencia frente al etiquetador anterior al backbone (sonda lineal sobre caracteristicas congeladas frente a un modelo afinado sobre todo Danbooru), no a la cabeza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con un backbone de 134 M parametros y entrada de 384 px, la huella es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con CUDA; el autor configura bf16 por defecto en CUDA. En CPU y MPS usa float32.
- Cabe en GPU consumer: si, dado el tamano del backbone (134 M parametros) y la cabeza de ~3 MB.
- Opciones de despliegue: la via oficial es el paquete `anime_tools` (instalacion con una linea via script) o `uv sync` en un checkout de `anima_lora`; la clase `AnimaTagger` expone `predict`, `predict_caption`, `predict_batch` y `predict_caption_batch`, y hay CLI con `python -m anime_tools.tagger.cli.main --mode predict --image image.png --show_scores`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; `predict_batch` ejecuta una sola pasada del backbone por lote, lo que reduce coste frente a llamadas individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cobertura de etiquetas | Licencia | Notas |
|---|---|---|---|---|---|
| Anima Tagger (este) | 134 M backbone + ~3 MB sidecar | 384 px | 2.532 etiquetas de Anima (2.182 via dbv4, 223 via sidecar, 127 deshabilitadas) | MIT (parte propia) + GPL-3.0 (backbone restringido) | Formato de leyenda especifico de Anima |
| animetimm/caformer_b36.dbv4-full (backbone) | 134 M | 384 px | 12.476 etiquetas Danbooru | GPL-3.0, acceso restringido | Base sobre la que se construye; no emite formato Anima |
| Etiquetador interno anterior con backbone PE | no disponible | no disponible | no disponible | no disponible | mAP 0,297 frente a 0,633 del actual en el split interno |

No se dispone de informacion sobre otros etiquetadores de anime comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El backbone `animetimm/caformer_b36.dbv4-full` es GPL-3.0 y tiene acceso restringido; no se incluye en el repositorio. Es necesario ejecutar `hf auth login` y aceptar los terminos en la pagina del backbone antes del primer uso.
- La licencia MIT del repositorio cubre solo la parte propia (vocabulario, reglas, grupos, umbrales y cabeza sidecar); el uso del backbone queda sujeto a GPL-3.0.
- 127 etiquetas del vocabulario de Anima quedan deshabilitadas con umbral que nunca dispara, por lo que el modelo no puede emitirlas.
- Los personajes originales de artistas (15 filas) se excluyen deliberadamente; personajes de franquicia que dbv4 no tiene si se mantienen.
- Las etiquetas retiradas de booru se pliegan sobre su nombre vivo mediante alias, lo que puede perder matices de la etiqueta original.
- La cabeza sidecar tiene rendimiento desigual: macro-F1 de 0,42 en generales renombradas frente a 0,81 en copyright y 0,86 en personajes.
- Los benchmarks proceden de un split interno de 791 imagenes del propio autor, no de un benchmark publico independiente; la comparacion con el etiquetador anterior es del mismo autor.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (es un clasificador, no un generador) ni limitaciones de idioma mas alla de que las etiquetas son terminos en ingles estilo booru.
- El modelo esta especializado en imagenes de anime; su comportamiento fuera de ese dominio no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ainsyeet/anima-tagger
- Backbone base: https://huggingface.co/animetimm/caformer_b36.dbv4-full
- Modelo de difusion Anima: https://huggingface.co/circlestone-labs/Anima
- Repositorio anime_tools: https://github.com/sorryhyun/anime_tools
- Repositorio anima_lora: https://github.com/sorryhyun/anima_lora
- Script de instalacion: https://github.com/sorryhyun/anime_tools/releases/latest/download/install.sh
