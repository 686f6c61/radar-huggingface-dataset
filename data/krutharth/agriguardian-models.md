# krutharth/agriguardian-models

## Resumen

AgriGuardian es una colección de checkpoints de visión por computador orientados a la clasificación de enfermedades de plantas, publicada por el usuario krutharth bajo el paraguas del proyecto AgriGuardian (equipo KSHETRIX). El repositorio no contiene un modelo único entrenado desde cero, sino un conjunto de pesos servidos por una aplicación: un clasificador principal basado en BioCLIP ViT-B/16 con múltiples cabezas (salud y 34 condiciones), y dos modelos de respaldo (una compuerta de salud EfficientNet-B0 y un clasificador de condiciones ConvNeXt-Tiny).

El modelo principal parte de BioCLIP, un modelo de visión-lenguaje preentrenado sobre datos biológicos, y le añade cabezas de clasificación específicas para el dominio agrícola. La relevancia práctica del repositorio es limitada como artefacto aislado: está pensado para ser consumido por la aplicación AgriGuardian, que verifica la integridad de los pesos mediante SHA-256 fijado y publica los resultados de evaluación en el repositorio de la aplicación, no en la model card de Hugging Face.

La información pública es escasa: no se documentan parámetros totales, longitud de contexto (no aplica en clasificación de imagen), idiomas, dataset de entrenamiento ni métricas de rendimiento en la propia model card. El tamaño del repositorio es de 0,3 GB, coherente con pesos de un ViT-B/16 más dos modelos ligeros de respaldo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BioCLIP ViT-B/16 multi-cabeza (principal); EfficientNet-B0 y ConvNeXt-Tiny (respaldo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión; etiquetas de clase en inglés presumiblemente) |
| Licencia | other (sin detallar en la model card) |
| Formato de pesos | .pth (PyTorch) para los tres checkpoints |
| Tarea | image-classification |
| Numero de clases | 1 cabeza de salud + 34 condiciones (cabeza de cultivo no publicada) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El checkpoint principal, `agriguardian_v4.pth`, es un BioCLIP ViT-B/16 con múltiples cabezas de clasificación: una para el estado de salud de la planta y otra para 34 condiciones específicas. BioCLIP es un modelo de visión-lenguaje preentrenado sobre el dataset biológico TreeOfLife, lo que le proporciona representaciones útiles para tareas de identificación de organismos; sobre esa base, el autor ha añadido cabezas específicas para el dominio de enfermedades de plantas. La cabeza de identificación de cultivo está entrenada pero no se ha publicado en este repositorio.

Los modelos de respaldo son una compuerta de salud EfficientNet-B0 (`health_gate`) y un clasificador de condiciones ConvNeXt-Tiny (`v2_1/D/convnext_tiny/best.pth`). No se documentan en la model card el número de imágenes de entrenamiento, la composición del dataset, si hubo aumento de datos, fine-tuning completo o solo de las cabezas, ni si se aplicaron técnicas de calibración. Tampoco se especifica el régimen de entrenamiento (épocas, learning rate, resolución de entrada). Los resultados de test se remiten a `models/vision/*/evaluation.json` en el repositorio de la aplicación, que no forma parte de esta información.

## Capacidades

- Clasificación de imagen de hojas y plantas en dos niveles: estado de salud (sano/enfermo) y condición específica entre 34 clases.
- Detección de enfermedades de plantas mediante un backbone con preentrenamiento biológico (BioCLIP), lo que puede mejorar la generalización a especies poco representadas frente a un ImageNet estándar.
- Modo de respaldo en cascada: la compuerta EfficientNet-B0 puede filtrar imágenes sanas antes de invocar el clasificador de condiciones ConvNeXt-Tiny, reduciendo coste computacional.
- Integración en aplicación: los pesos se cargan con verificación de integridad SHA-256, lo que permite despliegues reproducibles.
- No soporta tool calling, agentes, generación de texto, razonamiento multi-paso ni capacidades multimodales de lenguaje; es exclusivamente un clasificador de imagen.
- Capacidades multilingües: no aplica; las etiquetas de clase están definidas por el autor y no se documentan traducciones.

## Casos de uso

- Triaje automático de imágenes en una app móvil de agricultura: el modelo clasifica una foto de hoja en sano/enfermo y, si procede, devuelve una de las 34 condiciones, sirviendo como primera observación para el agricultor antes de consultar a un agrónomo.
- Filtrado previo en pipelines de inspección de cultivos: usar la compuerta EfficientNet-B0 para descartar imágenes sanas y reservar el ViT-B/16 para los casos sospechosos, reduciendo el coste de inferencia en flotas de drones o cámaras fijas.
- Asistencia a técnicos agrícolas: el clasificador de condiciones ConvNeXt-Tiny puede desplegarse en dispositivos de borde (edge) para dar una segunda opinión rápida en campo sin conexión.
- Etiquetado asistido de datasets agrícolas: usar las predicciones del modelo como preetiquetas para acelerar la anotación humana de nuevas imágenes de enfermedades, con revisión posterior por expertos.
- Monitorización de parcelas con cámaras trampa: clasificación periódica de imágenes capturadas para detectar brotes tempranos de enfermedad en invernaderos o parcelas experimentales.
- Investigación en visión agrícola: servir como baseline con backbone BioCLIP para comparar frente a fine-tunes sobre ImageNet en tareas de fitopatología.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `models/vision/*/evaluation.json` del repositorio de la aplicación, que no se incluye en esta ficha. No se dispone de métricas de accuracy, F1, precisión por clase ni matrices de confusión.

## Requisitos de hardware

- VRAM estimada para el ViT-B/16 en FP32: en torno a 1,5-2 GB para inferencia por lotes pequeños; en FP16 aproximadamente la mitad. Los modelos de respaldo (EfficientNet-B0 y ConvNeXt-Tiny) requieren menos de 1 GB en FP32.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el ViT-B/16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas para un ViT-B/16.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: al ser pesos `.pth` de PyTorch, el despliegue natural es TorchServe, FastAPI + PyTorch, o exportación a ONNX/TensorRT para producción. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificación de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgriGuardian v4 | BioCLIP ViT-B/16 multi-cabeza | no disponible | 1 salud + 34 condiciones | other | Hugging Face (repo krutharth) |
| PlantVillage fine-tunes (genéricos) | ResNet/ViT sobre PlantVillage | variable | variable (38 típicamente) | variable | múltiples repos en Hugging Face |
| BioCLIP (original) | ViT-B/16 visión-lenguaje | ~86 M (ViT-B) | zero-shot, sin cabezas | MIT (según el proyecto original) | Hugging Face / GitHub |
| ConvNeXt-Tiny (ImageNet) | CNN | ~28 M | 1000 ImageNet | MIT | Hugging Face |

La comparación con fine-tunes de PlantVillage es la más directa por tarea, pero no se dispone de métricas del modelo AgriGuardian para establecer una comparación cuantitativa. Frente a BioCLIP original, AgriGuardian añade cabezas supervisadas específicas, a costa de perder la capacidad zero-shot del modelo base.

## Limitaciones y advertencias

- La propia model card advierte que las salidas son "observaciones de IA, no un diagnóstico"; cualquier tratamiento debe confirmarse con un agrónomo cualificado.
- La cabeza de identificación de cultivo no se ha publicado, por lo que el modelo no puede informar de la especie de planta en esta versión.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado sobre un dataset no especificado, puede tener sesgos hacia las especies y condiciones mejor representadas en el conjunto de entrenamiento.
- Riesgo de alucinación: en clasificación de imagen se traduce en falsos positivos/negativos; sin métricas publicadas no es posible cuantificar la fiabilidad por clase.
- Licencia "other" sin texto: no se aclaran las restricciones de uso comercial, modificación ni redistribución. Es imprescindible contactar con el autor antes de un uso en producción.
- Idiomas y etiquetas: no se especifica el idioma de las etiquetas de clase ni si existen traducciones.
- El repositorio tiene 0 descargas y 0 likes, y la fecha de creación (2026-12-09) es posterior a la fecha actual; conviene verificar la autenticidad y vigencia del artefacto antes de integrarlo.
- Los pesos se sirven con SHA-256 fijado en la aplicación AgriGuardian; un uso fuera de esa aplicación requiere verificar manualmente la integridad.

## Enlaces

- Hugging Face: https://huggingface.co/krutharth/agriguardian-models
- Repositorio de la aplicación AgriGuardian (referenciado en la model card, no enlazado): `backend/app/services/storage.py` y `models/vision/*/evaluation.json`
- BioCLIP (modelo base): no se proporciona enlace en la información disponible
- Team KSHETRIX: no se proporciona enlace en la información disponible
