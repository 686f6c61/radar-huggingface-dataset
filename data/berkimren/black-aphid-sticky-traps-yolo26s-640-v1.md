# berkimren/black-aphid-sticky-traps-yolo26s-640-v1

## Resumen

`black-aphid-sticky-traps-yolo26s-640-v1` es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, publicado por el usuario `berkimren`, orientado a la deteccion de pulgon negro (black aphid) en trampas cromotropicas adhesivas de invernadero. Se trata de un baseline entrenado desde pesos preentrenados en COCO a una resolucion de 640 px, con una unica clase y un maximo de 100 epocas sobre una sola GPU.

El modelo surge como ejercicio de transparencia: tal y como advierte el autor en la model card, el entrenamiento no produjo un detector utilizable. Todas las metricas de validacion publicadas (mAP@50, mAP@50-95, precision y recall) son 0,0 %, por lo que el artefacto tiene valor unicamente documental y no debe emplearse para inferencia en produccion.

Su relevancia actual es limitada y metodologica: sirve como registro negativo dentro del ecosistema de modelos para agricultura de precision y como punto de partida para diagnosticar problemas en el dataset asociado (`berkimren/black-aphid-sticky-traps-yolo`), que contiene objetos muy pequenos y etiquetado incompleto en trampas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Resolucion de entrada | 640 px (entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`) |
| Numero de clases | 1 (`black aphid`) |
| Plataforma de entrenamiento | EVREN |
| Dataset de entrenamiento | 220 imagenes, 13.182 cajas (175 train / 45 val) |
| Biblioteca | `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de una etapa con backbone y cabeza de deteccion segun la implementacion de la biblioteca `ultralytics`. Se inicializo desde pesos preentrenados en COCO y se ajusto a una unica clase (`black aphid`) durante hasta 100 epocas, a 640 px y en una sola GPU.

Los datos provienen del dataset `berkimren/black-aphid-sticky-traps-yolo` (CC BY 4.0, DOI 10.5281/zenodo.14097660), que contiene 220 imagenes y 13.182 cajas etiquetadas. El propio autor senala varios problemas del dataset: la misma trampa en dias distintos puede aparecer en train y en val (por lo que la validacion puede ser optimista), los insectos son extremadamente pequenos y no todos los individuos estan etiquetados en trampas con alta densidad. Ademas, el texto fuente declara 13.357 instancias frente a las 13.182 cajas reales en los ficheros de etiquetas. No se menciona el uso de tecnicas como RLHF, DPO o decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos de una sola clase: pulgon negro sobre trampas adhesivas de invernadero.
- Localizacion mediante cajas delimitadoras a 640 px de resolucion.
- Conteo indirecto de insectos (el tag `counting` figura en el modelo), aunque no es una capacidad entrenada explicitamente.
- Inferencia mediante la API de Ultralytics (`YOLO.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision de lenguaje ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorizacion de plagas en invernadero: el modelo estaba destinado a detectar y contar pulgon negro en trampas adhesivas fotografadas periodicamente. **No es utilizable en este escenario tal como esta publicado**, dado que las metricas de validacion son 0,0 %.
- Base para depuracion de pipelines de entrenamiento: sirve como referencia para comparar configuraciones de YOLO26S y diagnosticar por que un entrenamiento no converge (por ejemplo, hiperparametros, aumentos de datos o calidad de las etiquetas).
- Documentacion de referencia en estudios de reproducibilidad: el autor lo publica expresamente para dejar constancia transparente de un resultado negativo.
- Punto de partida para reentrenamiento: sus pesos pueden servir como inicializacion en un nuevo experimento con un dataset corregido (resolucion mayor, etiquetado completo, splits sin fuga de trampas).
- Evaluacion de la calidad del dataset `black-aphid-sticky-traps-yolo`: los resultados nulos ayudan a justificar una revision de las etiquetas y del esquema de particion train/val.
- Docencia y formacion en deteccion de objetos: ejemplo de caso fallido que ilustra la importancia de validar metricas antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el dataset *Black aphid detection on greenhouse sticky traps (PestNu, 1 class)*:

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,0 % |
| box mAP@50-95 | 0,0 % |
| Precision | 0,0 % |
| Recall | 0,0 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| black aphid | no disponible | 0,0 % | 0,0 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Para un detector YOLO de escala S a 640 px, cabe esperar un consumo moderado, pero el dato no esta publicado.
- GPU recomendadas: no disponibles en la documentacion; el entrenamiento se realizo en una sola GPU sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por la escala del modelo (S) es probable que quepa en GPUs de consumo, pero sin cifras publicadas no puede afirmarse.
- Opciones de despliegue: biblioteca `ultralytics` (inferencia en PyTorch); no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables especificados en la informacion proporcionada. El propio modelo declara metricas nulas, por lo que cualquier comparacion cuantitativa con otros detectores de plagas (por ejemplo, familias YOLOv8 o YOLO11 de Ultralytics) no seria significativa con los datos disponibles.

| Modelo | Arquitectura | Resolucion | mAP@50 | Licencia | Estado |
|---|---|---|---|---|---|
| black-aphid-sticky-traps-yolo26s-640-v1 | YOLO26S | 640 px | 0,0 % | AGPL-3.0 | Baseline fallido, no usable |
| Alternativas de la familia YOLO | no disponible | no disponible | no disponible | AGPL-3.0 / Enterprise | no disponible |

## Limitaciones y advertencias

- **Modelo no funcional**: el autor advierte explicitamente de que el entrenamiento no produjo un detector utilizable; todas las metricas son 0,0 %. No debe usarse para predicciones.
- **Riesgo de alucinacion**: no aplica en el sentido de generacion de texto, pero si como riesgo de falsos positivos o ausencia total de detecciones en produccion.
- **Fuga de datos en la validacion**: la misma trampa en dias distintos puede aparecer en train y en val, lo que invalidaria incluso los resultados (ya nulos) como medida de generalizacion.
- **Etiquetado incompleto**: en trampas con alta densidad no todos los insectos estan etiquetados, lo que degrada la senal de entrenamiento.
- **Objetos muy pequenos**: los insectos son de tamano reducido; el autor recomienda entrenar a mayor resolucion que 640 px.
- **Licencia AGPL-3.0 en los pesos**: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento estan bajo CC BY 4.0 y exigen cita de los autores del dataset.
- **Sin soporte de cuantizacion ni formatos alternativos documentados**: solo se publica `best.pt`.
- **Sin idiomas ni capacidades de lenguaje**: no es un modelo multimodal ni de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/black-aphid-sticky-traps-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/black-aphid-sticky-traps-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.14097660
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/serada-siyah-yaprak-biti-tespiti-yapiskan-tuz-yolo26s
