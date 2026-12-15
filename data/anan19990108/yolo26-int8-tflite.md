# anan19990108/yolo26-int8-tflite

## Resumen

YOLO26n W8A8 TFLite es una exportación de investigación del detector de objetos YOLO26n de Ultralytics, cuantizado a INT8 (pesos y activaciones) y empaquetado en formato TensorFlow Lite. Lo publica el usuario anan19990108 y su propósito es servir como referencia reproducible de un intento de cuantización W8A8 sobre el modelo base, no como un artefacto listo para producción. El modelo trabaja a 640×640 con entrada FP32 RGB normalizada en [0,1] y salidas FP32 de cajas y puntuaciones de clase.

La relevancia de esta ficha es sobre todo metodológica: el propio autor advierte de que el artefacto público INT8 sufre una pérdida sustancial de precisión y no supera el umbral de 1 punto de AP/AP75 en dos subconjuntos etiquetados de COCO. El modelo se distribuye con licencia AGPL-3.0, heredada de Ultralytics, y su uso principal es el estudio de fallos de cuantización y la validación de pipelines de exportación TFLite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26n (familia YOLO, red convolucional de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640×640×3) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones INT8, entrada y salidas FP32) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas COCO-80 en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (`.tflite`, 2,72 MiB) |
| Libreria | TensorFlow / LiteRT |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO26 (revisión 070ac3c51435984d992ba92eb3f234daf4e4500d) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada de YOLO26n, el detector de una etapa de Ultralytics. La cuantización se aplica en modo W8A8: los pesos y las activaciones de las capas convolucionales se almacenan en INT8, mientras que la entrada (imagen RGB FP32 de 1×640×640×3) y las salidas (cajas FP32 de 1×4×8400 y puntuaciones de clase FP32 de 1×80×8400) permanecen en coma flotante. El grafo resultante tiene 88 constantes convolucionales que coinciden con los pesos fusionados de YOLO26n en un error L2 relativo de 1e-6, según el registro de evaluación del autor.

No se documenta en la información disponible el proceso de entrenamiento del modelo base (número de tokens o imágenes, composición del dataset, técnicas de aumento de datos o ajuste fino). La calibración de la cuantización se realizó sobre el export FP32 de TFLite identificado en el registro de evaluación, pero no se detalla el conjunto de calibración ni el algoritmo exacto empleado. El autor menciona un "estudio de recuperación de coordenadas enteras" en el que se explican el fallo observado y los candidatos descartados, sin incluir pesos de reemplazo sin cualificar.

## Capacidades

- Detección de objetos en imágenes RGB a resolución 640×640 con letterbox centrado y relleno negro.
- Salida de cajas en coordenadas de modelo (centro-X, centro-Y, ancho y alto en píxeles de 640), no normalizadas.
- Salida de puntuaciones para las 80 clases de COCO con identificadores basados en cero.
- Post-procesado incluido en el ejemplo: restauración exacta de la transformación letterbox, NMS consciente de clase con IoU 0,70 y hasta 300 detecciones.
- Ejecución en CPU mediante LiteRT 2.1.2 (el ejemplo incluido es de CPU, no evidencia de despliegue en HTP).
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente ni modo de pensamiento.
- No dispone de capacidades multilingües ni de generación de texto.

## Casos de uso

- Estudio de fallos de cuantización: el artefacto sirve como caso de referencia para investigar por qué una cuantización W8A8 degrada la AP de 44,93 % a 11,34 % en el subconjunto de diagnóstico, comparando el grafo INT8 con el export FP32.
- Validación de pipelines de exportación TFLite: permite comprobar que el flujo de conversión, calibración y post-procesado (letterbox, NMS, mapeo de etiquetas) produce salidas coherentes antes de aplicar la cuantización a otros modelos.
- Reproducción de experimentos: los checksums SHA-256 y el registro `evaluation/results.json` permiten reproducir las métricas publicadas con LiteRT 2.1.2 CPU y pycocotools 2.0.10.
- Docencia y formación: ilustra de forma concreta el impacto de la cuantización INT8 en un detector convolucional y la importancia de evaluar con subconjuntos etiquetados.
- Referencia negativa en comparativas: útil para contrastar el rendimiento de otras técnicas de cuantización (por ejemplo, QAT o cuantización selectiva) frente a este intento W8A8.
- Prototipado de inferencia en CPU: el ejemplo `examples/infer.py` permite ejecutar el modelo sobre una imagen local y obtener un JSON con cajas `xyxy`, identificadores COCO, etiquetas y puntuaciones, siempre que se acepte la pérdida de precisión documentada.
- No se recomienda su uso en producción para detección real, dado que el propio autor indica que el artefacto falla el umbral de 1 punto de AP/AP75.

## Benchmarks y rendimiento

Resultados de evaluación sobre subconjuntos de COCO val2017 (LiteRT 2.1.2 CPU, pycocotools 2.0.10, confianza 0,001, NMS IoU 0,70, máximo 300 detecciones):

| Subconjunto COCO val2017 | Artefacto | AP | AP50 | AP75 |
|---|---|---:|---:|---:|
| Diagnóstico 500 (IDs 100:600) | Referencia FP32 | 44,93 % | 61,50 % | 48,47 % |
| Diagnóstico 500 (IDs 100:600) | INT8 publicado | 11,34 % | 30,20 % | 7,05 % |
| Verificación disjunta 500 (IDs 600:1100) | Referencia FP32 | 45,19 % | 60,36 % | 48,04 % |
| Verificación disjunta 500 (IDs 600:1100) | INT8 publicado | 10,13 % | 29,28 % | 4,70 % |

Los subconjuntos son disjuntos entre sí, pero se usaron en experimentos previos del proyecto; no son resultados completos de COCO ni benchmarks independientes nuevos. La AP etiquetada en HTP no se ha medido. La comprobación previa de acuerdo sobre nueve fotogramas sin etiquetar no constituye una métrica AP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto pesa 2,72 MiB en INT8, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; el ejemplo incluido está pensado para CPU con LiteRT.
- Cabe en GPU de consumo: sí, por tamaño (2,72 MiB), aunque no se documenta compatibilidad con GPU concretas.
- Opciones de despliegue: LiteRT 2.1.2 (CPU), TensorFlow Lite; el ejemplo de inferencia es de CPU y no constituye evidencia de despliegue en HTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | AP (COCO val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n W8A8 TFLite (este) | no disponible | Imagen 640×640 | 11,34 % (subconjunto diagnóstico) | AGPL-3.0 | Hugging Face |
| Export FP32 de referencia (mismo proyecto) | no disponible | Imagen 640×640 | 44,93 % (subconjunto diagnóstico) | AGPL-3.0 | Incluido en el registro de evaluación |
| Ultralytics YOLO26n | no disponible | Imagen 640×640 | no disponible en la información proporcionada | AGPL-3.0 | Hugging Face (Ultralytics/YOLO26) |

No se dispone de datos de benchmarks de otros detectores comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión severa: la AP cae de 44,93 % a 11,34 % en el subconjunto de diagnóstico y de 45,19 % a 10,13 % en el de verificación; el autor indica explícitamente que el artefacto falla el umbral de 1 punto de AP/AP75.
- Artefacto de investigación: el propio autor lo describe como referencia de investigación y no incluye pesos de reemplazo sin cualificar.
- Evaluación parcial: las métricas provienen de dos subconjuntos de 500 imágenes con IDs ascendentes, no de COCO completo ni de benchmarks independientes nuevos.
- AP en HTP no medida: no hay evidencia de rendimiento en aceleradores HTP.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso comercial y redistribución; hay que revisar los términos de Ultralytics.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluación por subgrupos.
- Riesgo de alucinación no aplica (modelo de visión sin generación de texto), pero sí existe riesgo de detecciones erróneas por la degradación de precisión.
- Coordenadas de salida en píxeles de modelo (640), no normalizadas; integrar sin aplicar la transformación letterbox inversa produce cajas incorrectas.
- No se documentan requisitos de calibración ni el conjunto usado, lo que dificulta reproducir la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo26-int8-tflite
- Descarga del modelo TFLite: https://huggingface.co/anan19990108/yolo26-int8-tflite/resolve/main/yolo26n_w8a8.tflite?download=true
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Términos de licencia de Ultralytics: https://www.ultralytics.com/license
