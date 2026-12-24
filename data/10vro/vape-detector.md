# 10vro/vape-detector

## Resumen

El modelo `vape-detector` es un detector de objetos de una sola clase (`vape`) desarrollado por el usuario 10vro y publicado en Hugging Face el 20 de diciembre de 2026. Está construido sobre YOLO26s de Ultralytics y se distribuye como un checkpoint de la librería Ultralytics, con unas 10 millones de parámetros y una resolución de entrada esperada de 1024 px. Su propósito es localizar vapeadores desechables en fotografías, con especial énfasis en entornos de residuos: cintas transportadoras, residuos electrónicos y basura abandonada.

El modelo se presenta como una versión beta orientada a tareas de reciclaje y clasificación de residuos. Se ha afinado en fases sucesivas a partir de YOLO26s, combinando fotografías de vapeadores desechables, fotogramas de vídeos de reseñas públicas, imágenes de residuos de la web y escenas sintéticas de cintas transportadoras generadas con Google Gemini. Las etiquetas se anotaron con ayuda de SAM 3 de Meta y posteriormente se revisaron manualmente.

Su relevancia actual radica en que aborda un caso de uso concreto y poco cubierto (detección de residuos electrónicos específicos) con un modelo ligero, desplegable en GPU de consumo y con licencia AGPL-3.0, lo que facilita su integración en prototipos de clasificación automática de residuos siempre que se respeten las obligaciones de dicha licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de la familia Ultralytics YOLO) |
| Parametros totales | Aproximadamente 10 millones |
| Parametros activos | No es un modelo MoE; no aplica |
| Longitud de contexto | No aplica (modelo de visión para detección de objetos); resolución de entrada esperada: 1024 px |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión; no depende del idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | Checkpoint de Ultralytics (`.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s de Ultralytics, un detector de objetos de una sola etapa con una única clase (`vape`) y unas 10 millones de parámetros. La entrada prevista son imágenes de 1024 px. No es un transformer generativo ni un MoE: es un detector de visión entrenado específicamente para localización de objetos. El modelo se fine-tuneó desde YOLO26s en varias fases.

La primera versión se entrenó con vapeadores desechables fotografiados para el proyecto, fotogramas de vídeos de reseñas públicas, imágenes de residuos y basura de la web y fotografías cotidianas sin vapeadores procedentes de COCO. La segunda fase se centró en cintas transportadoras: la última etapa empleó 2291 imágenes, el 67 % de ellas de cintas, derivadas de 102 escenas sintéticas de cintas generadas con Google Gemini (con copias alteradas, ampliaciones de partes y vapeadores reales pegados sobre cintas vacías). Las cajas se anotaron con ayuda de SAM 3 de Meta y se revisaron y corrigieron manualmente. Las imágenes de entrenamiento no se incluyen en el repositorio porque muchas pertenecen a terceros.

## Capacidades

- Detección de objetos de una sola clase (`vape`) en imágenes de 1024 px.
- Localización de vapeadores desechables en contextos de residuos: cintas transportadoras, residuos electrónicos y basura abandonada.
- Detección de múltiples instancias por imagen (hasta 47 vapeadores detectados en una misma tanda de 17 imágenes de cinta).
- Puntuación de confianza por caja, con umbral configurable (los resultados se midieron a 0.4).
- Fusión de cajas solapadas recomendada: el modelo a veces coloca dos cajas sobre un mismo vapeador y las métricas se calcularon tras fusionar cajas con solapamiento IoU superior a 0,7.
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto: es exclusivamente un detector de visión.

## Casos de uso

- Clasificación de residuos en cintas transportadoras: el modelo detecta vapeadores en imágenes a 1024 px para activar una acción de retirada o clasificación; aunque no se ha probado en cintas reales, en pruebas con cintas sintéticas encontró 47 de 47 vapeadores.
- Auditoría de residuos electrónicos en plantas de reciclaje: sirve para generar inventarios automáticos de vapeadores desechables presentes en lotes fotografiados.
- Monitorización de basura abandonada: en 159 fotografías mixtas detectó 172 de 203 vapeadores con 18 cajas falsas, útil como filtro inicial en campañas de limpieza.
- Inventario de residuos para informes de sostenibilidad: el conteo automático sobre fotografías de contenedores o acopios permite estimar volúmenes de vapeadores desechables sin revisión manual completa.
- Prototipos de robótica de recogida: integrado con Ultralytics, el modelo puede alimentar la fase de percepción de un brazo o dron que localice vapeadores en una escena antes de actuar.
- Control de calidad en puntos de recogida: con un umbral más bajo (por ejemplo 0,25) se detectan más vapeadores en fotografías de basura, a costa de más falsos positivos, útil para cribar y derivar a revisión humana.
- Análisis de campañas de limpieza mediante muestreo visual: aplicado a lotes de fotografías de campo con iluminación adecuada, reduce el tiempo de etiquetado manual de inventarios de residuos.

## Benchmarks y rendimiento

El autor publica resultados de detección medidos a un umbral de confianza de 0,4, considerando un vapeador detectado cuando la caja se solapa con la correcta con IoU al menos 0,5. Las métricas se obtuvieron tras fusionar cajas con solapamiento IoU superior a 0,7.

| Conjunto de prueba | Vapeadores encontrados | Cajas falsas |
|---|---|---|
| 17 imágenes de cinta transportadora generadas con IA (8 sin vapeadores) | 47 de 47 | 13 |
| 28 fotografías reales de residuos y basura | 84 de 127 | 6 |
| 159 fotografías mixtas, mayoritariamente fotogramas de vídeo | 172 de 203 | 18 |
| 16 fotografías con licencia abierta de vapeadores desechables | 12 de 16 | 2 |

Ninguna de estas imágenes se usó en entrenamiento. El umbral se eligió sobre las 17 imágenes de cinta y las 159 fotografías mixtas ayudaron a seleccionar la mejor época de entrenamiento, por lo que esas dos puntuaciones están ligeramente favorecidas. El autor advierte de que el modelo no se ha probado en una cinta transportadora real, donde probablemente encontrará menos vapeadores. Frente a la primera versión (con umbral 0,35), mejora mucho en cintas (47 frente a 31 de 47 vapeadores y 13 frente a 93 cajas falsas) pero encuentra menos vapeadores en residuos y fotografías mixtas (84 frente a 91 de 127 en residuos), aunque con menos cajas falsas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con unos 10 millones de parámetros en FP32 el checkpoint ocupa alrededor de 40 MB, y la inferencia a 1024 px requiere típicamente entre 1 y 2 GB de VRAM en GPU y algo menos de 1 GB en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor no especifica modelos concretos.
- GPU de consumo: cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y muy probablemente en GPU integradas en modo CPU.
- Opciones de despliegue: la librería Ultralytics (`YOLO("vape-detector.pt")`), con inferencia vía PyTorch; given la dependencia de Ultralytics, es compatible con los flujos estándar de dicha librería (exportación a ONNX, TensorRT y otros formatos según el soporte de la versión).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información del repositorio. Como referencia estructural, el modelo se construye sobre YOLO26s de Ultralytics, por lo que comparte arquitectura y coste de inferencia con el checkpoint base, pero no se han encontrado datos de rendimiento de otros detectores especializados en vapeadores para comparar. Por tanto, la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El modelo es una versión beta y no ha sido probado en una cinta transportadora real; en escenarios reales el número de vapeadores detectados probablemente baje.
- El modelo a veces coloca dos cajas sobre un mismo vapeador; se recomienda fusionar cajas con solapamiento IoU superior a 0,7 para interpretar los resultados.
- Pierde vapeadores pequeños en planos amplios y vapeadores ocultos entre otra basura.
- Confunde objetos con forma similar: mecheros, barras de pegamento, protectores labiales, rotuladores y envases vacíos de vapeadores.
- El desenfoque de movimiento fuerte provoca muchos falsos negativos; se recomienda luz intensa y una exposición corta si la cinta está en movimiento.
- El autor advierte explícitamente de que no debe usarse para comprobar o vigilar personas.
- Algunas métricas están ligeramente favorecidas por la selección de umbral y época sobre los propios conjuntos de prueba.
- Licencia AGPL-3.0: implica obligaciones de código abierto (en particular la publicación del código fuente de la obra derivada y de las modificaciones) que deben evaluarse antes de usarla en productos comerciales propietarios.
- El repositorio tiene 0,0 GB, lo que sugiere que el checkpoint principal puede no estar incluido o que el tamaño se ha redondeado; conviene verificarlo antes de descargar.
- No hay datos sobre sesgos ni sobre comportamiento en idiomas (no aplica) ni en condiciones de iluminación distintas a las descritas.

## Enlaces

- Hugging Face: https://huggingface.co/10vro/vape-detector
- Repositorio Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
