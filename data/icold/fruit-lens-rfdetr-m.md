# Icold/fruit-lens-rfdetr-m

## Resumen

Fruit Lens es un detector de objetos de cuatro clases (manzana, platano, naranja y pera) obtenido mediante fine-tuning del modelo RF-DETR-M, un transformer de deteccion de objetos con licencia Apache 2.0 desarrollado originalmente por Roboflow. Lo publica el usuario Icold como checkpoint de produccion de la aplicacion de escritorio Fruit Lens, orientada al conteo local de fruta en fotografias. El repositorio tiene un tamano de 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

El modelo parte de los pesos `rfdetr-m-coco` y se ajusta sobre un subconjunto interno balanceado de 4.123 imagenes y 33.600 cajas, con exactamente un 25 por ciento por clase y 1.200 escenas vacias. La particularidad mas destacable es la inclusion de una clase adicional (pera) respecto al esquema clasico de tres clases, lo que se refleja en las metricas reportadas: mAP50 de 0,586 en el esquema de tres clases frente a 0,675 en el de cuatro.

Su relevancia es acotada: se trata de un fine-tune de nicho, no de un modelo fundacional. Resulta util como referencia practica de como adaptar RF-DETR a un dominio cerrado con pocas clases y un dataset pequeno, y como ejemplo de publicacion de un checkpoint con particion de validacion congelada y libre de duplicados cercanos (dHash).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-M (transformer de deteccion de objetos, DETR con real-time backbone) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (deteccion visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint `.pth` (formato RF-DETR / peaceofcake) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR-M, una familia de detectores basada en el paradigma DETR (transformer set-prediction) optimizada para inferencia en tiempo real. No se dispone en la informacion proporcionada de detalles sobre el backbone concreto, el numero de parametros ni el mecanismo de matching de consultas.

El fine-tuning se realizo a 512 px de resolucion, con batch de 2 y acumulacion de gradiente de 2 (batch efectivo de 4), durante 2 epocas y con semilla 0. El dataset de ajuste consta de 4.123 imagenes y 33.600 cajas, balanceado al 25 por ciento por clase, con 1.200 escenas vacias y copias duras y sinteticas. La evaluacion se hace sobre un holdout interno congelado de 2.288 imagenes y 4.819 cajas, sin duplicados exactos ni cercanos (dHash) respecto a los datos de entrenamiento, con umbral de confianza 0,41 ajustado en `val_tune`. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es esperable en un detector visual.

## Capacidades

- Deteccion de objetos en imagenes para cuatro clases fijas: `apple` (0), `banana` (1), `orange` (2) y `pear` (3).
- Prediccion de cajas delimitadoras con umbral de confianza configurable (valor recomendado: 0,41).
- Conteo de instancias de fruta en fotografias, incluyendo escenas sin fruta (entrenado con 1.200 escenas vacias para reducir falsos positivos).
- Robustez parcial ante oclusion y solapamiento, aunque con degradacion medible (F1 macro de 0,449 en el slice de oclusion).
- Inferencia local en el equipo del usuario, sin dependencia de API externa.
- Integracion mediante la libreria `peaceofcake` y mediante `leaderboard/models.py` del repositorio Fruit Lens.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general mas alla de las cuatro clases.

## Casos de uso

- Conteo de fruta en fotografias de cocina o despensa: el modelo detecta y cuenta manzanas, platanos, naranjas y peras en una sola imagen, con un umbral de 0,41 calibrado para equilibrar precision y recall.
- Inventario domestico o de pequeno comercio: integrado en la app de escritorio Fruit Lens, permite registrar existencias a partir de una foto, aprovechando el bajo peso del checkpoint (0,4 GB) para ejecucion local.
- Control de calidad en cadenas de manipulacion de fruta: como primer filtro de deteccion y conteo en imagenes de bandejas o cajas, siempre que se acepte la limitacion en escenas con solapamiento intenso.
- Educacion y demos de vision por computador: ejemplo reproducible de fine-tuning de RF-DETR con particion congelada y control de duplicados, util en cursos o talleres.
- Prototipado de aplicaciones de nutricion: la app Fruit Lens usa el detector para identificar fruta y genera sugerencias nutricionales o de recetas por separado; el modelo aporta la capa de percepcion.
- Benchmark interno de referencia: sirve como linea base para comparar futuros fine-tunes sobre el mismo holdout de 2.288 imagenes y 4.819 cajas.
- Automatizacion de etiquetado asistido: preanotar imagenes de fruta para revision humana, reduciendo el coste de anotacion en dominios similares.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el holdout interno congelado (2.288 imagenes, 4.819 cajas, umbral 0,41):

| Metrica | Valor |
|---|---|
| mAP50 (3 clases, sin pera) | 0,586 |
| mAP50 (4 clases) | 0,675 |
| mAP50:95 (4 clases) | 0,503 |
| F1 macro (4 clases) | 0,645 |
| MAE | 0,343 |
| AP50 clase pera | 0,941 |
| Falsos positivos por imagen en escenas vacias | 0,274 |
| F1 macro en slice de oclusion | 0,449 |
| F1 macro en slice dificil | 0,570 |

No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del checkpoint (0,4 GB) es previsible que quepa en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible. RF-DETR esta disenado para inferencia en tiempo real, lo que sugiere compatibilidad con GPUs modernas, pero no se aportan modelos concretos.
- Compatibilidad con GPU de consumo: probable por el tamano del repositorio, sin dato confirmado.
- Opciones de despliegue: libreria `peaceofcake` (metodo `RFDETR(...).predict(...)`) y el script `leaderboard/models.py` del repositorio Fruit Lens. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Clases | mAP50 | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Fruit Lens (RF-DETR-M fine-tune) | 4 (manzana, platano, naranja, pera) | 0,675 (4 clases) | Apache 2.0 | `.pth` | Fine-tune de nicho, checkpoint de app |
| RF-DETR-M base (`rfdetr-m-coco`) | 80 (COCO) | no disponible | Apache 2.0 | `.pth` | Modelo base; no incluye clase pera ni fruta especifica |
| Otros detectores de fruta | no disponible | no disponible | no disponible | no disponible | No se dispone de alternativas comparables en la informacion |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No validado para uso critico en seguridad; el autor lo restringe a conteo local de fruta en fotografias.
- Rendimiento degradado en fruta ocluida o muy solapada: F1 macro de aproximadamente 0,449 en el slice de oclusion y 0,570 en el slice dificil.
- Falsos positivos en escenas vacias: 0,274 por imagen, un valor no despreciable para aplicaciones de conteo estricto.
- Solo cuatro clases fijas; no generaliza a otras frutas ni a objetos fuera del dominio.
- El holdout es interno y propio del autor; no hay validacion externa ni comparacion con benchmarks publicos.
- Las imagenes de entrenamiento provienen de datasets publicos con sus propias licencias; la procedencia se detalla en el repositorio Fruit Lens, no en la model card.
- Las salidas nutricionales o de recetas de la app son generadas por otro componente y no deben atribuirse al detector.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin descargas ni validacion de la comunidad en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Icold/fruit-lens-rfdetr-m
- Repositorio Fruit Lens (referenciado en la model card, sin URL explicita): no disponible
- RF-DETR (modelo base, Apache 2.0): no disponible en la informacion proporcionada
- Paper o blog de RF-DETR: no disponible en la informacion proporcionada
