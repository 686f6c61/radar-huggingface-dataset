# likithjayaramgowda234/defect-inspection-models

## Resumen

`defect-inspection-models` es una colección de seis modelos ONNX publicada por Likith Jayaram Gowda como artefacto de su tesis de máster *Computer Vision and Deep Learning for Real-Time Quality Inspection in Manufacturing*. No es un modelo de lenguaje: son redes convolucionales de visión por computador orientadas a la inspección de defectos superficiales en entornos industriales. En concreto, para cada uno de tres conjuntos de datos públicos (NEU-DET, DAGM 2007 y KSDD2) se publican dos ficheros: un detector YOLOv8n (detección de objetos) y un clasificador MobileNetV3-Large en FP32 (clasificación de imagen).

El interés del paquete es doble. Por un lado, ofrece pesos ya exportados a ONNX, lo que permite ejecutarlos con ONNX Runtime sin depender de PyTorch ni de Ultralytics. Por otro, la model card es inusualmente transparente: documenta tamaños de split corregidos, métricas de test, hashes SHA-256 de cada fichero y una errata (`docs/ERRATA.md`) que reconoce fallos en la memoria original. Esa honestidad metodológica es poco frecuente en repositorios de tesis.

Ahora bien, el propio autor delimita el uso: "demo y educación únicamente, no para inspección en producción, decisiones de calidad ni uso de seguridad". Con 0 descargas y 0 likes en el momento de la consulta, se trata de un artefacto académico de nicho, no de un modelo con validación industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector) y MobileNetV3-Large (clasificador), exportados a ONNX |
| Parametros totales | no disponible (no se declara el recuento; YOLOv8n ronda 3,2 M y MobileNetV3-Large ~5,4 M según arquitecturas estándar, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible; los ficheros publicados son FP32 (`..._fp32_sanitized.onnx`); no se ofrecen variantes INT8 ni FP16 |
| Idiomas soportados | no aplica (visión por computador) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (6 ficheros; tamaño total del repo 0,1 GB) |

## Arquitectura y entrenamiento

El paquete contiene dos familias de arquitectura. Los detectores son YOLOv8n, la variante "nano" de la familia YOLOv8 de Ultralytics: un backbone CSPDarknet con cuello PAN-FPN y cabeza desacoplada, pensada para inferencia de baja latencia. Los clasificadores son MobileNetV3-Large, una CNN con bloques invertidos residuales, atención por squeeze-and-excitation y activaciones h-swish, diseñada para eficiencia en dispositivos con recursos limitados. Ambos se exportaron a ONNX en FP32; los clasificadores llevan el sufijo `sanitized`, que sugiere un proceso de limpieza del grafo para compatibilidad con ONNX Runtime.

El entrenamiento se realizó sobre tres conjuntos públicos de defectos superficiales. NEU-DET cubre superficies de acero laminado en caliente con cinco clases efectivas (`crazing`, `inclusion`, `patches`, `pitted_surface`, `rolled_in_scale`); la clase `scratched` se descartó en el preprocesado por falta de cajas de entrenamiento. DAGM 2007 son texturas sintéticas con una única clase `defect`. KSDD2 (KolektorSDD2) contiene superficies de piezas industriales con una clase `defect` y una clasificación binaria `defective`/`non_defective`. Los tamaños de entrenamiento declarados son 1085 imágenes (NEU-DET), no registrado (DAGM) y 4667 imágenes (KSDD2) para los detectores. No se documentan hiperparámetros, número de épocas, aumentos de datos ni estrategia de optimización en la información disponible.

La model card reconoce varias incidencias metodológicas: los tamaños de split de DAGM de la memoria original eran incorrectos, las cajas de DAGM se derivaron de máscaras por umbralización y rectángulos envolventes (no anotadas a mano), el conjunto de entrenamiento de KSDD2 contiene duplicados e imágenes de test, y la precisión del clasificador NEU-DET se midió sobre muestras correlacionadas (recortes de las mismas imágenes).

## Capacidades

- Detección de objetos: localización con cajas delimitadoras de defectos superficiales en imágenes industriales, con salida de clase y confianza.
- Clasificación de imagen: asignación de tipo de defecto (NEU-DET) o etiqueta binaria defectuoso/no defectuoso (DAGM y KSDD2).
- Ejecución en ONNX Runtime: los seis ficheros funcionan sin PyTorch ni Ultralytics, lo que simplifica el despliegue en entornos con dependencias mínimas.
- Entrada de imagen de tamaño configurable; la evaluación publicada se realizó a 672x672 píxeles.
- Detección con umbral de confianza e IoU ajustables (evaluación a confianza 0,001 e IoU 0,7).
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingües: es un modelo puramente visual.
- No incluye modo "thinking" ni etiquetas think; no aplica.

## Casos de uso

- Docencia y demostración de pipelines de inspección visual: el paquete permite montar un ejemplo completo de detección + clasificación sobre tres datasets públicos sin entrenar nada, útil en asignaturas de visión por computador o deep learning aplicado.
- Prototipado rápido de sistemas de control de calidad en laboratorio: usar el detector YOLOv8n para localizar defectos en una imagen de acero y el clasificador MobileNetV3-Large para etiquetar el tipo, todo con ONNX Runtime en una estación de trabajo.
- Evaluación comparativa de exportación ONNX: sirve para medir la diferencia entre pesos PyTorch y ONNX en un mismo conjunto de test (la model card reporta mAP@50 de 0,7209 en ONNX frente a 0,7235 en PyTorch para NEU-DET).
- Integración en cuadernos de investigación sobre defectos superficiales: los hashes SHA-256 y las rutas de origen permiten reproducir exactamente las métricas publicadas.
- Pruebas de concepto en entornos embebidos o edge: MobileNetV3-Large y YOLOv8n son arquitecturas ligeras; con ONNX Runtime se pueden ejecutar en CPU o en aceleradores modestos, aunque el rendimiento real no se documenta.
- Referencia para auditoría metodológica: la errata y las tablas de splits corregidos son un ejemplo de trazabilidad que puede citarse en revisiones de trabajos similares.
- No debe usarse para inspección real en producción, decisiones de calidad ni aplicaciones de seguridad, según indica el propio autor.

## Benchmarks y rendimiento

Datos de test publicados en la model card (conjuntos de test declarados):

| Modelo / dataset | Metrica | Valor ONNX | Valor PyTorch | Notas |
|---|---|---|---|---|
| NEU-DET detector | mAP@50 | 0,7209 | 0,7235 | 233 imágenes, conf. 0,001, IoU 0,7, entrada 672x672 |
| NEU-DET detector | mAP@50-95 | 0,3957 | 0,4000 | mismas condiciones |
| NEU-DET detector | Precision / Recall | 0,6336 / 0,7187 | 0,6336 / 0,7187 | idénticos |
| NEU-DET clasificador | Accuracy | 0,9863 | 0,9863 | 805 muestras (233 imágenes), macro-F1 0,9857 |
| DAGM detector | mAP@50 | 0,9959 | 0,9910 | 766 imágenes |
| DAGM detector | mAP@50-95 | 0,6284 | 0,6363 | mismas condiciones |
| DAGM detector | Precision / Recall | 0,9641 / 1,0 | 0,9641 / 1,0 | recall perfecto |
| DAGM clasificador | Accuracy | 0,9634 | 0,9634 | 766 imágenes, macro-F1 0,9159 |
| KSDD2 detector | mAP@50 | no disponible en el extracto | no disponible | la model card se trunca antes de las métricas de KSDD2 |
| KSDD2 clasificador | Accuracy | no disponible en el extracto | no disponible | ídem |

Advertencias sobre estas cifras: la accuracy del clasificador NEU-DET se midió sobre muestras correlacionadas (recortes de las mismas imágenes); al eliminar 5 recortes casi duplicados baja a 0,9862. El detector NEU-DET no se reevaluó tras esa limpieza. Los conjuntos de entrenamiento de KSDD2 contienen duplicados e imágenes de test, lo que puede inflar las métricas de ese dataset. No se publican latencias ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño de los ficheros (12,3 MB por detector YOLOv8n; 17,1 MB por clasificador MobileNetV3-Large en FP32), la huella en memoria es muy reducida, del orden de decenas de MB en FP32.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT). Para prototipado basta una GPU de consumo; no se documentan requisitos mínimos.
- Cabe en GPU de consumo: sí, con amplio margen; incluso en CPU la inferencia es viable por el tamaño de las redes, aunque no se publican latencias.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de TensorRT u OpenVINO según el backend; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a modelos de visión).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros (aprox.) | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| defect-inspection-models (este) | YOLOv8n + MobileNetV3-Large, ONNX | no declarado | imagen 672x672 en evaluación | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLOv8n estándar (Ultralytics) | Detector de objetos | ~3,2 M | imagen configurable | AGPL-3.0 | Ultralytics / Hugging Face |
| MobileNetV3-Large estándar (PyTorch Hub) | Clasificador de imagen | ~5,4 M | imagen 224x224 típica | BSD-3 (torchvision) | torchvision |
| PatchCore / PaDiM (detección de anomalías no supervisada) | Detección de anomalías industriales | no disponible | imagen completa | varía (MIT/Apache en implementaciones) | repos de investigación |

La comparación es aproximada: este paquete no introduce arquitecturas nuevas, sino pesos especializados en tres datasets concretos. Frente a YOLOv8n y MobileNetV3-Large genéricos, la diferencia es el dominio (defectos superficiales) y la exportación ONNX; frente a métodos de detección de anomalías como PatchCore, la aproximación es supervisada y requiere anotaciones. No se dispone de comparativas publicadas con otros modelos en los mismos splits.

## Limitaciones y advertencias

- Uso restringido por el autor: demo y educación únicamente; no apto para inspección en producción, decisiones de calidad ni seguridad.
- NEU-DET cubre solo 5 de las 6 clases originales; `scratched` se descartó en el preprocesado.
- La accuracy del clasificador NEU-DET se midió sobre muestras correlacionadas (recortes de las mismas imágenes), lo que sobreestima el rendimiento real.
- El conjunto de entrenamiento de KSDD2 contiene duplicados e imágenes de test, con posible fuga de datos.
- Las cajas de DAGM se derivaron de máscaras por umbralización, no anotadas manualmente; pueden contener desalineaciones.
- Los tamaños de split de DAGM de la memoria original eran incorrectos; los publicados aquí son los corregidos.
- No hay clase "sin defecto" en el clasificador NEU-DET, lo que limita su uso en imágenes limpias.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte para uso en red; conviene revisar con asesoría legal antes de cualquier uso comercial.
- No se publican latencias, throughput ni requisitos de hardware; la evaluación de rendimiento en producción queda sin datos.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso externo ni validación por terceros.
- Las métricas de KSDD2 no aparecen completas en el extracto disponible; no deben asumirse.

## Enlaces

- Hugging Face: https://huggingface.co/likithjayaramgowda234/defect-inspection-models
- Repositorio del autor (código, demo y tesis): https://github.com/likithjayaramgowda/Thesis
- Errata de la tesis: `docs/ERRATA.md` dentro del repositorio anterior
- Dataset NEU-DET: no disponible enlace directo en la información proporcionada
- Dataset DAGM 2007: no disponible enlace directo en la información proporcionada
- Dataset KolektorSDD2 (KSDD2): no disponible enlace directo en la información proporcionada
- Paper o publicación de la tesis: no disponible enlace directo; se referencia el repositorio del autor
