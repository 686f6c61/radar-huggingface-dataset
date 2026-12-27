# berkimren/zebrafish-craniovertebral-skeleton-yolo26n-320-v1

## Resumen

El modelo `zebrafish-craniovertebral-skeleton-yolo26n-320-v1`, publicado por el usuario berkimren en Hugging Face, es un detector de objetos basado en Ultralytics YOLO26N entrenado para localizar 25 estructuras del esqueleto craneovertebral en larvas de pez cebra (Deep-Fish-Bone) a partir de micrografias de campo claro. Se trata de un baseline de la variante nano, con entrada de 320 px y entrenado durante 1 epoca sobre 1 GPU.

El modelo parte de pesos preentrenados en COCO y se ha ajustado sobre el conjunto de datos `berkimren/zebrafish-craniovertebral-skeleton-yoloseg` (122 imagenes, 2.833 poligonos, 34 peces). Su relevancia practica es limitada: el propio autor advierte de que el entrenamiento no produjo un detector utilizable, ya que todas las metricas de validacion son 0,0 %. Se publica unicamente por transparencia y no debe emplearse para predicciones.

La ficha se incluye, por tanto, como referencia tecnica del experimento y de la infraestructura de entrenamiento utilizada (plataforma EVREN), no como recomendacion de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26N (Ultralytics, familia YOLO26); variante nano de deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, precision no declarada) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Se trata de una red de deteccion de objetos de la familia YOLO26 en su variante nano, cargada con pesos preentrenados en COCO y ajustada para deteccion de objetos sobre micrografias de larvas de pez cebra. El pipeline declarado es el habitual de Ultralytics (`YOLO`, `.predict(..., imgsz=320)`); la libreria declarada es `ultralytics` y el tag `instance-segmentation` aparece junto a `object-detection`, aunque las metricas reportadas son exclusivamente de cajas (`box mAP`).

El conjunto de datos de entrenamiento contiene 122 imagenes de campo claro y 2.833 poligonos con 25 clases (N, P, D1, D2, M1, M2, VC, CB1, CB2, CH1, CH2, CL1, CL2, EN1, EN2, Hm1, Hm2, Oc1, Oc2, Op1, Op2, Br1a, Br1b, Br2a, Br2b). Se eliminaron 67 anotaciones duplicadas de una misma imagen (conservando la de mejor valoracion) y una imagen byte-identica. El particionado se realizo por pez sobre 34 peces, con divisiones de 83 / 20 / 19 y semilla 42. El entrenamiento se ejecuto en la plataforma EVREN durante un maximo de 1 epoca sobre 1 GPU, a 320 px.

## Capacidades

- Deteccion de objetos en imagenes de micrografia de campo claro de larvas de pez cebra.
- Clasificacion de 25 clases correspondientes a estructuras craneovertebrales (por ejemplo N, P, D1, D2, VC, CB1, CH1, Br1a).
- Salida de cajas delimitadoras con etiquetas de clase y puntuaciones de confianza segun el formato estandar de Ultralytics.
- No procesa texto ni lenguaje natural; no tiene capacidades multilingues, de razonamiento ni de generacion.
- No soporta tool calling, agentes ni modos de razonamiento; no dispone de vision general fuera del dominio de las micrografias entrenadas.

## Casos de uso

- Prototipado de un pipeline de fenotipado morfologico en larvas de pez cebra: el modelo serviria para ensayar la integracion con Ultralytics y el formato de etiquetas de 25 clases, aunque con las metricas actuales (0,0 %) no es utilizable en investigacion real.
- Referencia reproducible de un experimento baseline: util para auditoria del proceso de entrenamiento (1 epoca, 1 GPU, 320 px) y para documentar por que un ajuste tan corto no converge.
- Punto de partida para continuar el entrenamiento: el checkpoint `best.pt` puede retomarse para un ajuste con un numero de epocas suficiente y data augmentation apropiada, siempre que se valide correctamente.
- Documentacion de un flujo completo de extremo a extremo en micrografia (descarga del dataset, preparacion de poligonos, particionado por pez y exportacion de pesos), sin uso analitico directo.
- Pruebas de integracion en la plataforma EVREN: verificacion de la interfaz de descarga mediante `huggingface_hub` y de la API de Ultralytics para deteccion de objetos.
- Percepcion para organismos modelo en docencia y divulgacion: demostracion de las limitaciones de un entrenamiento insuficiente frente a un detector utilizable.
- Revision metodologica del dataset fuente Deep-Fish-Bone: el modelo permite evidenciar problemas de datos (67 anotaciones duplicadas, una imagen identica) que conviene resolver antes de reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validacion del dataset `berkimren/zebrafish-craniovertebral-skeleton-yoloseg`:

| Metrica | Caja | Precisión | Recall |
|---|---|---|---|
| mAP@50 | 0,0 % | 0,0 % | 0,0 % |
| mAP@50-95 | 0,0 % | 0,0 % | 0,0 % |

Por clase, todas las 25 clases reportan precision 0,0 % y recall 0,0 %, con AP@50 no disponible. No hay resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada configurar el modelo YOLO26N a 320 px: no disponible (no se declaran parametros ni precision); en la practica una variante nano a 320 px cabe en cualquier GPU de consumo moderna.
- GPU de entrenamiento declarada: 1 GPU en la plataforma EVREN durante un maximo de 1 epoca; el modelo de GPU no se especifica.
- GPU recomendadas: no disponibles; por tamano de la variante nano cabria esperar compatibilidad con NVIDIA RTX 4090, RTX 3060 o superiores, dado que la arquitectura YOLO26N es de baja capacidad.
- Despliegue: `ultralytics` (carga directa de `best.pt`), exportacion a ONNX o TensorRT mediante `model.export()`, y `llama.cpp`/Ollama no aplican (no es modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Metricas en el dataset | Licencia | Estado |
|---|---|---|---|---|---|
| zebrafish-craniovertebral-skeleton-yolo26n-320-v1 | no disponible | 320 px | mAP@50 = 0,0 % | AGPL-3.0 | Baseline de 1 epoca |
| Modelos YOLO26N COCO-pretrained publicos | no disponible | configurable | no evaluados en este dominio | AGPL-3.0 | Punto de partida del ajuste |
| Detector ideal ajustado con >20 epocas sobre Deep-Fish-Bone | no disponible | variable | no disponibles | no disponible | No existe para este dataset |

No hay modelos comparables evaluados en el mismo dataset en la informacion disponible.

## Limitaciones y advertencias

- El modelo no ha aprendido un detector funcional: todas las metricas de validacion (mAP@50, mAP@50-95, precision y recall) son 0,0 %. Segun el autor, no debe usarse para predicciones.
- Entrenado durante 1 epoca como maximo: la posible causa del fallo es un presupuesto de optimizacion insuficiente.
- Licencia AGPL-3.0 en los pesos por emplear Ultralytics YOLO; cualquier uso comercial exige una licencia Ultralytics Enterprise.
- Los datos de entrenamiento son CC BY 4.0 y requieren citar a los autores del dataset (Kumar et al., 2026) en derivados.
- No dispone de resultados verificados (`verified: false` en el model-index).
- El commit solo declara la tarea `object-detection`, aunque el tag de instancia-segmentacion aparece; no hay evidencias de instantias por mascara evaluadas.
- El conjunto de datos es pequeno (122 imagenes) y la particion se hace por pez, lo que limita la robustez ante variaciones de iluminacion o de camara.
- Sin garantia de cobertura sobre todas las variantes anatomicas: la evaluacion por clase arrojo 0,0 % en todas.
- No aplica a idiomas, testo ni vision general fuera del dominio de microscopia de campo claro en larvas de pez cebra.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/berkimren/zebrafish-craniovertebral-skeleton-yolo26n-320-v1
- Dataset: https://huggingface.co/datasets/berkimren/zebrafish-craniovertebral-skeleton-yoloseg
- DOI del dataset (Deep-Fish-Bone): https://doi.org/10.5281/zenodo.23125004
- Registro del entrenamiento en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/zebra-baligi-larvasinda-kafa-omurga-iskeleti-bolutleme-deep-fish-bone-25-sinif-cc-by-40-yolo26n
