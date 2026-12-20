# needle-tools/Lucida-webgpu

## Resumen

Lucida-webgpu es una versión cuantizada en ONNX del modelo Lucida, orientada a la eliminación de fondos y al matting de imágenes directamente en el navegador mediante WebGPU. Lo publica el usuario needle-tools y deriva del modelo base tomohisa/lucida-web, a su vez basado en el proyecto Lucida de egeorcun. El pipeline declarado es image-segmentation y la librería de inferencia es onnxruntime.

El modelo resuelve un problema muy concreto: ejecutar segmentación de primer plano y generación de canal alfa en cliente, sin enviar imágenes a un servidor, aprovechando la aceleración WebGPU. El artefacto principal, lucida-q8.onnx, emplea pesos de matriz de 8 bits y un decodificador optimizado para WebGPU, con requisito de soporte de shader-f16. La entrada es un tensor pixel_values RGB normalizado en FP16 de 1 × 3 × 1024 × 1024 y la salida es un canal alpha en FP16 de 1 × 1 × 1024 × 1024 en rango 0–1.

Su relevancia radica en que permite integrar eliminación de fondo de alta resolución (1024 × 1024) en aplicaciones web ligeras, con un repositorio de 0,3 GB y licencia MIT, lo que facilita su uso comercial y su distribución sin dependencias de servidor. No obstante, la información pública disponible es muy escasa: no hay detalles de arquitectura interna, entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación/matting de imagen; arquitectura interna no documentada) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 1024 × 1024 píxeles) |
| Tipos de cuantización | pesos de matriz en 8 bits (lucida-q8.onnx); entrada y salida en FP16 |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | ONNX (onnxruntime) |
| Tamaño del repositorio | 0,3 GB |
| Resolución de entrada | 1 × 3 × 1024 × 1024 (RGB normalizado, FP16) |
| Resolución de salida | 1 × 1 × 1024 × 1024 (canal alpha, FP16, rango 0–1) |
| Normalización de entrada | media [0.485, 0.456, 0.406], desviación [0.229, 0.224, 0.225] |
| Requisito de ejecución | WebGPU con soporte de shader-f16 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Se trata de un modelo de segmentación de imagen con salida de canal alfa (matting), derivado de tomohisa/lucida-web y del proyecto Lucida de egeorcun. El grafo ONNX acepta una imagen RGB normalizada de 1024 × 1024 en FP16 y devuelve una máscara alpha del mismo tamaño.

La variante publicada en este repositorio aplica cuantización de pesos de matriz a 8 bits y un decodificador optimizado para WebGPU, con dependencia de shader-f16. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO (poco habituales en modelos de segmentación). Para detalles de datos de entrenamiento y licencias, la model card remite a las notas del repositorio de Lucida en GitHub.

## Capacidades

- Eliminación de fondo (background removal) en imágenes RGB.
- Generación de canal alfa (image matting) con valores continuos en rango 0–1, apto para composición con transparencia.
- Segmentación de primer plano a resolución fija de 1024 × 1024 píxeles.
- Inferencia en navegador mediante ONNX Runtime Web y WebGPU.
- Ejecución en cliente sin envío de imágenes a servidor (procesamiento local).
- Uso de precisión FP16 en entrada y salida, con pesos cuantizados a 8 bits.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Herramientas web de eliminación de fondo: el modelo se ejecuta en el navegador con WebGPU y devuelve un canal alpha de 1024 × 1024, de modo que el usuario puede recortar fondos sin subir sus imágenes a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Editores de imagen y vídeo en cliente: integración del grafo ONNX en un editor basado en canvas o WebGL para aplicar matting en tiempo real sobre fotografías de producto o retratos.
- Comercio electrónico y catálogos: generación automática de recortes con transparencia para fichas de producto, aprovechando la resolución de 1024 × 1024 y la licencia MIT para uso comercial.
- Aplicaciones de videollamada o streaming: sustitución de fondo en el navegador procesando fotogramas individuales con el canal alpha generado, siempre que el dispositivo soporte WebGPU y shader-f16.
- Flujos de diseño y marketing: creación de assets con transparencia para composiciones, banners o thumbnails directamente en una aplicación web sin backend.
- Procesamiento por lotes en el cliente: aplicación de recortes a colecciones de imágenes en una PWA, con el modelo cargado una sola vez (repositorio de 0,3 GB) y ejecución repetida en GPU local.
- Prototipado de pipelines de segmentación: uso del ONNX cuantizado como referencia para validar integraciones de ONNX Runtime Web antes de desplegar variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en navegador con WebGPU y soporte obligatorio de shader-f16; sin esa capacidad, el modelo no puede ejecutarse según la model card.
- Entrada y salida en FP16 de 1024 × 1024, lo que implica un consumo de memoria moderado, aunque no se especifica la VRAM exacta necesaria.
- GPU de escritorio recomendadas: cualquier GPU compatible con WebGPU y shader-f16 (por ejemplo, gama RTX de NVIDIA, Radeon RX de AMD o Apple Silicon con Metal/WebGPU); no se detallan modelos concretos en la información disponible.
- En GPUs de consumo: es plausible su ejecución en tarjetas gráficas de gama media con WebGPU, pero no hay datos oficiales de compatibilidad ni de rendimiento por modelo.
- Opciones de despliegue: ONNX Runtime Web con backend WebGPU en navegador; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa con alternativas concretas. Los modelos de matting y eliminación de fondo comparables (por ejemplo, variantes de U2-Net, MODNet o BiRefNet) no aparecen referenciados en la documentación proporcionada, por lo que no se pueden contrastar parámetros, contexto, rendimiento ni licencia con datos verificables.

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| needle-tools/Lucida-webgpu | no disponible | 1024 × 1024 (imagen) | MIT | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La documentación pública es mínima: no hay detalles de arquitectura, dataset de entrenamiento ni evaluación cuantitativa.
- Requiere WebGPU con shader-f16; dispositivos o navegadores sin ese soporte no podrán ejecutar el modelo.
- La resolución de entrada está fijada a 1024 × 1024; imágenes de otra relación de aspecto deberán redimensionarse o rellenarse, lo que puede afectar a la calidad del recorte.
- El modelo está cuantizado a 8 bits, lo que puede introducir pérdida de precisión en los bordes del matting frente a la versión original en mayor precisión.
- No se documentan sesgos específicos, pero al ser un modelo de segmentación entrenado con datos no descritos, puede fallar en categorías de imagen poco representadas.
- Riesgo de artefactos en bordes finos (pelo, tejidos transparentes) no evaluado en la información disponible.
- La licencia MIT permite uso comercial, pero la model card remite a las notas de licencias y datos de Lucida en GitHub, que conviene revisar antes de un despliegue en producción.
- No apto para tareas de texto, razonamiento ni generación; su alcance se limita a segmentación y matting de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/needle-tools/Lucida-webgpu
- Modelo base: https://huggingface.co/tomohisa/lucida-web/tree/bd9d4aaa0c372a399f2c03c74252b1f22e56d9f1
- Repositorio Lucida (egeorcun): https://github.com/egeorcun/lucida
- Notas de datasets y licencias de Lucida: https://github.com/egeorcun/lucida#datasets--licensing
- Licencia MIT del repositorio: ./LICENSE (referenciada en la model card)
