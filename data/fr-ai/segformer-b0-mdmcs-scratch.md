# fr-ai/segformer-b0-mdmcs-scratch

## Resumen

SegFormer-B0 MDMCS es un modelo de segmentación semántica de imágenes de tipo transformer jerárquico (SegFormer, variante B0), desarrollado por el usuario fr-ai y publicado en Hugging Face el 24 de diciembre de 2026 bajo licencia Apache-2.0. Está especializado en la detección de defectos en superficies de hormigón y puentes, con cinco clases en total (fondo y cuatro tipos de defecto: fisuras, descascarillamiento, corrosión y armadura expuesta). Su nombre, «scratch», indica que se ha entrenado desde inicialización aleatoria en Hugging Face Transformers sin emplear pesos preentrenados de NVIDIA (MiT/SegFormer).

El modelo se ha ajustado sobre el conjunto de datos MDMCS/HRCDS (CC BY 4.0, DOI 10.17632/6x4dzzrs2h.2) con partición oficial de 1000/100/100 imágenes, durante 4 épocas en CPU a 512 px de resolución (semilla 42). En la partición de test de 100 imágenes obtiene una precisión de píxel de 0,9150 y un mIoU de 0,3917 en las cinco clases (0,2584 en las cuatro clases de defecto), con resultados muy desiguales: detecta aceptablemente descascarillamiento (IoU 0,6164) y corrosión (IoU 0,4131), pero no detecta fisuras (IoU 0) y apenas detecta armadura expuesta (IoU 0,0039). Es relevante ahora como punto de partida reproducible y ligero para inspección asistida de estructuras, pero sus resultados exigen validación adicional antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B0 (transformer jerárquico con decoder MLP ligero) |
| Parametros totales | no disponible (arquitectura SegFormer-B0, del orden de millones de parámetros; el autor no publica cifra exacta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de 512 px según el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (modelo de Hugging Face Transformers; distinto de GGUF) |

## Arquitectura y entrenamiento

SegFormer es un transformer de segmentación que combina un codificador jerárquico (MiT, transformer con atención lineal) con un decodificador MLP sin capas convolucionales ni positional encodings, lo que permite procesar mapas de características a múltiples escalas. En esta variante B0, la más pequeña de la familia, el modelo tiene un coste computacional bajo, adecuado para entrenamiento en CPU y despliegue en entornos con pocos recursos.

El entrenamiento se realizó desde cero (inicialización aleatoria en Hugging Face Transformers, sin pesos NVIDIA), sobre el conjunto MDMCS/HRCDS con 1000 imágenes de entrenamiento, 100 de validación y 100 de test. Se entrenaron 4 épocas en CPU con resolución de 512 px y semilla 42. No se documentan técnicas de aumento de datos, función de pérdida, optimizador, hiperparámetros ni ajuste posterior (RLHF, DPO u otros), y no se indican enlaces a checkpoint intermedio más allá de la ruta local `/tmp/ml-work/train/ckpt/best` en la máquina original.

## Capacidades

- Segmentación semántica de imágenes en cinco clases: fondo, fisuras (crack), descascarillamiento (spalling), corrosión (corrosion) y armadura expuesta (exposed_rebar).
- Inferencia sobre imágenes de superficies de hormigón y puentes con resolución de trabajo de 512 px.
- Clasificación a nivel de píxel con salida de mapa de segmentación, consumo ligero de recursos compatibles con CPU.
- Rendimiento máximo en descascarillamiento (IoU 0,6164) y corrosión (IoU 0,4131) según la model card.
- No soporta generación de texto, tool calling, agentes, razonamiento multilingüe ni capacidades de audio; es un modelo estrictamente de visión.
- No dispone de modo «thinking» ni de procesamiento de vídeo documentado.

## Casos de uso

- Inspección asistida de pilares y tableros de hormigón en tareas de mantenimiento: el modelo puede segmentar imágenes capturadas con drones o cámaras portátiles para localizar zonas con corrosión y descascarillamiento, las dos clases donde obtiene IoU superior a 0,4, aunque requiere revisión humana de resultados.
- Preetiquetado en pipelines de etiquetado interno: sirve como generador inicial de máscaras para acelerar el trabajo de anotadores humanos en catálogos de daños estructurales, dado su bajo coste de entrenamiento e inferencia y su licencia Apache-2.0 permisiva.
- Detección de corrosión en superficies de puentes dentro de un flujo de inspección periódica: con IoU 0,4131 y F1 0,5847 en corrosión, es adecuado como primera criba sobre conjuntos grandes de fotografías para priorizar las que se revisan a mano.
- Análisis de descascarillamiento y pérdida de recubrimiento: su mejor prestación (IoU 0,6164, F1 0,7627) lo hace útil como señal de alerta de degradación superficial, siempre en un contexto de ayuda a la decisión y no de certificación.
- Base de experimentación docente o de investigación: al estar entrenado desde cero con configuración reproducible (semilla 42, 4 épocas, split oficial 1000/100/100), es apropiado como referencia para comparar mejoras de red, aumento de datos o pérdidas sobre la misma tarea sin partir de un preentrenamiento ajeno.
- Prototipado en dispositivos con recursos limitados: la variante B0 y una ventana de imagen de 512 px permiten ejecutar inferencias en CPU o en GPUs de gama de entrada para demostraciones de laboratorio y validaciones de concepto en campo.

## Benchmarks y rendimiento

Resultados del autor en la partición de test oficial (n = 100 imágenes):

| Metrica | Valor |
|---|---|
| mIoU (5 clases) | 0,3917 |
| mIoU (clases de defecto) | 0,2584 |
| Pixel accuracy | 0,9150 |
| Crack IoU / F1 | 0,0000 / 0,0000 |
| Spalling IoU / F1 | 0,6164 / 0,7627 |
| Corrosion IoU / F1 | 0,4131 / 0,5847 |
| Exposed rebar IoU / F1 | 0,0039 / 0,0078 |

No se han publicado resultados comparativos con otros modelos en la información disponible. Cabe señalar que el modelo no predijo ningún píxel de fisura en el conjunto de test, por lo que sus métricas en esa clase son nulas y no existe evidencia de detección de fisuras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por la arquitectura B0 y el tamaño de imagen de 512 px, el consumo cabe holgadamente en GPU de consumo (p. ej. 4–8 GB) y es viable en CPU, tal como demuestra el propio entrenamiento en CPU.
- GPU recomendadas: no documentadas por el autor. Dada la escala del modelo, cualquier GPU de consumo actual (RTX 3060/4060 o superiores) o incluso CPU es suficiente; no se requiere A100/H100.
- Compatibilidad con GPU de consumo: sí, previsiblemente en cualquier GPU con pocos GB de VRAM, aunque el autor no publica medidas exactas.
- Opciones de despliegue: Hugging Face Transformers (modelo de tipo image-segmentation); no se mencionan conversiones a GGUF, ONNX, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles; el autor solo documenta 4 épocas de entrenamiento en CPU sin tiempos concretos.

## Comparativa con modelos similares

No se han encontrado modelos comparables con métricas publicadas en la información proporcionada. Como referencia estructural, la familia SegFormer-B0 en variantes preentrenadas (p. ej. en ADE20K o Cityscapes) difiere en que aquí el modelo se ha inicializado de forma aleatoria, por lo que su rendimiento no es directamente comparable con un SegFormer-B0 preentrenado y ajustado finamente sobre el mismo dataset.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SegFormer-B0 MDMCS (este) | no disponible | 512 px | Apache-2.0 | Hugging Face |
| SegFormer-B0 genérico | no disponible | variable | Apache-2.0 | Hugging Face (NVIDIA) |
| Alternativas específicas de defectos en hormigón | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte que «no es un modelo de inspección certificado» y que su uso como detector de fisuras es inadecuado: la predicción de fisuras es cero en el test (IoU 0).
- El rendimiento en armadura expuesta es prácticamente nulo (IoU 0,0039), por lo que tampoco debe usarse para esa clase.
- El entrenamiento es muy corto (4 épocas en CPU) y desde inicialización aleatoria, lo que explica las métricas bajas de mIoU en clases de defecto (0,2584) y sugiere un ajuste incompleto.
- La precisión de píxel de 0,9150 puede ser engañosa dado el desequilibrio de clases (el fondo domina); no debe interpretarse como calidad global de segmentación.
- No se documentan datos sobre sesgos, idioma (no aplica) ni composición de escenas más allá del dataset MDMCS/HRCDS.
- El dataset MDMCS/HRCDS se distribuye bajo CC BY 4.0 y el modelo bajo Apache-2.0; el uso comercial es posible según el modelo, pero el autor no ofrece garantías de idoneidad y conviene revisar las condiciones del dataset para datos derivados.
- No se indican cantidades de cuantización ni formato de pesos específico; cualquier despliegue fuera de Transformers requiere conversión y validación propias.
- Al ser un modelo recién publicado (0 descargas, 0 likes en el momento de la consulta), no hay evidencia externa de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fr-ai/segformer-b0-mdmcs-scratch
- Dataset MDMCS/HRCDS (DOI): https://doi.org/10.17632/6x4dzzrs2h.2
- Referencia de la arquitectura SegFormer en Hugging Face Transformers: no disponible en la información proporcionada
- Paper de SegFormer: no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
