# LibreYOLO/LibreYOLO26s-seg

## Resumen

LibreYOLO26s-seg es el modelo de segmentacion de instancias de tamano "small" de la familia LibreYOLO26, publicada por el proyecto de codigo abierto LibreYOLO. Ejecuta segmentacion de instancias en tiempo real sobre las 80 clases de COCO, con una convincente relacion entre precision y coste computacional, a diferencia de otros modelos de la categoria que priorizan la precision maxima. Por tanto, resulta una opcion interesante para poner en produccion en entornos con recursos limitados.

Trabaja con entradas de 640 x 640 pixeles y alcanza un Mask mAP 50:95 de 43,48 en COCO val2017 con solo 9,74 millones de parametros y 31,6 GFLOPs. Sobre una NVIDIA T4 procesa una imagen en 4,84 ms, lo que lo hace compatible con despliegues en tiempo real sobre hardware modesto. Es un fine-tune de LibreYOLO26s y se distribuye bajo licencia Apache 2.0, con pesos en formato PyTorch (`.pt`) y una libreria propia, `libreyolo`, para su uso.

Su relevancia actual radica en que ofrece una alternativa permisiva en licencia a modelos de segmentacion tipo YOLO cuyos pesos se publican bajo licencias mas restrictivas o con modelos de licenciamiento comercial negociado. Al ser Apache 2.0 y estar construido sobre componentes abiertos (backbone HGNetv2 de D-FINE, entrenado a partir de pesos ImageNet de PaddleClas), reduce la friccion legal para adoptarlo en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO de segmentacion de instancias (backbone HGNetv2) |
| Parametros totales | 9,74 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (vision por computador; entrada de 640 x 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), 39,6 MB |

## Arquitectura y entrenamiento

LibreYOLO26s-seg es un modelo de segmentacion de instancias en una etapa, de la familia YOLO, con un backbone HGNetv2 y una cabeza que produce simultaneamente cajas, clases y mascaras por instancia. La entrada es de 640 x 640 pixeles y el modelo opera sobre las 80 clases de COCO.

El entrenamiento se realizo en varias fases documentadas por el autor: el backbone HGNetv2 parte del checkpoint de D-FINE entrenado en Objects365 (`dfine_m_obj365.pth`), que a su vez inicio desde pesos ImageNet de PaddleClas; despues, el detector completo se entreno sobre Objects365 v2 (dando lugar a LibreYOLO26s-obj365); luego se hizo fine-tuning en COCO train2017 para obtener LibreYOLO26s; y, finalmente, ese detector se ajusto para segmentacion de instancias sobre COCO train2017, produciendo este modelo. No se detalla en la informacion disponible el numero total de tokens ni el uso de tecnicas de RLHF/DPO (no aplica a un modelo visual).

## Capacidades

- Segmentacion de instancias: genera mascaras por objeto individual junto a su caja y clase, para las 80 categorias de COCO.
- Deteccion de objetos (cajas delimitadoras), derivada de la misma cabeza.
- Inferencia en tiempo real: 4,84 ms por imagen en una NVIDIA T4 a 640 x 640.
- Uso orientado a fotograma individual (imagen estatica o fotograma de video); no se declara seguimiento temporal de objetos.
- Entrenamiento y fine-tuning disponibles en la misma libreria `libreyolo` para adaptar el modelo a otras clases.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades linguisticas: no aplica, es un modelo puramente visual.

## Casos de uso

- Automatizacion industrial y control de calidad: en una linea de fabricacion, el modelo segmenta cada pieza en la imagen para medir su area o detectar defectos por region; sus 4,84 ms en T4 permiten inspeccionar decenas de imagenes por segundo.
- Analitica de video en tiempo real: en camaras de vigilancia o contar personas y vehiculos, la segmentacion por instancia permite filtrar por forma y tamano, no solo por caja.
- Agricultura de precision: segmentar frutos, hojas o malas hierbas en imagenes de campo para calcular cobertura y estimar cosecha, con hardware tipo Jetson o GPU de bajo coste.
- Moda y comercio electronico: segmentar prendas y accesorios en fotos de producto para generar fondos transparentes por objeto, integrarlo en un pipeline automatico de catalogo.
- Robo y manipulacion: obtener mascaras de los objetos de la escena para calcular la region de agarre antes de planificar con el brazo robotico; el bajo coste de inferencia encaja en bucles de control.
- Edicion de imagen y aumento automatico: segmentar objetos para aplicar mascaras o composiciones por instancia en herramientas de edicion o generacion aumentada.
- Conteo biologico y medioambiental: segmentar animales o plantas en imagenes de trampas de camara para conteo automatico y seguimiento de poblaciones con despliegue embarcado.

## Benchmarks y rendimiento

Resultados declarados por el autor en COCO val2017 (mascaras, metrica Mask mAP 50:95; valores no verificados de forma independiente):

| Modelo | Mask mAP 50:95 | Parametros (M) | FLOPs (G) | Latencia T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-seg | 36,3 | 3,61 | 9,8 | 2,34 |
| LibreYOLO26s-seg | 43,48 | 9,74 | 31,6 | 4,84 |
| LibreYOLO26m-seg | 45,4 | 13,41 | 45,7 | 6,08 |
| LibreYOLO26l-seg | 48,0 | 33,13 | 106,1 | 10,52 |
| LibreYOLO26xl-seg | 49,5 | 57,46 | 189,0 | 16,13 |

El dato oficial del model-index para LibreYOLO26s-seg es Mask mAP 50:95 = 43,48 en COCO val2017.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita, pero con 9,74 M de parametros (39,6 MB en `.pt`) la huella es muy inferior a 1 GB incluso con activaciones a 640 x 640; cabe con holgura en cualquier GPU.
- GPU recomendadas: NVIDIA T4 (referencia del autor, 4,84 ms por imagen), y por encima cualquier RTX 30/40, A10, L4, A100 o H100.
- Cabe en GPU de consumo: si, incluidas RTX 4090, RTX 3080, RTX 3060 e incluso GPUs integradas via inferencia con cuantizacion o en CPU para aplicaciones de baja tasa.
- Opciones de despliegue: la libreria oficial `libreyolo` (a partir de la version 1.10.0); no se documentan exportaciones a GGUF, vLLM, TGI o similar en la informacion disponible.
- Latencia y throughput: 4,84 ms por imagen en NVIDIA T4 (unos 206 fotogramas por segundo en teoria, sin contar pre/postprocesado); no se aportan cifras de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Mask mAP 50:95 | Latencia de referencia | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LibreYOLO26s-seg | 9,74 | 43,48 | 4,84 ms (T4) | Apache 2.0 | Hugging Face + libreria `libreyolo` |
| LibreYOLO26n-seg | 3,61 | 36,3 | 2,34 ms (T4) | Apache 2.0 | misma coleccion |
| LibreYOLO26m-seg | 13,41 | 45,4 | 6,08 ms (T4) | Apache 2.0 | misma coleccion |
| Modelos YOLO de segmentacion de terceros (p. ej. Ultralytics YOLO11-seg, YOLOv8-seg) | no disponible | no disponible | no disponible | no disponible en la informacion | no disponible |

No se proporcionan datos comparativos frente a otros detectores/segmentadores publicados; la comparativa se limita, por tanto, a la propia familia LibreYOLO26.

## Limitaciones y advertencias

- Rendimiento limitado al dominio de entrenamiento: esta ajustado a las 80 clases de COCO; en clases fuera de ese conjunto o en dominios muy distintos (imagenes medicas, aereas) puede requerir fine-tuning y mostrar mermas notables.
- Sesgos de los datos: hereda los sesgos de Objects365 v2 y COCO train2017 en cuanto a distribucion demografica, geografica y de iluminacion; no se documentan analisis de sesgo especificos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si puede producir segmentaciones erroneas o detecciones falsas en condiciones adversas (oclusiones, objetos pequenos, baja resolucion).
- Limitaciones de resolucion: la entrada esta fijada a 640 x 640; objetos muy pequenos o de gran escala pueden segmentarse con bordes poco precisos.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin royalties, siempre que se mantenga el aviso de licencia y se respeten los creditos listados en el archivo NOTICE.
- Caveats de produccion: los resultados de benchmark son declarados por el autor y no verificados de forma independiente; el modelo es reciente (publicado el 24 de diciembre de 2026) con solo 217 descargas y 1 like en el momento de redactar la ficha, por lo que falta validacion de la comunidad.
- Compatibilidad: depende de la libreria `libreyolo` desde la version 1.10.0; los formatos de exportacion a otros runtimes no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-seg
- Repositorio GitHub principal: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper y metodologia: https://github.com/LibreYOLO/libreyolo26
- Documentacion: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido en Colab: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos del backbone D-FINE (Objects365): https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
