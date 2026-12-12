# Ghongha007/plane-spotter-rtdetr

## Resumen

plane-spotter-rtdetr es un detector de objetos especializado en localizar aeronaves en imagenes satelitales opticas de alta resolucion y en asignarles una categoria funcional amplia: aviacion civil pequena, mediana o grande, transporte/utilitario/AWACS militar, y combate/entrenamiento militar. Lo desarrolla el usuario OSINT JOURNO (Ghongha007) como fine-tuning del detector RT-DETR (`PekingU/rtdetr_r50vd`, Apache-2.0) sobre las imagenes reales del dataset RarePlanes, y se distribuye exclusivamente en formato ONNX con las capas de multiplicacion de matrices cuantizadas a 8 bits.

El modelo resuelve un problema acotado pero relevante para periodismo de datos e investigacion OSINT: el cribado rapido de grandes extensiones de imagen satelital para encontrar aeronaves y priorizar la revision manual. No identifica modelos concretos de avion, sino que propone una categoria funcional que el analista debe verificar. La relevancia actual reside en su empaquetado ligero (149 MB en int8), su ejecucion en navegador y su licencia de datos abierta.

Arquitectonicamente es un transformer de deteccion end-to-end (RT-DETR) con backbone ResNet-50, sin NMS posterior, que recibe teselas de 640 x 640 pixeles y devuelve hasta 300 cajas con cinco clases. El repositorio ocupa 0,1 GB y no se han registrado descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (transformer de deteccion end-to-end) con backbone ResNet-50 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 640 x 640 px) |
| Tipos de cuantizacion | ONNX int8 (capas MatMul cuantizadas); existe version fp32 no publicada en el repo |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | CC BY-SA 4.0 (pesos); modelo base Apache-2.0 |
| Formato de pesos | ONNX (`aircraft_detector_int8.onnx`, 149 MB) |

## Arquitectura y entrenamiento

El modelo parte de RT-DETR con backbone ResNet-50 vd, un detector transformer que elimina la necesidad de supresion no maxima (NMS) y predice directamente un conjunto fijo de cajas mediante consultas aprendidas. La entrada es un tensor `pixel_values` float32 de forma `[1, 3, 640, 640]` en RGB, estirado a 640 x 640 sin padding y dividido por 255, sin normalizacion media/desviacion estandar. La salida son `logits` `[1, 300, 5]` (sigmoide por clase) y `pred_boxes` `[1, 300, 4]` en formato centro x, centro y, ancho y alto como fracciones de la entrada.

El entrenamiento se realizo exclusivamente con teselas reales de RarePlanes (sin datos sinteticos): 40 epocas en Kaggle con 2 x T4 (unos 9,7 minutos por epoca), entrada de 640 px, batch 8, optimizador AdamW, volteos horizontal y vertical, rotaciones de 90 grados y precision mixta. La validacion uso 8 aerodromos completos apartados del split oficial de entrenamiento (715 teselas), incluyendo uno con aviones de combate; se conservo el checkpoint con mejor mAP de validacion (epoca 12 de 40). Las teselas con aeronaves militares se mostraron cuatro veces por epoca, dado que estas representan aproximadamente el 3 % de los datos. Se descartaron cajas de menos de 2 px. Las clases se construyeron a partir del atributo `role` de RarePlanes, agrupando los roles militares mas raros (caza/interceptor/ataque, entrenador, bombardero) en una sola clase por escasez de ejemplos.

## Capacidades

- Deteccion de aeronaves en imagenes satelitales opticas de alta resolucion (entrenado con teselas de 512 px a 0,31-0,39 m por pixel).
- Clasificacion funcional en cinco clases: civil pequena (envergadura < 15 m), civil mediana (15-36 m), civil grande (>= 36 m), transporte/utilitario/AWACS militar y combate/entrenamiento/bombardero militar.
- Deteccion end-to-end sin NMS, con hasta 300 cajas por imagen.
- Inferencia en navegador mediante ONNX, sin subir imagenes a servidores (demo en Spaces).
- Capacidad de teselado y fusion de cajas duplicadas cuando el usuario introduce la resolucion de la imagen (implementado en la herramienta de demostracion).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.

## Casos de uso

- Cribado OSINT de aerodromos: procesar teselas satelitales de bases aereas y obtener cajas candidatas para revision manual, priorizando las imagenes con mayor concentracion de aeronaves.
- Periodismo de datos: cuantificar la presencia de aeronaves en una instalacion a lo largo del tiempo comparando imagenes fechadas, usando las detecciones como punto de partida verificable.
- Monitorizacion de flotas civiles en grandes aeropuertos: contar y clasificar por categoria de envergadura aviones en plataformas y calles de rodaje, con posterior validacion humana.
- Analisis de cementerios de aviones (boneyards): inventariar aeronaves retiradas en instalaciones como Davis-Monthan, aceptando que la clasificacion de rol es menos fiable en aviones con recubrimientos protectores.
- Investigacion academica en teledeteccion: usar el modelo como baseline reproducible (ONNX int8, scripts publicos en GitHub) para experimentos de deteccion de aeronaves sobre RarePlanes.
- Despliegue en entornos con recursos limitados: al ser un ONNX de 149 MB que corre en CPU (0,85 s por tesela) y en navegador, sirve para herramientas de escritorio o aplicaciones web sin infraestructura GPU.
- Verificacion cruzada de imagenes con datos de seguimiento de vuelos: las detecciones sirven como senal inicial para contrastar con registros oficiales o datos ADS-B.

## Benchmarks y rendimiento

Evaluacion estilo COCO sobre las teselas reales de test oficiales de RarePlanes (2.710 teselas de 512 px, 6.812 aeronaves):

| Version | mAP@[.5:.95] | mAP@.5 | mAP small | CPU s/tesela | Tamano |
|---|---|---|---|---|---|
| ONNX fp32 (no publicado en el repo) | 0,723 | 0,898 | 0,414 | 0,91 | 172 MB |
| ONNX int8 (`aircraft_detector_int8.onnx`) | 0,720 | 0,894 | 0,413 | 0,85 | 149 MB |

Rendimiento por rol con el modelo int8 (mAP@[.5:.95]; aeronaves de test entre parentesis):

| Rol | mAP@[.5:.95] | Aeronaves en test |
|---|---|---|
| Civil pequena | 0,765 | 2.616 |
| Civil mediana | 0,827 | 2.874 |
| Civil grande | 0,759 | 967 |
| Transporte/utilitario/AWACS militar | 0,711 | 230 |
| Combate/entrenamiento/bombardero militar | 0,538 | 125 |

Deteccion de aeronaves independientemente del rol (modelo a precision completa, al final del entrenamiento): mAP@[.5:.95] 0,820 y mAP@.5 0,985. El baseline Faster R-CNN (ResNet-50) del paper de RarePlanes reporta 0,733 para aeronaves y 0,682 para los tres roles civiles, con posibles diferencias en los detalles de evaluacion. El autor advierte que el split de RarePlanes es por escena y no por aerodromo: 27 de los 47 aerodromos de test aparecen tambien en entrenamiento en otras fechas, por lo que los resultados en aerodromos nuevos seran inferiores. Ademas, una reejecucion del modelo PyTorch en CPU en el cuaderno de exportacion dio mAP 0,683, discrepancia de causa desconocida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (149 MB int8, 172 MB fp32), la inferencia en GPU requiere muy poca memoria (del orden de pocos cientos de MB incluyendo activaciones).
- GPU recomendadas: el autor entreno en 2 x Tesla T4; para inferencia basta cualquier GPU moderna (T4, A10, RTX 3060 en adelante), aunque el modelo esta disenado para correr en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer, e incluso en CPU a 0,85 s por tesela de 640 px.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), ejecucion en navegador via ONNX Web, y cualquier runtime compatible con ONNX. No se distribuyen pesos PyTorch ni GGUF.
- Latencia y throughput: 0,85 s por tesela en CPU (int8) y 0,91 s (fp32); el throughput en GPU no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plane-spotter-rtdetr (este) | no disponible (RT-DETR R50) | 640 x 640 px | mAP@[.5:.95] 0,720 (int8) en RarePlanes test | CC BY-SA 4.0 | ONNX en HF, demo en navegador |
| Faster R-CNN ResNet-50 (baseline del paper RarePlanes) | no disponible | no disponible | 0,733 (aeronaves), 0,682 (roles civiles) | no disponible | referencia del paper |
| PekingU/rtdetr_r50vd (modelo base) | no disponible | 640 x 640 px | no disponible en esta ficha (detector COCO generico) | Apache-2.0 | HF |
| Otros detectores de aeronaves en RarePlanes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un sistema de identificacion: no nombra modelos de avion; solo propone una categoria funcional amplia que debe verificarse con forma, dimensiones y otras fuentes.
- Falsos positivos esperables: el entrenamiento no incluyo teselas sin aeronaves, por lo que produce cajas falsas sobre vehiculos, edificios y marcas en el terreno.
- Falsos negativos, especialmente en aeronaves pequenas (mAP small 0,414).
- Confusion de roles, sobre todo entre aeronaves militares (mAP 0,538 en combate/entrenamiento/bombardero); en pruebas con imagenes nuevas de Davis-Monthan etiqueto cazas con recubrimiento blanco como "civil pequena" y transportes grandes como "civil grande".
- Rendimiento degradado en aerodromos no vistos en entrenamiento (el split de RarePlanes filtra por escena, no por aerodromo) y en condiciones distintas: SAR, vistas oblicuas, nubes y resoluciones mas bajas.
- Aeronaves en hangares o refugios son invisibles al modelo.
- Licencia CC BY-SA 4.0: impone atribucion y compartir igual; conviene revisar implicaciones para uso comercial o productos derivados. El modelo base es Apache-2.0.
- El autor prohibe explicitamente usar el modelo como base para decisiones que puedan causar dano a personas.
- Discrepancia no resuelta entre la evaluacion en CPU con PyTorch (mAP 0,683) y las versiones ONNX (0,720-0,723); el autor no ha determinado la causa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ghongha007/plane-spotter-rtdetr
- Demo en navegador (Spaces): https://huggingface.co/spaces/Ghongha007/plane-spotter
- Codigo y scripts de entrenamiento: https://github.com/Ghongha007/plane-spotter
- Perfil del autor: https://huggingface.co/OSINT-JOURNO
- Modelo base RT-DETR: https://huggingface.co/PekingU/rtdetr_r50vd
- Paper de RarePlanes: https://arxiv.org/abs/2006.02963
