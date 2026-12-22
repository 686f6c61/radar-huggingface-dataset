# davvoj/CorridorKeyDespill-gf-2048

## Resumen
CorridorKeyDespill-gf-2048 es un modelo de segmentacion de imagen y video-matting desarrollado por el usuario davvoj como fork comunitario del proyecto CorridorKey de Corridor Digital. Su proposito es resolver en una sola pasada tres tareas clasicas del flujo de trabajo VFX: generacion de matte (canal alfa), despill (neutralizacion del derrame de color de pantallas verdes o azules) y relighting (recoloreado del derrame mediante "respill" a cualquier color). La red subyacente es GreenFormer, un encoder de imagen Hiera con decoder y refiner a resolucion completa, afinada desde los pesos originales de CorridorKey v1.0 primero a 1024 x 1024 y luego a 2048 x 2048.

El modelo es relevante porque encapsula en un unico pase de inferencia lo que tradicionalmente requiere varias herramientas y ajustes manuales, y porque expone una formulacion en luz lineal que permite recalcular el color del derrame sin volver a inferir. No obstante, el propio autor lo describe como un modelo conservado para experimentacion: recomienda usar los modelos CorridorKey 2 del mismo fork para trabajo real, ya que GreenFormer mostro peores resultados en datos de entrenamiento y en footage real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GreenFormer: encoder de imagen Hiera, decoder y refiner a resolucion completa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por frame; procesa un frame cada vez a 2048 x 2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | Corridor Key Licence 2.0 |
| Formato de pesos | safetensors (gf-2048.safetensors, 400 MB) |

## Arquitectura y entrenamiento
GreenFormer combina un encoder de imagen Hiera con un decoder y un refiner a resolucion completa. El modelo deriva por fine-tuning de los pesos originales de CorridorKey v1.0 de Corridor Digital, entrenado primero a 1024 x 1024 y posteriormente a 2048 x 2048. El fork redimensiona cada frame a 2048 x 2048 antes de la inferencia y devuelve el resultado a la resolucion original; la red siempre opera a ese tamano. No procesa video de forma temporal: ve un frame aislado cada vez, por lo que no hay modelado de coherencia temporal entre frames.

En una sola pasada el modelo produce cuatro salidas: alpha (el matte), A (foreground con despill, derrame neutralizado), N (foreground sin la luz de la pantalla) y G (foreground con la luz de la pantalla convertida en gris neutro). Cualquier otro color de derrame se obtiene por formula en luz lineal, FG(m) = N + m * (G - N), donde m es la nueva luz en RGB lineal relativa al brillo de la pantalla, sin necesidad de un segundo pase. El modelo requiere una pista (hint) por frame: bien una clave de color automatica, bien un matte propio proporcionado por el usuario. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades
- Generacion de matte (canal alfa) para pantallas verdes y azules.
- Despill: neutralizacion del derrame de color de la pantalla sobre el sujeto.
- Respill y relighting: recoloreado del derrame a cualquier color mediante la formula en luz lineal, con soporte de colores hex, luces en RGB lineal y parametros hsk (hue, saturation, strength).
- Salida de componentes intermedios N, G y matte para recalcular colores posteriormente sin reejecutar el modelo (recolor.py).
- Procesamiento de frames individuales a 2048 x 2048 con redimensionado automatico de entrada y salida.
- Deteccion automatica del color de pantalla (verde, azul o codigo hex) o uso de un matte propio por frame.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No conserva valores HDR superiores a 1 en la salida.

## Casos de uso
- Chroma key en produccion VFX: el modelo genera el matte y aplica despill en un unico pase sobre frames de hasta 2048 x 2048, reduciendo el numero de nodos y ajustes manuales en el pipeline de composicion.
- Relighting de derrame para integracion de plate: gracias a la formula FG(m) = N + m * (G - N), el compositor puede simular el color de luz de la nueva escena (por ejemplo, una luz calida de atardecer) sin volver a ejecutar la red.
- Experimentacion e investigacion en matting: al ser un fork comunitario con arquitectura GreenFormer documentada, sirve como base para probar variantes de despill, funciones de perdida o resoluciones de entrenamiento.
- Prototipado de herramientas de postproduccion: el fork incluye infer.py y recolor.py, lo que facilita integrar el modelo en scripts de procesado por lotes de footage.
- Evaluacion comparativa de arquitecturas: permite contrastar GreenFormer frente a los modelos CorridorKey 2 del mismo fork en conjuntos de footage propios, tal como sugiere el autor.
- Docencia y formacion en VFX: el modelo ilustra de forma practica la separacion entre matte, despill y relighting en luz lineal, con salidas intermedias inspeccionables (N, G, alpha).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor ofrece valoraciones cualitativas: GreenFormer mostro peores resultados que CorridorKey 2 tanto en datos de entrenamiento como en footage real, tiende a conservar el estudio alrededor de la pantalla (paredes, techo, set iluminado en verde) o a dejarlo semitransparente, elimina el color de props del color de la pantalla (por ejemplo, una taza verde) y produce un matte menos estable entre frames.

## Requisitos de hardware
- VRAM estimada: aproximadamente 8 GB de memoria de GPU para inferencia.
- GPU recomendadas: NVIDIA con CUDA PyTorch; el autor no especifica modelos concretos (no disponible).
- GreenFormer no dispone de modo de bajo consumo de VRAM.
- No cabe en GPUs consumer de gama baja con menos de 8 GB; si en GPUs consumer con 8 GB o mas (no se detallan modelos concretos).
- Opciones de despliegue: el fork CorridorKeyDespill con infer.py y recolor.py; requiere ffmpeg (o el paquete imageio-ffmpeg) solo para salida de video.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Resolucion | Uso recomendado | Licencia | Disponibilidad |
|---|---|---|---|---|
| gf-2048 (este modelo) | 2048 x 2048 | Experimentacion (GreenFormer) | Corridor Key Licence 2.0 | Hugging Face, repo de 0,4 GB |
| ck2-2048 (mismo fork) | 2048 x 2048 | Footage con un lado superior a 1024 px | Corridor Key Licence 2.0 | Hugging Face |
| ck2-1024 (mismo fork) | 1024 x 1024 | Footage de hasta 1024 x 1024 | Corridor Key Licence 2.0 | Hugging Face |
| gf-1024 (mismo fork) | 1024 x 1024 | Experimentacion (GreenFormer) | Corridor Key Licence 2.0 | Hugging Face |
| CorridorKey v1.0 (original) | no disponible | Modelo base original de Corridor Digital | no disponible | Hugging Face (nikopueringer/CorridorKey_v1.0) |

Segun el autor, los modelos ck2-2048 y ck2-1024 ofrecen mejores resultados en la practica que GreenFormer, por lo que la comparativa favorece a los primeros para produccion.

## Limitaciones y advertencias
- El autor recomienda usar CorridorKey 2 en lugar de este modelo salvo para experimentacion.
- Tiende a conservar el estudio alrededor de la pantalla o a dejarlo semitransparente, y elimina el color de props del color de la pantalla.
- No conserva valores HDR superiores a 1; el fork avisa cuando la entrada los contiene.
- Requiere una pista por frame (clave de color automatica o matte propio); sin ella no funciona.
- El matte es menos estable entre frames que en CorridorKey 2, al no modelar temporalidad.
- Los colores de respill tienden a salir algo mas tenues de lo solicitado; el modelo fue entrenado con luces de intensidad moderada y los colores saturados (rojo o azul puros) superan el rango de entrenamiento ya con fuerza 1.
- La clave de color automatica trata todo lo que no es color de pantalla como sujeto, por lo que en planos amplios de estudio los soportes de luz y el rigging aparecen como foreground; en esos casos hay que aportar un matte aproximado con --hint video.
- Licencia Corridor Key Licence 2.0: revisar el archivo LICENSE antes de cualquier uso comercial; no es una licencia open source estandar.
- Es un fork comunitario no fabricado ni avalado por Corridor Digital; los errores deben reportarse en el repositorio del fork, no en el proyecto original.
- No se dispone de informacion sobre sesgos ni sobre el dataset de entrenamiento.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/davvoj/CorridorKeyDespill-gf-2048
- Repositorio del fork: https://github.com/davvoj/CorridorKeyDespill
- Issues del fork: https://github.com/davvoj/CorridorKeyDespill/issues
- Modelo ck2-2048: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-2048
- Modelo ck2-1024: https://huggingface.co/davvoj/CorridorKeyDespill-ck2-1024
- Modelo gf-1024: https://huggingface.co/davvoj/CorridorKeyDespill-gf-1024
- Modelo base original: https://huggingface.co/nikopueringer/CorridorKey_v1.0
- Licencia: LICENSE en el repositorio del modelo en Hugging Face
