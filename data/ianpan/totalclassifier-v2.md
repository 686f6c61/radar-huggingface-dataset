# ianpan/totalclassifier-v2

## Resumen

TotalClassifier v2 es un modelo de clasificación de imagen médica multi-etiqueta desarrollado por ianpan, orientado a la detección de 117 estructuras anatómicas en tomografías computarizadas (CT). Se implementa sobre la librería `timm` y ofrece tres variantes con distintos compromisos entre precisión y coste computacional: Fast (MobileNetV4 Conv Small, entrada 192), Balanced (ConvNeXt Atto, entrada 224) y Large (ConvNeXt Small, entrada 320).

El modelo recibe una imagen 2D, una pila ordenada de cortes adyacentes o las tres vistas de un volumen CT, y produce 117 puntuaciones independientes por fotograma. No emplea estado recurrente: cada inferencia es independiente. Está pensado para investigación y requiere validación del punto de operación y la orientación sobre datos representativos antes de usar sus recortes en producción.

Su relevancia radica en que combina un rendimiento alto en la tarea (macro AP entre 94,19 % y 96,80 % en el conjunto de test oficial) con una huella de parámetros pequeña y una licencia permisiva Apache 2.0, lo que facilita su integración en pipelines de imagen médica y su reproducción experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV4 Conv Small / ConvNeXt Atto / ConvNeXt Small) con cabeza lineal multi-etiqueta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 192, 224 o 320 px según variante) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería timm, PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación multi-etiqueta construida sobre backbones de `timm`. Cada variante usa un backbone distinto: MobileNetV4 Conv Small (Fast, entrada 192), ConvNeXt Atto (Balanced, entrada 224) y ConvNeXt Small (Large, entrada 320). La entrada son tres fotogramas en orden RAS creciente, cada uno con cuatro ranuras de intensidad (ventanas de visualización). El stem se inicializa con pesos de ImageNet en los canales centrales y pesos vecinos a cero; durante el entrenamiento se reemplazan ambos vecinos por el centro el 25 % de las veces, y los extremos replican vecinos ausentes. Las cuatro ventanas se usan el 40 % del tiempo, una ventana estándar el 20 % y una ventana arbitraria el 40 %. Las características finales se agrupan espacialmente y se pasan a un clasificador lineal multi-etiqueta.

El entrenamiento utilizó exclusivamente TotalSegmentator CT v3.0.0 (1.624 estudios de entrenamiento, 120 de desarrollo, 80 de reserva, 109 de test oficial y 6 retenidos por riesgo de solapamiento). Se entrenó durante 20.000 pasos en 10 épocas, con batches de 192 centros muestreados equitativamente en los tres planos, semilla 42, AdamW, learning rate 0,0005, weight decay 0,01, 1.000 actualizaciones de warmup, decaimiento coseno hasta 0,000001, clipping de gradiente a 1,0 y BF16 mixto. La variante Large (I07) combina BCE enmascarada con una pérdida de máscara central de stride 4 ponderada a 0,25. Las variantes K01 y L02 sustituyen la mitad de la pérdida de clasificación por destilación binaria con temperatura 2 desde el modelo I07 congelado en su EMA final. Las exportaciones usan el EMA final y omiten el decodificador auxiliar, el profesor y los estados del optimizador.

## Capacidades

- Clasificación multi-etiqueta de 117 estructuras anatómicas en CT (incluye vértebra L6 en el índice 104).
- Procesamiento de imágenes 2D individuales, pilas ordenadas de cortes adyacentes o las tres vistas de un volumen CT.
- Generación de máscaras de recorte (crop) por órgano con margen configurable en milímetros.
- Funciones auxiliares para carga canónica de NIfTI, remuestreo a espaciado objetivo, exportación con ventanas y preparación de DICOM.
- Soporte de landmarks, tolerancia a huecos, buffers asimétricos y carga offline.
- Ajuste fino (fine-tuning) sobre los checkpoints publicados.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Segmentación asistida por recorte en radiología: el modelo puntúa cada corte y la función `crop` devuelve la región de interés de un órgano con margen en milímetros, lo que permite aislar volúmenes de hígado, pulmón u otras estructuras antes de un análisis posterior.
- Preprocesamiento de pipelines de imagen médica: al detectar las 117 estructuras en cada fotograma, se puede usar como filtro de control de calidad para descartar estudios con orientación atípica, artefactos metálicos o adquisiciones truncadas antes de pasarlos a un modelo de segmentación más pesado.
- Evaluación de concordancia con pseudo-etiquetas: el protocolo RSNA permite medir el acuerdo del modelo con TotalSegmentator 2.11.0 sobre 116 estructuras compartidas, útil para validar nuevos lotes de datos sin anotación experta.
- Investigación en clasificación multi-etiqueta: las tres variantes (Fast, Balanced, Large) permiten estudiar el compromiso precisión-coste en un mismo diseño, con macro AP de 94,19 % a 96,80 % en el test oficial.
- Integración en estaciones de trabajo con recursos limitados: la variante Fast (MobileNetV4 Conv Small, entrada 192) puede ejecutarse en CPU o GPU de gama baja para cribados preliminares, mientras que Large se reserva para análisis de mayor precisión.
- Control de calidad de adquisiciones DICOM: el flujo de ejemplo DICOM-a-resultados permite procesar series RSNA y comprobar la cobertura anatómica detectada antes de almacenar el estudio.
- Ajuste fino sobre cohortes propias: al publicarse los pesos y las instrucciones de reproducción, un equipo puede reentrenar o adaptar el modelo a un protocolo de adquisición concreto.

## Benchmarks y rendimiento

Conjunto de test oficial (109 estudios, rejilla original de 1,5 mm, todas las etiquetas, fotogramas adyacentes y autocast CUDA BF16):

| Variante | Checkpoint | Entrada | Backbone | Macro AP | Mean box IoU |
|---|---|---|---:|---|---:|---:|
| Fast | K01 | 192 | MobileNetV4 Conv Small | 94,19 % | 60,41 % |
| Balanced (por defecto) | L02 | 224 | ConvNeXt Atto | 95,35 % | 66,74 % |
| Large | I07 | 320 | ConvNeXt Small | 96,80 % | 72,96 % |

Evaluación externa bloqueada (200 series RSNA retenidas, acuerdo con pseudo-etiquetas de TotalSegmentator 2.11.0 en 116 estructuras compartidas):

| Variante | Native AP | Isolated AP | 1,5 mm AP | 1,5 mm box IoU |
|---|---:|---:|---:|---:|
| Fast | 94,00 % | 92,92 % | 94,29 % | 59,37 % |
| Balanced | 95,43 % | 94,57 % | 95,68 % | 66,33 % |
| Large | 96,66 % | 95,85 % | 96,92 % | 72,86 % |

La métrica macro AP promedia las etiquetas dentro de cada plano anatómico y luego los tres planos por igual. El mean IoU promedia los estudios positivos por etiqueta y las etiquetas por igual. Las cajas usan umbral 0,4 y sin padding. La inferencia nativa usa cortes ordenados sin información de espaciado; la inferencia aislada repite el corte central; el protocolo de 1,5 mm remuestrea el CT e interpola los logits a los centros nativos antes de puntuar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,2 GB y las entradas son de 192 a 320 px, por lo que el consumo es reducido.
- GPU recomendadas: no se especifican en la información disponible; el ejemplo de la model card usa `device="cpu"` y la evaluación oficial emplea autocast CUDA BF16, lo que implica soporte de GPU con BF16.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte BF16 o FP16, dado el tamaño del repositorio y la resolución de entrada; no se indican modelos concretos.
- Opciones de despliegue: paquete Python propio (`totalclassifier`) instalable como wheel desde el repositorio de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El propio modelo se compara internamente entre sus tres variantes (Fast, Balanced y Large), cuyos datos aparecen en la sección de benchmarks.

## Limitaciones y advertencias

- Uso exclusivamente para investigación; no está validado para diagnóstico clínico ni para establecer la ausencia de un órgano o excluir patología.
- El modelo no tiene estado recurrente: cada fotograma se puntúa de forma independiente.
- La evaluación externa RSNA mide acuerdo con pseudo-etiquetas de TotalSegmentator, no con verdad experta independiente; los errores del profesor pueden afectar los resultados.
- El conjunto de reserva excluye L6 por falta de ejemplos positivos; el índice 104 es `vertebrae_L6` y nunca debe mapearse a la clase S1 antigua.
- Lesiones grandes, cambios postoperatorios, artefactos metálicos, adquisiciones oblicuas, escaneos truncados y anatomía atípica pueden degradar el rendimiento.
- Es necesario validar el punto de operación y la orientación sobre datos representativos antes de usar un recorte.
- La agrupación de estudios reduce el riesgo de duplicados conocidos, pero no garantiza la independencia entre pacientes.
- Licencia Apache 2.0: permite uso comercial, pero las advertencias clínicas y de validación siguen aplicando.
- No dispone de inferencia alojada; el paquete implementa una interfaz PyTorch propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianpan/totalclassifier-v2
- Repositorio GitHub: https://github.com/i-pan/totalclassifier-v2
- Registro de experimentos: https://github.com/i-pan/totalclassifier-v2/blob/v2.0.0/docs/ledger.csv
- Instrucciones de reproducción: https://github.com/i-pan/totalclassifier-v2/blob/v2.0.0/docs/REPRODUCE.md
- Dataset TotalSegmentator CT v3.0.0: https://zenodo.org/records/22688904
