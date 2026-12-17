# google/gmr-v4

## Resumen

GMR (GNM Mesh Regressor) v4.0 es una red Vision Transformer (ViT) desarrollada por Google que predice los parametros 3D del modelo de cabeza parametrico GNM v4.0 (identidad, expresion, rotaciones por articulacion y traslacion en espacio de camara) a partir de una unica imagen RGB recortada de un rostro. Sus salidas alimentan directamente el modelo de cabeza parametrico GNM para reconstruccion facial 3D y seguimiento (tracking). La variante publicada, `gmr_head_v4_0`, empareja un codificador de imagen ViT-L preentrenado con TIPSv2 a resolucion 252 x 252 con una cabeza de decodificacion transformer de atencion cruzada que predice cada grupo de parametros GNM desde un token dedicado.

El modelo se distribuye como TFLite en fp32 con batch estatico de 1, acompandado de un `metadata.json` con la configuracion de recorte ROI (252 x 252, `expansion_factor` 0.2, padding por replicacion), el esquema GNM objetivo (`V4_0`, `HEAD`) y las firmas de servicio. Es relevante para investigadores de vision por computador y graficos que necesitan reconstruccion facial 3D de alta fidelidad, anotacion offline de datos y avatares 3D para telepresencia y animacion facial en VFX. Su licencia Apache 2.0 facilita la integracion en proyectos comerciales y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L, backbone TIPSv2 preentrenado) con cabeza transformer de atencion cruzada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 252 x 252 x 3) |
| Tipos de cuantizacion | fp32 (unico formato publicado) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (fp32, batch estatico 1); ~1.87 GB |

## Arquitectura y entrenamiento

GMR Head combina un codificador ViT-L preentrenado con TIPSv2 sobre imagenes de 252 x 252 píxeles y una cabeza de decodificacion transformer de atencion cruzada que predice cada grupo de parametros GNM desde un token especifico. Las salidas son: 253 coeficientes de identidad (base PCA de forma de cabeza GNM v4.0), 383 coeficientes de expresion (base PCA de expresion facial), 4 matrices de rotacion 3 x 3 ortonormales para las 4 articulaciones cinematicas de la cabeza GNM (`ROTMATS`) y una traslacion raiz 3D `(x, y, z)` en espacio de camara en metros. Se exportan dos firmas de servicio: `inference` (solo imagen) e `inference_with_camera_to_image` (imagen mas intrínsecos de camara ROI, matriz pinhole 3 x 3).

El entrenamiento combina renders sinteticos fotorrealistas de cabezas con diversidad de identidades 3D, peinados, ropa, accesorios (gafas, sombreros), expresiones y condiciones de iluminacion simuladas, junto con capturas multi-vista de estudio sincronizadas de participantes con consentimiento de diversos grupos demograficos. La evaluacion se realizo sobre un conjunto equilibrado multi-vista de 7.282 secuencias de video de 149 sujetos (75 mujeres, 74 hombres), midiendo el error medio por punto 2D (MPPE 2D, en píxeles) de las proyecciones de los vertices del mesh GNM reconstruido frente a ground truth 3D multi-vista proyectado a 2D, desglosado por genero, rango de edad (13-19, 20-35, 36-55, 56+), 8 categorias etnicas y Monk Skin Tone (MST 1-10).

## Capacidades

- Prediccion de parametros 3D de cabeza GNM v4.0 desde una unica imagen RGB recortada de rostro (identidad, expresion, rotaciones por articulacion, traslacion en camara).
- Reconstruccion facial 3D de alta fidelidad alimentando directamente el modelo parametrico GNM.
- Seguimiento facial (head-tracking) a partir de fotogramas de video.
- Extraccion de recortes ROI a partir de imagenes de cuadro completo (`roi_from_box`) y prediccion desde multiples ROI (`predict_from_rois`).
- Soporte opcional de intrínsecos de camara pinhole para la firma `inference_with_camera_to_image`.
- Salida de matrices de rotacion ortonormales 3 x 3 por articulacion (4 articulaciones) y traslacion raiz en metros.
- Sin capacidades linguisticas, de generacion de texto, tool calling, agentes ni multilingues (es un modelo de vision).

## Casos de uso

- Reconstruccion de actuacion facial (facial performance reconstruction): a partir de fotogramas de video se predicen los parametros GNM por fotograma, lo que permite animar un avatar 3D con la expresion e identidad del actor en tiempo real o en postproduccion.
- Anotacion offline de datos 3D: procesamiento por lotes de imagenes para etiquetar parametros de cabeza GNM en conjuntos de datos de investigacion en vision por computador, aprovechando el batch estatico 1 y el formato TFLite para despliegue en pipelines automatizados.
- Avatares 3D para telepresencia: el modelo extrae identidad y expresion de una unica imagen del usuario y alimenta el modelo GNM para generar una cabeza parametrica personalizada en llamadas de videoconferencia.
- Animacion facial para VFX: integracion en flujos de captura de movimiento facial donde las matrices de rotacion por articulacion y los coeficientes de expresion se transfieren a rigs de personajes en produccion audiovisual.
- Seguimiento de cabeza en aplicaciones de realidad aumentada: con la firma `inference_with_camera_to_image` y los intrínsecos de camara, se estima la pose 3D de la cabeza (rotaciones y traslacion) para superponer elementos virtuales alineados con la camara.
- Investigacion en reconstruccion facial 3D: evaluacion comparativa de metodos de regresion de parametros 3DMM/GNM usando el conjunto de evaluacion multi-vista de 7.282 secuencias y 149 sujetos.
- Filtros y efectos en tiempo real en dispositivos moviles: el formato TFLite fp32 con batch 1 y entrada 252 x 252 esta orientado a inferencia en dispositivos, aunque el tamano (~1.87 GB) condiciona el despliegue.

## Benchmarks y rendimiento

La model card menciona una evaluacion cuantitativa con MPPE 2D (píxeles) desglosada por genero, edad, 8 categorias etnicas y Monk Skin Tone (MST 1-10) sobre 7.282 secuencias, pero la tabla de resultados aparece truncada en la informacion proporcionada y no incluye valores numericos. Por tanto:

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa ~1.87 GB en fp32 y opera con batch estatico 1 y entrada 252 x 252 x 3, por lo que el pico de memoria es moderado pero no se especifica.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato TFLite sugiere despliegue en dispositivos y moviles, pero no se detallan requisitos concretos.
- Opciones de despliegue: TFLite (formato publicado), con SDK Python `gnm` (`GMRModel.from_remote`, `from_custom_dir`, `predict`, `predict_from_rois`); descarga desde mirror HTTP, Hugging Face o Kaggle.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, GMR v4.0 se posiciona como regresor de parametros de cabeza parametrica 3D (categoria 3DMM/GNM) a partir de imagen unica, pero no se dispone de cifras de parametros, contexto ni rendimiento de alternativas para una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GMR v4.0 (google/gmr-v4) | no disponible | no aplica (vision) | MPPE 2D sin valores publicados en la info disponible | Apache 2.0 | Hugging Face, Kaggle, mirror HTTP |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa renders sinteticos y capturas de estudio de participantes consentidos; la evaluacion por genero, edad, etnia y Monk Skin Tone sugiere preocupacion por sesgos demograficos, pero no se publican valores numericos en la informacion disponible para cuantificarlos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de predicciones imprecisas de parametros 3D ante rostros fuera de distribucion (iluminacion extrema, oclusiones, accesorios no vistos).
- Limitaciones de entrada: espera un recorte de un unico rostro humano (252 x 252, expansion_factor 0.2, replicate padding); no es un detector multi-persona ni funciona sobre imagenes sin recortar.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no obstante, la model card declara fuera de alcance la vigilancia biometrica, el reconocimiento facial y el perfilado de identidad, asi como el diagnostico medico.
- Caveats para produccion: el modelo se publica en fp32 con batch estatico 1 y ~1.87 GB, lo que limita el throughput en lotes; no se documentan requisitos de hardware ni latencias; la tabla de benchmarks esta incompleta en la informacion disponible.
- Idiomas: no aplica (modelo de vision); no se documenta soporte para otro tipo de entradas.

## Enlaces

- Hugging Face: https://huggingface.co/google/gmr-v4
- Repositorio GitHub: https://github.com/google/GNM
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
