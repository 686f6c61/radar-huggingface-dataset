# alexan-farbos/projetc-diagnostic-plantes

## Resumen

`alexan-farbos/projetc-diagnostic-plantes` es un clasificador de imágenes basado en EfficientNet-B0 y exportado a ONNX que identifica simultáneamente la planta y la enfermedad presente en una fotografía de hoja, sin que el usuario deba indicar de qué especie se trata. Lo desarrolla el usuario de Hugging Face alexan-farbos como proyecto de aprendizaje, y cubre 6 cultivos (tomate, patata, pimiento, maíz, manzano y vid) con 27 clases de enfermedad o hoja sana, más una clase adicional «autre» para plantas fuera del ámbito.

El modelo se distribuye como un único fichero `effnet_b0_fonds.onnx` que se ejecuta con `onnxruntime` sin necesidad de PyTorch, con la lista de 28 clases embebida en los metadatos del modelo. Su relevancia práctica está en que incorpora una regla de decisión explícita que rechaza dar diagnóstico cuando la confianza es baja, algo poco habitual en clasificadores académicos y crítico en un dominio donde un falso positivo puede llevar a tratamientos innecesarios.

La principal advertencia es la enorme brecha entre laboratorio y campo: 99,2 % de exactitud en PlantVillage frente a 31,9 % en PlantDoc, un dato que el propio autor documenta con transparencia y que condiciona por completo su uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (timm), fine-tuning completo desde pesos ImageNet |
| Parametros totales | no disponible (EfficientNet-B0 estándar: ~5,3 M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 224 × 224 píxeles RGB) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | fr (etiqueta declarada; las clases son nombres de planta y enfermedad en francés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`effnet_b0_fonds.onnx`) |
| Entrada | Imagen RGB 224 × 224, normalización ImageNet, tensor (lote, 3, 224, 224) |
| Salida | 28 logits (27 clases de enfermedad/hoja sana + clase «autre») |
| Pipeline | image-classification |
| Tamaño del repo | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un EfficientNet-B0 preentrenado en ImageNet y ajustado completamente (fine-tuning completo, no solo la cabeza) sobre el conjunto PlantVillage en su versión en color. El dataset de entrenamiento comprende 33 872 fotografías de las 27 clases de los 6 cultivos del proyecto, más 3 000 imágenes de naranjo, soja, melocotonero, cerezo y calabaza etiquetadas como «autre». El particionado es estratificado 70 / 15 / 15.

Las aumentaciones incluyen recorte aleatorio, volteos, rotación, variaciones de color y desenfoque. Destaca una técnica específica para reducir el sesgo de fondo de laboratorio: durante el entrenamiento, una de cada dos imágenes se recorta usando la versión segmentada de PlantVillage y se recompone sobre una fotografía de exterior (jardín, césped, bosque) procedente de Places365. El entrenamiento se realizó durante 10 épocas con AdamW (lr 3·10⁻⁴, weight decay 10⁻²), OneCycleLR, label smoothing 0,1 y lotes de 64, conservando la época con mejor F1 macro de validación.

Como innovación operativa, el modelo se acompaña de una regla de decisión en cuatro pasos: si la clase más probable es «autre» se rechaza por planta no cubierta; si la confianza agregada sobre la planta es inferior al 70 % se rechaza por planta no reconocida; si la enfermedad más probable representa menos del 60 % de la confianza sobre la planta se rechaza por enfermedad incierta; en caso contrario se emite diagnóstico completo.

## Capacidades

- Clasificación de imagen de hoja en 28 clases: 27 clases de enfermedad o hoja sana de 6 cultivos más la clase «autre».
- Identificación conjunta de especie y enfermedad sin indicar la planta de antemano.
- Detección de plantas fuera del ámbito mediante la clase «autre».
- Mecanismo de abstención (rechazo explícito) cuando la confianza es insuficiente, con umbrales configurables en la lógica de servicio.
- Inferencia ligera con `onnxruntime`, sin dependencia de PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio: es un clasificador de imagen cerrado.

## Casos de uso

- Aplicación móvil de diagnóstico agrícola para agricultores: el modelo se integra en una app que captura una foto de hoja y devuelve especie y enfermedad; la regla de decisión evita mostrar diagnósticos cuando la confianza es baja, reduciendo el riesgo de tratamientos erróneos.
- Filtrado previo en un sistema de triaje de imágenes: como primera etapa de un pipeline más complejo, se usa para descartar imágenes de plantas no cubiertas (clase «autre») antes de enviarlas a un modelo más grande o a un agrónomo humano.
- Clasificación por lotes en servidor: con `onnxruntime` y entrada fija de 224 × 224, el modelo procesa lotes de fotografías en CPU o GPU de forma económica, adecuado para digitalizar archivos de imágenes de campo.
- Prototipado educativo y de investigación: el repositorio de GitHub del autor incluye código, datos y experimentos, lo que lo convierte en una base reproducible para estudiar el efecto de fondos realistas en clasificación de enfermedades de plantas.
- Uso como línea base (baseline) en experimentos de dominio: al documentarse explícitamente el rendimiento en PlantDoc, sirve como referencia para comparar modelos que intenten cerrar la brecha laboratorio-campo.
- Integración en sistemas de monitorización de cultivos con captura controlada: en condiciones similares a las de entrenamiento (hoja única, fondo uniforme, buena iluminación), el modelo alcanza 99,2 % de exactitud, por lo que es utilizable en escenarios de invernadero o cabina de fotografía.
- Detección de plantas fuera de ámbito en inventarios: la clase «autre» permite marcar automáticamente imágenes de cultivos no soportados (naranjo, soja, melocotonero, cerezo, calabaza y otras) para su revisión manual.

## Benchmarks y rendimiento

| Conjunto de test | Exactitud | F1 macro | Planta reconocida |
|---|---|---|---|
| Test laboratorio (PlantVillage, 5 531 fotos) | 99,2 % | 98,9 % | — |
| Test campo (PlantDoc, 2 242 fotos) | 31,9 % | 26,4 % | 59,9 % |

Con la regla de decisión aplicada:

| Conjunto de imágenes | Diagnóstico emitido | Rechazo | Acierto cuando responde |
|---|---|---|---|
| Validación (laboratorio) | 91,2 % | 8,4 % | diagnóstico exacto: 99,7 % |
| Test campo (PlantDoc) | 27,4 % | 67,4 % | diagnóstico exacto: 43,3 % · planta exacta: 83,9 % |
| Plantas desconocidas (arándano, frambuesa, fresa) | 7,8 % | 91,6 % | — |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; EfficientNet-B0 en ONNX ocupa del orden de decenas de MB (el tamaño exacto del fichero no se indica en la model card, y el repo figura como 0.0 GB). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU con `onnxruntime`, dado el reducido coste computacional de EfficientNet-B0 a 224 × 224.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de borde con ONNX Runtime.
- Opciones de despliegue: `onnxruntime` (Python), ONNX Runtime Mobile/Web, o exportación a otros runtimes compatibles con ONNX. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alexan-farbos/projetc-diagnostic-plantes | EfficientNet-B0 (ONNX) | 28 (6 cultivos + «autre») | 224 × 224 RGB | MIT | Hugging Face, ONNX |
| EfficientNet-B0 estándar (timm) | EfficientNet-B0 | 1 000 (ImageNet) | 224 × 224 RGB | Apache 2.0 (timm) | Hugging Face / PyTorch Hub |
| Clasificadores PlantVillage típicos (ResNet, MobileNet) | CNN genérica | variable | 224 × 224 | variable | múltiples repositorios |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a arquitectura, licencia y disponibilidad.

## Limitaciones y advertencias

- Brecha laboratorio-campo severa: 99,2 % en PlantVillage frente a 31,9 % en PlantDoc. El modelo aprendió con hojas aisladas, fondo uniforme y buena iluminación; en fotos reales de jardín falla con mucha frecuencia.
- Ámbito cerrado: solo reconoce las 6 plantas y 27 clases aprendidas. Un 7,8 % de plantas desconocidas testadas recibe un diagnóstico erróneo.
- Una hoja por foto: no está diseñado para fotografías de plantas completas ni de varias hojas.
- Riesgo de alucinación en el sentido de clasificación confiada pero incorrecta: la regla de decisión mitiga el problema rechazando el 67,4 % de las imágenes de campo, pero cuando responde en campo solo acierta el diagnóstico exacto en el 43,3 % de los casos.
- Restricciones de licencia de datos: aunque el modelo es MIT, PlantVillage es CC BY-SA 3.0, PlantDoc es CC BY 4.0 y Places365 tiene uso restringido a investigación y enseñanza no comercial; conviene revisar las implicaciones si se redistribuyen datos derivados.
- Uso previsto: proyecto de aprendizaje. No sustituye el criterio de un profesional y no debe guiar por sí solo el tratamiento de cultivos.
- Idiomas: etiquetas en francés; no hay soporte multilingüe documentado.
- Sin datos de cuantización ni de latencia/throughput publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexan-farbos/projetc-diagnostic-plantes
- Repositorio de código, datos y experimentos: https://github.com/alexan-farbos/projetc
- Paper PlantVillage: https://arxiv.org/abs/1511.08060
- Paper PlantDoc: https://arxiv.org/abs/1911.10317
- Places365: http://places2.csail.mit.edu/
