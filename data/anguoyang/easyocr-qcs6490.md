# anguoyang/easyocr-qcs6490

## Resumen

Este repositorio no contiene un modelo de lenguaje generativo, sino la medición independiente de EasyOCR (detección y reconocimiento de texto en escenas) ejecutado sobre el SoC Qualcomm QCS6490, en la placa Dragonwing RB3 Gen 2 Vision Kit. EasyOCR es un pipeline de visión por computador que localiza regiones con texto en una imagen y transcribe su contenido; aquí se exporta como un único grafo combinado (detección + reconocimiento) para su despliegue con el runtime QNN de Qualcomm.

La ficha publica únicamente números medidos y el método empleado: no distribuye pesos ni artefactos compilados. La medición se realizó con el protocolo uniforme de un barrido de 28 modelos en 14 categorías, usando ONNX en fp32 con las opciones de compilación por defecto de AI Hub y sin cuantización explícita, lo que da un tiempo de inferencia estimado de 515,1 ms para una entrada de 1 × 3 × 608 × 800 píxeles.

Su relevancia es de tipo benchmarking de borde: permite comparar el coste de ejecutar OCR completo en un SoC de bajo consumo frente a las cifras por componente publicadas en el `perf.yaml` de `qai-hub-models` 0.66.0, aunque ambas no son directamente comparables por diferencias de protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas (detector de texto + reconocedor) exportado como grafo único; arquitectura interna de cada red no disponible |
| Parametros totales | no disponible (tamaño de artefacto ONNX: 83.057.768 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | Medición en fp32 sin cuantización explícita; el `perf.yaml` upstream reporta variantes W8A8 TFLite |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache-2.0 (licencia del modelo upstream) |
| Formato de pesos | ONNX fp32 (exportado desde `qai-hub-models` 0.66.0); no se publican pesos en este repositorio |

## Arquitectura y entrenamiento

El artefacto medido es un grafo combinado de EasyOCR que integra detección de texto en escenas y reconocimiento de caracteres en una sola exportación ONNX de 83.057.768 bytes. El pipeline original de EasyOCR separa ambas tareas en redes independientes (detector y reconocedor), pero esta medición las fusiona para perfilar el coste conjunto en un único grafo sobre QNN. No se dispone de información sobre la arquitectura interna de cada red, el número de parámetros ni los datos de entrenamiento empleados por el modelo upstream.

El método de medición consiste en un perfil de grafo único mediante la API de Qualcomm AI Hub (`submit_inference_job(..., profile=True)`), tomando el campo `execution_summary.estimated_inference_time` del job de perfilado. No se aplicó cuantización explícita ni ajustes de compilación distintos de los valores por defecto de AI Hub. Los identificadores de job son `j57839o9p` (compilación) y `jp4203e1g` (perfilado). No se documenta ningún proceso de entrenamiento, ajuste fino ni técnica de optimización adicional.

## Capacidades

- Detección de regiones con texto en imágenes de escena (scene-text detection).
- Reconocimiento y transcripción del texto detectado (scene-text recognition).
- Procesamiento de una imagen de entrada de 1 × 3 × 608 × 800 píxeles por inferencia.
- Ejecución en un único grafo combinado sobre el runtime QNN de Qualcomm.
- Soporte de cuantización W8A8 en TFLite según el `perf.yaml` upstream (no medida en esta ficha).
- No dispone de generación de texto, razonamiento, tool calling, capacidades de agente, modo thinking, visión general ni audio.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de documentos en dispositivos de borde: el grafo combinado permite extraer texto de fotografías de documentos en un SoC QCS6490 sin depender de la nube, con un coste estimado de 515,1 ms por imagen de 608 × 800.
- Lectura de matrículas o rótulos en cámaras industriales: la detección y el reconocimiento en un solo grafo simplifican la integración en pipelines de visión embebida con runtime QNN.
- Automatización de inventario y logística: captura de etiquetas y códigos textuales en dispositivos portátiles con presupuesto energético reducido, aprovechando la ejecución local en el SoC.
- Accesibilidad en dispositivos asistivos: transcripción de texto presente en el entorno (carteles, menús, pantallas) para lectura en voz alta, con latencia inferior a un segundo por fotograma según la estimación publicada.
- Verificación de calidad en línea de producción: inspección de marcados, lotes y serigrafías sobre piezas mediante OCR embebido, comparando los tiempos medidos con los requisitos del ciclo de la línea.
- Benchmarking y selección de hardware: uso de las cifras publicadas (515,1 ms en fp32, frente a 52,9 ms del detector y 159,1 ms del reconocedor en W8A8 TFLite según `perf.yaml`) para decidir entre despliegue combinado o por componentes en QCS6490.
- Prototipado de aplicaciones de lectura en RB3 Gen 2: referencia de rendimiento para equipos que integren EasyOCR en la Dragonwing RB3 Gen 2 Vision Kit con el runtime QNN.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado (grafo combinado, fp32 ONNX) | 515,1 ms (515.112 µs) |
| Entrada | 1 × 3 × 608 × 800 imagen |
| Salida | resultados de detección + reconocimiento (grafo único) |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, compilación por defecto de AI Hub, sin cuantización explícita |
| Fecha de medición | 2026-11-20 |
| Detector upstream (W8A8 TFLite, `perf.yaml` 0.66.0) | 52,9 ms, 50/50 capas en NPU |
| Reconocedor upstream (W8A8 TFLite, `perf.yaml` 0.66.0) | 159,1 ms, 144/144 capas en CPU |

Nota: las cifras del `perf.yaml` upstream corresponden a componentes separados y a otra precisión, por lo que no son directamente comparables con los 515,1 ms del grafo combinado en fp32. La cifra publicada es una estimación de perfil por grafo, no una latencia extremo a extremo de aplicación.

## Requisitos de hardware

- Dispositivo de referencia: Dragonwing RB3 Gen 2 Vision Kit con SoC Qualcomm QCS6490.
- Runtime: QNN (Qualcomm AI Hub), con compilación por defecto.
- VRAM/RAM estimada: no disponible; el artefacto ONNX ocupa 83.057.768 bytes en disco.
- GPU recomendadas: no aplica; la ejecución se realiza sobre el SoC QCS6490 (NPU/CPU según el mapeo de capas del `perf.yaml` upstream).
- Ejecución en GPU de consumo: no disponible; el modelo está orientado a hardware Qualcomm embebido.
- Opciones de despliegue: Qualcomm AI Hub (`submit_inference_job`), runtime QNN; variantes W8A8 TFLite reportadas en `perf.yaml`.
- Latencia estimada: 515,1 ms por imagen de 608 × 800 en fp32 (perfil de grafo único).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| EasyOCR combinado (esta medición) | OCR (detección + reconocimiento), grafo único | no disponible (ONNX de 83,1 MB) | no aplica | 515,1 ms en fp32 ONNX (QNN) | Apache-2.0 (upstream) | Solo cifras y método; sin pesos |
| EasyOCR por componentes (`perf.yaml` 0.66.0) | OCR en dos redes separadas | no disponible | no aplica | Detector 52,9 ms (W8A8 TFLite, NPU); reconocedor 159,1 ms (W8A8 TFLite, CPU) | Apache-2.0 | Disponible vía `qai-hub-models` |
| Otros modelos del barrido qcs-model-zoo | 28 modelos en 14 categorías | no disponible | no aplica | No disponible en esta información | no disponible | Repositorio público qcs-model-zoo |

No se dispone de datos de otros motores OCR (PaddleOCR, Tesseract, TrOCR) en la información proporcionada, por lo que no se incluye comparación con ellos.

## Limitaciones y advertencias

- Este repositorio no contiene pesos ni artefactos compilados; solo publica números medidos y método. No es directamente desplegable.
- La cifra de 515,1 ms es una estimación de perfil por grafo, no una latencia extremo a extremo de aplicación; el rendimiento real dependerá del preprocesado, postprocesado y la integración.
- Los números no son comparables con las entradas del `perf.yaml` upstream por diferencias de precisión (fp32 frente a W8A8) y de granularidad (grafo único frente a componentes).
- La medición se hizo con opciones de compilación por defecto de AI Hub y sin cuantización explícita; configuraciones optimizadas podrían reducir el tiempo de forma significativa, pero no se han publicado.
- No se documentan sesgos, tasas de error de reconocimiento ni evaluación de precisión del OCR; solo se reporta tiempo de inferencia.
- Cobertura de idiomas no disponible en la información proporcionada.
- La licencia Apache-2.0 corresponde al modelo upstream; el uso comercial de EasyOCR debe verificarse contra la licencia del proyecto original y de sus dependencias.
- El hardware objetivo es específico (QCS6490 con runtime QNN); el traslado a otras plataformas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/anguoyang/easyocr-qcs6490
- Repositorio qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Repositorio qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitudes de evaluación: https://forwarddeployedge.com/solutions/evaluation/
