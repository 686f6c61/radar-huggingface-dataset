# kenantabak/yolo26s-autonomous-driving-speed-signs-tr

## Resumen

yolo26s-autonomous-driving-speed-signs-tr es un modelo de deteccion de objetos basado en la arquitectura YOLO26s de Ultralytics, desarrollado por Kenan Tabak y publicado en la plataforma EVREN (SSYZ). El modelo esta especializado en la deteccion de senales de trafico y vehiculos para sistemas avanzados de asistencia a la conduccion (ADAS) y conduccion autonoma, cubriendo 16 clases: diez limites de velocidad (20-120 km/h), una senal de trafico generica de 90, y cinco categorias de actores viales (coche, autobus, camion, motocicleta, furgoneta y persona).

El modelo se ha entrenado sobre el dataset "Trafik Taşıtları ve Hız Sınırı Levhaları Tespiti (16 Clases)" version 1.0, compuesto por 2519 imagenes y 7099 anotaciones, con un enfoque explicito en la deteccion de senales de pequeno tamano en escenas de conduccion. Alcanza un mAP@50 del 94,95 % y un mAP@50-95 del 79,95 % en el conjunto de validacion, con un F1 de 92,07 %, lo que lo situa como una solucion ligera y de alto rendimiento para despliegue en entornos embebidos o vehiculares.

Es relevante ahora porque los modelos YOLO de ultima generacion (YOLO26) ofrecen un equilibrio entre precision y coste computacional muy adecuado para inferencia en tiempo real en camaras de salpicadero, y porque el modelo se distribuye con licencia CC BY 4.0, lo que facilita su reutilizacion en investigacion y prototipos. El repositorio ocupa 0,1 GB y los pesos principales pesan 19,4 MB, lo que permite su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en formato nativo Ultralytics; compatible con exportacion ONNX) |
| Idiomas soportados | tr, en (etiquetas y documentacion; el modelo no procesa texto) |
| Licencia | CC BY 4.0 (con condiciones adicionales de Ultralytics AGPL-3.0) |
| Formato de pesos | .pt (Ultralytics), exportable a ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26s de Ultralytics, un detector de objetos de una etapa basado en red neuronal convolucional con cabeza de deteccion anclada. El tamano "s" (small) corresponde a la variante compacta de la familia, con un peso de 19,4 MB, disenada para inferencia en tiempo real. La entrada se configura a 768 px durante el entrenamiento, un valor superior al habitual de 640 px, justificado por el autor para mejorar la deteccion de senales de trafico pequenas y lejanas (el 40,3 % de las cajas anotadas corresponden a senales pequenas).

El entrenamiento se realizo durante 70 epocas con paciencia de 22, batch de 24, optimizador automatico con cos_lr activado, y una politica de augmentacion muy restrictiva: fliplr=0.0 y flipud=0.0 (desactivados porque el volteo horizontal invertiria los digitos de los limites de velocidad y los haria ilegibles), degrees=0.0, erasing=0.0, hsv_h=0.01 y hsv_s=0.4. El coste de entrenamiento declarado es de 0,202 GPU-horas. No se especifica el numero total de tokens ni composicion del dataset mas alla de las 2519 imagenes y 7099 anotaciones, ni si se aplicaron tecnicas de RLHF/DPO (no aplicables a un detector de objetos).

## Capacidades

- Deteccion de objetos en imagenes: 16 clases (10 limites de velocidad, 1 senal de trafico de 90, coche, autobus, camion, motocicleta, furgoneta y persona).
- Deteccion de senales de velocidad entre 20 y 120 km/h con alta precision (AP@50 superior al 98,5 % en todas las clases de velocidad).
- Deteccion de actores viales (vehiculos y peatones) en escenas de conduccion.
- Inferencia en tiempo real apta para camaras de salpicadero y sistemas ADAS.
- Exportacion a ONNX para despliegue en entornos de produccion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues limitadas a etiquetas y documentacion en turco e ingles; el modelo no procesa texto.
- No dispone de modo thinking, vision-language, audio ni otras capacidades multimodales mas alla de la vision por computador.

## Casos de uso

- Asistencia a la conduccion (ADAS): el modelo detecta en tiempo real los limites de velocidad y los actores viales circundantes a partir de la camara del vehiculo, permitiendo al sistema alertar al conductor o ajustar el control de crucero adaptativo.
- Sistemas de alerta de exceso de velocidad: integrado en un pipeline de vision a bordo, identifica la senal de limite vigente y la compara con la velocidad del vehiculo para emitir avisos.
- Analisis de video de trafico: procesamiento por lotes de grabaciones de camaras de vigilancia o salpicadero para extraer estadisticas de vehiculos y senales detectadas.
- Prototipado rapido en investigacion: su peso reducido (19,4 MB) y su licencia CC BY 4.0 permiten usarlo como baseline en experimentos de deteccion de senales de trafico.
- Despliegue en dispositivos embebidos: la exportacion a ONNX y el bajo coste computacional de la variante "s" permiten ejecutarlo en GPUs de gama media o en hardware de borde en vehiculos.
- Validacion de mapas y senalizacion: comparar las senales detectadas en imagenes con bases de datos de infraestructura viaria para detectar senales ausentes o mal ubicadas.
- Educacion y demos: ejemplo practico de entrenamiento de un detector YOLO especializado con augmentacion adaptada al dominio.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 94,95 % |
| mAP@50-95 | 79,95 % |
| Precision | 92,43 % |
| Recall | 92,12 % |
| F1 | 92,07 % |
| Mejor epoca | 69 / 70 |

Rendimiento por clase (AP@50):

| Clase | AP@50 | Precision | Recall | F1 |
|---|---|---|---|---|
| speed_limit_20 | 99,50 % | 98,38 % | 100,00 % | 99,18 % |
| speed_limit_30 | 99,50 % | 98,78 % | 100,00 % | 99,38 % |
| speed_limit_70 | 99,50 % | 98,39 % | 100,00 % | 99,19 % |
| speed_limit_120 | 99,50 % | 99,73 % | 100,00 % | 99,87 % |
| traffic_sign_90 | 99,50 % | 97,55 % | 100,00 % | 98,76 % |
| speed_limit_80 | 99,44 % | 98,08 % | 98,50 % | 98,29 % |
| speed_limit_50 | 99,29 % | 95,13 % | 97,06 % | 96,44 % |
| speed_limit_40 | 99,17 % | 99,04 % | 98,08 % | 98,56 % |
| speed_limit_60 | 98,98 % | 100,00 % | 98,39 % | 99,19 % |
| speed_limit_100 | 98,53 % | 92,79 % | 96,92 % | 94,81 % |
| bus | 95,93 % | 87,87 % | 93,10 % | 90,41 % |
| car | 92,75 % | 87,27 % | 92,57 % | 89,84 % |
| motorbike | 86,80 % | 86,59 % | 79,31 % | 82,79 % |
| person | 85,35 % | 83,51 % | 80,68 % | 82,07 % |
| van | 84,49 % | 62,59 % | 78,16 % | 69,51 % |
| truck | 81,90 % | 88,13 % | 65,12 % | 74,90 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (19,4 MB) y la variante "s" de YOLO26, se estima un consumo bajo, apto para GPUs de gama media.
- GPU recomendadas: no especificadas por el autor; por la naturaleza del modelo, cabe esperar buen rendimiento en RTX 3060/4060, RTX 4090, A100 y H100, aunque no se aportan mediciones.
- Compatibilidad con GPU de consumo: si, el modelo cabe en GPUs de consumo por su reducido tamano.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni FPS.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolo26s-autonomous-driving-speed-signs-tr | YOLO26s | no disponible (peso 19,4 MB) | no aplica | 94,95 % | CC BY 4.0 (+ AGPL-3.0 Ultralytics) | Hugging Face |
| YOLO11s (generico) | YOLO11s | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| YOLOv8s (generico) | YOLOv8s | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |

No se dispone de datos de benchmarks comparables de otros detectores especializados en senales de trafico en la informacion proporcionada; los valores de mAP de los modelos genericos no se incluyen para no inventar cifras.

## Limitaciones y advertencias

- Sesgos conocidos: el dataset de entrenamiento (2519 imagenes) procede de una unica fuente (Roboflow Universe, tfm-fsyyt) y esta centrado en el contexto viario turco; el rendimiento puede degradarse en otros paises, condiciones meteorologicas o tipos de senal no representados.
- Riesgo de alucinacion: como todo detector de objetos, puede producir falsos positivos en escenas con textura o formas similares a senales; el recall en clases como truck (65,12 %) y van (78,16 %) es notablemente inferior al de las senales de velocidad.
- Limitaciones de contexto o idioma: el modelo no procesa texto; las etiquetas y la documentacion estan en turco e ingles. No cubre senales de trafico distintas de los limites de velocidad y la senal de 90.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion, pero las condiciones de Ultralytics AGPL-3.0 aplican adicionalmente al framework; es necesario revisar la compatibilidad para uso en productos propietarios.
- Caveat para produccion: los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false); el modelo se entreno con solo 70 epocas y 0,202 GPU-horas, lo que sugiere margen de mejora con datasets mayores.
- El entrenamiento con fliplr=0.0 y flipud=0.0 limita la robustez ante imagenes invertidas o rotadas, algo poco frecuente en camaras de salpicadero pero relevante en otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenantabak/yolo26s-autonomous-driving-speed-signs-tr
- Pagina del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/trafik-tasitlari-ve-hiz-siniri-levhalari-tespiti
- Dataset en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/trafik-tasitlari-ve-hiz-siniri-levhalari-tespiti-16-sinif
- Perfil del desarrollador en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catalogo de datasets de vision por computador en turco: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
- Dataset original en Roboflow Universe: https://universe.roboflow.com/tfm-fsyyt/traffic-objects-nrll5
