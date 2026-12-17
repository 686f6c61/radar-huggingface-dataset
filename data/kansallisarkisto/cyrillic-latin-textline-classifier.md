# Kansallisarkisto/cyrillic-latin-textline-classifier

## Resumen

`cyrillic-latin-textline-classifier` es un clasificador de imagenes basado en ConvNeXt Tiny, desarrollado por Kansallisarkisto (Archivos Nacionales de Finlandia) en el marco del proyecto ArchXAI, financiado por el Central Baltic Programme. Su tarea es binaria: determinar si una imagen de linea de texto (manuscrita o impresa) esta escrita en alfabeto cirilico o latino.

El modelo resuelve un problema concreto de los pipelines de HTR (handwritten text recognition) y OCR: en corpus historicos de archivos nacionales de Estonia, Finlandia y Letonia conviven documentos en cirilico y en alfabeto latino, y cada linea debe enrutarse al modelo de reconocimiento de texto correcto. Este clasificador actua como etapa previa de enrutamiento, evitando aplicar un modelo cirilico a lineas latinas o viceversa.

Es relevante porque los corpus archivisticos multilingues y multi-escritura son habituales en instituciones de patrimonio documental, y un clasificador ligero (ConvNeXt Tiny, imagenes de 96 x 768 px) permite filtrar lineas antes de invocar modelos de reconocimiento mas costosos. El modelo se publica con licencia Apache 2.0 y un repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt Tiny (red convolucional, clasificador de imagenes) |
| Parametros totales | no disponible (ConvNeXt Tiny de torchvision, del orden de decenas de millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 96 x 768 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasifica escritura, no idioma; datos de entrenamiento en finlandes, sueco, estonio, leton y aleman en alfabeto latino, mas cirilico) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,3 GB; pesos de PyTorch/torchvision presumiblemente, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de ConvNeXt Tiny inicializado con pesos ImageNet-1k de torchvision y se ajusta fino para clasificacion binaria (`0 = cyrillic`, `1 = latin`). La entrada es una unica imagen RGB de una linea horizontal de texto, redimensionada a 96 x 768 pixeles sin conservar la relacion de aspecto. La salida son dos logits.

El conjunto de entrenamiento contiene 225 759 lineas (164 299 latinas y 61 460 cirilicas, un 27,2 %), procedentes de documentos historicos manuscritos e impresos de los archivos nacionales de Estonia, Finlandia y Letonia, mas 19 942 lineas sinteticas de texto impreso latino (8,8 % del total). El muestreo por epoca aplica pesos por linea: una linea de un documento con n lineas pesa 1/raiz(n), y los pesos se escalan para que las lineas cirilicas representen el 40 % del peso total de muestreo. Se extraen 120 000 lineas por epoca durante 15 epocas, con batch size 32, optimizador Adam y learning rate 0,0001. Se usa media exponencial de pesos (decay 0,9997) y se selecciona el checkpoint por mejor AUC de validacion (0,9991), correspondiente a la epoca 14.

La validacion (10 208 lineas) y el test (11 590 lineas) se construyen reteniendo paginas completas: cada pagina pertenece a un unico conjunto, aunque las colecciones si aparecen en entrenamiento. Las colecciones con menos de 5 paginas solo estan en entrenamiento. Las etiquetas provienen mayoritariamente de las transcripciones de ground truth (escritura de las letras), complementadas con metadatos a nivel de documento y etiquetado asistido por OCR con revision manual en parte de los datos nuevos. Una linea se etiqueta como cirilica si contiene al menos una letra cirilica, aunque sea una sola palabra dentro de una linea latina; las lineas solo de digitos o puntuacion se etiquetan como latinas.

## Capacidades

- Clasificacion binaria de escritura (cirilico frente a latino) sobre imagenes de lineas de texto manuscritas o impresas.
- Deteccion de lineas mixtas: una linea con una sola palabra cirilica se clasifica como cirilica.
- Integracion como etapa de enrutamiento en pipelines de HTR/OCR.
- Entrada de imagen RGB de 96 x 768 px, redimensionado sin mantener aspecto.
- Salida de dos logits con regla de decision a umbral 0,5.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador de imagenes.

## Casos de uso

- Enrutamiento en pipelines HTR de archivos nacionales: cada linea de una pagina digitalizada se clasifica antes de pasar al modelo de reconocimiento correspondiente (cirilico o latino), evitando errores de transcripcion por aplicar el alfabeto equivocado.
- Procesamiento de corpus historicos multilingues: en colecciones de Estonia, Finlandia y Letonia con documentos en varios alfabetos, el modelo separa automaticamente las lineas y permite segmentar el corpus por escritura antes de la transcripcion.
- Digitalizacion de fondos mixtos en bibliotecas y archivos: permite estimar la proporcion de lineas cirilicas y latinas de un lote de imagenes sin transcripcion completa, util para planificar recursos de reconocimiento.
- Control de calidad de transcripciones: comparar la escritura predicha por el clasificador con la del texto transcrito para detectar lineas mal asignadas a un modelo OCR.
- Filtrado previo en proyectos de investigacion: seleccionar subconjuntos de lineas cirilicas para estudios linguisticos o para entrenar modelos de reconocimiento especificos.
- Clasificacion de lineas en documentos con cambios de escritura: paginas con titulos o anotaciones en cirilico dentro de un documento principalmente latino se detectan linea a linea, algo que un clasificador a nivel de documento no captaria.
- Preprocesado en sistemas de bajo coste: al ser ConvNeXt Tiny con entrada de 96 x 768 px, puede ejecutarse en CPU o GPU modesta como etapa previa a modelos de reconocimiento mucho mas pesados.

## Benchmarks y rendimiento

Resultados en el conjunto de test (11 590 lineas: 2 548 cirilicas y 9 042 latinas, 648 paginas de 244 colecciones), con intervalos de confianza del 95 % obtenidos por 300 remuestreos de paginas completas:

| Metrica | Lineas | Resultado |
|---|---|---|
| cirillic found (recall de cirilico) | 2 548 | 97,1 % (96,1 - 98,1) |
| latin correct | 9 042 | 99,0 % (98,6 - 99,3) |
| Balanced accuracy | 11 590 | 98,0 % (97,4 - 98,6) |
| Overall accuracy | 11 590 | 98,6 % (depende de la mezcla de clases) |
| AUC (cirilico frente a latino) | 11 590 | 0,9982 (0,9974 - 0,9988) |

Desglose por tipo de coleccion:

| Colecciones | Lineas (cirilico / latino) | cirillic found | latin correct | AUC |
|---|---|---|---|---|
| Todas las lineas de test | 11 590 (2 548 / 9 042) | 97,1 % (96,1 - 98,1) | 99,0 % (98,6 - 99,3) | 0,9982 (0,9974 - 0,9988) |
| Colecciones de una sola escritura (una escritura es al menos el 95 % de las lineas) | 9 389 (1 537 / 7 852) | 99,0 % (98,5 - 99,5) | 99,6 % (99,4 - 99,7) | 0,9995 (0,9990 - 0,9998) |
| Colecciones de escritura mixta (ambas escrituras presentes) | 2 201 (1 011 / 1 190) | 94,2 % (91,2 - 96,3) | 95,2 % (92,9 - 97,1) | 0,9877 (0,9812 - 0,9920) |

AUC de validacion del checkpoint seleccionado: 0,9991.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. ConvNeXt Tiny con entrada de 96 x 768 px es un modelo pequeno; el repositorio completo ocupa 0,3 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible. Por tamano del modelo (ConvNeXt Tiny), es adecuado para GPUs consumer como RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: si, por el tamano de la arquitectura (ConvNeXt Tiny); no se han publicado cifras concretas de VRAM.
- Opciones de despliegue: no disponible en la informacion proporcionada. Al ser un modelo de vision de PyTorch/torchvision, el despliegue natural seria via PyTorch o TorchServe, pero no se documentan opciones en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El modelo es especifico de una tarea de nicho (clasificacion de escritura cirilico/latino en lineas de texto historico) y no se han identificado alternativas comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Las cifras de evaluacion son optimistas: las paginas de test estan retenidas, pero otras paginas de las mismas colecciones estaban en entrenamiento, y paginas vecinas de un documento o volumen se parecen entre si. En colecciones no vistas en entrenamiento la calidad sera menor.
- Las colecciones con menos de 5 paginas no aparecen en el test; su comportamiento no esta medido.
- El modelo clasifica escritura, no idioma: la etiqueta `latin` agrupa finlandes, sueco, estonio, leton y aleman.
- Las lineas solo de digitos o puntuacion se etiquetan como `latin`, pero no tienen escritura propia y la decision del modelo sobre ellas no es fiable.
- El rendimiento en colecciones de escritura mixta es notablemente inferior (recall de cirilico 94,2 %, AUC 0,9877) que en colecciones de una sola escritura (99,0 % y 0,9995).
- La exactitud global (98,6 %) depende de la mezcla de clases del conjunto evaluado; deben leerse las metricas por clase.
- La salida es un par de logits con umbral 0,5; no se documentan calibracion de probabilidades ni umbrales alternativos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de la licencia.
- No se documentan sesgos especificos ni riesgos de alucinacion (no es un modelo generativo), pero el dominio de entrenamiento se limita a documentos historicos de archivos de Estonia, Finlandia y Letonia, por lo que la generalizacion a otras tradiciones tipograficas o manuscritas no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kansallisarkisto/cyrillic-latin-textline-classifier
- ConvNeXt Tiny en torchvision: https://docs.pytorch.org/vision/main/models/generated/torchvision.models.convnext_tiny.html
- Proyecto ArchXAI (Central Baltic Programme): https://centralbaltic.eu/project/archxai/
