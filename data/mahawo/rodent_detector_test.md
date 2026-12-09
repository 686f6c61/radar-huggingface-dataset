# MaHaWo/rodent_detector_test

## Resumen

El modelo `rodent_detector_test` es un detector de objetos basado en la arquitectura YOLO (concretamente derivado de `yolo26n.pt`), publicado por el usuario MaHaWo en Hugging Face bajo el identificador `MaHaWo/rodent_detector_test`. Está diseñado para la detección de especies animales en imágenes de cámaras trampa, con un conjunto de 26 clases que incluyen roedores (ratas, ratones, bandicotas), aves rapaces, felinos, cánidos y reptiles. El modelo se distribuye en formato ONNX y está pensado para integrarse en pipelines de inferencia mediante la librería ONNX Runtime.

Se trata, según declara explícitamente el autor, de un modelo de prueba ("dummy model for pipeline testing") y no de un modelo listo para producción. Esta advertencia es fundamental: el propio autor indica que su rendimiento en otras especies, configuraciones de cámara y entornos no ha sido validado. A pesar de ello, incluye métricas de validación sobre el split de entrenamiento, lo que permite hacerse una idea de su comportamiento en el dominio específico para el que fue entrenado.

El modelo es relevante como ejemplo de integración de detectores YOLO en formato ONNX para tareas de visión artificial aplicadas a ecología y monitorización de fauna. Su licencia AGPL-3.0 impone restricciones importantes para uso comercial. El tamaño del repositorio es de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que el modelo es extremadamente ligero.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO (derivado de yolo26n.pt), detector de objetos de una etapa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (formato ONNX; se desconoce si incluye cuantización) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLO, un detector de objetos de una etapa que predice simultáneamente cajas delimitadoras y probabilidades de clase en una única pasada forward. El autor indica que el modelo base es `yolo26n.pt`, la variante "nano" de la familia YOLO, lo que implica un diseño compacto orientado a inferencia rápida. El pipeline declarado es `object-detection` y la librería es ONNX, lo que indica que el modelo se exportó a formato ONNX para su despliegue con ONNX Runtime u otros motores compatibles.

El modelo incluye un umbral de confianza interno de 0.001: las cajas con puntuación inferior se descartan dentro del propio modelo, y las cajas solapadas de la misma clase con IoU superior a 0.5 se fusionan mediante NMS integrado. Un detalle técnico relevante es que el bundle estira las imágenes al tamaño de entrada, mientras que durante el entrenamiento se aplicó letterboxing; el efecto de esta discrepancia sobre la precisión no ha sido medido. El checkpoint utilizado es `best.pt`, con hash SHA256 `56dfa2801b6791d1cc23356c89ae139d6881952be46a8fee7ff0950661b2f2c2`. No se dispone de información sobre el número de tokens, composición del dataset ni técnicas de RLHF/DPO (no aplicables a un detector de objetos).

## Capacidades

- Detección de objetos en imágenes: identifica y localiza 26 clases de animales en imágenes de cámaras trampa.
- Clases soportadas: Accipiter virgatus, Bandicota bengalensis, Bandicota indica, Canis familiaris, Falco tinnunculus, Felis catus, Glaucidium castanotum, Glaucidium radiatum, Ketupa nipalensis, Ketupa zeylonensis, Milvus migrans, Mus booduga, Mus musculus, Naja naja, Ninox scutulata, Otus thilohoffmanni, Pavo cristatus, Ptyas mucosa, Python molurus, Rattus norvegicus, Rattus rattus, Suncus murinus, Tatera indica, Tyto javanica, Urva edwardsii y Vandeleuria oleraceus.
- NMS integrado: fusiona cajas solapadas de la misma clase con IoU superior a 0.5.
- Umbral de confianza configurable internamente (0.001 por defecto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales más allá de la detección de objetos.

## Casos de uso

- Monitorización de fauna en cámaras trampa: el modelo puede procesar imágenes capturadas por cámaras trampa para detectar la presencia de roedores, aves rapaces, felinos y reptiles, facilitando inventarios de biodiversidad en estudios ecológicos. Es adecuado por su conjunto de clases específicamente seleccionado para este dominio.
- Investigación en ecología de roedores: permite automatizar la identificación de especies como Rattus rattus, Rattus norvegicus, Mus musculus o Bandicota indica en grandes volúmenes de imágenes, reduciendo el trabajo manual de revisión.
- Detección de depredadores en entornos agrícolas: la presencia de rapaces (Milvus migrans, Falco tinnunculus) o cánidos (Canis familiaris) puede monitorizarse para estudiar interacciones ecológicas, aunque el autor advierte que no debe usarse para decisiones de control de plagas sin verificación humana.
- Prototipado de pipelines de visión artificial: al ser un modelo de prueba en formato ONNX, es útil para validar la integración de ONNX Runtime, el preprocesado de imágenes y el postprocesado de detecciones en un sistema mayor.
- Pruebas de despliegue en edge: su naturaleza ligera (variante nano) y formato ONNX permiten evaluar su comportamiento en dispositivos de borde o sistemas embebidos con recursos limitados.
- Docencia y experimentación: sirve como ejemplo práctico de exportación de YOLO a ONNX y de evaluación de métricas de detección (precisión, recall, mAP) en un contexto académico.
- Filtrado preliminar en estudios de biodiversidad: puede actuar como primer filtro para descartar imágenes sin animales de interés antes de una revisión manual más detallada.

## Benchmarks y rendimiento

Los datos de validación proporcionados por el autor sobre el split de entrenamiento son los siguientes:

| Métrica | Valor |
|---|---|
| Precisión (B) | 0.73496 |
| Recall (B) | 0.63416 |
| mAP50 (B) | 0.68265 |
| mAP50-95 (B) | 0.56495 |
| Val/Box Loss | 0.7391 |
| Val/Cls Loss | 0.92899 |
| Val/L1 Loss | 0.01415 |
| Fitness | 0.56495 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de validación interna. No se ofrecen comparaciones con otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un modelo de detección de objetos de variante nano en formato ONNX, se espera un consumo de memoria moderado, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible. Por su naturaleza ligera, podría ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: probablemente sí, dada la variante nano, pero no confirmado en la información disponible.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y potencialmente otros motores compatibles con ONNX como TensorRT, OpenVINO o DirectML. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor no ofrece comparaciones con otras variantes de YOLO ni con detectores alternativos. No disponible.

## Limitaciones y advertencias

- Modelo de prueba: el autor declara explícitamente que es un "dummy model for pipeline testing" y no debe usarse en producción.
- Rendimiento no validado fuera del dominio: no se ha establecido el comportamiento en otras especies, configuraciones de cámara o entornos distintos al del entrenamiento.
- Discrepancia de preprocesado: el bundle estira las imágenes al tamaño de entrada, mientras que el entrenamiento usó letterboxing; el impacto en precisión no se ha medido.
- Métricas sobre el split de entrenamiento: las métricas de validación describen solo el split usado durante el entrenamiento, que también seleccionó el checkpoint, por lo que pueden estar sesgadas al alza.
- Umbral de confianza muy bajo (0.001): puede generar un número elevado de detecciones falsas positivas que el NMS no filtra por clase.
- Fuera de alcance: objetos no incluidos en la lista de clases, identificación o seguimiento de individuos, y decisiones de seguridad o control de plagas sin verificación humana.
- Licencia AGPL-3.0: impone obligaciones de compartir el código fuente modificado y puede ser incompatible con uso comercial propietario; es necesario revisar los términos antes de cualquier despliegue comercial.
- Riesgo de sesgo: al no documentarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de representación de especies, hábitats o condiciones de iluminación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en la detección.

## Enlaces

- Hugging Face: https://huggingface.co/MaHaWo/rodent_detector_test
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
