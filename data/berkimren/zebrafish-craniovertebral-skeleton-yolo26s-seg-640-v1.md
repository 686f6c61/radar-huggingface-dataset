# berkimren/zebrafish-craniovertebral-skeleton-yolo26s-seg-640-v1

## Resumen

zebrafish-craniovertebral-skeleton-yolo26s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, publicado por el usuario berkimren en Hugging Face. Resuelve una tarea muy especifica de bioimagen: la segmentacion multi-clase del esqueleto craneovertebral en larvas de pez cebra a partir de imagenes de microscopia de campo claro (brightfield).

El modelo se entrena desde pesos preentrenados en COCO a una resolucion de 640 px, durante un maximo de 100 epocas y en una sola GPU, sobre el conjunto de datos Deep-Fish-Bone, que contiene 122 imagenes y 2.833 poligonos anotados en 25 clases anatomicas. La particion se realiza por pez (34 peces en total: 83/20/19, semilla 42) para evitar fuga de informacion entre entrenamiento y validacion.

Es relevante porque ofrece una linea base reproducible y ligera para fenotipado automatico de esqueletos en pez cebra, un organismo modelo habitual en estudios de desarrollo y toxicologia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (detector-segmentador de instancias de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo es un YOLO26S-SEG de Ultralytics, una arquitectura de red neuronal convolucional de una etapa que predice simultaneamente cajas delimitadoras y mascaras de instancia. Se parte de pesos preentrenados en COCO y se ajusta a 640 px de resolucion durante un maximo de 100 epocas en una unica GPU. No se documenta en la informacion disponible el numero de parametros, el coste computacional ni detalles de aumento de datos.

El conjunto de entrenamiento es Deep-Fish-Bone (DOI 10.5281/zenodo.23125004), con 122 imagenes de campo claro y 2.833 poligonos en 25 clases. Se elimino la anotacion duplicada de una imagen (67 registros descartados, conservando el de mejor valoracion) y una imagen byte-identica. Cada mascara de estructura se convirtio en un unico poligono (la parte mas grande). La particion se hizo por pez sobre 34 peces (83/20/19, semilla 42). El entrenamiento se ejecuto en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias multi-clase en imagenes de microscopia de campo claro de larvas de pez cebra, con 25 clases anatomicas del esqueleto craneovertebral.
- Prediccion conjunta de cajas delimitadoras y mascaras de instancia por estructura.
- Inferencia sobre imagenes individuales a 640 px mediante la libreria Ultralytics (`model.predict`).
- Sin capacidades de generacion de texto, razonamiento linguistico ni tool calling.
- Sin soporte multilingue ni de agentes.

## Casos de uso

- Fenotipado automatico de esqueleto en larvas de pez cebra: cuantificar la presencia y posicion de cada una de las 25 estructuras anatomicas en imagenes de campo claro para estudios de desarrollo o toxicologia, sustituyendo el recuento manual.
- Cribado de mutagenesis o de compuestos: procesar lotes de imagenes de larvas y comparar la tasa de deteccion por clase entre grupos control y tratados, usando las metricas por clase del modelo como referencia.
- Analisis morfometrico de estructuras oseas: extraer poligonos por instancia y calcular areas y relaciones espaciales entre elementos craneales y vertebrales.
- Integracion en pipelines de bioimagen: usar el modelo como paso de segmentacion previo a un analisis posterior (por ejemplo, alineamiento con un atlas o medicion de angulos) mediante la API de Ultralytics.
- Linea base para comparacion: servir como referencia de rendimiento (mAP@50 de 59.5% en caja y 44.8% en mascara) frente a modelos mas grandes o ajustados especificamente a esta tarea.
- Docencia y prototipado: ejemplo reproducible de ajuste de YOLO-SEG sobre un dataset biologico pequeno en una sola GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card). Metricas de validacion en el dataset Deep-Fish-Bone, 25 clases:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 59.5% (0.59491) | 44.8% |
| mAP@50-95 | 34.1% (0.34086) | 20.0% |
| Precision | 48.1% | 39.7% |
| Recall | 74.3% | 60.1% |

AP@50, precision y recall por clase (caja):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| N | 99.5% | 79.4% | 100.0% |
| P | 99.5% | 94.8% | 100.0% |
| Hm1 | 83.8% | 49.4% | 97.7% |
| D1 | 83.7% | 45.8% | 100.0% |
| CB1 | 81.7% | 49.0% | 100.0% |
| Br1a | 79.3% | 46.9% | 100.0% |
| CB2 | 76.9% | 51.0% | 100.0% |
| Br1b | 75.9% | 54.5% | 85.0% |
| CL2 | 73.2% | 48.6% | 85.2% |
| CH1 | 69.7% | 48.0% | 94.7% |
| Op2 | 67.2% | 49.5% | 100.0% |
| CH2 | 67.0% | 44.2% | 79.0% |
| Oc2 | 66.8% | 52.8% | 73.7% |
| Hm2 | 66.7% | 49.8% | 100.0% |
| EN1 | 60.0% | 38.6% | 80.0% |
| CL1 | 59.5% | 47.9% | 80.0% |
| Op1 | 53.8% | 49.4% | 100.0% |
| D2 | 49.8% | 48.3% | 100.0% |
| EN2 | 43.6% | 34.0% | 65.0% |
| VC | 37.5% | 31.1% | 50.0% |
| Oc1 | 33.0% | 43.4% | 52.6% |
| Br2a | 32.2% | 100.0% | 0.0% |
| M1 | 20.5% | 45.7% | 15.8% |
| Br2b | 2.2% | 0.0% | 0.0% |
| M2 | 1.7% | 0.0% | 0.0% |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el entrenamiento se realizo en una sola GPU, sin especificar el modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; el modelo es de escala "s" (small) y 640 px, lo que en la practica suele caber en GPU de consumo, pero el dato no esta documentado.
- Opciones de despliegue: libreria Ultralytics con pesos `best.pt` via `huggingface_hub.hf_hub_download` y `YOLO(...).predict(...)`. No se documentan exportaciones a ONNX, TensorRT ni otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion proporcionada. Como referencia de categoria, este modelo es un YOLO26S-SEG ajustado a un dataset biologico de 122 imagenes y 25 clases; no se dispone de datos de otros segmentadores sobre Deep-Fish-Bone.

| Aspecto | Este modelo | Alternativas en la misma tarea |
|---|---|---|
| Parametros | no disponible | no disponible |
| Contexto/resolucion | 640 px | no disponible |
| mAP@50 (caja) | 59.5% | no disponible |
| Licencia | AGPL-3.0 | no disponible |
| Disponibilidad | Hugging Face (repo publico) | no disponible |

## Limitaciones y advertencias

- Dataset muy pequeno (122 imagenes, 34 peces): el rendimiento puede degradarse al generalizar a otras cepas, condiciones de iluminacion, aumentos o equipos de microscopia distintos a los del conjunto original.
- Clases con rendimiento practicamente nulo: Br2b (AP@50 2.2%, precision y recall 0%), M2 (1.7%, 0% / 0%) y Br2a (32.2% con recall 0%), lo que sugiere ausencia o mala calidad de anotaciones para esas estructuras.
- Precision global moderada (48.1% en caja) con recall notablemente mayor (74.3%), lo que implica un volumen alto de falsos positivos; conviene umbralizar por clase.
- La metrica de mascara es sensiblemente inferior a la de caja (mAP@50 44.8% frente a 59.5%), por lo que la calidad geometrica de las segmentaciones es limitada.
- Riesgo de invarianza insuficiente ante cambios de escala, orientacion o contraste de las muestras de campo claro.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento tienen licencia CC BY 4.0; si se usa el modelo debe citarse a los autores del dataset (Kumar, N., Raman, R., Muller, M., Maree, R., & Geurts, P., 2026, Zenodo, DOI 10.5281/zenodo.23125004).
- Modelo sin validacion externa verificada: las metricas del model-index aparecen como `verified: false`.
- No apto para uso clinico ni diagnostico; es una linea base de investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/zebrafish-craniovertebral-skeleton-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/zebrafish-craniovertebral-skeleton-yoloseg
- Orbit/DOIPublicacion del dataset: https://doi.org/10.5281/zenodo.23125004
- Ficha de entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/zebra-baligi-larvasinda-kafa-omurga-iskeleti-yolo26s-seg
