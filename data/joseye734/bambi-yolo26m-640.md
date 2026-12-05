# joseye734/bambi-yolo26m-640

## Resumen

BAMBI YOLO26m 640 es un detector de objetos de una sola clase (`animal`) especializado en fauna en imágenes aéreas de dron, concretamente en el subconjunto térmico del BAMBI Detection Dataset. Lo desarrolla el usuario de Hugging Face joseye734 como un ajuste fino del modelo `yolo26m.pt` de Ultralytics, entrenado a una resolución de entrada de 640 × 640 píxeles. El modelo resuelve el problema de localizar animales (corzo, ciervo, jabalí) en fotogramas de vídeo de bosque capturados desde el aire, una tarea en la que los detectores generalistas fallan sistemáticamente al confundir especies o no detectarlas.

El modelo es relevante ahora porque demuestra que un ajuste fino de 20 épocas sobre 8.000 imágenes etiquetadas mejora de forma medible a un detector previo del mismo proyecto (v3): el recall pasa del 92,2 % al 95,3 % y el mAP50–95 de 0,796 a 0,827 en el conjunto de prueba de BAMBI (1.826 imágenes). Es un modelo experimental, no un producto: el autor lo publica junto con sus métricas, huellas SHA-256 y una comparación cualitativa con el YOLO26s generalista en siete vídeos, lo que permite auditar su comportamiento real.

La arquitectura es la familia YOLO26 de Ultralytics (detector single-stage tipo transformer/CNN, sin que la model card detalle la topología interna), con variante de tamaño "m" (medium). El repositorio ocupa 0,2 GB y distribuye pesos en formato `.pt`, ONNX FP32 y ONNX FP16. La licencia es AGPL-3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), detector de objetos single-stage, variante "m" (medium) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 × 640 píxeles) |
| Tipos de cuantización | FP32 (ONNX de referencia) y FP16 (ONNX ligero); no se documentan INT8 ni otras |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de clase son `animal`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (original Ultralytics), `.onnx` FP32, `.onnx` FP16 |

## Arquitectura y entrenamiento

El modelo parte de `yolo26m.pt` de Ultralytics y se ajusta a 640 × 640 píxeles durante 20 épocas, conservando el checkpoint con mejor puntuación en validación. El dataset de entrenamiento combina 8.000 imágenes del subconjunto térmico aéreo del BAMBI Detection Dataset (versión 1.0.0, CC BY 4.0, autores Vincent Coucke, David Schedl, Christoph Praschl, Anna Maschek y Wolfram Jantsch) con 300 fotogramas de un vídeo de bosque sin animales, presumiblemente para reducir falsos positivos. La validación usó 800 imágenes y el test final las 1.826 imágenes del split de prueba oficial de BAMBI.

La innovación técnica principal no está en la arquitectura, sino en el ajuste de dominio: el modelo colapsa todas las especies en una única clase `animal` (en los archivos conserva el nombre original `bambi_detect - v6 2025-05-22 2-22pm`), lo que evita la confusión entre especies que sufre el YOLO26s generalista. La exportación ONNX se realizó con Ultralytics 8.4.227 el 5 de diciembre de 2026. No se documenta el uso de RLHF, DPO ni decodificación especulativa, que no aplican a un detector de objetos.

## Capacidades

- Detección de objetos de una sola clase (`animal`) en imágenes aéreas y térmicas de dron.
- Localización mediante cajas delimitadoras (bounding boxes) de corzo, ciervo y jabalí, agrupados bajo la etiqueta `animal`.
- Ejecución en CPU y en GPU mediante exportaciones ONNX (FP32 y FP16).
- Inferencia sobre fotogramas de vídeo individuales; el autor lo evaluó sobre clips de 150 fotogramas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la detección visual.

## Casos de uso

- Monitorización de fauna en bosques mediante dron: el modelo detecta animales en fotogramas térmicos aéreos a 640 × 640, adecuado para censos de corzo, ciervo y jabalí con un recall del 95,3 % en el conjunto de prueba de BAMBI.
- Despliegue en hardware portátil: la exportación FP16 (40,9 MB) está pensada para ejecutarse en una Legion Go con DirectML, lo que permite inferencia en campo sin servidor.
- Filtrado previo de grabaciones: procesar clips de vídeo de bosque para marcar fotogramas con presencia animal y reducir el volumen de revisión manual, aunque el autor advierte que los totales de cajas por vídeo no miden animales encontrados correctamente.
- Investigación en ecología: usar el modelo como línea base reproducible (con huellas SHA-256 y métricas en `metrics.json` y `results.csv`) para comparar futuros ajustes sobre el mismo dataset.
- Integración en pipelines de visión con ONNX Runtime: el formato ONNX permite incrustar el detector en aplicaciones Python/C++ sin depender de Ultralytics en producción.
- Detección de falsos positivos en vídeos sin fauna: el modelo produjo 0 detecciones en el vídeo de bosque sin animales, útil como paso de descarte en flujos de anotación.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba de BAMBI (1.826 imágenes), según la model card:

| Prueba BAMBI | v3 (modelo anterior) | m640 |
|---|---:|---:|
| Recall (proporción de animales anotados encontrados) | 92,2 % | 95,3 % |
| mAP50–95 | 0,796 | 0,827 |

Comparación cualitativa por vídeo frente al YOLO26s generalista (mismos fotogramas, entrada 640, umbral de confianza 0,25):

| Vídeo | YOLO26s generalista | m640 |
|---|---:|---:|
| Bosque sin fauna | 0 | 0 |
| Jabalí al atardecer | 1.109 cajas con etiquetas variadas | 0 (no detectó el jabalí) |
| Corzo con luz | 212 etiquetadas como caballo o perro | 1.020 etiquetadas como animal |
| Jirafa de Malawi | 346 | 14 |
| Pelícano | 2.888 | 208 |
| Jirafa de MMLA | 1.451 | 0 |
| Onagro de MMLA | 5.797 | 0 |

El autor advierte que estos totales por vídeo no miden cuántos animales se encontraron correctamente y que la comparación mezcla cambio de tamaño de modelo y de entrenamiento; para aislar el efecto del ajuste falta comparar con `yolo26m.pt` de partida. No se han publicado benchmarks estándar (COCO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los archivos (40,9 MB FP16, 81,7 MB FP32 ONNX; 44,0 MB el `.pt`), la huella en memoria es reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no documentadas por el autor; el modelo está pensado para ejecutarse en CPU y en una Legion Go con DirectML. Cualquier GPU con soporte ONNX Runtime (RTX 4090, A100, H100) puede ejecutarlo, pero no hay cifras de rendimiento publicadas.
- Cabe en GPU consumer: sí, por tamaño de pesos; no se especifica modelo concreto más allá de la Legion Go.
- Opciones de despliegue: ONNX Runtime (CPU y DirectML), Ultralytics (formato `.pt`); no se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y throughput: no disponibles. El autor indica que falta medir la velocidad y comprobar el funcionamiento en la Legion Go con DirectML. En una prueba local en CPU sobre 150 fotogramas del corzo, FP32 produjo 363 cajas y FP16 produjo 362, pero sin tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Clase(s) | Recall / mAP50–95 en BAMBI | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BAMBI YOLO26m 640 (este) | no disponible (variante m) | 640 × 640 | 1 (`animal`) | 95,3 % / 0,827 | AGPL-3.0 | Hugging Face (joseye734) |
| BAMBI v3 (modelo anterior del proyecto) | no disponible | no disponible | 1 (`animal`) | 92,2 % / 0,796 | no disponible | no disponible |
| YOLO26s generalista (Ultralytics) | no disponible (variante s) | 640 × 640 | 80 clases COCO | no medido en BAMBI | AGPL-3.0 (Ultralytics) | Ultralytics |

No se dispone de datos de otros detectores especializados en fauna aérea térmica en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo describe como tal; no hay garantías de robustez en producción.
- Falsos negativos en escenas reales: no detectó el jabalí al atardecer, ni la jirafa de MMLA ni el onagro de MMLA (0 cajas en los tres vídeos).
- Dominio estrecho: entrenado sobre el subconjunto térmico aéreo de BAMBI; su comportamiento en imágenes RGB, otras especies o altitudes distintas no está validado.
- Una sola clase: no distingue especie, solo `animal`; inadecuado si se necesita clasificación taxonómica.
- Sesgos conocidos: no documentados; el dataset BAMBI es de origen europeo y podría no generalizar a fauna de otras regiones (los vídeos de jirafa, pelícano y onagro sugieren mal rendimiento fuera de dominio).
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí de falsos positivos; el autor incluyó 300 fotogramas sin animales para mitigarlo, con 0 detecciones en el vídeo de bosque sin fauna.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que use el modelo en red; revisar antes de uso comercial cerrado.
- Falta de métricas de velocidad: no hay latencia ni throughput publicados, lo que impide estimar coste de despliegue.
- Los totales de cajas por vídeo no son una métrica de calidad; no deben citarse como rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joseye734/bambi-yolo26m-640
- Dataset BAMBI Detection Dataset v1.0.0 (CC BY 4.0): https://doi.org/10.5281/zenodo.15773102
- Ultralytics (framework YOLO26): https://github.com/ultralytics/ultralytics
