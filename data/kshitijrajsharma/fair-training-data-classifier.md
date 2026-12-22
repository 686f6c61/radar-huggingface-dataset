# kshitijrajsharma/fAIr-training-data-classifier

## Resumen

fAIr training data classifier es un clasificador de imagenes desarrollado por Kshitij Raj Sharma en el contexto del proyecto fAIr de Humanitarian OpenStreetMap Team (HOT). Su funcion es detectar automaticamente "chips" de entrenamiento (recortes de 256 x 256 px a zoom 19 de imagenes aereas) cuyas etiquetas de OpenStreetMap presentan problemas: `incomplete` (incompletas), `misaligned` (desalineadas) o `stale` (obsoletas). El modelo recibe cuatro canales (RGB mas la mascara de etiquetas) y devuelve cuatro probabilidades de clase, permitiendo filtrar datos de entrenamiento defectuosos antes de usarlos en modelos de segmentacion de edificios.

La relevancia practica reside en la calidad del dato: en proyectos humanitarios de mapeo con voluntarios, una fraccion significativa de las etiquetas OSM contiene errores que degradan el rendimiento de los modelos entrenados con ellas. Este clasificador actua como control de calidad previo al entrenamiento. El repositorio ocupa 0,7 GB e incluye cinco checkpoints (semillas 0 a 4) mas un fichero de calibracion de Platt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (timm `resnet18.a1_in1k`) con stem de 4 canales, entrada reescalada 2x |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 256 x 256 px, 4 canales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | AGPL-3.0-or-later |
| Formato de pesos | checkpoints de PyTorch Lightning (`seed0.ckpt` a `seed4.ckpt`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone ResNet-18 con pesos preentrenados en ImageNet (`resnet18.a1_in1k` de timm), modificado con un stem de cuatro canales para aceptar RGB mas la mascara de etiquetas OSM, y con la entrada reescalada 2x. La salida es una clasificacion en cuatro clases: `fine`, `incomplete`, `misaligned` y `stale`.

El entrenamiento usa el split `train` del dataset homonimo. Cada uno de los 254 chips verificados como correctos genera 12 muestras por epoca, presentadas aleatoriamente como `fine` (etiquetas conservadas) o como problema sintetico (etiquetas eliminadas, desplazadas, escaladas, rotadas o pegadas sobre terreno vacio). Los 263 chips revisados aparecen 8 veces por epoca. Se garantiza que cada chip de entrenamiento queda a mas de 3 tiles de cualquier chip de validacion o test. La configuracion es de 12 epocas, batch 64, AdamW (lr 0,001, weight decay 0,0001), schedule coseno, precision mixta bf16 y aumentos de datos (flips, giros de 90 grados y cambios de brillo).

La calibracion se realiza mediante un ajuste logistico de `p_fine` frente a la clase revisada (Platt scaling) que produce `p_problem`, y el umbral `p_fine_threshold` (0,0044) se elige para maximizar F1, ambos ajustados sobre 328 chips de validacion. La inferencia promedia los cinco checkpoints de semilla.

## Capacidades

- Clasificacion de imagenes aereas en cuatro clases: `fine`, `incomplete`, `misaligned`, `stale`.
- Entrada multimodal de cuatro canales: imagen RGB mas mascara de etiquetas OSM.
- Deteccion de problemas de calidad de etiquetas en chips de 256 x 256 px a zoom 19.
- Salida probabilistica calibrada (`p_problem`) y umbral configurable para decidir si un chip se marca.
- Promediado de cinco semillas para reducir varianza en la prediccion.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Control de calidad previo al entrenamiento de segmentadores de edificios: el modelo marca los chips con etiquetas defectuosas antes de incluirlos en el dataset de entrenamiento, evitando que errores de mapeo se propaguen al modelo final.
- Priorizacion de tareas de mapeo voluntario: los chips con `p_fine` bajo se envian a revisores humanos, concentrando el esfuerzo de validacion en los casos mas sospechosos (precision 0,91 en el umbral sobre test2 + test3).
- Deteccion de etiquetas desalineadas: es la clase mejor detectada (27 de 29 chips misaligned marcados en test), por lo que sirve para corregir desplazamientos sistematicos de poligonos OSM.
- Integracion en pipelines de fAIr: mediante `tdc-predict` se procesa la salida de `fAIr-ds-builder` y se genera un CSV de predicciones con las probabilidades por chip.
- Auditoria de datasets existentes: permite estimar la tasa de problemas de un conjunto de chips ya recopilado y decidir si merece la pena limpiarlo o reetiquetarlo.
- Filtrado selectivo por clase: usando `p_problem` o un umbral mas alto se pueden recuperar chips `incomplete`, a costa de marcar mas chips correctos como sospechosos.

## Benchmarks y rendimiento

| Conjunto | Chips | Problemas | AUROC | Average precision | F1 en umbral |
|---|---|---|---|---|---|
| test2 + test3 | 161 | 46 | 0,918 (0,781 a 0,981) | 0,881 (0,571 a 0,977) | 0,744 (0,293 a 0,901) |
| test2 | 116 | 33 | 0,934 (0,770 a 0,997) | 0,900 (0,462 a 0,996) | 0,793 (0,148 a 0,966) |
| test3 | 45 | 13 | 0,877 (0,518 a 0,984) | 0,805 (0,293 a 0,965) | 0,600 (0,000 a 0,800) |

Los intervalos son intervalos bootstrap del 95 % sobre tiles de zoom 15 (16 x 16 chips cada uno). Una linea base de clase mayoritaria obtiene average precision 0,286 y F1 0 en test2 + test3. En el umbral, sobre test2 + test3 se marcan 29 de 46 chips con problemas y 3 de 115 chips correctos (precision 0,91, recall 0,63). Por clase: 27 de 29 misaligned, 1 de 4 stale y 1 de 13 incomplete.

## Requisitos de hardware

- Un ResNet-18 con entrada de 256 x 256 px y cuatro canales es un modelo pequeno; la inferencia cabe con holgura en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) y probablemente en CPU para lotes moderados.
- VRAM estimada: no disponible en la informacion proporcionada; por el tamano del backbone (repo de 0,7 GB con cinco checkpoints) se espera un consumo de inferencia de pocos GB, aunque no se confirma.
- Opciones de despliegue: el flujo documentado es `tdc-predict` (script del repositorio) sobre checkpoints de Lightning; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia contextual, el modelo se situa en la categoria de clasificadores de calidad de datos geoespaciales con backbone ResNet-18; no hay datos de alternativas directas en la documentacion facilitada.

## Limitaciones y advertencias

- Las etiquetas `incomplete` se detectan mal en el umbral: solo 1 de 13 chips incomplete se marca. Para encontrarlas hay que usar `p_problem` o subir el umbral, a costa de marcar mas chips correctos.
- El resultado para `stale` es incierto: los conjuntos de test solo contienen 4 chips stale.
- Los intervalos de confianza son amplios: 161 chips en test, 46 con problemas, repartidos en 45 tiles de zoom 15.
- Dominio restringido: solo edificios, solo zoom 19 y solo imagenes de OpenAerialMap.
- Licencia AGPL-3.0-or-later: impone obligaciones de copyleft si se distribuye el modelo o se ofrece como servicio en red; revisar implicaciones para uso comercial.
- Los datos de entrenamiento combinan etiquetas OSM (ODbL 1.0) e imagenes de OpenAerialMap bajo CC-BY, CC-BY-NC o CC-BY-SA 4.0 segun el proyecto, lo que puede limitar usos comerciales de los derivados.
- Riesgo de falsos positivos en chips correctos (3 de 115 en el umbral) y de falsos negativos en chips con problemas (17 de 46 no marcados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kshitijrajsharma/fAIr-training-data-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/kshitijrajsharma/fAIr-training-data-classifier
- Codigo: https://github.com/kshitijrajsharma/training-data-classifier
- fAIr-ds-builder: https://github.com/hotosm/fAIr-ds-builder
