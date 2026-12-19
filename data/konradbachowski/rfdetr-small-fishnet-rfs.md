# KonradBachowski/rfdetr-small-fishnet-rfs

## Resumen

RF-DETR Small fine-tuned on Fishnet.ai (repeat-factor sampling) es un modelo de deteccion de objetos derivado de RF-DETR Small (Roboflow, licencia Apache-2.0) y ajustado sobre un subconjunto del dataset Fishnet.ai de The Nature Conservancy. Lo desarrolla HeyNeuron (BIG GROWTH Sp. z o.o.) como demostracion publica de tecnicas de manejo de clases raras aplicadas al monitoreo electronico pesquero y a la vigilancia de capturas incidentales (bycatch) en buques palangreros de atun del Pacifico Occidental y Central.

El modelo detecta 12 clases: 11 clases de peces y la clase persona (ALB, BET, BILL, DOL, HUMAN, LAG, OTH, PLS, SHARK, SKJ, TUNA, YFT). Se entreno con un muestreo por factor de repeticion al estilo LVIS, con factores de hasta 10x para las clases mas escasas, y consigue una mejora medible frente a una linea base con la misma receta pero sin remuestreo (mAP50-95 de 0.447 frente a 0.426 en el conjunto de test).

Su relevancia radica en que documenta de forma reproducible el efecto del remuestreo de clases raras en un detector de objetos de dominio especifico, con resultados de robustez verificados sobre 20 mitades aleatorias del conjunto de test. No es un modelo de lenguaje: es un detector de imagenes de 512 px basado en la libreria rfdetr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector de objetos basado en transformer, libreria rfdetr 1.13.2) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors y .pth (rfdetr_small_fishnet_rfs.pth) |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Small, un detector de objetos de Roboflow implementado en la libreria rfdetr 1.13.2 y con licencia Apache-2.0, con resolucion de entrada de 512 px. El ajuste se realizo sobre un subconjunto de Fishnet.ai con 22 324 imagenes de entrenamiento, 91 903 cajas anotadas y 12 clases; los conjuntos oficiales de validacion y test tienen 5 000 y 8 001 imagenes respectivamente.

La innovacion principal es el uso de repeat-factor sampling al estilo LVIS, con factores de repeticion de hasta 10x para las clases mas raras. El entrenamiento se ejecuto durante 10 epocas con AdamW, tasa de aprendizaje 1e-4, tamano de lote 16, pesos EMA y una unica GPU NVIDIA L4, con aumento de datos consistente en volteo horizontal con probabilidad 0.5. El autor indica que la receta es de 10 epocas y no un estado del arte ajustado.

## Capacidades

- Deteccion de objetos en imagenes de monitoreo electronico a bordo de buques palangreros, con 12 clases (11 de peces y persona).
- Localizacion y clasificacion de capturas incidentales (tiburones, aves marinas, mamiferos marinos) entre las clases representadas.
- Deteccion de personas en cubierta (clase HUMAN), util como senal auxiliar en el monitoreo.
- Manejo mejorado de clases raras gracias al remuestreo por factor de repeticion: la sensibilidad (recall) de las clases raras sube de 0.442 a 0.525 y su F1 de 0.461 a 0.579.
- Inferencia mediante la API de rfdetr (`RFDETRSmall(...).predict(...)` con umbral configurable).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues.

## Casos de uso

- Monitoreo electronico pesquero (EMS) a bordo: el modelo procesa fotogramas de camaras instaladas en buques palangreros para contar y clasificar capturas y capturas incidentales, aprovechando su resolucion de 512 px y su entrenamiento sobre imagenes reales de flota.
- Vigilancia de bycatch: la mejora en recall de clases raras (0.442 a 0.525) lo hace adecuado para detectar especies poco frecuentes como tiburones o aves marinas en auditorias de sostenibilidad.
- Clasificacion fina de tunidos: distingue clases como ALB, BET, SKJ, YFT y TUNA, util para trazabilidad de capturas por especie.
- Revision asistida de grabaciones: como prefiltro que marca fotogramas candidatos a revision humana, reduciendo el volumen de video que debe revisarse manualmente.
- Deteccion de presencia humana en cubierta: la clase HUMAN permite senalar fotogramas con personas para tareas de seguridad o control operativo.
- Linea base de investigacion: sirve como referencia reproducible para estudios sobre desbalanceo de clases en deteccion de objetos, dado que el autor publica comparativas frente a una linea base con la misma receta.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test reservado (COCO mAP):

| Variante | mAP50-95 |
|---|---|
| Linea base (misma receta, sin remuestreo) | 0.426 |
| Este modelo (repeat-factor sampling) | 0.447 |

Datos adicionales aportados por el autor:

| Metrica | Valor |
|---|---|
| mAP50-95 en validacion | 0.478 |
| Recall en clases raras (linea base -> este modelo) | 0.442 -> 0.525 |
| F1 en clases raras (linea base -> este modelo) | 0.461 -> 0.579 |
| Variante sin volteo horizontal (mAP50-95) | 0.445 |

Prueba de robustez: sobre 20 mitades aleatorias de las secuencias de test, este modelo supero a la linea base en todas ellas (+0.010 a +0.032, media +0.021). Queda empatado con la variante sin volteo (mejor en 11 de 20 mitades). Cada variante se entreno una sola vez, por lo que no se midio la variacion entre semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0.3 GB y el entrenamiento se realizo en una unica NVIDIA L4.
- GPU recomendadas: el autor entreno en NVIDIA L4; no se publican recomendaciones de inferencia.
- Encaje en GPU de consumo: no disponible (no se especifica VRAM minima).
- Opciones de despliegue: libreria rfdetr (Python). El autor menciona experimentos de aceleracion con TensorRT que se publicaran por separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RF-DETR Small + Fishnet RFS) | no disponible | 512 px | mAP50-95 0.447 (test) | CC BY-SA 4.0 | Hugging Face |
| RF-DETR Small (base, Roboflow) | no disponible | 512 px | no disponible en la informacion | Apache-2.0 | libreria rfdetr |
| Linea base sin remuestreo (misma receta) | no disponible | 512 px | mAP50-95 0.426 (test) | no disponible | no disponible |

No se dispone de datos comparativos frente a otros detectores como YOLO o DETR clasicos en la informacion proporcionada.

## Limitaciones y advertencias

- Las clases PLS y TUNA tienen muy pocos ejemplos en test, por lo que su AP no es significativo.
- Entrenado con una unica flota y configuracion de camara: se espera desplazamiento de dominio (domain shift) en otros buques.
- No es un detector de caras; no debe usarse por si solo para anonimizacion.
- Cada variante se entreno una sola vez, por lo que no se ha medido la variacion entre semillas.
- La receta de la linea base es de 10 epocas y no representa un estado del arte ajustado.
- La licencia CC BY-SA 4.0 es copyleft: los pesos derivados deben compartirse bajo la misma licencia y con atribucion al dataset Fishnet.ai (The Nature Conservancy) y al codigo RF-DETR (Roboflow, Apache-2.0).
- El modelo no redistribuye imagenes del dataset.
- No hay informacion sobre sesgos demograficos ni sobre cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/KonradBachowski/rfdetr-small-fishnet-rfs
- Dataset Fishnet.ai: https://www.fishnet.ai
- Paper del dataset (arXiv:2106.09178): https://arxiv.org/abs/2106.09178
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
