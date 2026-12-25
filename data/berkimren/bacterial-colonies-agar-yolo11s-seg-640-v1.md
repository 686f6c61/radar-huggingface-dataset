# berkimren/bacterial-colonies-agar-yolo11s-seg-640-v1

## Resumen

`berkimren/bacterial-colonies-agar-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, publicado por el usuario `berkimren` en Hugging Face. Su tarea es detectar y segmentar colonias bacterianas en placas de agar, distinguiendo entre 8 especies (Efae, Sepi, Kpne, Saur, Paer, Kaer, Ecoli, Spyo) y una clase genérica de contaminante, 9 clases en total.

Se trata de un baseline entrenado desde pesos COCO-pretrained de YOLO11S-SEG a una resolución de entrada de 640 px, durante hasta 100 épocas sobre 1 GPU. El conjunto de datos de entrenamiento contiene 111 imágenes RGB de 1800x1224 px derivadas de escaneos hiperespectrales, con 1.128 polígonos anotados.

Es relevante para el ámbito de la microbiología automatizada y el análisis de imágenes de laboratorio, pero debe considerarse un modelo experimental: presenta un rendimiento desigual entre clases (Efae y Sepi superan el 93% AP@50, mientras Ecoli cae al 20,9% y Spyo al 3,7%), la licencia AGPL-3.0 restringe el uso comercial sin licencia Enterprise de Ultralytics y la model card lo declara explícitamente "research use only, not for diagnosis".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (detector-segmentador de instancias, single-stage, basado en CNN con cuello FPN/PAN) |
| Parametros totales | No disponible (el sufijo "s" de YOLO11 indica variante small; el número exacto no se publica) |
| Parametros activos | No aplica (no es un MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | No disponible (peso `best.pt` en formato PyTorch; no se publican conversiones a INT8/FP16) |
| Idiomas soportados | No disponible (tarea de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 para los pesos (uso comercial requiere licencia Enterprise de Ultralytics); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`), descargable vía `huggingface_hub` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO11S-SEG de Ultralytics: un backbone CNN que extrae características multiescala, un cuello del tipo FPN/PAN para fusionar información a distintas resoluciones y cabezas de detección y segmentación de máscaras que operan en paralelo. La entrada es una imagen RGB de 640x640 px y la salida combina cajas delimitadoras, clases y máscaras poligonales por instancia.

El entrenamiento parte de pesos YOLO11S-SEG preentrenados en COCO, se ejecuta a 640 px durante hasta 100 épocas y se realizó en 1 GPU sobre la plataforma EVREN (`evren.ssyz.org.tr`). El dataset de entrenamiento, `berkimren/bacterial-colonies-agar-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.20178469), consta de 111 imágenes RGB de 1800x1224 px derivadas de escaneos hiperespectrales, con 1.128 polígonos. Las máscaras semánticas originales se dividieron en regiones conectadas y se convirtieron a polígonos, de modo que colonias en contacto forman un único polígono; las clases agar, placa y fondo se excluyeron. La partición original (85 / 15 / 11) se conservó, y 8 imágenes son de agar vacío. La misma placa en días distintos aparece en varias particiones, por lo que las métricas pueden ser optimistas. No se documenta RLHF, DPO ni entrenamiento por preferencias (no aplica a este tipo de modelo).

## Capacidades

- Detección de instancias de colonias bacterianas en placas de agar (segmentación de instancias, no semántica pura).
- Clasificación en 9 clases: Efae, Sepi, Kpne, Saur, Paer, Kaer, Ecoli, Spyo y contaminante.
- Segmentación con máscaras por instancia (salida Mask en el modelo) además de cajas delimitadoras.
- Manejo de imágenes con agar vacío (8 imágenes del dataset sin colonias).
- Inferencia con `YOLO.predict(..., imgsz=640)` y trazado con `results[0].show()`.
- No dispone de tool calling, agentes, multi-step reasoning ni capacidades multilingües (no son aplicables).
- No incluye modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- **Recuento automatizado de colonias en laboratorio de microbiología**: el modelo detecta y segmenta cada colonia en la placa de agar, permitiendo contar instancias y clasificarlas por especie en una imagen de 1800x1224 px reescalada a 640 px. Adecuado para triaje o prototipado en investigación, no para diagnóstico.
- **Control de calidad en cultivos de rutina**: validar automáticamente si una placa cumple con ausencia de contaminantes o presencia esperada de la especie sembrada, usando la clase `contaminant` y las 8 clases de especie.
- **Investigación en segmentación seminal**: servir como baseline reproducible (con pesos, dataset y métricas publicadas) para comparar arquitecturas de segmentación de instancias en microbiología.
- **Integración en pipelines de análisis de imágenes de laboratorio**: el modelo se carga con `ultralytics` y `huggingface_hub` y se ejecuta sobre lotes de imágenes; encaja en scripts de postprocesado que exportan máscaras a formato COCO o YOLO para análisis posterior.
- **Detección de placas vacías o mal cultivadas**: las 8 imágenes de agar vacío entrenan al modelo para no alucinar colonias en placas sin crecimiento, útil para filtrado previo en lotes grandes.
- **Prototipado de aplicaciones móviles o edge de laboratorio**: al ser YOLO11S-SEG (variante small) y admitir entrada 640 px, puede desplegarse en GPU de consumo o incluso en dispositivos con aceleración, para recuento rápido en campo o en laboratorios con recursos limitados.
- **Etiquetado asistido para nuevos datasets**: usar el modelo como pre-anotador de colonias en placas nuevas y revisar manualmente las predicciones antes de exportar a un conjunto de entrenamiento ampliado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset *Bacterial colony segmentation on agar plates* (9 clases, split original 85/15/11). El autor no verifica estos números (`verified: false` en el model-index).

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 76,7% | 75,2% |
| mAP@50-95 | 60,5% | 50,9% |
| Precision | 71,8% | 70,7% |
| Recall | 55,5% | 55,0% |

Rendimiento por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Efae | 95,3% | 76,4% | 95,7% |
| Sepi | 93,9% | 46,7% | 93,8% |
| Kpne | 80,1% | 66,1% | 71,4% |
| Saur | 67,3% | 70,6% | 63,6% |
| contaminant | 64,5% | 72,5% | 26,6% |
| Paer | 64,0% | 43,6% | 75,0% |
| Kaer | 35,1% | 28,9% | 28,6% |
| Ecoli | 20,9% | 30,9% | 22,7% |
| Spyo | 3,7% | 100,0% | 0,0% |

Observaciones: el rendimiento es muy desigual; Efae y Sepi son fiables, mientras Ecoli (20,9%) y Spyo (3,7%, con recall 0%) son prácticamente inutilizables con este baseline. El recall global del 55,5% (Box) indica que se pierden más de la mitad de las instancias.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la documentación. Como referencia, la variante YOLO11S-SEG tiene una huella pequeña (del orden de unos pocos cientos de MB en FP16), pero el dato concreto no se ha publicado.
- **GPU recomendadas**: el entrenamiento se realizó en 1 GPU no especificada (plataforma EVREN). Para inferencia se puede usar cualquier GPU con al menos unos GB de VRAM; no hay recomendación oficial.
- **Cabe en GPU de consumo**: previsiblemente sí (el sufijo "s" corresponde a la variante small de YOLO11), pero no hay confirmación documentada.
- **Opciones de despliegue**: Ultralytics (Python, `YOLO.predict`), exportación a ONNX/TensorRT/OpenVINO disponible en la propia librería Ultralytics (no verificada en la model card). vLLM, llama.cpp, Ollama y TGI no son aplicables (modelo de visión, no LLM).
- **Latencia y throughput**: no disponibles en la documentación.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto/Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bacterial-colonies-agar-yolo11s-seg-640-v1 | YOLO11S-SEG (small) | Segmentación de instancias, 9 clases, 640 px | box mAP@50 76,7%, mask mAP@50 75,2% | AGPL-3.0 | Hugging Face |
| Ultralytics YOLO11-SEG (COCO generalista) | YOLO11S-SEG | Segmentación de instancias COCO (80 clases genéricas) | No disponible para colonias | AGPL-3.0 | Repositorio Ultralytics |
| Segmentadores semánticos genéricos (U-Net, Segment Anything) | Variable | Segmentación semántica/de instancias sin clases de microbiología | No disponible en este dominio | Según variante | Público |

No hay otros modelos comparables en la información disponible; la comparativa se limita a referencias genéricas.

## Limitaciones y advertencias

- **Modelo experimental y de investigación**: la model card indica explícitamente "Research use only, not for diagnosis". No usar en entornos clínicos sin validación adicional.
- **Rendimiento muy desigual por clase**: Ecoli (AP@50 20,9%) y Spyo (3,7%, recall 0%) no son fiables. El modelo no debe usarse para identificación de esas especies.
- **Fuga de datos en la partición**: la misma placa en días distintos aparece en varias particiones, por lo que las métricas publicadas pueden ser optimistas.
- **Segmentación de instancias con polígonos fusionados**: las colonias en contacto forman una sola máscara, lo que impide recuentos exactos cuando hay solapamiento.
- **Sesgos y dominio limitado**: el dataset es pequeño (111 imágenes) y procede de escaneos hiperespectrales (condiciones controladas de laboratorio); el modelo puede degradarse con otras iluminaciones, placas o equipos.
- **Riesgo de alucinación visual**: con recall global del 55,5%, el modelo omite instancias y puede confundir contaminantes o detectar falsos positivos en agar vacío.
- **Restricción de licencia**: AGPL-3.0 en los pesos. Cualquier uso comercial requiere licencia Enterprise de Ultralytics; el código y los derivados deben cumplir AGPL-3.0.
- **Datos de entrenamiento**: CC BY 4.0 obliga a citar a los autores del dataset (Mikulić et al., 2026) en publicaciones o usos derivados.
- **Sin soporte de texto ni idioma**: no es apto para tareas de lenguaje; su uso se restringe a visión por computador.
- **Formato de salida y postprocesado**: requiere código Ultralytics para interpretar las máscaras; no se publican conversiones a formatos estándar (ONNX, TensorRT) verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/bacterial-colonies-agar-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/bacterial-colonies-agar-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.20178469
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/petri-kabinda-bakteri-kolonisi-bolutleme-8-tu-yolo11s-seg
- Repositorio Ultralytics YOLO: no disponible en la información proporcionada
- Papel de la arquitectura YOLO11: no disponible en la información proporcionada
