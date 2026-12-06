# diarizeapp/ben2-matting-onnx

## Resumen

BEN2 Foreground Video Matting ONNX es una exportación a formato ONNX del modelo Bilateral Edge-preserving Network (BEN2), orientada a la eliminación de fondos y a la generación de mattes alfa de alta precisión en imágenes y vídeo. El repositorio está mantenido por el ecosistema diarizeapp, que lo distribuye como artefacto canónico para evitar roturas de dependencias por enlaces 404 en pipelines de producción.

El modelo resuelve el problema del matting de primer plano (foreground matting): separar un sujeto del fondo generando una máscara alfa con bordes preservados, algo crítico en edición de vídeo, videollamadas con fondo virtual o generación de assets con transparencia. Frente a una simple segmentación binaria, el matting produce valores alfa continuos que permiten composiciones realistas sobre nuevos fondos.

La relevancia actual del repositorio reside en su empaquetado para despliegue heterogéneo: incluye un artefacto ONNX en fp16 (201,8 MiB) con ejecución soportada en CUDA, DirectML, CPU con SIMD y NPU Hexagon HTP de Snapdragon X Elite, además de una política de auto-selección de precisión según el hardware disponible. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bilateral Edge-preserving Network (BEN2); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (artefacto publicado); la política de enrutado menciona fp8_e4m3fn, int8_qdq, int4_w4a16_nbits y variantes QNN w4a16/w8a16 para NPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ben2.fp16.onnx, monolítico); pesos FP32 legacy eliminados |
| Tamano del repositorio | 0,6 GB |
| Tamano del artefacto principal | 201,8 MiB (fp16) |
| Pipeline declarado | image-text-to-image |
| Libreria | ben2 |

## Arquitectura y entrenamiento

La model card describe BEN2 como una Bilateral Edge-preserving Network, es decir, una red diseñada para preservar bordes bilaterales en la estimación del matte alfa. No se proporcionan detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se empleó ajuste fino con preferencias humanas. Tampoco se documenta la innovación arquitectónica concreta más allá de la denominación de la red.

Lo que sí está documentado es el proceso de exportación y cuantización. El repositorio publica un único artefacto monolítico en fp16 con una similitud coseno de 0,999784 frente a los pesos FP32 originales y una relación señal-ruido de 33,65 dB, lo que indica una degradación numérica muy baja tras la conversión. Los pesos FP32 legacy han sido retirados del repositorio. La política de auto-selección de hardware prefiere fp8_e4m3fn en GPUs NVIDIA Ada/Blackwell con TensorRT, int8_qdq o int4_w4a16_nbits en Turing/Ampere, y binarios EPContext precompilados para la NPU Hexagon.

## Capacidades

- Generación de mattes alfa de primer plano con preservación de bordes, apta para composición sobre nuevos fondos.
- Eliminación de fondo en imágenes y en vídeo (el nombre del modelo indica matting de vídeo).
- Segmentación de matte alfanumérico, según la descripción de la model card.
- Ejecución acelerada por hardware en CUDA, DirectML, CPU x86_64/ARM NEON y NPU Hexagon HTP con formas estáticas fijas (por ejemplo, 1024x1024).
- Despliegue mediante ONNX Runtime con Execution Providers estándar.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Fondos virtuales en videollamadas: el modelo genera un matte alfa continuo por fotograma que permite sustituir el fondo del interlocutor conservando el detalle del pelo y los bordes, con inferencia en tiempo real sobre GPU o NPU.
- Edición y postproducción de vídeo: extracción de la máscara del sujeto para componer sobre nuevas secuencias, aprovechando el soporte de matting de vídeo y la preservación de bordes bilaterales.
- Generación de assets con transparencia: producción de PNG con canal alfa para catálogos de producto o material de marketing, ejecutando el artefacto fp16 en CPU o DirectML sin necesidad de GPU dedicada.
- Automatización de pipelines de e-commerce: procesado por lotes de imágenes de producto para eliminar fondos de forma homogénea, integrándose vía ONNX Runtime en servicios backend.
- Aplicaciones móviles y de escritorio en ARM: uso del artefacto con formas estáticas en la NPU Hexagon de Snapdragon X Elite para eliminar fondos en local con bajo consumo energético.
- Preprocesado para otros modelos de visión: generación de máscaras alfa que alimentan etapas posteriores de composición, reiluminación o aumento de datos en entrenamiento.
- Herramientas de creación de contenido en navegador o escritorio: distribución del ONNX de 201,8 MiB como dependencia estable dentro de una aplicación, evitando roturas por enlaces caídos gracias al mantenimiento del repositorio canónico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de fidelidad de la cuantización: coseno de 0,999784 y SNR de 33,65 dB frente a FP32 para el artefacto fp16.

## Requisitos de hardware

- VRAM estimada: el artefacto fp16 ocupa 201,8 MiB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, sumando memoria para activaciones.
- GPU recomendadas: NVIDIA con SM >= 7.5 (Turing o superior) para fp16 vía CUDA o TensorRT; Ada/Blackwell para fp8; cualquier GPU compatible con DirectML en Windows.
- GPU consumer: sí, cabe en GTX 16xx, RTX 20xx, RTX 30xx, RTX 40xx y equivalentes AMD vía DirectML.
- CPU: soporte universal x86_64 y ARM NEON mediante ONNX Runtime.
- NPU: Qualcomm Hexagon HTP en Snapdragon X Elite, con formas estáticas fijas (por ejemplo, 1024x1024) y binarios EPContext precompilados.
- Opciones de despliegue: ONNX Runtime con CUDAExecutionProvider, DmlExecutionProvider, TensorrtExecutionProvider, CPUExecutionProvider y el EP de QNN para Hexagon.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de matting que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo de segmentación visual puede comportarse peor en sujetos, tonos de piel, ropa o fondos poco representados en su dataset de entrenamiento, que no se detalla.
- Riesgo de artefactos en el matte (halos, bordes duros o pérdida de detalle fino como pelo o transparencias) en escenas complejas; no hay métricas publicadas de calidad sobre datasets de referencia.
- La NPU Hexagon requiere formas estáticas fijas, lo que limita la resolución dinámica en ese backend.
- El pipeline declarado (image-text-to-image) no se corresponde con la naturaleza real del modelo, que es de matting; conviene no asumir capacidades generativas a partir de esa etiqueta.
- No se especifican idiomas soportados ni capacidades de texto; no debe usarse como modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y conservación del aviso de licencia; no se documentan restricciones adicionales.
- El repositorio tiene un único artefacto publicado y pocas descargas (77), por lo que la validación comunitaria es escasa; conviene verificar el SHA-256 del archivo antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/diarizeapp/ben2-matting-onnx
- Repositorio del mantenedor: https://github.com/benzy/diarize
