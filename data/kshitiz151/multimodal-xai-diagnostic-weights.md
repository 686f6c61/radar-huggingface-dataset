# Kshitiz151/multimodal-xai-diagnostic-weights

## Resumen

`multimodal-xai-diagnostic-weights` es un checkpoint de clasificación binaria de neumonía sobre radiografías de tórax pediátricas, publicado por el usuario de Hugging Face Kshitiz151 y desarrollado en el repositorio GitHub `mkshitizreddy-ctrl/multimodal-xai-diagnostic`. A pesar del nombre del repositorio, el checkpoint publicado es exclusivamente de visión: no acepta entrada tabular ni fusiona características sintéticas, y corresponde a un clasificador DenseNet-121 con atención CBAM que emite un único logit de probabilidad de neumonía.

El modelo se entrenó sobre el dataset público Pediatric Chest X-Ray Pneumonia (5.856 registros, 5.824 tras eliminar 32 duplicados exactos), con 3.727 imágenes de entrenamiento, 932 de validación y 1.165 de test. En test alcanza un AUROC de 0,997782 y una exactitud del 98,03 % a umbral 0,5, pero el propio autor documenta que la etiqueta es recuperable sin anatomía (un clasificador basado solo en el tamaño de fichero llega a AUROC 0,980) y que el modelo no transfiere a un hospital externo (AUROC 0,612 en VinDr-PCXR).

Es relevante ahora como caso de estudio metodológico sobre evaluación y explicabilidad en IA médica: el autor publica auditorías de Grad-CAM, controles de máscaras desplazadas y análisis de fugas de datos junto al checkpoint, y advierte explícitamente de que no es un dispositivo médico ni está validado para uso clínico. El repositorio ocupa 0,1 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (inicializada en ImageNet) con atención CBAM y dropout 0,2; una única salida logit para `Pneumonia` con activación sigmoide |
| Parametros totales | no disponible (el repositorio pesa 0,1 GB, coherente con DenseNet-121, unos 8 millones de parámetros, pero no se declara) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224 × 224 píxeles en escala de grises replicada a 3 canales) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch, `best_model.pth`) |
| Idiomas soportados | no aplica (modelo de visión sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es una DenseNet-121 inicializada con pesos de ImageNet, a la que se añade un módulo de atención CBAM (atención de canal y atención espacial) y un clasificador final con un único logit de neumonía y dropout de 0,2. La entrada es una radiografía de tórax en escala de grises redimensionada a 224 × 224 sin preservar la relación de aspecto, replicada a 3 canales y normalizada con media 0,5 y desviación estándar 0,25. El checkpoint seleccionado es la época 9, elegida por AUROC macro de validación.

El entrenamiento se realizó con AdamW, tasa de aprendizaje 1e-4, weight decay 1e-5, scheduler de coseno, tamaño de lote 32, hasta 15 épocas con parada temprana (paciencia 4) y semilla 42. La aumentación se limitó a volteo horizontal (p = 0,5) y rotación de hasta 5 grados. Los splits se construyeron tras eliminar 32 duplicados exactos y se verificaron por hash SHA-256 y por identificadores de paciente para las imágenes con etiqueta de neumonía; como la identidad de paciente de las imágenes Normales no se pudo verificar, el autor no reclama separación completa a nivel de paciente. La generación de splits no se ha reproducido desde cero, aunque la verificación de splits y el entrenamiento y la evaluación de visión sí se volvieron a ejecutar.

## Capacidades

- Clasificación binaria de neumonía (probabilidad sigmoide, umbral 0,5) en radiografías de tórax pediátricas en imagen única.
- Soporte de explicabilidad mediante Grad-CAM sobre el único logit de salida; la demo evita dibujar un mapa de calor cuando el mapa es completamente nulo (268 de 1.165 imágenes de test, 23,0 %).
- No admite entrada tabular ni multimodal: el checkpoint es solo de visión y los modelos de fusión de características sintéticas son independientes y no se publican en esta ficha.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think: es un clasificador de visión puro.

## Casos de uso

- Docencia sobre clasificación de imágenes médicas: permite reproducir un pipeline completo (DenseNet-121 + CBAM, splits deduplicados, AUROC) en asignaturas de visión por computador y machine learning aplicado, con la ventaja de que el autor publica las métricas y los scripts de verificación.
- Demostración de técnicas de explicabilidad: la demo sirve para enseñar el comportamiento de Grad-CAM, incluido el caso degenerado de mapas totalmente nulos cuando la probabilidad predicha de neumonía es muy baja (≤ 0,134).
- Auditoría metodológica de fugas de datos en datasets médicos: el autor incluye un clasificador que solo ve propiedades de adquisición (AUROC 0,980–0,986), lo que convierte este repositorio en un material útil para enseñar por qué una métrica alta no implica señal clínica.
- Estudio de generalización externa: el checkpoint y el análisis en VinDr-PCXR (AUROC 0,612, sensibilidad del 24 % a umbral seleccionado en validación original) permiten ilustrar el problema de *domain shift* entre hospitales y dispositivos.
- Control negativo en proyectos de investigación: como baseline débil en transferencia, puede usarse para contrastar con modelos entrenados o adaptados con datos locales (en un estudio del propio autor, el reentrenamiento con 500 radiografías locales eleva el AUROC externo de 0,673 a 0,763 de media en tres modelos de este tipo).
- Validación de herramientas de evaluación de modelos: la disponibilidad de probabilidades por imagen (`gradcam_testset_measurements.csv`) permite comprobar que el cálculo de AUROC, intervalos de Wilson y matrices de confusión coincide con lo reportado.
- No es adecuado para diagnóstico, triaje o cribado: el propio autor lo excluye explícitamente de cualquier flujo clínico.

## Benchmarks y rendimiento

| Metrica | Valor | IC 95 % de Wilson |
|---|---|---|
| AUROC (test, 1.165 imágenes: 849 neumonía, 316 normal) | 0,997782 | no disponible |
| Exactitud a umbral 0,5 | 0,9803 (1142/1165) | [0,9705, 0,9868] |
| Sensibilidad (recall) | 0,9859 (837/849) | [0,9755, 0,9919] |
| Especificidad | 0,9652 (305/316) | [0,9388, 0,9805] |
| Precisión | 0,9870 (837/848) | [0,9769, 0,9927] |

Matriz de confusión en test: VP 837, FN 12, VN 305, FP 11. El set de test es 73 % neumonía, por lo que la exactitud refleja en parte la prevalencia; no se evaluó la calibración del checkpoint.

Resultados de las auditorías publicadas:

| Evaluacion | Resultado |
|---|---|
| Grad-CAM con mapa completamente nulo | 268/1.165 (23,0 %): 266 de 316 normales y 2 de 849 neumonías (ambas falsos negativos, probabilidades 0,004 y 0,070) |
| Fracción media de activación positiva dentro de pulmones segmentados (897 mapas no nulos) | 0,499 (DE 0,152); es un proxy de solapamiento, no de corrección de la explicación |
| Intervención: máscara solo pulmones frente a región desplazada | AUROC 0,9746 frente a 0,9374 |
| Intervención: pulmones en gris | AUROC 0,9759 (pérdida de 0,022 frente a 0,005 del control desplazado) |
| Clasificadores solo con propiedades de adquisición | AUROC 0,980 (tamaño de fichero) a 0,986 |
| Reentrenamiento solo con tórax o con caja central fija (3 semillas) | AUROC 0,9975 y 0,9965, a la par del modelo publicado |
| Eliminación por parches ordenada por Grad-CAM frente a aleatoria | Ventaja decreciente entre el 5 % y el 20 % de eliminación, se reduce al 30 % e invierte al 40 % |
| Transferencia externa en VinDr-PCXR (Vietnam, 170 neumonía y 907 sin hallazgos) | AUROC 0,612; sensibilidad del 24 % con especificidad 0,88; media de tres entrenamientos 0,652 |
| Emparejamiento de encuadre y brillo (estudio separado, tres modelos) | AUROC externo medio de 0,673 a 0,749; reentrenamiento con 500 radiografías locales: 0,763; peor acuerdo de Grad-CAM con cajas de radiólogos (-0,040) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación, pero DenseNet-121 con entrada de 224 × 224 ocupa del orden de decenas de megas en precisión completa y bien por debajo de 1 GB en FP16.
- GPU recomendadas: no se especifican; el checkpoint es una CNN pequeña y funciona tanto en GPU de datacenter (A100, H100) como en GPU de consumo.
- Cabe en cualquier GPU de consumo: incluso modelos de pocos GB de VRAM (GTX 1650, RTX 3050, RTX 4090) son suficientes; también puede ejecutarse en CPU con latencia aceptable por imagen.
- Opciones de despliegue: el checkpoint es PyTorch (`.pth`) y no hay conversiones publicadas a ONNX, TensorRT, GGUF ni formato para vLLM, llama.cpp, Ollama o TGI, que además no aplican a un clasificador de visión. El despliegue habitual sería un servicio propio con PyTorch o TorchServe.
- Latencia y throughput: no disponibles. El repositorio incluye scripts de evaluación y una demo en vivo, pero no se publican cifras de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Kshitiz151/multimodal-xai-diagnostic-weights` | DenseNet-121 + CBAM, clasificador binario | no disponible (repo de 0,1 GB) | 224 × 224 píxeles en escala de grises, 3 canales replicados | AUROC interno 0,9978; AUROC externo VinDr-PCXR 0,612 | MIT | Hugging Face (0 descargas) |
| Clasificador solo con propiedades de adquisición (descrito por el autor) | clasificador de características no anatómicas | no disponible | no disponible | AUROC 0,980–0,986 en el mismo test | no disponible | no disponible como artefacto publicado |
| Modelos reentrenados con datos locales (estudio del autor) | familia similar | no disponible | entrada similar | AUROC externo medio 0,763 | no disponible | no disponible |

No se dispone de otros modelos comparables publicados en la información proporcionada; cualquier comparación adicional con clasificadores de radiografía de tórax externos queda marcada como no disponible.

## Limitaciones y advertencias

- Prototipo de investigación: el autor declara explícitamente que no es un dispositivo médico y que no está validado para uso clínico; no debe emplearse para diagnóstico, triaje, cribado ni ningún flujo clínico.
- Alucinación: no aplica en el sentido generativo, pero sí existe riesgo de interpretar como evidencia clínica un AUROC casi perfecto obtenido en un dataset con prevalencia del 73 % y sin evaluación de calibración.
- Sesgos y fugas conocidas: la etiqueta es recuperable sin anatomía (AUROC 0,980 basado solo en el tamaño de fichero), y un entrenamiento solo con tórax o con una caja central fija iguala el rendimiento (AUROC 0,9975 y 0,9965), por lo que el AUROC publicado no demuestra dependencia de patología pulmonar.
- Explicabilidad limitada: Grad-CAM produce mapas nulos en el 23,0 % del test y, en el estudio de reparación externa, ninguna explicación superó a una caja media; no deben usarse los mapas de calor para localizar enfermedad.
- Generalización: no transfiere al único hospital externo probado (VinDr-PCXR, AUROC 0,612, sensibilidad del 24 % a especificidad 0,88). Otros hospitales, dispositivos, grupos de edad y protocolos de adquisición no se han evaluado.
- Separación de pacientes: no se reclama separación completa a nivel de paciente porque la identidad de las imágenes Normales no pudo verificarse.
- Idiomas y texto: no aplica; el modelo no procesa texto, no es multimodal en producción y no acepta entrada tabular.
- Licencia MIT: permisiva para uso comercial en términos de licencia, pero la restricción clínica del autor y la falta de validación externa desaconsejan cualquier despliegue en producción sanitaria.
- Reproducibilidad parcial: los scripts de generación de splits no se han vuelto a ejecutar desde cero; solo se verificaron los splits y se repitieron entrenamiento y evaluación de visión.
- Metadatos del repositorio: 0 descargas y 0 likes, sin pipeline declarado ni idiomas declarados; el nombre del repositorio ("multimodal") no refleja el contenido del checkpoint publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kshitiz151/multimodal-xai-diagnostic-weights
- Repositorio GitHub del proyecto: https://github.com/mkshitizreddy-ctrl/multimodal-xai-diagnostic
- Guía de reproducción: https://github.com/mkshitizreddy-ctrl/multimodal-xai-diagnostic/blob/master/docs/reproduce.md
- Notas sobre conciencia anatómica y auditorías: https://github.com/mkshitizreddy-ctrl/multimodal-xai-diagnostic/blob/master/docs/lung_aware_notes.md
- Evaluación externa: https://github.com/mkshitizreddy-ctrl/multimodal-xai-diagnostic/blob/master/docs/external_test/README.md
- Estudio de reparación externa: https://github.com/mkshitizreddy-ctrl/multimodal-xai-diagnostic/blob/master/docs/outside_repair/README.md
