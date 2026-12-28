# dardan-robotics/plume-region-research

## Resumen

Plume-region-research es un modelo de segmentacion temporal de regiones desarrollado por Dardan Robotics, Inc. y publicado en Hugging Face con fines de investigacion. No es un modelo de lenguaje: es una red neuronal convolucional entrenada para localizar regiones de "pluma" en secuencias de imagenes infrarrojas en escala de grises, a partir de cuatro observaciones temporales y un fotograma de referencia (la mediana de tres fotogramas previos de puesta en marcha).

Su relevancia actual es precisamente negativa. El propio autor lo etiqueta como candidato de investigacion rechazado: con el umbral calibrado de 0,725, el modelo no detecto ninguna de las 713 regiones etiquetadas en la prueba emparejada y produjo cero alertas de control sobre 1.071 ejemplos. Los pesos se publican unicamente para reproducir el fallo, analizar umbrales offline y estudiar negativos duros, no para operar sistemas de alarma, estimacion de concentracion, despeje ni navegacion robotica.

La arquitectura es un codificador-decodificador convolucional pequeno, con 429.617 parametros totales segun los metadatos del Hub y un unico mapa de respuesta de 160 × 216. El modelo se entreno sobre datos simulados del dataset plume-scene-stress y se distribuye bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador convolucional con canales de diferencia temporal y de referencia |
| Parametros totales | 429.617 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa 4 observaciones temporales en [t-8, t-4, t-2, t] mas la mediana de 3 fotogramas de referencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria: pytorch) |
| Entrada | Imagenes en escala de grises alineadas de 320 × 240 |
| Salida | Mapa de respuesta de 160 × 216; candidatos con 12 pixeles conectados o mas, conectividad de 8 vecinos, maximo 12 regiones, coordenadas xyxy con extremos exclusivos |

## Arquitectura y entrenamiento

El modelo es un codificador-decodificador convolucional que combina cuatro observaciones en escala de grises con la mediana de tres fotogramas de puesta en marcha previos a la misma vista, empleando canales de diferencia temporal y de referencia. El preprocesado aplica escalado bilineal de la luma a [0,1]. La salida es un mapa de respuesta de 160 × 216 del que se extraen regiones candidatas con umbral de 12 pixeles conectados, conectividad de ocho vecinos y un limite de 12 regiones; las puntuaciones son promedios sobre el soporte conectado y carecen de calibracion probabilistica.

El entrenamiento se realizo en AWS con los grupos simulados 1-18 del dataset, 4.040 extremos de entrenamiento disponibles, fondos aleatorios, cambios de contraste y polaridad, volteos horizontales, recortes y observaciones congeladas ocasionales. Cada ocurrencia usa la mediana de puesta en marcha de las filas de fondo 0-2. En la seleccion se eligio el paso 1.265 de 1.610 por Dice agregado sobre una submuestra de validacion de 194 ventanas, con un Dice de 0,4292; el criterio de seleccion (Dice agregado) difiere del IoU de caja completa. El grupo 24 se excluye a partir de t >= 370. El gemelo simulado en t se usa para puntuar o para crear una entrada negativa separada; la entrada principal nunca ve su gemelo contemporaneo. No se menciona uso de RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Segmentacion temporal de regiones candidatas sobre secuencias de imagenes infrarrojas en escala de grises de 320 × 240, con salida de mapa de respuesta de 160 × 216.
- Filtrado por umbral configurable con extraccion de componentes conexas (conectividad de 8 vecinos, 12 pixeles minimos, maximo 12 regiones).
- Rechazo a estado de revision en la ruta de diagnostico CPU para clips de bajo contraste o congelados.
- Reproduccion offline de fallos: scripts de evaluacion emparejada, reentrenamiento independiente en CUDA y diagnostico sobre PNG limpios.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, soporte multilingue, tool calling ni capacidades de agente.
- No se incluye carga automatica del modelo por parte de robot alguno.

## Casos de uso

- Reproduccion de fallos en investigacion: el modelo sirve para regenerar el experimento emparejado con los scripts getsim.py, pair_arrays.py y score_reference.py y confirmar que el umbral calibrado de 0,725 no detecta ninguna de las 713 regiones etiquetadas.
- Analisis offline de umbrales: evaluar el compromiso entre falsos positivos y detecciones variando el umbral; a 0,50 localizo 329 de 713 cajas simuladas pero 308 de esos aciertos tambien aparecian en el gemelo de fondo, y se produjeron detecciones en 880 de 1.071 controles simulados.
- Estudio de regiones pequenas: el umbral de 0,50 encontro 36 coincidencias de 87 regiones pequenas, lo que permite caracterizar el comportamiento en objetos de baja extension.
- Diagnostico CPU sobre PNG limpios: la ruta diagnostic.py permite revisar clips de bajo contraste y congelados; en 36 muestras de AWS de las seis familias reservadas reprodujo recuentos y coordenadas a 0,50 y envio a revision los 18 controles planos y 6 congelados.
- Generacion de negativos duros: el gemelo simulado en t se emplea para construir negativos separados y alimentar pipelines de investigacion sobre falsos positivos por geometria de equipamiento o artefactos de imagen.
- Estudio de generalizacion entre familias: el conjunto de prueba cubre seis familias y permite comparar el rendimiento entre dominios simulados y analizar la dependencia de fotogramas vecinos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Umbral calibrado 0,725 (test emparejado, 1.071 ejemplos) | 0 alertas de control y 0 detecciones de entrada; 0 de las 713 regiones etiquetadas |
| Umbral exploratorio 0,50 (713 cajas simuladas) | 329 localizadas, de las cuales 308 tambien aparecen en el gemelo de fondo |
| Regiones pequenas a 0,50 | 36 de 87 coincidencias |
| Controles simulados con detecciones a 0,50 | 880 de 1.071 |
| Calibracion del umbral 0,725 | ≤1 % de falsas alarmas sobre 773 ventanas de validacion de fondo |
| Validacion (submuestra de 194 ventanas, paso 1.265) | Dice agregado de 0,4292 |
| Diagnostico CPU (36 muestras AWS, 6 familias) | Recuentos y coordenadas reproducidos a 0,50; 18 controles planos y 6 congelados a revision |
| MMLU, HumanEval, GSM8K | no disponible (modelo no linguistico) |

La comparativa de rendimiento se limita a estos datos publicados por el autor; no se han publicado metricas adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita, pero con 429.617 parametros el modelo cabe en cualquier GPU moderna e incluso en CPU; el repositorio ocupa 0,0 GB.
- GPU recomendadas: la model card documenta ejecucion en CUDA (replay con score_reference.py y reentrenamiento con train_reference.py) y en AWS; no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: si, por el reducido numero de parametros, aunque no hay modelo concreto confirmado en la documentacion.
- Despliegue: no se contemplan vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision; la evaluacion se realiza mediante scripts PyTorch del repositorio (gestsim.py, pair_arrays.py, score_reference.py, train_reference.py, diagnostic.py).
- Latencia y throughput: no disponibles; se advierte que los kernels de GPU pueden variar entre ejecuciones.
- Dependencias: requirements.txt con una build de Torch compatible y un checkout limpio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dardan-robotics/plume-region-research | CNN codificador-decodificador de segmentacion temporal | 429.617 | 4 observaciones + mediana de 3 referencias, 320 × 240 | 0 detecciones con umbral calibrado 0,725; 329/713 a 0,50 con 308 coincidencias en gemelo | CC BY 4.0 | Hugging Face |
| Detector de camara anterior (mencionado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | experimento separado, no publicado en esta informacion |
| Alternativas de segmentacion temporal en infrarrojo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Candidato de investigacion rechazado: con el umbral calibrado de 0,725 el modelo no detecto ninguna de las 713 regiones etiquetadas; no debe usarse para alarmas autonomos, estimacion de concentracion, decisiones de despeje, navegacion ni comandos de robot.
- Bajar el umbral no lo arregla: a 0,50 se localizan 329 cajas pero 308 tambien aparecen en el gemelo de fondo y hay detecciones en 880 de 1.071 controles, de modo que se intercambia un fallo por otro.
- Las puntuaciones no tienen calibracion probabilistica.
- Las observaciones comparten fotogramas vecinos y un acierto puede reflejar la geometria del equipamiento o artefactos de imagen generados.
- El conjunto de prueba incluye 358 entradas de simulacion por debajo del corte de etiqueta elegido.
- No existe validacion de campo independiente ni ensayo documentado de liberacion fisica.
- Sesgos conocidos: no disponibles de forma explicita, salvo la dependencia de datos simulados y de la mediana de puesta en marcha.
- Riesgo de alucinacion: no aplica como modelo linguistico, pero el detector puede generar falsos positivos no calibrados; la salida vacia siempre requiere revision.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: CC BY 4.0 exige atribucion a Dardan Robotics, Inc.; los derechos del dataset de origen (weathon/sim_gast) son independientes y estan sujetos a sus propios terminos.
- Caveat de produccion: no se incluye carga automatica del modelo por parte de un robot y los kernels de GPU pueden variar entre ejecuciones.
- El criterio de seleccion del checkpoint (Dice agregado sobre 194 ventanas) difiere del IoU de caja completa.

## Enlaces

- Hugging Face: https://huggingface.co/dardan-robotics/plume-region-research
- Dataset emparejado de benchmark: https://huggingface.co/datasets/dardan-robotics/plume-scene-stress
- Dataset de origen weathon/sim_gast: https://huggingface.co/datasets/weathon/sim_gast
- Revision concreta del dataset de origen: https://huggingface.co/datasets/weathon/sim_gast/tree/9bb770e6be6091d350f60c71b510fdbff0e94606
- Historial de entrenamiento (history.json): https://huggingface.co/dardan-robotics/plume-region-research/blob/main/history.json
- Rejilla de validacion (validation.json): https://huggingface.co/dardan-robotics/plume-region-research/blob/main/validation.json
- Licencia (LICENSE.md): https://huggingface.co/dardan-robotics/plume-region-research/blob/main/LICENSE.md
