# EnochSignus/abr-birefnet-lite-webgpu

## Resumen

abr-birefnet-lite-webgpu es una conversión del modelo de segmentación de imágenes BiRefNet (variante lite) preparada específicamente para ejecutarse en navegador mediante ONNX Runtime Web con el backend WebGPU. Lo publica el usuario EnochSignus como artefacto de soporte para su aplicación ABR (Auto BG Remover), una herramienta de eliminación automática de fondos. El modelo no introduce cambios en los pesos ni en la aritmética respecto al original; solo reorganiza la topología del grafo ONNX para respetar el límite de 8 storage buffers por nodo que impone WebGPU.

La base es BiRefNet_lite, una red de segmentación de imagen binaria construida sobre un backbone Swin Transformer de tipo tiny con anchura de embedding 96. El modelo original (BiRefNet) procede del trabajo de ZhengPeng y está pensado para segmentación de primer plano de alta calidad, con especial énfasis en matting fino de bordes (pelo, pelaje, transparencias). Esta versión lite reduce el coste computacional para hacer viable la inferencia en el navegador del usuario final.

Es relevante ahora porque demuestra un patrón práctico de despliegue de segmentación de imagen en cliente sin servidor: el modelo se ejecuta en la GPU del usuario vía WebGPU, con el repositorio ocupando solo 0,3 GB y licencia MIT, lo que facilita su integración en aplicaciones web de edición de imagen. No es un modelo de lenguaje ni un modelo generativo: es un segmentador de imagen especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer tiny (BiRefNet lite), segmentación de imagen |
| Parametros totales | no disponible (repo de 0,3 GB; pesos en fp32 y fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 (`model.onnx`) y fp16 (`model_fp16.onnx`); no se documentan otras |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (copyright 2024 ZhengPeng) |
| Formato de pesos | ONNX (compatible con transformers.js / ONNX Runtime Web) |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imagen de propósito general que combina un backbone Swin Transformer con un decodificador multi-escala y módulos de refinamiento de bordes. La variante lite emplea Swin-T con anchura de embedding 96, lo que reduce parámetros y coste frente a las variantes mayores. El modelo produce una máscara de segmentación binaria (primer plano frente a fondo) con énfasis en la calidad de los bordes.

Esta conversión concreta no reentrena ni modifica los pesos: parte de `onnx-community/BiRefNet_lite-ONNX` en la revisión `de15b22ba131738a16dff04aab8bdf8dc32e3ac1` y aplica tres transformaciones puramente topológicas para que el grafo sea compatible con WebGPU. Cada `Concat` con más de 6 entradas se convierte en un árbol de `Concat`; cada `Split` con más de 6 salidas se convierte en un `Slice` por salida; y cada `GatherND` con batch size 1 se reescribe como `Reshape` más `Gather` con índices int32. La motivación es el límite de 8 storage buffers por nodo de WebGPU.

La verificación (denominada M-01 en la model card) se realizó ejecutando el archivo parcheado y el original en el backend CPU de ONNX Runtime con las optimizaciones de grafo desactivadas. Para ambos archivos (`model.onnx` y `model_fp16.onnx`), con 15 entradas, la diferencia absoluta máxima fue 0.0, es decir, equivalencia numérica exacta. No se documenta el dataset de entrenamiento original ni detalles de RLHF/DPO, por no ser aplicables a este artefacto de conversión.

## Capacidades

- Segmentación de imagen binaria (primer plano frente a fondo) a partir de una imagen de entrada.
- Matting de bordes de alta calidad, orientado a pelo, pelaje y contornos finos.
- Inferencia en navegador mediante ONNX Runtime Web con backend WebGPU.
- Ejecución en cliente sin servidor, con los pesos descargados al navegador del usuario.
- Compatibilidad con el ecosistema transformers.js (pipeline `image-segmentation`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio: es exclusivamente visión.

## Casos de uso

- Eliminación automática de fondos en aplicaciones web: es el caso de uso nativo (ABR, Auto BG Remover); el modelo se carga en el navegador y genera la máscara del sujeto sin enviar la imagen a un servidor, lo que preserva la privacidad.
- Editor de fotos en cliente: integrar la segmentación como paso previo a recorte, sustitución de fondo o composición, aprovechando que la inferencia ocurre en la GPU local vía WebGPU.
- Generación de avatares y fotos de perfil: separar al sujeto del fondo para aplicar fondos corporativos o neutros en flujos de onboarding.
- Herramientas de e-commerce: extraer el producto del fondo para generar imágenes de catálogo con fondo blanco o transparente de forma masiva desde el navegador.
- Preprocesado para pipelines de visión: producir máscaras de primer plano que alimenten modelos posteriores (reconocimiento, reidentificación, composición) sin depender de infraestructura de servidor.
- Aplicaciones de videollamada o streaming: segmentación de fondo en tiempo real en el navegador, siempre que la latencia de WebGPU en el dispositivo del usuario sea suficiente.
- Prototipado e investigación: servir como referencia de cómo adaptar grafos ONNX a las restricciones de WebGPU, reutilizable para otros modelos de visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta una prueba de equivalencia numérica (diferencia absoluta máxima de 0.0 entre el archivo parcheado y el original en CPU con optimizaciones desactivadas), que valida la fidelidad de la conversión pero no mide calidad de segmentación ni velocidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 0,3 GB, por lo que la huella en memoria es del orden de cientos de MB según se use fp32 o fp16.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (Chrome/Edge con WebGPU habilitado). No se documentan modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPU integradas y dedicadas recientes con WebGPU; no se aportan cifras de VRAM mínima.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU (objetivo principal), transformers.js, y ONNX Runtime en CPU como referencia de verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abr-birefnet-lite-webgpu (este) | no disponible (Swin-T, embed 96) | no aplica | Segmentación de imagen | MIT | Hugging Face, ONNX para WebGPU |
| onnx-community/BiRefNet_lite-ONNX (base) | no disponible (Swin-T, embed 96) | no aplica | Segmentación de imagen | MIT | Hugging Face, ONNX genérico |
| BiRefNet (original, ZhengPeng) | no disponible | no aplica | Segmentación de imagen | MIT | GitHub, pesos originales |

La comparativa se limita a la familia BiRefNet porque no se dispone de datos de otros segmentadores (por ejemplo, variantes de U2-Net o SAM) en la información proporcionada. Las diferencias entre este artefacto y su base son exclusivamente de compatibilidad con WebGPU, no de capacidad.

## Limitaciones y advertencias

- Es un modelo de segmentación de imagen, no un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- No se documentan sesgos específicos, pero al ser un modelo de visión hereda los sesgos del dataset de entrenamiento original de BiRefNet, no descritos en esta ficha.
- Riesgo de fallo en escenas complejas: fondos con colores similares al sujeto, transparencias o imágenes de baja resolución pueden degradar la máscara; no hay métricas publicadas que cuantifiquen este riesgo.
- Dependencia de WebGPU: el navegador y el dispositivo del usuario deben soportar WebGPU; en su defecto habría que recurrir al backend CPU, con mayor latencia.
- La verificación de equivalencia se hizo en CPU con optimizaciones desactivadas; no se documenta validación numérica en el backend WebGPU real.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de ZhengPeng y la referencia al repositorio original.
- Artefacto de conversión con pocas descargas (15) y un solo like en el momento de la consulta: madurez y mantenimiento no garantizados.
- No se especifican los idiomas ni la resolución de entrada esperada; conviene consultar la model card del modelo base para esos detalles.

## Enlaces

- Hugging Face: https://huggingface.co/EnochSignus/abr-birefnet-lite-webgpu
- Modelo base en Hugging Face: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- Repositorio original de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
