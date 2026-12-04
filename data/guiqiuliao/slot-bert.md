# GuiqiuLiao/slot-BERT

## Resumen

Slot-BERT es un modelo de descubrimiento de objetos auto-supervisado diseñado específicamente para vídeo quirúrgico. Lo desarrolla GuiqiuLiao en el marco del proyecto PCASOlab, y se publica como acompañamiento del artículo "Slot-BERT: Self-supervised Object Discovery in Surgical Video" en la revista Medical Image Analysis. El modelo aborda el problema de segmentar y rastrear estructuras anatómicas e instrumentos en vídeo de cirugía sin necesidad de anotaciones manuales, algo crítico dado el coste y la escasez de datos etiquetados en el dominio médico.

Técnicamente no es un modelo de lenguaje: es una arquitectura de aprendizaje orientado a objetos (object-centric learning) que combina un backbone DINO ViT-B/16 congelado con un mecanismo de slots (representaciones latentes que compiten por explicar regiones de la imagen) y un binder temporal para mantener la coherencia entre fotogramas. El repositorio distribuye tres checkpoints preentrenados sobre distintos dominios quirúrgicos (abdominal, torácico y Cholec), cada uno con siete slots y un peso aproximado de 355 MB.

La relevancia actual radica en que ofrece una alternativa auto-supervisada a la segmentación supervisada en un dominio donde las anotaciones son caras y sensibles, y en que publica pesos verificados con hashes junto al código de carga, lo que facilita la reproducibilidad. No obstante, la propia model card advierte que la validación es cualitativa y no constituye una evaluación de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Object-centric learning: backbone DINO ViT-B/16 congelado + slots + processor + decoder + temporal binder |
| Parametros totales | no disponible (checkpoint por componente de ~355 MB por conjunto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana temporal de 5 o 11 fotogramas según el modelo (Thoracic y Cholec requieren 11) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch `.pth` en precisión original) |
| Idiomas soportados | no aplica (modelo de visión); metadatos declaran `en` para documentación |
| Licencia | PENN Academic Software License (académica, restringida) |
| Formato de pesos | PyTorch `.pth` por componente (`initializer1.pth`, `encoder1.pth`, `processor1.pth`, `decoder1.pth`, `temporal_binder1.pth`) |

## Arquitectura y entrenamiento

Slot-BERT sigue el paradigma de aprendizaje orientado a objetos: un encoder visual (DINO ViT-B/16 congelado) extrae características por fotograma, y un conjunto de slots latentes compite mediante atención por explicar distintas regiones de la escena. Un processor refina las representaciones, un decoder genera máscaras suaves por slot y un temporal binder impone coherencia a lo largo de la ventana de fotogramas. La inicialización de slots es de tipo RNN y el binder temporal se ejecuta sin máscara en inferencia. Existe una variante con fusión Xslot e inicialización de slots futuros que no se activa en el loader publicado.

El entrenamiento es auto-supervisado sobre vídeo quirúrgico, sin etiquetas semánticas por píxel. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de refinamiento tipo RLHF (no aplicables aquí). Los checkpoints liberados corresponden al índice de guardado 1, seleccionados tras previsualizaciones cualitativas sobre dos clips de Cholec y dos de Thoracic, con 29 fotogramas, siete slots y semilla fija. La procedencia exacta de inicialización y época de entrenamiento de los conjuntos Thoracic y Cholec no está establecida por los ficheros, y la release no reclama una reproducción exacta de las métricas del paper.

## Capacidades

- Descubrimiento de objetos no supervisado en vídeo quirúrgico: genera máscaras suaves por slot con forma `[T, 7, 14, 14]` y mapas de IDs de slot a resolución completa `[T, H, W]`.
- Segmentación temporal coherente: el temporal binder mantiene la identidad de los slots a lo largo de la ventana de fotogramas, promediando ventanas solapadas con stride `max(1, context // 2)`.
- Procesamiento de clips de al menos 5 u 11 fotogramas según el modelo, con entrada `[3, T, H, W]` en rango 0–255 y redimensionado interno a 224×224 con normalización `(x - 124) / 60`.
- Soporte de orden de color RGB y BGR mediante el parámetro `color_order` del loader.
- Inferencia en CPU y GPU (`device="cpu"` o `cuda:0`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni generación de texto. No es un modelo multimodal de lenguaje.
- Los IDs de slot no tienen etiquetas semánticas fijas ni están alineados entre modelos o vídeos distintos.

## Casos de uso

- Análisis retrospectivo de cirugías: aplicar el checkpoint abdominal o Cholec a grabaciones completas para obtener máscaras por slot y estudiar la presencia y evolución de instrumentos y tejidos a lo largo del procedimiento, sin necesidad de anotación manual.
- Preetiquetado para revisión humana: usar las máscaras generadas como propuesta inicial que un cirujano o anotador corrige, reduciendo el coste de construir datasets de segmentación quirúrgica.
- Investigación en aprendizaje orientado a objetos: emplear los checkpoints como línea base reproducible para comparar variantes de slots, binders o inicializaciones en el dominio médico.
- Seguimiento de instrumentos en vídeo torácico: con el checkpoint thoracic y ventanas de 11 fotogramas, rastrear la identidad de slots asociados a instrumentos a lo largo de un clip.
- Docencia y visualización anatómica: generar mapas de slots sobre clips de demostración para ilustrar la separación de estructuras en materiales formativos, dado que el modelo no requiere etiquetas.
- Validación de pipelines de vídeo quirúrgico: integrar el loader y los hashes publicados en pruebas de regresión que verifiquen que las máscaras de previsualización coinciden con las registradas en `validation.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la validación realizada es una comprobación cualitativa de cordura sobre cuatro clips, no una evaluación de benchmarks ni una reproducción de las métricas del artículo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; cada conjunto de checkpoints ocupa ~355 MB, y el backbone DINO ViT-B/16 está incluido en el encoder, por lo que la huella en memoria es moderada y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con suficiente memoria para ViT-B/16 y la ventana temporal; una RTX 4090 o superior ofrece margen amplio, y tarjetas de gama media deberían ser suficientes. No se publican cifras de latencia ni throughput.
- Cabe en GPU de consumo: sí, según el tamaño de los pesos, aunque no se especifican requisitos mínimos exactos.
- Opciones de despliegue: carga mediante el loader incluido (`load_slotbert.py`) o el CLI, con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia PENN Academic Software License restringe el uso a investigación académica; el uso comercial no está permitido según los términos publicados.
- Los slots no tienen etiquetas semánticas fijas y sus IDs no se alinean entre modelos ni entre vídeos, lo que impide interpretarlos directamente sin análisis posterior.
- La reproducibilidad numérica no está garantizada: cambios de CPU/GPU, dependencias o semilla pueden alterar los resultados.
- El loader publicado no activa la fusión Xslot ni la inicialización de slots futuros, y el launcher original de GitHub espera un `model1.pth` monolítico que no coincide con los componentes separados liberados.
- Los checkpoints Thoracic y Cholec no tienen procedencia de inicialización ni época de entrenamiento verificadas, y la release no reclama correspondencia exacta con los resultados del paper.
- La validación es cualitativa sobre cuatro clips; no hay evidencia de rendimiento sistemático ni de robustez fuera de los dominios previsualizados.
- No se incluyen los clips quirúrgicos ni las visualizaciones revisadas, solo pesos, configuración, código de carga y documentación.
- Riesgo de sesgo hacia los dominios y centros quirúrgicos representados en los datos de entrenamiento, no cuantificado en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GuiqiuLiao/slot-BERT
- Código fuente oficial: https://github.com/PCASOlab/slot-BERT
- Artículo (Medical Image Analysis): https://doi.org/10.1016/j.media.2026.103972
- Licencia: https://github.com/PCASOlab/slot-BERT/blob/main/LICENSE.txt
