# AbstractPhil/geofractal-agatha-diffusion-training

## Resumen

Agatha y Lia son dos modelos de texto a imagen de pequeno tamano (alrededor de 42 millones de parametros) desarrollados por AbstractPhil dentro de la biblioteca geofractal. El repositorio no contiene codigo de inferencia, sino los registros de entrenamiento de ambos modelos: pesos en distintos hitos, hojas de muestras, evaluaciones, sondas y registros. Ambos se entrenaron con la misma receta y sobre el mismo conjunto de datos (COCO 2014 a 256 px) para comparar dos disenos arquitectonicos.

Agatha es el diseno bajo prueba: un tronco transformer de un solo bloque seguido de seis torres expertas (cuatro de atencion con codificacion posicional rotatoria distinta y dos convolucionales) cuyos empujes se mezclan con pesos aprendidos por nivel de ruido y se integran mediante un oscilador amortiguado resuelto en forma cerrada. Lia es el control: un transformer plano de 13 bloques construido con las mismas piezas que el tronco de Agatha, sin torres ni oscilador.

El objetivo de ambos es flow matching: predecir la velocidad que lleva el ruido al latente de la imagen. La relevancia del repositorio es metodologica: documenta una comparacion controlada, con semillas multiples y criterio de decision fijado de antemano, en la que el control (Lia) supera al diseno experimental (Agatha) en todas las metricas. Es un caso de estudio sobre evaluacion rigurosa de arquitecturas de difusion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agatha: tronco transformer de 1 bloque + 6 torres expertas (4 de atencion con codificacion rotatoria cantor, beatrix, simplex y helix; 2 convolucionales: wide_resnet y frecuencia) + integrador de oscilador amortiguado. Lia: transformer de 13 bloques con modulacion layer-norm (estilo DiT) |
| Parametros totales | Agatha: 42.023.588. Lia: 42.907.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (256 tokens de latente de imagen: rejilla 2 x 2 de parches del latente 32 x 32 x 32 de FLUX.2; ancho 384, 6 cabezas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las leyendas se procesan con T5-base) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | no disponible (el repo contiene pesos crudos y promediados en hitos; tamano del repo 6,4 GB) |

## Arquitectura y entrenamiento

Agatha parte de un tronco transformer de un solo bloque que lee los tokens del latente y la leyenda. Sobre el, seis torres generan un empuje por token: cuatro torres de atencion, cada una con su propio codigo posicional rotatorio (cantor, beatrix, simplex, helix), y dos convolucionales (wide_resnet y una de frecuencia que opera sobre una entrada filtrada paso alto). Unos pesos aprendidos, un conjunto por nivel de ruido, mezclan los empujes, y un oscilador amortiguado resuelto en forma cerrada transforma la mezcla en la velocidad predicha. Es una reescritura completa de la version 1 tras una auditoria, con cada parte expresada como formula exacta y con pruebas. El objetivo es el camino recto de flow matching (Lipman et al.) y rectified flow (Liu et al.).

Lia se construyo con las mismas piezas de Agatha (mismos embeddings, mismas rutas de leyenda y de paso de tiempo, mismo bloque transformer) apiladas 13 veces y leidas por una capa lineal que arranca en cero. Sigue el patron de DiT (Peebles y Xie) con modulacion layer-norm que empieza en cero, sin las compuertas por rama de DiT. Su profundidad y tamano igualan a U-ViT-S/2 (13 capas, 44 M de parametros), y los 13 bloques quedan a un 2,1 % del recuento de parametros de Agatha. Ambos modelos comparten la representacion de imagen: parches 2 x 2 del latente 32 x 32 x 32 de FLUX.2 (256 tokens, ancho 384, 6 cabezas), estados de leyenda de T5-base leidos por atencion cruzada y el paso de tiempo mediante modulacion layer-norm que arranca en cero.

## Capacidades

- Generacion de imagenes a partir de texto (texto a imagen) mediante flow matching, a partir de leyendas procesadas con T5-base.
- Modelo de investigacion: su proposito es servir de banco de pruebas comparativo entre arquitecturas, no de generador de produccion.
- Agatha incorpora mezcla de expertos con pesos dependientes del nivel de ruido e integracion por oscilador amortiguado, lo que permite estudiar el efecto de geometrias posicionales multiples.
- Lia sirve como linea base reproducible de transformer plano para difusion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles; el procesamiento de texto depende de T5-base.

## Casos de uso

- Investigacion en arquitecturas de difusion: comparar el diseno de torres expertas con oscilador frente a un transformer plano bajo la misma receta, usando los pesos por hito y las semillas publicadas como referencia reproducible.
- Estudio de codificaciones posicionales: las cuatro torres de atencion de Agatha emplean codigos rotatorios distintos (cantor, beatrix, simplex, helix), lo que permite aislar el efecto de cada geometria en tareas de sintesis de imagen.
- Experimentos de flow matching a pequena escala: con 42 M de parametros y latentes de 256 tokens, el modelo es adecuado para pruebas en una sola GPU sobre COCO 2014 a 256 px.
- Docencia y divulgacion: el repositorio incluye registros de entrenamiento, hojas de muestras y sondas que ilustran como se disena un control experimental y como se interpretan FID, CLIP y perdida en validacion.
- Analisis de metodologia de evaluacion: el caso documenta un criterio de decision fijado antes de los experimentos y la comparacion de la dispersion entre semillas frente a la diferencia entre modelos.
- Reproduccion de lineas base: Lia, al igualar el tamano de U-ViT-S/2, puede emplearse como referencia de transformer plano en estudios comparativos con el mismo conjunto de datos.

## Benchmarks y rendimiento

COCO 2014 a 256 px, 100.000 pasos, pesos promediados (EMA):

| Metrica | Agatha semilla 0 | Agatha semilla 1 | Lia semilla 0 | Lia semilla 1 |
|---|---|---|---|---|
| Perdida en validacion (2.000 fotos, menor es mejor) | 0,9737 | 0,9734 | 0,9632 | 0,9629 |
| FID (5.000 prompts, guidance 3, menor es mejor) | 24,00 | 23,58 | 18,96 | 18,86 |
| CLIP score (guidance 3, mayor es mejor) | 22,56 | 22,67 | 23,44 | 23,44 |

Lia lidera en todas las metricas y en ambas semillas. Las dos semillas de cada modelo coinciden en torno a 0,0003 en perdida de validacion; la diferencia entre modelos es de 0,0105 en la semilla 0 y 0,0106 en la semilla 1, unas 36 veces la dispersion entre semillas de Agatha. El veredicto declarado es que el control gana.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 42 M de parametros, los pesos en precision completa ocupan del orden de 170 MB, y el repo completo pesa 6,4 GB por acumular hitos, muestras y registros.
- GPU recomendadas: no disponibles; por tamano, el modelo cabe en cualquier GPU consumer moderna, aunque el autor no publica requisitos.
- Cabe en GPU consumer: si, por el reducido numero de parametros; no se especifican modelos concretos.
- Opciones de despliegue: no disponibles; el repositorio no incluye codigo de inferencia y remite a la carpeta `src/geofractal/router/prefab/agatha_v2` de la biblioteca geofractal.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FID, COCO 256) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agatha | 42,0 M | 256 tokens de latente | 24,00 / 23,58 | cc-by-nc-sa-4.0 | Pesos y registros en HF |
| Lia | 42,9 M | 256 tokens de latente | 18,96 / 18,86 | cc-by-nc-sa-4.0 | Pesos y registros en HF |
| U-ViT-S/2 | 44 M | no disponible | no disponible | no disponible | Referencia bibliografica |

La comparativa se limita a los dos modelos del repositorio y a U-ViT-S/2 como referencia de tamano y conjunto de datos; no se dispone de resultados de FID de U-ViT-S/2 en la informacion proporcionada.

## Limitaciones y advertencias

- El diseno experimental de Agatha no supera a su control: Lia obtiene mejor perdida, FID y CLIP en ambas semillas, por lo que Agatha no es una opcion recomendable frente a un transformer plano del mismo tamano.
- Modelo de investigacion con 42 M de parametros y resolucion de 256 px: la calidad de generacion es propia de un banco de pruebas, no de un generador de uso general.
- Licencia cc-by-nc-sa-4.0: prohibido el uso comercial y obligacion de compartir bajo la misma licencia las obras derivadas.
- El repositorio no contiene codigo de inferencia; para ejecutar los modelos hay que acudir a la biblioteca geofractal.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue; las leyendas dependen de T5-base.
- Riesgo de alucinacion visual y de fidelidad limitada a la leyenda inherente a un modelo de este tamano y conjunto de datos (COCO).
- Los resultados se limitan a COCO 2014 a 256 px y a 100.000 pasos; no hay evidencia de generalizacion a otros dominios o resoluciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbstractPhil/geofractal-agatha-diffusion-training
- Biblioteca geofractal: https://github.com/AbstractEyes/geofractal
- Carpeta de codigo agatha_v2: https://github.com/AbstractEyes/geofractal/tree/main/src/geofractal/router/prefab/agatha_v2
- Documento AGATHA_V2_CORE.md: https://github.com/AbstractEyes/geofractal/blob/main/src/geofractal/router/prefab/agatha_v2/AGATHA_V2_CORE.md
- Version 1 de Agatha: https://github.com/AbstractEyes/geofractal/tree/main/src/geofractal/router/prefab/agatha
- Documento BEATRIX_CORE.md: https://github.com/AbstractEyes/geofractal/blob/main/src/geofractal/router/prefab/agatha/BEATRIX_CORE.md
- Registros COCO 256: https://huggingface.co/AbstractPhil/geofractal-agatha-diffusion-training/blob/main/coco256/README.md
- Flow matching (Lipman et al.): https://arxiv.org/abs/2210.02747
- Rectified flow (Liu et al.): https://arxiv.org/abs/2209.03003
- DiT (Peebles y Xie): https://arxiv.org/abs/2212.09748
- U-ViT (Bao et al.): https://arxiv.org/abs/2209.12152
- COCO (Lin et al.): https://arxiv.org/abs/1405.0312
