# hydravision/yolo26m-person

## Resumen

YOLO26m-person es un modelo de detección de objetos basado en la arquitectura YOLO26m, desarrollado por hydravision y publicado en Hugging Face bajo licencia MIT. Se trata de un modelo especializado en una única clase: la detección de personas (ID de clase 0). A diferencia de los modelos YOLO genéricos, que cubren las 80 clases del dataset COCO, esta variante ha sido entrenada y optimizada exclusivamente para localizar personas, lo que la orienta a tareas de videovigilancia, analítica de aforo o seguimiento de individuos en entornos controlados.

El modelo parte de la familia YOLO26m, una generación de detectores de la saga YOLO orientada a despliegue en tiempo real sobre GPU. El autor declara un entrenamiento sobre un dataset propio denominado Person_Reinforcement_Batch y una precisión objetivo en FP16 con motores TensorRT sobre hardware RTX 5090 con CUDA 13.3. El repositorio ocupa aproximadamente 0,1 GB, lo que es coherente con un modelo de tamaño medio (variante "m" de la familia) y pesos en formato de precisión reducida.

La relevancia de este modelo radica en su especialización y en su integración declarada con el ecosistema HydraVMS e HydraForge del propio autor, orientado a sistemas de gestión de vídeo (VMS). No obstante, la información pública disponible es muy escasa: la model card está parcialmente en portugués, no incluye métricas de rendimiento, no detalla el número de parámetros ni la longitud de contexto (concepto, por otra parte, poco aplicable a un detector de objetos) y no especifica los formatos de pesos más allá de la mención a TensorRT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (detector de objetos de la familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 declarado como precisión objetivo; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | no disponible; se menciona TensorRT Engine (FP16) como destino de despliegue |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26m, un detector de objetos de una etapa (single-stage) de la familia YOLO. Este tipo de modelos combina un backbone de extracción de características con un cuello de agregación multiescala y una cabeza de predicción que regresa simultáneamente las cajas delimitadoras y las probabilidades de clase en una sola pasada, lo que permite inferencia en tiempo real. La variante "m" (medium) se sitúa en un punto intermedio de la escala de tamaños de la familia, aunque el número exacto de parámetros no se especifica en la información disponible.

El entrenamiento se realizó sobre un dataset propio denominado Person_Reinforcement_Batch, orientado al refuerzo de la detección de personas. La model card no detalla el número de imágenes, la composición del dataset, si hubo aumento de datos, ni si se aplicaron técnicas de destilación o ajuste fino a partir de un checkpoint previo de YOLO26m. Tampoco se documentan procesos de alineación (RLHF/DPO), algo por otra parte ajeno a un detector de objetos. La única innovación técnica declarada es la optimización para FP16 y la compilación a motores TensorRT sobre RTX 5090 con CUDA 13.3, lo que sugiere un flujo de despliegue centrado en GPU NVIDIA de última generación.

## Capacidades

- Detección de personas en imágenes: localiza individuos y devuelve cajas delimitadoras con su puntuación de confianza para la clase única "persona" (ID 0).
- Detección en vídeo: por su naturaleza de detector en tiempo real, es apto para procesar flujos de vídeo fotograma a fotograma.
- Entrada de tamaño fijo: el modelo está configurado para imágenes de 640x640 píxeles.
- Integración con ecosistema HydraVMS y HydraForge, según declara el autor, orientado a sistemas de gestión de vídeo.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingües, de visión general (más allá de la detección de personas), de audio ni de modo de razonamiento.
- No se documentan capacidades de seguimiento (tracking) más allá de la mención del autor a "detección y rastreo", sin detallar el algoritmo de asociación temporal.

## Casos de uso

- Videovigilancia y control de accesos: el modelo detecta personas en flujos de cámara de seguridad y permite activar alertas o registrar eventos cuando se identifica presencia humana en zonas restringidas. Su especialización en una sola clase reduce falsos positivos frente a detectores genéricos.
- Analítica de aforo y ocupación: contando las cajas de personas detectadas por fotograma, se puede estimar la ocupación de una sala, una tienda o un vagón de transporte, siempre que se combine con lógica de conteo y, opcionalmente, tracking.
- Sistemas de gestión de vídeo (VMS): integrado en HydraVMS, el modelo puede alimentar pipelines de metadatos de vídeo para indexar segmentos donde aparecen personas y facilitar búsquedas posteriores.
- Automatización de auditoría de presencia en entornos industriales: verificar que los operarios están presentes en sus puestos o que se respetan zonas de seguridad, procesando vídeo en tiempo real sobre GPU.
- Detección previa en pipelines de análisis de personas: como primer estadio de un sistema más amplio (reconocimiento de pose, reidentificación, análisis de comportamiento), el modelo recorta regiones de persona que se pasan a modelos especializados posteriores.
- Prototipado rápido en investigación de visión por computador: al ser un modelo MIT de tamaño medio y una sola clase, sirve como baseline para experimentos de detección de personas o para comparar contra otros detectores en un dataset propio.
- Despliegue en el borde con GPU: gracias a la compilación a TensorRT en FP16, puede ejecutarse en estaciones con GPU NVIDIA para procesar varias cámaras simultáneamente con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como mAP, precisión, recall, latencia ni throughput, ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un detector de tamaño medio en FP16, es razonable esperar un consumo moderado (del orden de pocos GB), pero no se confirma en la información proporcionada.
- GPU recomendadas: el autor declara entrenamiento y optimización sobre RTX 5090 con CUDA 13.3 y TensorRT. Cualquier GPU NVIDIA compatible con TensorRT y CUDA 13.3 debería poder ejecutar el motor compilado, aunque no se detallan requisitos mínimos.
- ¿Cabe en GPU de consumo? No confirmado, pero por el tamaño del repositorio (0,1 GB) y la orientación a TensorRT, es plausible que quepa en GPU de consumo modernas; no obstante, no hay datos que lo verifiquen.
- Opciones de despliegue: TensorRT (declarado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos. Tampoco se detalla si se publican pesos en PyTorch (.pt) o solo el motor compilado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de este modelo, por lo que no es posible establecer una comparación rigurosa con alternativas como YOLOv8, YOLOv9, YOLOv10 o YOLO11 en sus variantes de detección de personas. Cualquier comparación requeriría métricas (mAP, latencia) que no se han publicado.

## Limitaciones y advertencias

- Modelo de clase única: solo detecta personas (ID 0); no reconoce otras categorías de objetos.
- Ausencia de métricas: sin mAP, precisión ni recall publicados, no es posible evaluar su calidad objetiva antes de desplegarlo.
- Documentación incompleta: la model card está parcialmente en portugués, no detalla el dataset, el número de parámetros ni los formatos de pesos disponibles más allá de la mención a TensorRT.
- Riesgo de sesgo: al entrenarse sobre un dataset propio no documentado (Person_Reinforcement_Batch), pueden existir sesgos de dominio (iluminación, ángulos de cámara, demografía, indumentaria) que afecten a la generalización en entornos distintos.
- Riesgo de falsos positivos y negativos: como todo detector, puede confundir personas parcialmente ocluidas o de pequeño tamaño con otros elementos, y no se documentan umbrales de confianza recomendados.
- Dependencia de hardware: la optimización declarada para RTX 5090 y CUDA 13.3 puede limitar la portabilidad a GPUs más antiguas o a otros aceleradores.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar que los pesos publicados estén efectivamente cubiertos por dicha licencia.
- Sin garantías de producción: al no haber benchmarks ni validación externa, su uso en sistemas críticos (seguridad, vigilancia) debe acompañarse de evaluación propia y de salvaguardas.
- Advertencia ética y legal: la detección de personas en vídeo puede estar sujeta a normativa de protección de datos (RGPD) y a requisitos de videovigilancia; su despliegue debe cumplir la legislación aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/hydravision/yolo26m-person
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos) asociados al modelo.
