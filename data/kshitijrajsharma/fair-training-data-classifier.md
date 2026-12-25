# kshitijrajsharma/fAIr-training-data-classifier

## Resumen

fAIr training data classifier es un modelo de clasificacion de imagenes desarrollado por kshitijrajsharma en el marco del ecosistema fAIr de Humanitarian OpenStreetMap Team (HOT). Su proposito es detectar automaticamente chips de entrenamiento (recortes de imagen aerea con etiquetas de OpenStreetMap georreferenciadas) cuyas etiquetas presentan problemas de calidad, clasificandolas en cuatro categorias: `fine`, `incomplete`, `misaligned` y `stale`.

El modelo recibe como entrada un chip remuestreado a 0,15 m por pixel en ventanas de 512 px con cuatro canales (RGB mas la mascara de etiquetas rasterizada) y devuelve cuatro probabilidades de clase. Un valor bajo de `p_fine` indica que las etiquetas probablemente tienen algun problema, lo que permite priorizar la revision humana antes de entrenar modelos de segmentacion o deteccion.

Es relevante porque automatiza el control de calidad de datos de entrenamiento en proyectos humanitarios de mapeo, donde la revision manual de etiquetas OSM es costosa. La arquitectura es un ResNet18 de la libreria timm con un stem de cuatro canales, entrenado en 12 epocas sobre chips de edificios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet18 (timm `resnet18.a1_in1k`) con stem de 4 canales |
| Parametros totales | no disponible (backbone ResNet18 estandar con stem modificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; ventana de entrada de 512 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, sin componente textual) |
| Licencia | AGPL-3.0-or-later (backbone ImageNet Apache-2.0) |
| Formato de pesos | checkpoints de PyTorch Lightning (`seed0.ckpt` a `seed4.ckpt`), config.yaml y calibration.json |

## Arquitectura y entrenamiento

El modelo parte del backbone `resnet18.a1_in1k` de timm con pesos preentrenados en ImageNet, modificado con un stem de cuatro canales para aceptar RGB mas la mascara de etiquetas rasterizada. Se entrenan cinco semillas (seed0 a seed4) y la prediccion final promedia las salidas de los cinco checkpoints. La entrada se produce a 0,15 m por pixel en ventanas de 512 px.

El entrenamiento usa el split `train` del dataset `kshitijrajsharma/fAIr-training-data-classifier`: cada uno de 254 chips verificados como `fine` genera 12 muestras por epoca, dibujadas aleatoriamente como `fine` (etiquetas desplazadas como maximo 0,45 m por eje) o como problema sintetico (etiquetas eliminadas, desplazadas, escaladas, rotadas o pegadas sobre terreno vacio); 263 chips revisados aparecen 8 veces por epoca. Cada chip de entrenamiento esta a mas de 150 m de cualquier chip de validacion o test. La configuracion es de 12 epocas, batch 64, AdamW (lr 0,001, weight decay 0,0001), schedule coseno, precision mixta bf16, con aumentos de datos consistentes en volteos, giros de 90 grados y cambios de brillo. La calibracion aplica Platt scaling (ajuste logistico del logit de `p_fine` frente a problema o `fine`) sobre 328 chips de validacion escogidos aleatoriamente, con umbral `p_fine_threshold` fijado en 0,0016 para maximizar F1.

## Capacidades

- Clasificacion de imagenes aereas de 512 px con cuatro canales (RGB mas mascara de etiquetas) en cuatro clases: `fine`, `incomplete`, `misaligned` y `stale`.
- Deteccion de etiquetas OSM incompletas, desalineadas o desactualizadas en chips de entrenamiento de edificios.
- Salida de probabilidades calibradas: `p_fine` como indicador de calidad y `p_problem` como probabilidad calibrada de problema, ademas de clases individuales.
- Procesamiento por ventana con agregacion de varias ventanas en chips de mas de 512 px (el score final es el de la peor ventana, lo que aumenta la tasa de marcado).
- Integracion con el pipeline del proyecto fAIr-ds-builder para generar CSV de predicciones y banderas sobre conjuntos de datos.
- No soporta tool calling, agentes, texto ni multimodalidad generativa: es un clasificador de vision puro.

## Casos de uso

- Control de calidad previo al entrenamiento de modelos de segmentacion de edificios: el modelo marca chips con `p_fine` igual o inferior a 0,0016 para revision humana antes de incorporarlos al dataset de entrenamiento.
- Priorizacion de revision en proyectos de mapeo humanitario: dado que en el conjunto de test se detecta el 61 % de los chips problematicos con precision 0,93, permite revisar primero los chips marcados y reducir el trabajo manual.
- Deteccion de desalineacion de etiquetas OSM: en el umbral por defecto se marcan 27 de 29 chips `misaligned` en el conjunto combinado de test, por lo que es la clase con mejor cobertura y resulta util para corregir georreferenciacion.
- Auditoria de conjuntos de datos de OSM en produccion: el script `tdc-predict` genera `preds.csv` con probabilidades y banderas a partir de un build de fAIr-ds-builder, lo que permite auditar lotes completos de chips.
- Filtrado de chips `stale` en actualizaciones de mapeo: aunque la cobertura es baja (0 de 4 en test), el modelo puede emplearse como alarma previa complementada con revision humana.
- Integracion en pipelines de datos geoespaciales: al operar sobre imagenes a 0,15 m por pixel con mascara de etiquetas OSM, encaja en flujos automatizados que verifican calidad de etiquetas antes de entrenamientos periodicos de modelos de segmentacion.
- Investigacion sobre calidad de etiquetas OSM: la calibracion de Platt y el umbral F1 documentados permiten reproducir el experimento y comparar metricas con otros clasificadores.

## Benchmarks y rendimiento

| Conjunto | Chips | Problemas | AUROC | Average precision | F1 en umbral |
|---|---|---|---|---|---|
| test2 + test3 | 161 | 46 | 0,927 (0,820 a 0,978) | 0,888 (0,574 a 0,972) | 0,737 (0,278 a 0,887) |
| test2 | 116 | 33 | 0,949 (0,819 a 0,993) | 0,915 (0,456 a 0,991) | 0,807 (0,200 a 0,943) |
| test3 | 45 | 13 | 0,863 (0,492 a 0,982) | 0,816 (0,303 a 0,968) | 0,526 (0,000 a 0,720) |

Los intervalos son de bootstrap al 95 % sobre celdas de malla de 1.200 m. Con una linea base de mayoria en test2 + test3 se obtiene average precision 0,286 y F1 0. En el umbral por defecto, sobre test2 + test3 se marcan 28 de 46 chips problematicos y 2 de 115 chips `fine` (precision 0,93, recall 0,61); por clase, 27 de 29 `misaligned`, 0 de 4 `stale` y 1 de 13 `incomplete`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un ResNet18 con entrada de 512 x 512 x 4 canales es ligero, del orden de cientos de MB en fp32, aunque el repo ocupa 1,3 GB por almacenar cinco checkpoints y los datos asociados.
- GPU recomendadas: no especificadas por el autor; puede ejecutarse en GPU consumer por el tamano del backbone.
- Cabe en GPU consumer: si, cualquier GPU con al menos unos pocos GB de VRAM es suficiente para un clasificador ResNet18; las cifras concretas no estan publicadas.
- Opciones de despliegue: scripts propios del repositorio (`tdc-predict` sobre checkpoints de PyTorch Lightning); no se documentan exportaciones a ONNX, TensorRT, vLLM ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Parametros | Contexto | Licencia | Rendimiento |
|---|---|---|---|---|---|---|
| fAIr training data classifier | ResNet18 4 canales | 512 px RGB + mascara | no disponible | ventana 512 px | AGPL-3.0-or-later | AUROC 0,927 en test2 + test3 |
| Clasificadores genericos de calidad de imagen (no especificado) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables especificos para deteccion de problemas en chips de etiquetas OSM; el autor no ofrece comparativa con alternativas.

## Limitaciones y advertencias

- Las etiquetas `incomplete` se detectan muy deficientemente en el umbral por defecto (1 de 13 en test2 + test3); subir el umbral mejora la deteccion pero marca mas chips `fine`.
- Solo hay 4 chips `stale` en los conjuntos de test, por lo que el resultado para esa clase es incierto.
- Los intervalos de confianza son amplios: los 161 chips de test caen en 41 celdas de malla, lo que refleja correlacion entre chips cercanos.
- Todos los chips de test caben en una ventana; el umbral y `p_problem` no estan probados en chips de mas de una ventana, que se puntuan como su peor ventana y por tanto se marcan con mas frecuencia.
- Entrenado y evaluado solo en edificios con imagenes de OpenAerialMap de zoom 19 (0,23 a 0,30 m por pixel) entre 34 S y 38 N; otras imagenes no han sido probadas.
- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft para distribucion y uso en red; los chips de entrenamiento incluyen etiquetas OSM bajo ODbL 1.0 e imagenes de OpenAerialMap con licencias CC-BY, CC-BY-NC o CC-BY-SA 4.0 segun proyecto, lo que requiere revisar compatibilidad en uso comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; en produccion conviene combinar el umbral con revision humana.
- No hay">
</no>
</think>
