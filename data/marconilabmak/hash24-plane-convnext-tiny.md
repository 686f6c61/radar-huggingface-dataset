# marconilabmak/hash24-plane-convnext-tiny

## Resumen

HASH24 · plane · convnext-tiny es un clasificador de imagenes de ecografia obstetrica materno-fetal que asigna cada fotograma 2-D en modo B a una de nueve clases del conjunto de etiquetas HASH: abdomen, brain, femur, thorax, cervix, other, spine, placenta y heart_rate. Lo desarrolla el autor marconilabmak en el marco del proyecto HASH, orientado a la evaluacion comparativa de IA aplicada a ecografia en el punto de atencion.

El modelo es un ajuste fino de `facebook/convnext-tiny-224` sobre el split de entrenamiento del dataset HASH Kisenyi 2024, recogido en el Kisenyi Health Centre IV de Kampala (Uganda) en julio de 2024 con equipos Mindray DC-N3, Mindray DP-10 y Philips Lumify C5-2. Cuenta con 27.827.049 parametros y un tamano de repositorio de aproximadamente 0,1 GB en formato safetensors.

Su relevancia radica en que la evaluacion no se limita al split interno: el autor reporta resultados en conjuntos externos nunca usados para entrenamiento ni seleccion (hash_2025 y fetal_planes_db), con intervalos de confianza al 95 % obtenidos por bootstrap a nivel de paciente. El modelo se distribuye bajo licencia restringida y esta explicitamente marcado como uso exclusivo en investigacion, no como dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con bloques ConvNeXt), variante tiny a 224x224 |
| Parametros totales | 27.827.049 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin salida de texto) |
| Licencia | marconi-lab-restricted (campo `license: other`, `license_name: marconi-lab-restricted`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es ConvNeXt en su variante tiny, una red convolucional pura que moderniza el diseno de ResNet con convoluciones depthwise de kernel 7x7, normalizacion LayerNorm, activacion GELU e inversion de cuello de botella. Se parte del checkpoint preentrenado `facebook/convnext-tiny-224` y se reemplaza la cabeza de clasificacion por una de 9 clases. La entrada se procesa a 224x224 tras un preprocesado especifico: recorte del contenido no negro (pixel > 10), conversion a escala de grises replicada en 3 canales, relleno a cuadrado con negro, redimensionado bilineal a 224x224 y normalizacion por canal con media [0,485, 0,456, 0,406] y desviacion [0,229, 0,224, 0,225].

El entrenamiento usa AdamW con learning rate 0,0001, weight decay 0,05, schedule coseno con warmup 0,1, batch size 32, perdida de entropia cruzada con pesos inversos a la frecuencia de clase, y aumento de datos consistente en rotacion ±10 grados, random resized crop con escala 0,85-1, flip horizontal y variacion de brillo/contraste ±15 %. Se fijo semilla 42, con maximo de 50 epocas y early stopping con paciencia 8 sobre macro-F1 de validacion; se ejecutaron 18 epocas en una NVIDIA L4. Los splits son a nivel de paciente (ningun paciente aparece en mas de un split) y estan estratificados por dispositivo. El conjunto de entrenamiento es pequeno y desbalanceado: va de 33 imagenes de heart_rate a 403 de brain en entrenamiento, y de 14 a 125 en validacion.

## Capacidades

- Clasificacion de imagenes de ecografia obstetrica 2-D en modo B en 9 clases del conjunto de etiquetas HASH.
- Salida de probabilidades por clase (softmax sobre los logits), adecuada para umbralizacion y analisis de confianza.
- Evaluacion reportada con vistas restringidas: core4 (solo abdomen, brain, femur y thorax, con prediccion restringida a esas 4 clases) y vistas native, native_open y native_restricted.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo puramente discriminativo de vision.
- No dispone de modo de razonamiento ni de etiquetas think.
- Incluye en el repositorio utilidades de preprocesado (`hash_preprocessing.py` con `base_preprocess` y `to_tensor`, y `preprocessing.json`) para replicar exactamente el pipeline de inferencia.

## Casos de uso

- Clasificacion automatica de planos en estudios de ecografia obstetrica en el punto de atencion: el modelo etiqueta cada fotograma como abdomen, brain, femur, thorax, cervix, other, spine, placenta o heart_rate, lo que permite organizar y filtrar automaticamente capturas de un estudio sin revision manual previa.
- Control de calidad de adquisicion en programas de formacion: al clasificar los fotogramas se puede detectar si un operador ha obtenido los planos estandar esperados (vista core4) y senalar planos ausentes o mal etiquetados durante la sesion.
- Triaje y priorizacion de revision: las probabilidades por clase permiten ordenar los fotogramas por confianza y dirigir la atencion del experto hacia los casos ambiguos o de baja confianza, reduciendo el tiempo de revision en conjuntos grandes.
- Investigacion comparativa en el benchmark HASH: el modelo sirve como linea base reproducible (semilla 42, hiperparametros documentados) para comparar tecnicas de IA en ecografia materno-fetal, con evaluacion en conjuntos externos como hash_2025 y fetal_planes_db.
- Etiquetado asistido de nuevos datasets: dado su rendimiento en la vista core4 (0,986 de exactitud en el test interno y 0,966 en fetal_planes_db), puede usarse para preanotar fotogramas de las cuatro clases principales antes de la revision humana.
- Analisis retrospectivo de cohortes: aplicar el modelo a archivos de ecografia ya almacenados para estratificar estudios por planos presentes y estudiar la cobertura de planos por centro, dispositivo o periodo.
- Integracion en pipelines de investigacion con transformers: el modelo se carga con `AutoModelForImageClassification` y se ejecuta en CPU o GPU, lo que facilita su inclusion en cuadernos y scripts de analisis ya existentes.

## Benchmarks y rendimiento

Resultados reportados por el autor. Los valores son estimaciones puntuales con intervalos de confianza al 95 % obtenidos por bootstrap a nivel de paciente (1.000 remuestreos). Macro se refiere a la media no ponderada sobre clases; balanced accuracy es la media de sensibilidad; especificidad y AUROC son uno-contra-resto; Kappa es el de Cohen.

| Conjunto de evaluacion | Ambito | Vista | n | Exactitud | Balanced acc. | Macro F1 | Macro sens. | Macro spec. | Macro AUROC | Kappa |
|---|---|---|---|---|---|---|---|---|---|---|
| internal | internal | native | 435 | 0,830 (0,795-0,868) | 0,814 (0,769-0,856) | 0,784 (0,741-0,827) | 0,814 (0,769-0,856) | 0,979 (0,975-0,984) | 0,969 (0,960-0,977) | 0,798 (0,758-0,844) |
| internal | internal | core4 | 278 | 0,986 (0,968-1,000) | 0,978 (0,950-1,000) | 0,981 (0,956-1,000) | 0,978 (0,950-1,000) | 0,995 (0,990-1,000) | 0,999 (0,997-1,000) | 0,979 (0,953-1,000) |
| hash_2025 | primary | native | 127 | 0,795 (0,728-0,862) | 0,776 (0,690-0,851) | 0,765 (0,676-0,837) | 0,776 (0,690-0,851) | 0,975 (0,966-0,983) | 0,962 (0,939-0,979) | 0,756 (0,680-0,832) |
| hash_2025 | primary | core4 | 72 | 0,917 (0,848-0,973) | 0,910 (0,834-0,975) | 0,876 (0,767-0,962) | 0,910 (0,834-0,975) | 0,976 (0,958-0,992) | 0,989 (0,969-0,999) | 0,873 (0,776-0,958) |
| fetal_planes_db | primary | native | 2395 | 0,772 (0,743-0,803) | 0,763 (0,743-0,783) | 0,715 (0,683-0,744) | 0,763 (0,743-0,783) | 0,950 (0,943-0,956) | 0,960 (0,954-0,966) | 0,704 (0,667-0,742) |
| fetal_planes_db | primary | core4 | 1313 | 0,966 (0,957-0,976) | 0,967 (0,956-0,976) | 0,953 (0,940-0,966) | 0,967 (0,956-0,976) | 0,990 (0,987-0,993) | 0,998 (0,997-... | no disponible |

Mejor resultado en validacion HASH 2024: exactitud 0,848, balanced accuracy 0,840, macro-F1 0,823. La informacion proporcionada se trunca en la ultima fila (AUROC y Kappa de fetal_planes_db en vista core4), por lo que esos dos valores no estan disponibles. No se han publicado en la informacion disponible resultados de benchmarks en modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,8 millones de parametros en fp32 los pesos ocupan aproximadamente 111 MB, y en fp16 unos 56 MB, a lo que se suma la memoria de activaciones para lotes de imagenes 224x224.
- GPU recomendadas: el autor entreno en una NVIDIA L4; por tamano, el modelo cabe con holgura en cualquier GPU consumer reciente (por ejemplo RTX 3060, RTX 4070, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, sin requisitos especiales de memoria.
- Opciones de despliegue: libreria transformers (`AutoModelForImageClassification`), endpoints compatibles segun los tags del Hub (`endpoints_compatible`); no se documentan conversiones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la misma categoria (clasificacion de planos de ecografia fetal) con los que contrastar parametros, contexto, rendimiento o licencia. Como referencia estructural, el propio modelo parte de `facebook/convnext-tiny-224`, pero no se dispone de sus metricas en esta tarea concreta.

| Modelo | Parametros | Contexto / entrada | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marconilabmak/hash24-plane-convnext-tiny | 27.827.049 | imagen 224x224 | exactitud 0,830 en test interno (vista native) | marconi-lab-restricted | Hugging Face |
| facebook/convnext-tiny-224 | no disponible en la informacion | imagen 224x224 | no disponible para esta tarea | no disponible en la informacion | Hugging Face |
| Alternativas de clasificacion de planos fetales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivo en investigacion: el propio autor indica que no es un dispositivo medico, que no ha sido validado prospectivamente y que no debe usarse para decisiones clinicas.
- Licencia restrictiva (`marconi-lab-restricted`): las condiciones concretas de uso comercial no estan detalladas en la informacion disponible; debe consultarse al autor antes de cualquier uso fuera de investigacion.
- Tamano de muestra reducido y desbalanceado: heart_rate tiene solo 33 imagenes de entrenamiento y 14 de validacion, y spine 49 y 16, lo que limita la fiabilidad en esas clases.
- Caida de rendimiento fuera de dominio: la exactitud en vista native baja de 0,830 en el test interno a 0,795 en hash_2025 y 0,772 en fetal_planes_db, con macro-F1 de 0,715 en este ultimo.
- Dependencia fuerte del preprocesado: el modelo espera exactamente el pipeline descrito (recorte de contenido no negro, escala de grises replicada, relleno cuadrado, redimensionado bilineal y normalizacion con medias y desviaciones concretas); desviarse de el degrada las predicciones.
- Entrenado con un conjunto limitado de dispositivos (Mindray DC-N3, Mindray DP-10, Philips Lumify C5-2) y en un unico centro (Kisenyi Health Centre IV, Kampala); la generalizacion a otros equipos y sitios no esta garantizada.
- Ambito de entrada restringido a fotogramas 2-D en modo B de ecografia obstetrica; no se ha validado con otros tipos de imagen ni con otras modalidades.
- Riesgo de error en clases poco representadas y en la clase comodin "other"; las probabilidades deben interpretarse con cautela y con revision humana en el bucle.
- No se documentan sesgos demograficos ni analisis de subgrupos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marconilabmak/hash24-plane-convnext-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/marconilabmak/hash-kisenyi-2024-ultrasound-planes
- Modelo base: https://huggingface.co/facebook/convnext-tiny-224
- Ficheros incluidos en el repositorio: `hash_preprocessing.py`, `preprocessing.json` (disponibles en la URL del modelo)
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada
