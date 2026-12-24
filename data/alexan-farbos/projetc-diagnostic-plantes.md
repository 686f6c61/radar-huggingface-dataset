# alexan-farbos/projetc-diagnostic-plantes

## Resumen

Tomato Vision es un modelo de clasificación de imágenes basado en EfficientNet-B0 que identifica una planta y su enfermedad a partir de una fotografía de hoja, sin que el usuario indique la especie. Lo desarrolla el usuario alexan-farbos y cubre 6 plantas (tomate, patata, pimiento, maíz, manzano y vid) con 27 clases de enfermedad o hoja sana, más una clase «otra» para plantas fuera del alcance. Se distribuye en formato ONNX, lo que permite ejecutarlo con `onnxruntime` sin depender de PyTorch.

El modelo está pensado para un contexto agrícola de diagnóstico asistido y tiene un tamaño reducido (repo de 0,0 GB), adecuado para despliegue en entornos con recursos limitados. Su interés radica en que combina una arquitectura ligera con una regla de decisión explícita que rechaza responder cuando la confianza es baja, un patrón relevante para producción en visión artificial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (timm), preentrenado en ImageNet y ajustado por completo |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | fr |
| Licencia | MIT |
| Formato de pesos | ONNX (`effnet_b0_fonds.onnx`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes EfficientNet-B0 de la librería `timm`, inicializado con pesos de ImageNet y ajustado completamente. La entrada es una imagen RGB de 224 × 224 con normalización ImageNet en formato NCHW. La lista de 28 clases se almacena en los metadatos del modelo ONNX.

El entrenamiento se realizó sobre PlantVillage (versión en color), con 33 872 fotos de las 27 clases de las 6 plantas del proyecto y 3 000 fotos adicionales de naranjo, soja, melocotonero, cerezo y calabaza para la clase «otra». El reparto fue estratificado 70/15/15. Se aplicaron aumentos como recorte aleatorio, volteos, rotación, variación de color y desenfoque. Una innovación destacable es el uso de fondos realistas: durante el entrenamiento, una de cada dos imágenes se recorta con la versión segmentada de PlantVillage y se recompone sobre una foto exterior de Places365. Se entrenó 10 épocas con AdamW (tasa 3·10⁻⁴, weight decay 10⁻²), OneCycleLR, label smoothing 0,1 y lotes de 64, conservando la mejor época según F1 macro de validación.

## Capacidades

- Clasificación de imágenes de hojas en 28 clases (27 de enfermedad o hoja sana y una clase «otra»).
- Identificación conjunta de planta y enfermedad sin indicar la especie en la entrada.
- Rechazo controlado mediante regla de decisión: devuelve «planta no soportada», «planta no reconocida» o «enfermedad incierta» según umbrales de confianza.
- Ejecución con `onnxruntime` sin PyTorch.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso.
- Modelo de una sola hoja por imagen; no está diseñado para plantas completas ni múltiples hojas.

## Casos de uso

- Diagnóstico asistido en aplicaciones móviles de jardinería: el modelo procesa una foto de hoja en el dispositivo con `onnxruntime` y devuelve planta y enfermedad, con rechazo explícito cuando la confianza es baja.
- Triaje en explotaciones agrícolas: integrado en un servicio que recibe fotos de campo y filtra casos dudosos para revisión humana, aprovechando la regla de decisión que rechaza el 67,4 % de las imágenes de campo.
- Clasificación por lotes en pipelines de análisis de imágenes: el formato ONNX permite ejecutar inferencia en servidores sin GPU dedicada para grandes volúmenes de fotos de laboratorio.
- Control de calidad de datasets agrícolas: usar la clase «otra» para detectar imágenes que no pertenecen a las 6 especies soportadas.
- Educación y demostración técnica: ejemplo de despliegue ONNX ligero con metadatos embebidos de clases y regla de decisión documentada.
- Filtrado previo en sistemas de monitorización de cultivos: descartar automáticamente imágenes no reconocidas antes de enviarlas a un modelo más pesado o a un experto.
- Prototipado de asistentes agrícolas: base para integrar diagnóstico de enfermedades en aplicaciones de campo con recursos de cómputo limitados.

## Benchmarks y rendimiento

| Conjunto de prueba | Exactitud | F1 macro | Planta reconocida |
|---|---|---|---|
| Test laboratorio (PlantVillage, 5 531 fotos) | 99,2 % | 98,9 % | — |
| Test campo (PlantDoc, 2 242 fotos) | 31,9 % | 26,4 % | 59,9 % |

Con la regla de decisión:

| Conjunto de imágenes | Diagnóstico dado | Rechazo | Acierto cuando responde |
|---|---|---|---|
| Validación (laboratorio) | 91,2 % | 8,4 % | diagnóstico exacto: 99,7 % |
| Test campo | 27,4 % | 67,4 % | diagnóstico exacto: 43,3 % · planta exacta: 83,9 % |
| Plantas desconocidas (arándano, frambuesa, fresa) | 7,8 % | 91,6 % | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de EfficientNet-B0 y la entrada de 224 × 224, es un modelo muy ligero que cabe en CPU y en GPU de gama baja.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse con `onnxruntime`, por lo que puede correr en CPU sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo, aunque no se aportan mediciones concretas.
- Opciones de despliegue: `onnxruntime` (documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia de categoría, EfficientNet-B0 es una arquitectura de clasificación de imágenes ampliamente usada; el modelo comparte categoría con otros clasificadores de enfermedades de plantas basados en PlantVillage, pero no se aportan datos de comparación.

## Limitaciones y advertencias

- Brecha laboratorio/campo: entrenado con fotos de laboratorio (una hoja aislada, fondo uniforme, buena iluminación); en fotos reales de jardín la exactitud cae al 31,9 %.
- Alcance cerrado: solo reconoce las 6 plantas y 27 clases aprendidas; un 7,8 % de las plantas desconocidas probadas reciben un diagnóstico erróneo.
- Una hoja por foto: no está diseñado para plantas completas ni múltiples hojas.
- Uso: proyecto de aprendizaje; no sustituye el criterio de un profesional y no debe guiar por sí solo tratamientos de cultivos.
- Licencias de datos: PlantVillage (CC BY-SA 3.0), PlantDoc (CC BY 4.0) y Places365 (uso de investigación y docencia no comercial), lo que puede condicionar el uso comercial del modelo derivado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea cuando la confianza es baja, mitigado parcialmente por la regla de decisión.
- Idioma: el modelo es de visión; el tag de idioma es fr y la documentación está en francés.

## Enlaces

- Hugging Face: https://huggingface.co/alexan-farbos/projetc-diagnostic-plantes
- Repositorio de código: https://github.com/alexan-farbos/tomato-vision
- PlantVillage (paper): https://arxiv.org/abs/1511.08060
- PlantDoc (paper): https://arxiv.org/abs/1911.10317
- Places365: http://places2.csail.mit.edu/
