# dronefreak/gc10det-yolo26m

## Resumen

`dronefreak/gc10det-yolo26m` es un modelo de deteccion de objetos obtenido por ajuste fino (finetune) de Ultralytics YOLO26m sobre el conjunto de datos GC10-DET, un benchmark de defectos superficiales en acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que homogeneiza el entrenamiento y la evaluacion de detectores en distintos dominios.

El modelo resuelve la localizacion y clasificacion de diez tipos de defectos metalurgicos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imagenes industriales de linea de escaneo en escala de grises. Cuenta con 21,84 millones de parametros y una carga computacional declarada de 75,4 GFLOPs a 640 px, lo que lo sitúa en el rango medio de la familia YOLO26.

Su relevancia radica en que ofrece un punto de partida listo para inspeccion industrial automatizada con licencia AGPL-3.0, y en que el autor publica metricas detalladas por clase junto con advertencias sobre la particion del dataset y el desequilibrio de clases, algo poco frecuente en checkpoints asi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos en una etapa, familia Ultralytics) |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen a 640 px (resolucion de entrenamiento y evaluacion) |
| Tipos de cuantizacion | No especificados por el autor; exportable a TensorRT bf16 segun las mediciones publicadas |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics) y safetensors (tag declarado en el Hub) |

Datos adicionales: FLOPs de 75,4 G a 640 px, tamano del repositorio 0,1 GB, biblioteca `ultralytics`, pipeline `object-detection`.

## Arquitectura y entrenamiento

El checkpoint parte de `Ultralytics/YOLO26` en su variante media (21,9 M de parametros) y se ajusta sobre GC10-DET con la receta de DetectionBench. No se documentan innovaciones propias del ajuste: se trata de un finetune estandar de detector en una etapa con prediccion directa de cajas y atributos de clase.

El entrenamiento duro 180 epocas maximas (detenido de forma temprana en la epoca 79), con paciencia de 25, batch automatico, entrada de 640 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo por otro lado ajeno a un detector. El conjunto GC10-DET contiene 2.300 imagenes etiquetadas y 1.840 de entrenamiento, con una media de 1,55 instancias por imagen; el autor indica que la particion train/valid/test es propia (80/10/10 generada con semilla sobre la lista ordenada y barajada) porque el articulo original del dataset no define division oficial.

## Capacidades

- Deteccion de objetos: localizacion con cajas delimitadoras y clasificacion en diez clases de defectos superficiales de acero.
- Clasificacion de defectos metalurgicos: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia sobre imagenes en escala de grises de linea industrial (line-scan), tipicas de inspeccion superficial de acero laminado.
- Exportacion a TensorRT bf16 (se ha medido latencia de 1,73 ms por imagen en una RTX 4070 SUPER, sin NMS).
- Integracion con el ecosistema Ultralytics mediante prediccion directa (confianza configurable, p. ej. `conf=0.25`).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision generalista ni capacidades multilingues: es un detector puro.

## Casos de uso

- Inspeccion en linea de acero laminado: el modelo detecta diez clases de defectos superficiales en imagenes de escaneo industrial; su latencia declarada de 1,73 ms por imagen (TensorRT bf16, lote 1) permite integrarlo en un flujo de captura continua con margen amplio para el postprocesado NMS.
- Control de calidad en acabado de bobinas: el uso de cajas medianas (3,48 % del area de imagen segun el autor) y una densidad baja (1,55 instancias por imagen) encaja con la revision de defectos visibles en piezas grandes, no con microdefectos.
- Priorizacion manual de revision: al devolver puntuaciones de confianza y clases, el modelo permite ordenar las piezas que requieren inspeccion humana y reducir el volumen de revision visual.
- Trazabilidad y registro de defectos: las detecciones pueden almacenarse junto con la imagen original para construir historicos por linea de produccion y estudiar tendencias por clase (por ejemplo, inclusiones o puntos de aceite).
- Prototipado rapido de inspeccion con Ultralytics: con `pip install ultralytics` y una llamada a `model.predict`, un equipo puede validar viabilidad en un lote propio antes de invertir en entrenamientos dedicados.
- Benchmark interno de detectores para vision industrial: dado que DetectionBench utiliza la misma receta y evaluacion para todos los modelos del zoo, el checkpoint sirve como baselne medido frente a RF-DETR y otras variantes de YOLO en el dominio metalurgico.
- Integracion en flujos de datos industriales: el modelo exportado a TensorRT puede ejecutarse en un equipo con GPU junto a la camara, cerrando el bucle de alertas en linea sin salida a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px (Ultralytics `val`, confianza 0,001, IoU 0,7; precision y recall a la confianza de mejor F1; latencia en TensorRT bf16, lote 1, RTX 4070 SUPER, solo red):

| Metrica | Valor |
|---|---|
| mAP@50 | 73,97 % |
| mAP@50-95 | 36,94 % |
| Precision | 75,70 % |
| Recall | 68,19 % |
| Latencia | 1,73 ms (579 FPS) |

Comparativa del zoo GC10-DET publicado por el autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 | 0,53 |
| YOLO26m (este modelo) | 73,97 | 36,94 | 75,70 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase declarados por el autor (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 31,02 | 15,79 |
| crescent_gap | 96,72 | 60,27 |
| inclusion | 38,43 | 9,81 |
| oil_spot | 56,38 | 24,57 |
| punching_hole | 91,87 | 46,21 |
| rolled_pit | 99,50 | 41,10 |
| silk_spot | 52,75 | 24,22 |
| waist_folding | 88,97 | 47,57 |
| water_spot | 87,46 | 52,34 |
| welding_line | 96,63 | 47,50 |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 21,9 M de parametros en bf16/FP16 el peso ocupa aproximadamente decenas de MB, por lo que la huella dominante sera la de activaciones y el sistema de inferencia; no se publica una cifra medida.
- GPU recomendadas: el autor mide accuracion en PyTorch y latencia en una RTX 4070 SUPER con TensorRT bf16; no se publican mediciones en A100, H100 ni otras GPUs de datacenter.
- GPU de consumo: con 21,9 M de parametros y una latencia de 1,73 ms en RTX 4070 SUPER, es razonable esperar que quepa sin problemas en GPUs de consumo modernas, aunque no hay datos medidos para tarjetas concretas distintas de la citada.
- Opciones de despliegue: biblioteca Ultralytics (PyTorch), exportacion a TensorRT bf16 segun las mediciones del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 1,73 ms por imagen (579 FPS) en RTX 4070 SUPER, TensorRT bf16, lote 1, red solamente; el NMS no esta incluido en esa cifra.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos de lenguaje (la categoria no aplica). La comparativa relevante es la del zoo GC10-DET de DetectionBench, recogida en la seccion de benchmarks: frente a RF-DETR Small y Medium, este YOLO26m obtiene menores mAP@50 y mAP@50-95 pero una latencia por debajo de RF-DETR Medium; frente a otras variantes de la familia YOLO26 y YOLOv8/11, queda en una posicion intermedia en precision global. Para un contraste con alternativas externas al zoo, no hay datos proporcionados.

## Limitaciones y advertencias

- No existe particion oficial de GC10-DET: el autor genera una division 80/10/10 con semilla; los resultados no son directamente comparables con articulos que usen otra particion.
- Conjunto pequeno (1.840 imagenes de entrenamiento, 2.300 en total, 10 clases), por lo que las puntuaciones absolutas dependen notablemente de la particion y las metricas por clase en clases raras son ruidosas.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` tiene solo 74 instancias (2,1 % del total), lo que explica su mAP@50 de 31,02 y su mAP@50-95 de 15,79. Tambien `inclusion` (38,43 / 9,81) se puede leer con cautela.
- Imagenes dispersas con un defecto predominante: 1,55 instancias por imagen de media (mediana 1, maximo 11) y cajas de tamano mediano (3,48 % del area de imagen); no es un modelo validado para escenas densas ni para objetos pequenos.
- Dominio visual especifico: imagenes en escala de grises de linea industrial; los resultados no trasladan directamente fuera de ese contexto (inspeccion metalurgica) y viceversa.
- Licencia AGPL-3.0: impone obligaciones de copyleft en el uso en red y puede ser incompatible con productos cerrados sin cumplir esos terminos; conviene revisar el impacto legal antes de produccion.
- No se han publicado resultados de sesgo, robustez ante cambios de iluminacion o dominio, ni de cuantizacion mas alla de la prueba con TensorRT bf16.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de falsos positivos y negativos en la deteccion, amplificado por la sensibilidad de las clases raras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26m
- Dataset: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Articulo GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
- Articulo YOLO26 (Jocher et al., 2026): arXiv:2606.03748
