# kramit1116/defect-inspection-student

## Resumen

`defect-inspection-student` es un modelo de segmentacion semantica de defectos superficiales en imagenes de acero en escala de grises (800x128) desarrollado por el usuario kramit1116. Se trata de un U-Net con backbone MobileNetV3-large, destilado a partir de un ensamble de dos modelos SegFormer-B5, y distribuido en formato ONNX FP32 con un tamano de 27,5 MB. El modelo forma parte del proyecto `defect-inspection-service` y esta pensado para ejecutarse en CPU con ONNX Runtime.

El modelo segmenta cuatro clases de defecto (etiquetadas como a, b, c y d) y fue entrenado mediante destilacion de conocimiento sobre 9.685 imagenes de entrenamiento y 1.708 de validacion procedentes de una competicion de Kaggle sobre defectos superficiales. Su relevancia radica en que demuestra que un estudiante compacto puede conservar aproximadamente el 92% de la puntuacion micro del profesor (0,721 frente a 0,786) manteniendo un coste computacional muy bajo, aunque con perdida notable en las clases a y b.

La ficha se basa unicamente en la informacion disponible en la model card y los metadatos de Hugging Face; no se han publicado datos adicionales sobre arquitectura interna detallada, regimen de entrenamiento ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con backbone MobileNetV3-large |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32 ONNX (INT8 descartado por perdida de precision) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | other |
| Formato de pesos | ONNX (`student_fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura U-Net cuyo encoder es MobileNetV3-large y cuyo decoder es un U-Net estandar, segun indica la model card. La entrada son imagenes de acero en escala de grises de 800x128 pixeles, y la salida es una segmentacion semantica de cuatro clases de defecto (a, b, c, d). El modelo se distribuye en ONNX FP32 con un tamano de 27,5 MB y esta disenado para inferencia en CPU mediante ONNX Runtime.

El entrenamiento se realizo mediante destilacion de conocimiento a partir de un ensamble de dos miembros de SegFormer-B5, con dos vistas y escala 2. Se ejecuto en una unica corrida de Kaggle sobre una GPU Tesla T4 con semilla 42, usando 9.685 imagenes de entrenamiento y 1.708 de validacion procedentes de una competicion de Kaggle sobre defectos superficiales. No se detalla el numero de tokens ni la composicion exacta del dataset (mas alla de que son imagenes de acero en gris), ni si se aplico RLHF/DPO (no procede en un modelo de vision). La model card indica que una version INT8 perdio demasiada precision y no se publico.

## Capacidades

- Segmentacion semantica de cuatro clases de defecto superficial (a, b, c, d) en imagenes de acero en escala de grises de 800x128.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Integracion con el servicio `defect-inspection-service` mediante `fetch_model.py`, con verificacion de checksum SHA-256 contra `manifest.json`.
- Umbrales por clase incluidos en `manifest.json` para la clasificacion final.
- Perfil de deriva (`drift_profile.json`) con estadisticas de entrada y salida de referencia para monitorizacion de drift.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales (thinking, vision general, audio).

## Casos de uso

- Inspeccion automatica de superficie de acero en linea de produccion: el modelo segmenta defectos en imagenes de 800x128 en CPU, lo que permite ejecutarlo en equipos industriales sin GPU dedicada y a bajo coste por inferencia.
- Control de calidad en fabricacion de bobinas o chapas: integrado en el servicio `defect-inspection-service`, permite clasificar y localizar defectos por clase (a, b, c, d) con umbrales ajustados por clase.
- Monitorizacion de deriva en produccion: el archivo `drift_profile.json` permite comparar estadisticas de entrada y salida en tiempo real y detectar cambios en la distribucion de imagenes (por ejemplo, iluminacion o lotes nuevos).
- Prototipado rapido en entornos sin GPU: al ser ONNX FP32 de 27,5 MB, se puede desplegar en portatiles, Raspberry Pi o contenedores ligeros con ONNX Runtime para pruebas de concepto.
- Pipeline de auditoria con verificacion de integridad: `fetch_model.py` rechaza el modelo si el SHA-256 no coincide con el manifiesto, lo que encaja en flujos de despliegue con trazabilidad.
- Base para destilacion adicional o fine-tuning: al ser un estudiante compacto y bien documentado, sirve como punto de partida para adaptar la segmentacion a otras clases de defecto o a otras resoluciones.
- Educacion e investigacion en destilacion de conocimiento: el par profesor (SegFormer-B5) y estudiante (MobileNetV3-large U-Net) con resultados comparados por clase es un caso practico reproducible.

## Benchmarks y rendimiento

Resultados de Dice por clase en 1.708 imagenes de validacion reservadas, con umbrales ajustados en una mitad y evaluados en la otra (dos folds). Fuente: `results/real/` del repositorio del servicio.

| Modelo | a | b | c | d | micro score |
|---|---|---|---|---|---|
| Profesor: 2 miembros SegFormer-B5, 2 vistas, escala 2 | 0,533 | 0,544 | 0,720 | 0,809 | 0,786 |
| Este modelo (destilado) | 0,356 | 0,473 | 0,646 | 0,718 | 0,721 |
| Misma arquitectura, entrenada solo con ground truth | 0,0 | 0,0 | 0,237 | 0,441 | 0,467 |

El estudiante conserva aproximadamente el 92% del micro score del profesor y supera ampliamente al modelo entrenado solo con ground truth (0,721 frente a 0,467). Es claramente mas debil en las clases a y b (0,356 y 0,473 frente a 0,533 y 0,544 del profesor). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de segmentacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo es FP32 ONNX de 27,5 MB y la model card indica que se ejecuta en CPU con ONNX Runtime, por lo que el requisito de VRAM es minimo (no requiere GPU).
- GPU recomendadas: no es necesaria GPU; la model card menciona que el entrenamiento se hizo en una Tesla T4, pero la inferencia esta pensada para CPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer, e incluso en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (CPU), integracion con el servicio `defect-inspection-service` mediante `python -m defectsvc.main` y `DEFAULT_MODEL=student/2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (micro Dice) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `defect-inspection-student` (este modelo) | no disponible (ONNX FP32, 27,5 MB) | Imagenes 800x128 en gris | 0,721 | other | Hugging Face |
| Profesor: ensamble de 2 SegFormer-B5 | no disponible | Imagenes 800x128 en gris, 2 vistas, escala 2 | 0,786 | no disponible | No publicado como modelo independiente |
| Misma arquitectura MobileNetV3-large U-Net entrenada solo con ground truth | no disponible | Imagenes 800x128 en gris | 0,467 | no disponible | No publicado como modelo independiente |

No se dispone de otros modelos comparables publicados en la informacion proporcionada mas alla del profesor y la variante sin destilacion descritos en la propia model card.

## Limitaciones y advertencias

- El modelo es claramente mas debil que el profesor en las clases a y b (Dice 0,356 y 0,473 frente a 0,533 y 0,544), por lo que su uso en produccion para esas clases debe evaluarse con cautela.
- La version INT8 se descarto por perdida de precision y no esta publicada; no hay alternativa cuantizada oficial.
- Los datos de entrenamiento y validacion proceden de una competicion de Kaggle y estan sujetos a las reglas de esa competicion; no se incluyen en el repositorio.
- La licencia es `other`, sin detalle de condiciones en la model card; es necesario revisar los terminos antes de un uso comercial.
- El modelo esta especializado en imagenes de acero en escala de grises de 800x128; no se ha validado para otras resoluciones, dominios o tipos de superficie.
- No se han publicado datos sobre sesgos, robustez frente a cambios de iluminacion o condiciones de captura distintas a las del dataset de origen.
- No se dispone de informacion sobre latencia, throughput ni consumo de memoria en produccion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es 0,0 GB, lo que sugiere que los archivos pueden no estar subidos o no ser accesibles publicamente.
- La fecha de creacion y actualizacion indicada (2026-12-16) es posterior a la fecha actual, lo que conviene verificar antes de confiar en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kramit1116/defect-inspection-student
- Repositorio del servicio: https://github.com/kramit1116/defect-inspection-service
- Archivo de pesos: https://huggingface.co/kramit1116/defect-inspection-student/resolve/main/student_fp32.onnx (segun la model card)
- Manifiesto con umbrales y checksum: `manifest.json` en el repositorio del modelo
- Perfil de deriva: `drift_profile.json` en el repositorio del modelo
