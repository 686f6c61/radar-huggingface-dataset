# MHkhan50/plantdoc-efficientnet-b0-selective-advice

## Resumen

PlantDoc Field Leaf-Disease Classifier with an "ask an agronomist" threshold es un conjunto de tres modelos EfficientNet-B0 (semillas 0, 1 y 2) preentrenados en ImageNet y ajustados sobre fotografías de campo del dataset PlantDoc, desarrollado por MHkhan50. Su salida es la media de las probabilidades softmax de los tres modelos, que asigna una de 28 clases de cultivo-enfermedad, junto con umbrales de confianza calibrados que deciden cuándo responder y cuándo derivar la imagen a un agrónomo.

El modelo aborda un problema práctico de los clasificadores de enfermedades de plantas en producción: la confianza excesiva en predicciones erróneas. En lugar de forzar siempre una etiqueta, incorpora un mecanismo de abstención selectiva con dos umbrales (80 % y 90 %) que sacrifica cobertura para aumentar la precisión en las imágenes respondidas. Es relevante porque demuestra un patrón de despliegue responsable en visión por computador agrícola, con auditoría de fugas de datos incluida.

La arquitectura es una CNN EfficientNet-B0 estándar de timm, con 28 clases de salida. No se dispone de información sobre longitud de contexto ni idiomas, al tratarse de un modelo de clasificación de imágenes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, timm) |
| Parámetros totales | no disponible (EfficientNet-B0 estándar, ~5,3 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantización | no disponible (pesos en precisión completa, safetensors) |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (tres ficheros: `efficientnet_b0_seed0.safetensors`, `seed1`, `seed2`) |

## Arquitectura y entrenamiento

El modelo es un EfficientNet-B0 preentrenado en ImageNet y ajustado sobre el dataset PlantDoc (Singh et al., 2020, CODS-COMAD, CC BY 4.0), que contiene fotografías de campo de hojas de cultivo con 28 clases de cultivo-enfermedad. Se entrenaron tres semillas (0, 1 y 2) con el mismo split y schedule, y en inferencia se promedian sus softmax. El preprocesado indicado es redimensionar a 288, recorte central a 256 y normalización ImageNet.

Los pesos publicados se reentrenaron en un Mac con MPS en precisión completa, replicando el split, semillas y schedule del estudio original en GPU de Kaggle. El autor documenta una auditoría de fugas: 16 fotos oficiales de test eran copias de fotos de entrenamiento (11 con etiqueta distinta) y se eliminaron antes de evaluar, dejando 220 fotos limpias. Los umbrales de abstención se calibraron sobre fotos de entrenamiento retenidas (held-out), no sobre el test.

## Capacidades

- Clasificación de imágenes de hojas de cultivo en 28 clases de cultivo-enfermedad.
- Predicción con abstención selectiva: dos umbrales calibrados (80 % y 90 %) que determinan si se responde o se deriva a un agrónomo.
- Ensemble de tres semillas con promedio de softmax para reducir varianza.
- Salida de probabilidades por clase (softmax) utilizable para umbrales personalizados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Triaje en aplicación móvil de campo: el agricultor fotografía una hoja y la app solo muestra un diagnóstico cuando la confianza supera el umbral del 90 % (50,5 % de fotos respondidas con 89,2 % de precisión); en caso contrario, muestra un aviso de "consulte a un agrónomo". Es adecuado porque evita diagnósticos erróneos en el campo.
- Priorización de visitas de agrónomos: las imágenes derivadas por el umbral se enrutan a una cola de revisión humana, concentrando el tiempo experto en los casos ambiguos.
- Filtrado previo en pipelines de monitorización de cultivos: el modelo descarta imágenes claramente sanas o con enfermedad evidente antes de pasarlas a un modelo más costoso o a revisión humana.
- Detección temprana de enfermedad en invernadero: con el umbral del 80 % (75,9 % de fotos respondidas, 80,2 % de precisión) se obtiene cobertura amplia para alertas tempranas, asumiendo mayor tasa de error.
- Análisis de salud foliar a escala en drones o robots agrícolas: la arquitectura EfficientNet-B0 es ligera (~5,3 M parámetros) y permite inferencia en dispositivos con recursos limitados.
- Investigación en aprendizaje selectivo: el modelo y su código sirven como referencia reproducible para estudiar calibración de umbrales y abstención en clasificación de imágenes.

## Benchmarks y rendimiento

Resultados sobre las 220 fotos limpias de test de PlantDoc (tras eliminar 16 con fuga):

| Configuración | Exactitud de enfermedad |
|---|---|
| Semilla individual 0 | 0,668 |
| Semilla individual 1 | 0,673 |
| Semilla individual 2 | 0,659 |
| Media de 3 semillas, todas respondidas | 0,686 [0,627, 0,745] |

Rendimiento con umbrales calibrados en fotos de entrenamiento retenidas:

| Conjunto de umbral | Umbral | Fotos respondidas | Precisión en respondidas |
|---|---|---|---|
| 80 % | 0,320 | 75,9 % | 0,802 |
| 90 % | 0,597 | 50,5 % | 0,892 |

El estudio original en GPU de Kaggle reporta con el mismo método 0,714 de exactitud (la diferencia de seis fotos está dentro del intervalo). También reporta exactitud de cultivo 0,87, sano frente a enfermo 0,93 y que el 2,3 % de hojas enfermas se clasificaron como sanas; estos valores no se recalcularon para estos pesos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para EfficientNet-B0 en precisión completa con batch pequeño; el repo ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; también Apple Silicon con MPS, como en el reentrenamiento del autor.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: PyTorch + timm (código de ejemplo en la model card), exportación a ONNX o TorchScript, y despliegue en servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros modelos en la información proporcionada. Como referencia estructural, el propio modelo es un EfficientNet-B0 (~5,3 M parámetros) con 28 clases; alternativas de la misma categoría serían otros clasificadores de PlantDoc (ResNet, ViT) o modelos agrícolas especializados, pero no hay datos de rendimiento comparables en la información disponible.

## Limitaciones y advertencias

- Un solo dataset y un solo split; varias clases tienen menos de cinco fotos de test.
- Las etiquetas no fueron revisadas por un agrónomo.
- Es un prototipo de investigación, no un servicio agronómico.
- Riesgo de falsos negativos: el 2,3 % de hojas enfermas se clasificaron como sanas en el estudio original.
- La precisión en fotos respondidas con umbral del 90 % es 0,892, pero solo cubre el 50,5 % de las fotos; el resto se deriva a un agrónomo.
- Los umbrales se calibraron en fotos de entrenamiento retenidas, no en el test; pueden requerir recalibración en otros dominios.
- Licencia CC BY 4.0: permite uso comercial con atribución; el dataset PlantDoc no se incluye en el repo.
- No hay información sobre sesgos, idiomas ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/plantdoc-efficientnet-b0-selective-advice
- Código, auditoría de fugas y resultados completos: https://github.com/MHKhan50/smart-farming-advisory-agents
- Dataset PlantDoc (Singh et al., 2020, CODS-COMAD, CC BY 4.0): no se incluye en el repo; referencia citada en la model card.
