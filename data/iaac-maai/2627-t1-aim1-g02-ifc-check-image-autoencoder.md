# iaac-maai/2627-t1-aim1-g02-ifc-check-image-autoencoder

## Resumen

El modelo `iaac-maai/2627-t1-aim1-g02-ifc-check-image-autoencoder` es un autoencoder convolucional de pequeno tamano (593.009 parametros) entrenado para detectar elementos BIM (Building Information Modeling) atipicos a partir de renders de IFCNet. Lo desarrolla el equipo 2 del hackathon de la asignatura AI Methods I del Master in AI for Architecture & Business Innovation (MaAI) del IAAC, en noviembre de 2026. El modelo aprende a reconstruir 18 clases comunes de elementos IFC y, cuando la reconstruccion es pobre, marca el elemento como "inusual" para revision humana. Ademas, el vector latente (64 dimensiones) permite una busqueda de similitud sobre una galeria de elementos.

El modelo resuelve un problema concreto de control de calidad en flujos BIM: detectar elementos anomalos o mal modelados sin necesidad de etiquetas de anomalia durante el entrenamiento. Se distribuye como fichero ONNX (inferencia en CPU) con licencia MIT, lo que facilita su integracion en herramientas de escritorio o pipelines ligeros. Su tamano reducido y su dependencia de renders limpios de IFCNet limitan su uso a prototipos y entornos academicos.

No se dispone de informacion sobre arquitectura transformer, contexto o idiomas: es un modelo puramente visual, no linguistico, por lo que las filas correspondientes se marcan como no disponibles o no aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional (`conv_64`), capa de salida lineal |
| Parametros totales | 593.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 64 x 64) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32) |
| Idiomas soportados | no aplica (modelo de imagenes) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`) + `config.json` + `gallery.npz` |
| Entrada | `image` float32 `[batch, 1, 64, 64]` |
| Salidas | `reconstruction` `[batch, 1, 64, 64]`, `latent` `[batch, 64]`, `score` `[batch]` |
| Umbral de decision | 0.0340 (percentil 95 del score en validacion normal) |
| Preprocesado | escala de grises, redimensionar a 64 x 64, normalizar 0-1, invertir (`x = 1 - x`) |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional con cuello latente de 64 dimensiones y 593.009 parametros. La entrada es una imagen en escala de grises de 64 x 64 pixeles con el objeto claro sobre fondo oscuro (tras invertir). El codificador comprime la imagen a un vector latente de 64 dimensiones y el decodificador la reconstruye; la perdida de entrenamiento es MSE de reconstruccion. El score de anomalia se define como el MSE de reconstruccion dividido por la masa de pixeles del objeto (media de pixeles + 0.001), una correccion introducida para mitigar el sesgo de tamano que hacia que los objetos finos se puntuaran como mas normales.

Los datos provienen de IFCNet (IFCNetCore, renders multi-vista PNG) con 20 clases IFC y 12 vistas por objeto. Se usaron 3 vistas por objeto, como maximo 300 objetos por clase, en escala de grises de 64 x 64: 11.931 imagenes de entrenamiento, 1.986 de validacion y 7.137 de test, con la validacion separada por objeto. Las clases normales de entrenamiento son 18 (AirTerminal, Beam, CableCarrierFitting, CableCarrierSegment, Door, DuctFitting, DuctSegment, Furniture, Lamp, Outlet, PipeFitting, PipeSegment, Plate, SanitaryTerminal, Slab, SpaceHeater, Valve, Wall); las clases de anomalia (`IfcStair`, `IfcRailing`) solo aparecen en test. El entrenamiento fue de 30 epocas con Adam (lr 1e-3), batch 128, MSE como perdida y seleccion de la mejor epoca por MSE de validacion, ejecutado en CPU. El autor indica que el modelo no esta completamente entrenado y usa una sola semilla.

## Capacidades

- Deteccion de anomalias en renders de elementos BIM: devuelve un score y un veredicto ("typical" o "unusual object, check it") segun el umbral 0.0340.
- Reconstruccion de imagenes de 64 x 64 en escala de grises.
- Extraccion de un vector latente de 64 dimensiones para busqueda de similitud.
- Busqueda de los 5 elementos mas similares en una galeria de 360 elementos (20 por clase) mediante similitud coseno sobre el latente normalizado L2.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de proposito especifico.
- No dispone de modo de razonamiento, vision general, audio ni generacion de texto.

## Casos de uso

- Control de calidad en modelos BIM: un coordinador sube el render de un elemento y el modelo devuelve un score; si supera el umbral, el elemento se marca para revision manual. Adecuado por su inferencia ligera en CPU y su integracion via ONNX.
- Triaje de elementos atipicos en modelos grandes: procesar por lotes renders de elementos y priorizar la revision humana solo de los que superan el umbral, reduciendo el trabajo manual.
- Busqueda de elementos similares en una galeria: dado un elemento nuevo, recuperar los 5 mas parecidos de la galeria de 360 elementos para comparar geometria o clase IFC.
- Prototipado rapido en herramientas de escritorio: al ser un ONNX de menos de 600.000 parametros, puede embeberse en aplicaciones de arquitectura sin infraestructura de GPU.
- Docencia y experimentacion academica: servir como base reproducible para comparar autoencoders densos y convolucionales en deteccion de anomalias sobre IFCNet.
- Filtro previo en pipelines de validacion IFC: descartar elementos claramente tipicos antes de aplicar comprobaciones geometricas o semanticas mas costosas.
- Generacion de embeddings para clustering exploratorio de elementos BIM: usar el latente de 64 dimensiones para agrupar elementos por similitud visual.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre IFCNet (misma particion y semilla, 30 epocas):

| Modelo | Parametros | Val MSE | Test MSE | ROC AUC | Precision | Recall | P@5 |
|---|---|---|---|---|---|---|---|
| dense_16 | 4.334.864 | 0.00179 | 0.00180 | 0.821 | 0.399 | 0.396 | 0.496 |
| dense_64 | 4.347.200 | 0.00154 | 0.00154 | 0.810 | 0.391 | 0.420 | 0.506 |
| conv_16 | 199.745 | 0.00158 | 0.00158 | 0.884 | 0.449 | 0.515 | 0.507 |
| conv_64 (este modelo) | 593.009 | 0.00055 | 0.00056 | 0.891 | 0.467 | 0.627 | 0.534 |

Referencias de P@5: pixeles crudos 0.504, aleatorio 0.063. El modelo conv_64 es el mejor de la comparativa interna en MSE, ROC AUC, precision, recall y P@5, aunque con valores absolutos modestos en precision y P@5.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo se ejecuta en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no necesarias. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa frente a CPU por el tamano del modelo.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion en aplicaciones Python via `onnxruntime` y `huggingface_hub`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (593.009 parametros, entrada 64 x 64) se espera latencia muy baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | ROC AUC | Precision | Recall | P@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| conv_64 (este modelo) | 593.009 | 64 x 64 gris | 0.891 | 0.467 | 0.627 | 0.534 | MIT | ONNX en Hugging Face |
| conv_16 | 199.745 | 64 x 64 gris | 0.884 | 0.449 | 0.515 | 0.507 | no disponible | comparativa interna del autor |
| dense_64 | 4.347.200 | 64 x 64 gris | 0.810 | 0.391 | 0.420 | 0.506 | no disponible | comparativa interna del autor |
| dense_16 | 4.334.864 | 64 x 64 gris | 0.821 | 0.399 | 0.396 | 0.496 | no disponible | comparativa interna del autor |

No se dispone de comparacion con modelos externos de deteccion de anomalias en BIM en la informacion proporcionada.

## Limitaciones y advertencias

- Muchas falsas alarmas: precision 0.467; las anomalias son el 6 % del test y el umbral marca el 5 % de las imagenes normales.
- Se pierde aproximadamente un tercio de las anomalias (recall 0.627), sobre todo barandillas y escaleras de formas simples y compactas.
- Sesgo de tamano: el score divide por la masa de pixeles para corregir el sesgo de MSE, pero objetos muy pequenos o muy grandes pueden puntuarse mal.
- Similitud debil: P@5 0.534, solo ligeramente mejor que pixeles crudos (0.504); el latente se entreno para reconstruccion, no para clases.
- Solo renders limpios de IFCNet: capturas reales de Revit o Rhino (otros angulos, colores, fondos) pueden puntuarse como inusuales.
- Configuracion pequena: 64 px, 3 vistas por objeto, maximo 300 objetos por clase, una sola semilla y modelo no completamente entrenado.
- Licencia del dataset IFCNet no declarada por sus autores; el modelo se uso solo con fines academicos no comerciales. Aunque el modelo tiene licencia MIT, el uso comercial sobre datos derivados de IFCNet requiere revisar la licencia del dataset.
- No es un modelo linguistico: no soporta texto, tool calling ni agentes; cualquier expectativa en ese sentido es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g02-ifc-check-image-autoencoder
- Codigo del proyecto: https://github.com/iaac-maai/hackathon-team2-ifcnet
- Dataset IFCNet: https://ifcnet.e3d.rwth-aachen.de/
- Paper IFCNet (Emunds et al., 2021): https://arxiv.org/abs/2106.09712
- IAAC MaAI: https://iaac.net/
