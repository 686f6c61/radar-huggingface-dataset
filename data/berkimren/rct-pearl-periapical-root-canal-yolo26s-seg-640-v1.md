# berkimren/rct-pearl-periapical-root-canal-yolo26s-seg-640-v1

## Resumen

`rct-pearl-periapical-root-canal-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el autor `berkimren` para detectar y segmentar estructuras dentales en radiografías periapicales: dientes tratados con endodoncia, material de relleno del conducto radicular, instrumentos separados y conductos no tratados. El modelo parte de pesos preentrenados en COCO y se afina a 640 px durante hasta 100 épocas sobre el conjunto de datos RCT-PEARL (1.233 imágenes, 3.637 polígonos, 4 clases).

La relevancia de este modelo es acotada pero concreta: es un baseline reproducible y de código abierto para una tarea clínica específica (evaluación de la obturación del conducto radicular), con métricas publicadas y un dataset subyacente con licencia CC BY 4.0. Su rendimiento es sólido en las dos clases mayoritarias (`treated_tooth` con AP@50 del 98,5 % y `root_filling` con 88,3 %) pero prácticamente nulo en las clases minoritarias (`separated_instrument` y `missed_canal`), lo que lo convierte en un punto de partida útil para investigación más que en una herramienta lista para producción clínica.

El modelo se distribuye en formato Ultralytics (`best.pt`) y está bajo licencia AGPL-3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, exportable a otros formatos vía Ultralytics) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) vía librería Ultralytics |

## Arquitectura y entrenamiento

YOLO26S-SEG es un modelo de segmentación de instancias de una sola etapa de la familia Ultralytics YOLO, con un backbone y cuello convolucionales y cabezas de detección y máscara. El modelo se inicializó desde pesos preentrenados en COCO y se afinó a resolución de 640 px durante hasta 100 épocas en una única GPU, sobre la plataforma EVREN.

El conjunto de entrenamiento es RCT-PEARL (`berkimren/rct-pearl-periapical-root-canal-yoloseg`, CC BY 4.0, DOI 10.5281/zenodo.24033967), con 1.233 imágenes y 3.637 polígonos repartidos en cuatro clases: `treated_tooth` (1.483), `root_filling` (2.108), `separated_instrument` (39) y `missed_canal` (7). El autor eliminó 78 pares de radiografías duplicadas (conservando una de cada par por prioridad train, val, test), lo que también eliminó 35 fugas entre particiones; el reparto resultante es 817 / 181 / 235. No se incluyen etiquetas de calidad de obturación, restauraciones ni puntos de ápice. El dataset está marcado como de uso exclusivamente investigador.

## Capacidades

- Segmentación de instancias en radiografías periapicales dentales con 4 clases: `treated_tooth`, `root_filling`, `separated_instrument` y `missed_canal`.
- Detección de cajas delimitadoras y máscaras por instancia (salida dual box/mask).
- Inferencia sobre imágenes a 640 px mediante la API `ultralytics.YOLO`.
- Exportación a formatos alternativos de despliegue a través de Ultralytics (no documentado en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de segmentación.

## Casos de uso

- **Investigación en evaluación de obturación endodóntica**: el modelo sirve como baseline para comparar futuros métodos de segmentación de `root_filling` y `treated_tooth` sobre RCT-PEARL, con métricas reproducibles (mAP@50 de 54,3 % en caja y 53,4 % en máscara).
- **Preetiquetado asistido de radiografías**: dado su alto recall en `treated_tooth` (97,0 %) y precisión del 94,7 %, puede usarse para generar propuestas iniciales de anotación que un odontólogo revise, acelerando la creación de nuevos datasets.
- **Detección de dientes tratados en cribado retrospectivo**: para filtrar grandes archivos de radiografías periapicales y localizar automáticamente piezas con endodoncia previa antes de una revisión manual.
- **Localización de material de relleno del conducto**: con AP@50 del 88,3 % en `root_filling`, es útil para indexar y recortar regiones de interés en estudios de seguimiento.
- **Prototipos de control de calidad en flujos clínicos de investigación**: integrado en un pipeline de análisis de imágenes para señalizar casos que requieren revisión, siempre con supervisión humana.
- **Docencia y demostración técnica**: ejemplo funcional de fine-tuning de YOLO26S-SEG sobre un dataset médico pequeño, útil para formar a desarrolladores en segmentación de instancias aplicada a radiología.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación de RCT-PEARL:

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 54,3 % | 53,4 % |
| mAP@50-95 | 37,7 % | 33,7 % |
| Precision | 95,2 % | 94,1 % |
| Recall | 44,5 % | 43,4 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| treated_tooth | 98,5 % | 94,7 % | 97,0 % |
| root_filling | 88,3 % | 91,1 % | 81,3 % |
| separated_instrument | 7,3 % | 100,0 % | 0,0 % |
| missed_canal | 0,0 % | 100,0 % | 0,0 % |

El rendimiento global está dominado por las dos clases mayoritarias; las dos clases con muy pocas instancias (39 y 7 polígonos respectivamente) no se detectan de forma efectiva.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (variante S de YOLO a 640 px), es esperable que quepa en GPUs consumer, aunque el dato no está confirmado.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1 GPU (modelo no especificado).
- Cabe en GPU consumer: previsiblemente sí (variante S de YOLO), sin cifra confirmada.
- Opciones de despliegue: librería `ultralytics` (PyTorch); exportación a otros formatos vía Ultralytics no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia interna, el propio autor lo describe como un baseline YOLO26S-SEG; no se dispone de datos de alternativas comparables (por ejemplo, otras variantes YOLO de segmentación o modelos especializados en radiografía dental) en la información proporcionada.

## Limitaciones y advertencias

- **Clases minoritarias no funcionales**: `separated_instrument` (AP@50 7,3 %, recall 0,0 %) y `missed_canal` (AP@50 0,0 %, recall 0,0 %) no se detectan; el modelo no sirve para esas dos clases sin reentrenamiento o aumento de datos.
- **Recall global bajo (44,5 %)**: pese a la alta precisión (95,2 %), el modelo omite muchas instancias, lo que limita su uso en cribado sin revisión humana.
- **Licencia AGPL-3.0**: los pesos se produjeron con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- **Datos de uso investigador**: el dataset RCT-PEARL está marcado como "research use only"; cualquier uso clínico requiere validación regulatoria adicional.
- **Sin validación externa**: las métricas proceden de un único split de validación del propio dataset; no hay evaluación en conjuntos externos ni verificación independiente (`verified: false`).
- **Riesgo de alucinación visual**: como todo detector, puede producir falsos positivos en imágenes fuera de dominio (otras modalidades radiográficas, artefactos, baja calidad).
- **Sesgo de dominio**: entrenado solo con radiografías periapicales de una única fuente; la generalización a otros equipos, poblaciones o protocolos de adquisición no está demostrada.
- **Sin información de sesgos demográficos**: no se reportan análisis de equidad por edad, sexo o procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/rct-pearl-periapical-root-canal-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/rct-pearl-periapical-root-canal-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24033967
- Plataforma de entrenamiento (EVREN): https://evren.ssyz.org.tr/models/u9f8927a84422/periapikal-rontgende-kanal-tedavili-dis-ve-ko-yolo26s-seg
