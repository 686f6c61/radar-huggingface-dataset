# evilaliv3/rectina

## Resumen

Rectina es un conjunto de cuatro checkpoints de deteccion de tinta (ink detection) desarrollados por evilaliv3 para el Vesuvius Challenge, la iniciativa de lectura de los papiros carbonizados de Herculano mediante tomografia computerizada de rayos X. El modelo resuelve un problema concreto: dado un volumen de superficie renderizado a lo largo de la normal de una superficie tifxyz, asignar a cada pixel de superficie una puntuacion float32 entre 0 y 1 que indique si porta tinta. Los lectores de referencia del ecosistema son Reader v2 y Reader v3, y Rectina se presenta como una alternativa con mejoras medibles de AUC en la mayoria de unidades de evaluacion.

La familia se organiza en dos pares: Rectina m1 (checkpoint tras el primer paso de entrenamiento) y Rectina m2 (tras dos pasos adicionales), comparados respectivamente con Reader v2 y Reader v3; y una segunda familia reconstruida, Rectina m3 (al final de la etapa 2) y Rectina m4 (al final de las etapas 3 y 4), entrenada desde cero con la rama principal de villa y renders bicubicos. La arquitectura es una U-Net 3D con stem 2D (vesuvius_unet_3d_stem_2d) que opera sobre recortes de 17 x P x P pixeles, con P = 128 para m1 y P = 384 para m2.

El interes actual radica en que el Vesuvius Challenge publica datos abiertos y los lectores de tinta son el cuello de botella para reconstruir texto legible en papiros que no pueden abrirse fisicamente. Rectina se distribuye con licencia MIT y pesos PyTorch con configuracion embebida, lo que facilita su reproduccion con el codigo ink_detection de villa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net 3D con stem 2D (vesuvius_unet_3d_stem_2d), recorte de entrada 17 x P x P |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoint PyTorch con configuracion embebida |
| Tamano del repo | 1.7 GB (cuatro checkpoints, figuras y tarjetas) |
| Tamano de parche | 128 px (m1), 384 px (m2); m3 y m4 no disponible |
| Salida | score float32 entre 0 y 1 por pixel de superficie (no calibrado) |
| Fecha de creacion | 2026-10-31 |
| Ultima actualizacion | 2026-12-13 |

## Arquitectura y entrenamiento

Rectina emplea una U-Net 3D con stem 2D que procesa recortes de 17 x P x P pixeles extraidos de un volumen de superficie renderizado a lo largo de la normal de una superficie tifxyz. La configuracion embebida en cada checkpoint permite reconstruir la arquitectura sin ficheros externos, y la inferencia se realiza con el codigo ink_detection del proyecto villa. La salida es un mapa de scores float32 por pixel de superficie; los valores ordenan pixeles pero no son probabilidades calibradas, advertencia que el propio README de Reader v3 tambien hace explicita.

El entrenamiento de m1 y m2 usa datos abiertos del Vesuvius Challenge. El primer paso (s1) muestrea lotes de 64 parches de ocho rollos con cuotas por rollo: 0139 (12), 1667 (8), Paris4 (6), 0814 (7), 0009B (8), 0343P (5), 0500P2 (7) y 0172 (11), sobre el conjunto de etiquetas 43965c9d120c de 103 unidades (74 con etiquetas desplazadas entre resoluciones de escaneo y colocadas con transformacion y offset registrados, 5 unidades nativas con desplazamiento medido y 24 unidades compuestas). Rectina m1 es el checkpoint de ese paso y m2 continua desde m1 durante dos pasos adicionales cuyas cuotas por rollo no aparecen en la tabla publicada de la receta. La familia m3/m4 se entreno de nuevo con la rama principal de villa, renders bicubicos de las superficies de entrenamiento, limite de revisitacion del muestreador y las etapas s1, ft116k y s2 para m3, seguidas de s3 y s4 para m4. Cada modelo es una unica ejecucion con una sola semilla.

## Capacidades

- Deteccion de tinta pixel a pixel sobre superficies renderizadas de papiros carbonizados: devuelve un score float32 entre 0 y 1 por pixel de superficie.
- Lectura de volumenes de superficie renderizados a lo largo de la normal de una superficie tifxyz.
- Procesamiento de recortes 3D de 17 x P x P pixeles, con P = 128 en m1 y P = 384 en m2 (m3 y m4 sin dato publicado).
- Ranking de pixeles por probabilidad relativa de tinta, apto para umbralizado y segmentacion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision 2D generica, audio ni otras modalidades fuera de la CT volumetrica.

## Casos de uso

- Segmentacion de tinta en superficies de papiros de Herculano: el modelo recibe un volumen de superficie renderizado y produce un mapa de scores por pixel que permite aislar las zonas con trazos de tinta para su posterior lectura por los lectores del Vesuvius Challenge.
- Comparacion y seleccion de lectores en pipelines de investigacion: al ofrecer cuatro checkpoints con metricas AUC frente a Reader v2 y v3 en 14 unidades de evaluacion, permite elegir el checkpoint mas adecuado segun la unidad y el presupuesto de computo.
- Reproduccion de resultados del Vesuvius Challenge: los checkpoints con configuracion embebida y el codigo ink_detection de villa permiten reproducir las cifras publicadas (por ejemplo, AUC 0.8395 de m1 y 0.8466 de m2 en la unidad ag1).
- Analisis de superficies a distintas resoluciones de parche: m1 con parche de 128 px y m2 con parche de 384 px permiten evaluar el efecto del campo receptivo sobre la deteccion de trazos finos.
- Generacion de mapas de calor para inspeccion humana: los scores continuos permiten a los investigadores priorizar regiones de un rollo para revision manual o para entrenar modelos posteriores de reconocimiento de caracteres.
- Integracion en pipelines de reconstruccion de texto: los mapas de tinta sirven como entrada a etapas de binarizacion, segmentacion de letras y OCR aplicado a papiros virtualmente desenrollados.
- Evaluacion metodologica de lectores de tinta: la disponibilidad de cuatro checkpoints y de las unidades de evaluacion permite estudiar la variabilidad entre ejecuciones y la calibracion de scores.

## Benchmarks y rendimiento

Los resultados publicados se expresan como diferencia de AUC frente a Reader v2 y Reader v3 sobre 14 unidades de evaluacion (8 retenidas y 6 de control en el caso de m1 frente a v3).

| Modelo | Referencia | Unidades donde supera | Diferencia media de AUC |
|---|---|---|---|
| Rectina m1 | Reader v2 | 12 de 14 | +0.0192 |
| Rectina m1 | Reader v3 | 6 de 8 retenidas y 3 de 6 de control | no disponible |
| Rectina m2 | Reader v3 | 11 de 14 | +0.0104 |
| Rectina m3 | Reader v2 | 9 de 14 | +0.0072 |
| Rectina m3 | Reader v3 | 6 de 14 | -0.0047 |
| Rectina m4 | Reader v3 | 10 de 14 | +0.0056 |
| Rectina m4 | Reader v2 | 11 de 14 | +0.0175 |

Ejemplo concreto publicado: en la unidad ag1, Rectina m1 obtiene AUC 0.8395 y Rectina m2 obtiene AUC 0.8466. El autor advierte que las diferencias de m3 y m4 son pequenas frente a la variacion entre evaluaciones, que no se muestra dispersion entre semillas (cada modelo es una unica ejecucion), que no hay correccion por comparaciones multiples y que los scores no estan calibrados. Una comprobacion de solapamiento de claves de segmento no encontro ninguna de las 14 unidades entre los segmentos de las configuraciones de entrenamiento, aunque la comparacion es de segmentos y no de areas vecinas de un mismo volumen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repo es de 1.7 GB para los cuatro checkpoints, figuras y tarjetas, lo que da una cota superior del peso combinado de los pesos.
- GPU recomendadas: no disponible. Al ser una U-Net 3D sobre recortes de 17 x 128 x 128 (m1) y 17 x 384 x 384 (m2), m2 requiere mas memoria por parche que m1; no se publican cifras de VRAM.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: inferencia con PyTorch y el codigo ink_detection de villa, segun indica la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- Latencia y throughput: no disponibles.
- El programa lector y los componentes de render, lectura y conversion se publicaran junto con la carpeta de resultados del articulo, segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rectina m1 | U-Net 3D, parche 128 px | no disponible | no aplica | +0.0192 AUC medio sobre Reader v2 en 12/14 unidades | MIT | Hugging Face (evilaliv3/rectina) |
| Rectina m2 | U-Net 3D, parche 384 px | no disponible | no aplica | +0.0104 AUC medio sobre Reader v3 en 11/14 unidades | MIT | Hugging Face (evilaliv3/rectina) |
| Rectina m3 | U-Net 3D (villa, renders bicubicos) | no disponible | no aplica | +0.0072 sobre v2 (9/14); -0.0047 sobre v3 (6/14) | MIT | Hugging Face (evilaliv3/rectina) |
| Rectina m4 | U-Net 3D (villa, renders bicubicos) | no disponible | no aplica | +0.0056 sobre v3 (10/14); +0.0175 sobre v2 (11/14) | MIT | Hugging Face (evilaliv3/rectina) |
| Reader v2 | Lector de tinta del Vesuvius Challenge | no disponible | no aplica | referencia base | no disponible | no disponible |
| Reader v3 | Lector de tinta del Vesuvius Challenge | no disponible | no aplica | referencia base; scores no calibrados | no disponible | no disponible |

## Limitaciones y advertencias

- Los scores de salida son un ranking relativo de tinta, no probabilidades calibradas; no deben interpretarse como probabilidades absolutas sin calibracion.
- Cada modelo es una unica ejecucion con una sola semilla: no se muestra dispersion entre semillas.
- No hay correccion por comparaciones multiples en las cifras de AUC publicadas.
- Las diferencias de m3 y m4 frente a Reader v3 son pequenas frente a la variacion entre evaluaciones, por lo que la superioridad no es concluyente en todos los casos.
- La comprobacion de solapamiento entre unidades de evaluacion y segmentos de entrenamiento compara segmentos, no areas vecinas de un mismo volumen, por lo que no descarta por completo la proximidad espacial.
- Las cuotas por rollo de los pasos adicionales de m2 no estan en la tabla publicada de la receta.
- El programa lector y los componentes de render, lectura y conversion no estaban publicados en el momento de la model card; se anuncian junto con la carpeta de resultados del articulo.
- No se publican datos de sesgos, idiomas (no aplica), parametros totales, cuantizacion ni requisitos de hardware.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantias y con datos de entrenamiento procedentes del Vesuvius Challenge, cuyos terminos de uso de datos deben respetarse por separado.
- El modelo esta especializado en deteccion de tinta en CT de papiros; no es transferible a otras tareas de vision sin reentrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/evilaliv3/rectina
- Carpeta Rectina m1: https://huggingface.co/evilaliv3/rectina/tree/main/m1
- Tarjeta Rectina m1: https://huggingface.co/evilaliv3/rectina/blob/main/m1/README.md
- Tarjeta Rectina m2: https://huggingface.co/evilaliv3/rectina/blob/main/m2/README.md
- Tarjeta Rectina m3: https://huggingface.co/evilaliv3/rectina/blob/main/m3/README.md
- Tarjeta Rectina m4: https://huggingface.co/evilaliv3/rectina/blob/main/m4/README.md
- Commit inicial de m1 y m2: https://huggingface.co/evilaliv3/rectina/commit/6375fb761e97641d0ae814d59f4db09a1331aef2
- Articulo sobre m1 y m2 (PDF): https://github.com/evilaliv3/vesuvius-challenge-pipeline/blob/e4001d64956660fd5fe6c7a55e227d8eacccfdb1/results/db27c806-rectina/article.pdf
- Carpeta de resultados del pipeline: https://github.com/evilaliv3/vesuvius-challenge-pipeline/tree/e4001d64956660fd5fe6c7a55e227d8eacccfdb1/results/db27c806-rectina
- Vesuvius Challenge: https://scrollprize.org
