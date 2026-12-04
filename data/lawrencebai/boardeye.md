# LawrenceBai/boardeye

## Resumen

BoardEye es un modelo de deteccion de objetos derivado de RF-DETR-Large (Roboflow, Robinson et al., arXiv:2511.09554, aceptado en ICLR 2026) y ajustado por LawrenceBai sobre el conjunto DsPCBSD+ para detectar nueve clases de defectos superficiales en placas de circuito impreso (PCB). Resuelve una tarea concreta de inspeccion optica industrial: localizar y clasificar fallos como roturas de taladro, cortocircuitos, circuitos abiertos, salpicaduras de cobre o mordeduras de raton, entre otros. Es relevante porque aplica un detector transformer en tiempo real a un dominio de objetos pequenos con evidencia reproducible y exportacion ONNX para inferencia en navegador.

El modelo se distribuye como pesos unicamente (128,05 MB en `.pth` y 121,6 MB en ONNX), con licencia Apache-2.0 y entrenamiento a 640 px, infiriendo a la resolucion del preset Large de 704 x 704. No es un modelo de lenguaje: es un detector de objetos de la familia DETR con backbone y cabecera de RF-DETR-Large, por lo que sus capacidades se limitan a vision por computador y localizacion de cajas.

La relevancia practica reside en su cadena de evaluacion: mAP@0.5:0.95 de 0.5397 re-evaluado de forma independiente con `pycocotools` sobre `checkpoint_best_ema.pth`, con tres semillas y `cudnn.deterministic`. El autor documenta ademas el cuello de botella real del problema (objetos pequenos, mediana de caja de ~21 px en imagenes de 226 x 226) y descarta explicitamente el tiling tipo SAHI por coste de -23% de mAP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Large (detector transformer DETR en tiempo real, segun arXiv:2511.09554) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 704 x 704) |
| Tipos de cuantizacion | no disponible (solo se distribuye fp32 en `.pth` y ONNX fp32) |
| Idiomas soportados | en, zh (etiquetas y documentacion; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pth` (checkpoint EMA) y ONNX (opset 17, entrada estatica `[1,3,704,704]`) |

## Arquitectura y entrenamiento

BoardEye es un fine-tuning de RF-DETR-Large, un detector de la familia DETR disenado para deteccion en tiempo real mediante busqueda de arquitectura neuronal. El checkpoint distribuido corresponde al run `rfdetr_l_640_v11a_lrl`, tercera etapa de una cadena de relevo v8 → v9 → v11a, reanudada desde el mejor checkpoint EMA de v9. El entrenamiento se realizo a 640 px sobre el dataset DsPCBSD+ en formato COCO (layout Roboflow), con 11 epocas, learning rate 5e-5, 748 pasos por epoca y pesos en bf16 (con incompatibilidad de dtype registrada frente a fused-Adam). La inferencia se ejecuta al preset Large de 704 x 704.

La receta no incluye RLHF ni DPO (no aplica a vision). La innovacion tecnica destacable es la exportacion ONNX fp32 (opset 17, 1.792 nodos sobre 41 operadores distintos) que permite ejecutar el modelo en el navegador mediante onnxruntime-web con WebGPU como primera opcion y WASM como fallback, sin enviar imagenes a un servidor. El autor documenta tambien que el tiling tipo SAHI fue probado y rechazado por degradar el mAP un 23%, y que la mejora de la etapa final sobre v9 fue marginal (+0.0008 mAP), atribuyendo los saltos reales al cambio a RF-DETR-L a 640 px y a la correccion de un bug de prefijo `file_name` en COCO.

## Capacidades

- Deteccion de objetos en imagenes de PCB con nueve clases: HB (hole breakout), SH (solder hole), OP (open circuit), BMFO (burnt mark / fake open), MB (mouse bite), CFO (conducting filament), SC (short circuit), CS (copper splash) y SP (spurious copper).
- Localizacion de objetos pequenos: mediana de caja de ~21 px en fuentes de 226 x 226, con `AP_small = 0.4563` frente a `AP_large = 0.7386`.
- Inferencia en navegador del cliente mediante ONNX (WebGPU/WASM), sin servidor GPU ni subida de imagenes.
- Salida estandar de deteccion (cajas y puntuaciones por clase) compatible con `pycocotools`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.
- Capacidades multilingues limitadas a etiquetas y documentacion en ingles y chino; el modelo no procesa lenguaje.

## Casos de uso

- Inspeccion optica automatizada (AOI) en linea de produccion: el modelo detecta y clasifica defectos superficiales en placas antes del montaje, con umbral configurable (`threshold=0.3` en el ejemplo del autor) para equilibrar falsos positivos y falsos negativos.
- Control de calidad en lotes de PCB: procesar imagenes de cada placa y registrar las detecciones por clase para trazabilidad y analisis de tendencias de defectos.
- Demo interactiva en navegador para formacion o validacion: cargar una imagen de PCB en la Space `boardeye-demo` y ver las detecciones en el dispositivo del usuario, sin infraestructura de servidor GPU.
- Pre-etiquetado asistido: usar el modelo para generar cajas candidatas sobre nuevas imagenes y que un anotador humano las revise, reduciendo el coste de construir datasets en dominios cercanos.
- Investigacion en deteccion de objetos pequenos: servir como linea base reproducible (checkpoint, config, metricas y checksums publicados) para comparar tecnicas de aumento de resolucion o tiling.
- Integracion en pipelines de vision industrial: exportar el ONNX a un runtime embebido o edge y ejecutar inferencia local en camaras o equipos de inspeccion sin dependencia de la nube.
- Analisis de causas raiz: la distribucion por clase de defectos detectados en un lote puede orientar ajustes de proceso (por ejemplo, exceso de cortocircuitos frente a circuitos abiertos).

## Benchmarks y rendimiento

| Metrica | Valor | Origen |
|---|---|---|
| mAP@0.5:0.95 | 0.5397 | Re-evaluacion independiente con `pycocotools`, 3 semillas (0/1/2), `cudnn.deterministic` |
| mAP@0.5 | 0.8677 | Misma ejecucion |
| mAP@0.75 | 0.5710 | Misma ejecucion |
| mAP@0.5:0.95 (pico del log) | 0.5411 | EMA registrado por el trainer en la epoca 9 del run `rfdetr_l_640_v11a_lrl` |
| AP_small | 0.4563 | `class_names.json` del repositorio |
| AP_large | 0.7386 | `class_names.json` del repositorio |

AP@0.5:0.95 por clase (registro de evaluacion agregado):

| Clase | AP | Clase | AP | Clase | AP |
|---|---|---|---|---|---|
| HB (hole breakout) | 0.8321 | OP (open circuit) | 0.5623 | SC (short circuit) | 0.5446 |
| SH (solder hole) | 0.5805 | BMFO (burnt mark / fake open) | 0.5006 | CS (copper splash) | 0.5167 |
| MB (mouse bite) | 0.4276 | CFO (conducting filament) | 0.4868 | SP (spurious copper) | 0.4025 |

Nota: `std = 0.0` y `CI95 = 0.0` entre las tres semillas reflejan determinismo del lado de la evaluacion, no estabilidad del modelo. El `eval_results.json` por imagen no se conservo, por lo que 0.5397 esta verificado solo a nivel agregado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint `.pth` ocupa 128,05 MB y el ONNX fp32 121,6 MB, lo que sugiere un consumo modesto en fp32 (orden de cientos de MB a pocos GB segun el runtime y el batch).
- GPU recomendadas: no especificadas por el autor; por el tamano del modelo, cualquier GPU con suficiente memoria para un detector DETR a 704 x 704 deberia bastar (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos; no hay cifras oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (incluido onnxruntime-web con WebGPU/WASM en navegador), PyTorch con `rfdetr==1.8.3` y el wrapper de `github.com/NextBai/boardeye`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP@0.5:0.95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BoardEye (RF-DETR-L fine-tuned) | no disponible | 704 x 704 | 0.5397 (DsPCBSD+) | Apache-2.0 | Pesos en HF + ONNX + demo |
| Roboflow/rf-detr-large (base) | no disponible | preset Large | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros detectores de defectos en PCB | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks entre BoardEye y alternativas de la misma categoria en la informacion proporcionada. La unica comparacion documentada es interna: la etapa v11a frente a v9 (+0.0008 mAP) y el rechazo del tiling SAHI (-23% mAP).

## Limitaciones y advertencias

- No es un sistema AOI de produccion validado: el autor lo describe como investigacion de inspeccion optica industrial.
- El cuello de botella es la geometria de los objetos pequenos (~21 px de mediana de caja), no la eleccion del detector; `AP_small = 0.4563` frente a `AP_large = 0.7386` limita el rendimiento global.
- Riesgo de alucinacion/falsos positivos inherente a la deteccion: el umbral (`threshold=0.3` en el ejemplo) debe calibrarse por escenario.
- Reproducibilidad parcial: la version 1.8.3 es un registro del autor; el `training_config.json` no contiene campo de version de paquete y el `requirements.txt` de entrenamiento solo fija un minimo `>=1.8.0`. La reproducibilidad depende del lock de inferencia y de un registro externo.
- El `eval_results.json` por imagen no se conservo: la metrica principal solo esta verificada a nivel agregado.
- Las cifras de las trece sondas preliminares archivadas son registros del autor no verificados (los directorios de ejecucion no estan presentes).
- Sesgos conocidos: no documentados; el modelo esta entrenado sobre un unico dataset (DsPCBSD+) y puede generalizar mal a otras fabricas, iluminaciones o tipos de placa.
- Idiomas: solo etiquetas y documentacion en ingles y chino; no procesa texto.
- Licencia Apache-2.0: permite uso comercial, pero no hay garantia de idoneidad para produccion ni validacion regulatoria.
- El tiling tipo SAHI degrada el mAP un 23%; no usarlo como estrategia de aumento de resolucion sin revalidar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawrenceBai/boardeye
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- Resultados bilingues (Static Space): https://huggingface.co/spaces/LawrenceBai/boardeye-results
- Demo interactiva en navegador: https://huggingface.co/spaces/LawrenceBai/boardeye-demo
- Repositorio de codigo y wrapper de inferencia: https://github.com/NextBai/boardeye
- Paper RF-DETR: arXiv:2511.09554
