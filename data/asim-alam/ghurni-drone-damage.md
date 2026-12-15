# asim-alam/ghurni-drone-damage

## Resumen

Ghurni-drone-damage es un modelo de segmentación de imágenes desarrollado por el usuario asim-alam, diseñado para marcar daños estructurales visibles, edificios destruidos y carreteras bloqueadas en fotografías capturadas por drones tras desastres naturales. El modelo se distribuye en formato ONNX con una etiqueta de pipeline `image-segmentation` y está orientado a respuesta ante catástrofes, con etiquetas específicas para edificios intactos, dañados y destruidos, así como carreteras despejadas y bloqueadas.

El modelo se entrenó y evaluó sobre el conjunto de datos RescueNet, que incluye un ciclón, y se validó de forma cualitativa con cinco fotografías de AIFloodSense Bangladesh. No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto, ya que el repositorio solo contiene el artefacto del modelo, la model card, métricas, un informe de paridad ONNX y un manifiesto de particiones. El tamaño del repositorio es de 0.0 GB, lo que sugiere un artefacto muy ligero o posiblemente incompleto.

La relevancia del modelo radica en su aplicación a la evaluación rápida de daños en escenarios de desastre, aunque su licencia restrictiva (research-only) y sus limitaciones de precisión lo hacen inadecuado para decisiones operativas o críticas sin revisión humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | research-only (CC BY-NC-ND según el sitio de los autores; CC0 según los artículos oficiales de Figshare, pendiente de reconciliación) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se ha proporcionado información sobre la arquitectura interna del modelo (tipo de red, número de capas, mecanismo de atención, etc.). El modelo se distribuye como un grafo ONNX con una entrada `image` de tipo float32 en formato RGB normalizado entre 0 y 1, con forma `[1, 3, 1024, 1024]`, y una salida `logits` de tipo float32 con forma `[1, 6, 256, 256]` en el orden de la tabla de clases. La normalización ImageNet está integrada en el grafo. Para obtener la segmentación final, es necesario aplicar un upsample a los logits antes del argmax y eliminar el padding de letterbox.

El entrenamiento se realizó sobre RescueNet, un conjunto de datos que incluye un ciclón. Las imágenes incluidas mantienen la pertenencia publicada dentro de bloques de adquisición disjuntos, separados por más de 32 minutos de tiempo de cámara, lo que supera la duración máxima de vuelo publicada del DJI Mavic Pro. No se dispone de información sobre el número de tokens, la composición del dataset, ni si se utilizaron técnicas de RLHF o DPO. Tampoco se mencionan innovaciones técnicas destacables como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de imágenes de drones para identificar daños estructurales en edificios (clases: `building_intact`, `building_damaged`, `building_destroyed`).
- Detección de carreteras bloqueadas (`road_blocked`) y despejadas (`road_clear`).
- Clasificación de píxeles en seis clases: `other`, `building_intact`, `building_damaged`, `building_destroyed`, `road_clear`, `road_blocked`.
- Procesamiento de imágenes RGB de 1024x1024 píxeles con normalización ImageNet integrada.
- Salida de logits de 256x256 que requieren upsampling y argmax para obtener la máscara final.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos especiales como thinking mode, visión o audio.

## Casos de uso

- Evaluación rápida de daños tras un desastre natural: el modelo puede procesar fotografías de drones para generar máscaras de segmentación que resalten edificios dañados o destruidos y carreteras bloqueadas, permitiendo a los operadores priorizar zonas de intervención. Es adecuado para este escenario porque está entrenado específicamente en imágenes de RescueNet con etiquetas de daño estructural.
- Planificación de rutas de rescate: las predicciones de `road_blocked` y `road_clear` pueden servir como capa preliminar para identificar vías potencialmente transitables, aunque el propio autor advierte que se debe verificar la foto original y los informes de campo antes de usar la predicción para planificación de rutas.
- Triaje visual en centros de coordinación de emergencias: el modelo puede generar overlays privados sobre imágenes de drones para que operadores humanos revisen y confirmen daños, gracias a su capacidad de segmentación por píxel en seis clases.
- Investigación en respuesta ante desastres: el modelo y sus métricas publicadas (precisión, recall, IoU por clase) permiten a investigadores reproducir y comparar resultados en el bloque de adquisición reservado de Hurricane Michael.
- Análisis cualitativo de imágenes de inundaciones: aunque no se reportan métricas de precisión para Bangladesh, el modelo se ejecutó como overlays cualitativos sobre cinco fotos de AIFloodSense Bangladesh, lo que permite explorar su comportamiento en dominios visualmente distintos.
- Generación de conjuntos de datos etiquetados asistidos: las máscaras de segmentación pueden servir como punto de partida para anotación humana en proyectos de cartografía de daños, siempre que se revise cada predicción dado el bajo recall en clases como `building_destroyed` y `road_blocked`.
- Evaluación de la robustez de modelos de segmentación en condiciones adversas: los ejemplos de fallo publicados (`failure-11993.png`, `failure-13148.png`, `failure-13688.png`) permiten estudiar casos donde la lluvia intensa, la cobertura arbórea, los escombros finos o los materiales de techo desconocidos oscurecen el daño.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al bloque de adquisición reservado de Hurricane Michael dentro de RescueNet:

| Clase | Precision | Recall | IoU |
| --- | ---: | ---: | ---: |
| other | 0.9615635935054824 | 0.8648549744926188 | 0.8359554184737521 |
| building_intact | 0.5400903997600432 | 0.28127521838713493 | 0.226923128224493 |
| building_damaged | 0.2907010058075911 | 0.7217806757158197 | 0.2614090000244148 |
| building_destroyed | 0.1642557619189185 | 0.23220487071158397 | 0.10644403265997278 |
| road_clear | 0.79996629267588 | 0.3687758314778282 | 0.33764082898548853 |
| road_blocked | 0.029934597178325965 | 0.4139264165342684 | 0.02871743602398351 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de propósito general sino de segmentación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB, lo que sugiere un artefacto muy ligero, pero no se proporcionan datos de memoria necesaria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye en formato ONNX, por lo que puede ejecutarse con runtime de ONNX (ONNX Runtime) en CPU o GPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos de segmentación de imágenes.
- Latencia y throughput estimados: no disponible. La model card menciona un "parity manifest" con latencia CPU exacta y tolerancia, pero no se incluyen los valores en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El modelo es un piloto de investigación específico para segmentación de daños estructurales en imágenes de drones, y no se han identificado alternativas con las que compararlo en los datos disponibles.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo está marcado como research-only. El sitio de los autores indica CC BY-NC-ND y los artículos oficiales de Figshare listan CC0, pero la reconciliación está pendiente. Se recomienda mantener los overlays privados hasta resolver esta discrepancia.
- No apto para decisiones operativas o críticas: el autor indica explícitamente que es un piloto de investigación y que no debe usarse para decisiones operativas o de seguridad sin revisión.
- Precisión baja en clases clave: el recall para `building_destroyed` es de 0.232 y para `road_blocked` es de 0.414, con precisiones de 0.164 y 0.030 respectivamente. El IoU de `road_blocked` es de 0.029, lo que indica una segmentación muy pobre.
- Condiciones adversas: la lluvia intensa, la cobertura arbórea, los escombros finos y los materiales de techo desconocidos pueden oscurecer el daño y degradar las predicciones.
- Verificación obligatoria: se debe comprobar la foto original y los informes de campo antes de usar una predicción para planificación de rutas.
- Sesgos y alucinaciones: no se dispone de información específica sobre sesgos conocidos ni riesgo de alucinación, aunque en un modelo de segmentación el riesgo se manifiesta como falsos positivos o falsos negativos en las máscaras.
- Limitaciones de contexto o idioma: no aplica, ya que el modelo procesa imágenes y no texto.
- Restricciones de redistribución: las imágenes de muestra y los overlays de Bangladesh se omiten del repositorio porque las imágenes fuente tienen términos de redistribución restrictivos o no resueltos.
- Limitaciones del conjunto de evaluación: RescueNet incluye un solo ciclón, y el heurístico de separación de bloques no puede descartar discrepancias de reloj de cámara, vuelos más largos o visitas repetidas. No se reportan métricas de precisión para Bangladesh porque AIFloodSense etiqueta agua de inundación y edificios, no daño estructural ni transitabilidad de carreteras.

## Enlaces

- Hugging Face: https://huggingface.co/asim-alam/ghurni-drone-damage
- Paper de RescueNet: https://www.nature.com/articles/s41597-023-02799-4
