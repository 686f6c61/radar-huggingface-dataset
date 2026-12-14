# multimodal-vision-ai/Wang-OvisOCR3-DocTags-0.8B-v2-ONNX

## Resumen

MVAI-DocTags-WC-0.8B-v2.0 es un modelo de vision-lenguaje especializado en el analisis estructurado de documentos de una sola pagina, distribuido en formato ONNX para su ejecucion en el navegador mediante Transformers.js y WebGPU. Lo publica el usuario multimodal-vision-ai y deriva del modelo OvisOCR3, del que hereda la arquitectura Qwen3.5 con un checkpoint de origen de 857.245.760 parametros. Su funcion concreta es transformar una imagen RGB de una pagina en texto DocTags, coordenadas de maquetacion y marcado de tablas en formato OTSL.

El modelo resuelve el problema del parsing documental en entornos cliente: en lugar de enviar documentos a un servidor, permite extraer estructura (titulos, parrafos, tablas, posiciones) directamente en el navegador. Esto es relevante para aplicaciones que necesitan privacidad, baja latencia o procesamiento offline, y para demos educativas como el DocTags Learning Center de MVAI.

La relevancia actual viene de su empaquetado: es una version ONNX optimizada para WebGPU con codificador visual en FP32 y decodificador en FP16, con una descarga inicial de unos 2,52 GB. No obstante, el repositorio no incluye pesos BF16 originales, datos de entrenamiento ni resultados de benchmarks publicos, y su validacion se limita a una prueba de ejecucion con una imagen sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje basado en Qwen3.5 (derivado de OvisOCR3) |
| Parametros totales | 857.245.760 (checkpoint de origen) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (maximo de generacion de 16.384 tokens) |
| Tipos de cuantizacion | FP32 en codificador visual; FP16 en features de imagen, embeddings y decodificador |
| Idiomas soportados | zh, en |
| Licencia | no disponible (se indica que aplican las licencias del modelo upstream y del runtime) |
| Formato de pesos | ONNX (con datos externos del decodificador divididos en tres fragmentos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo vision-lenguaje con un codificador visual que procesa imagenes RGB de una pagina y un decodificador de lenguaje basado en Qwen3.5 que genera la secuencia DocTags. La salida combina texto estructurado, coordenadas de region (layout) y marcado OTSL para tablas. La entrada admite imagenes de entre 65.536 y 2.073.600 pixeles de area.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones de decodificacion mas alla de la configuracion de inferencia: decodificacion greedy, penalizacion de repeticion de 1,02, maximo de 16.384 tokens generados y tokens de fin de secuencia con IDs 248044 o 248046. El prompt de instruccion es fijo (`Convert this page to docling.`) y el modo thinking esta desactivado. El repositorio no incluye pesos BF16 originales ni datos de entrenamiento.

## Capacidades

- Conversion de imagenes de documentos de una pagina a texto estructurado en formato DocTags.
- Extraccion de coordenadas de maquetacion (layout) para cada region detectada.
- Reconocimiento y marcado de tablas en formato OTSL.
- OCR en chino e ingles.
- Generacion conversacional siguiendo la plantilla de chat incluida.
- Ejecucion en navegador con WebGPU y shader-f16 mediante Transformers.js 4.4.0-next.0 y ONNX Runtime Web 1.31.1.
- Decodificacion greedy con control de repeticion y limite de 16.384 tokens.
- No se documenta soporte de tool calling, agentes, audio ni vision multi-imagen.

## Casos de uso

- Digitalizacion de facturas y recibos en el navegador: el modelo procesa una imagen de ticket y devuelve texto y coordenadas, util para demos de extraccion sin enviar datos a un servidor.
- Extraccion de tablas en aplicaciones web: el marcado OTSL permite reconstruir tablas de documentos escaneados directamente en el cliente.
- Procesamiento de documentos con privacidad: al ejecutarse en WebGPU local, los documentos no salen del dispositivo del usuario.
- Demo educativa de parsing documental: integrado en el DocTags Learning Center de MVAI para mostrar el flujo imagen-a-estructura.
- Preprocesado en pipelines de RAG: convertir paginas escaneadas a DocTags antes de indexar contenido en sistemas de recuperacion.
- Herramientas de accesibilidad: generar descripciones estructuradas y orden de lectura de documentos para lectores de pantalla.
- Prototipado rapido sin infraestructura: al no requerir GPU servidor, permite validar ideas de OCR estructurado en un portatil con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es una prueba de ejecucion en Chrome 150 con una NVIDIA GeForce RTX 5060 Laptop GPU sobre una imagen sintetica de ticket de dos lineas, ejecutada dos veces con salida DocTags identica; esta prueba solo verifica el flujo de ejecucion, no la calidad del contenido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la descarga inicial es de aproximadamente 2,52 GB y el repositorio ocupa 2,5 GB.
- GPU recomendadas: se ha validado en una NVIDIA GeForce RTX 5060 Laptop GPU; se requiere un navegador con soporte de WebGPU y shader-f16 (por ejemplo, Chrome 150).
- Cabe en GPU de consumo: si, segun la validacion con RTX 5060 Laptop; no se documentan pruebas en otras GPU.
- Opciones de despliegue: Transformers.js 4.4.0-next.0 con ONNX Runtime Web 1.31.1 en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el modelo deriva de OvisOCR3 y comparte familia con Qwen3.5, pero no se han publicado metricas que permitan una comparacion rigurosa con alternativas de OCR documental.

| Modelo | Parametros | Contexto | Licencia | Formato | Despliegue |
|---|---|---|---|---|---|
| MVAI-DocTags-WC-0.8B-v2.0 | 857.245.760 | no disponible | no disponible | ONNX | Navegador (Transformers.js/WebGPU) |
| OvisOCR3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de OCR documental | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de posibles errores en tablas densas, escaneos de baja calidad, escritura manual y documentos largos, tanto en contenido como en localizacion.
- La validacion es minima (una imagen sintetica, dos ejecuciones) y no mide calidad real de OCR.
- Solo soporta chino e ingles; no se documenta castellano.
- Procesa una unica pagina por inferencia; no esta pensado para documentos multipagina.
- Requiere navegador con WebGPU y shader-f16; la compatibilidad fuera de Chrome 150 y RTX 5060 no esta verificada.
- La licencia no esta disponible, por lo que el uso comercial queda sujeto a las condiciones del modelo upstream y del runtime, que no se detallan.
- El repositorio no incluye pesos BF16 ni datos de entrenamiento, lo que limita la reproducibilidad y el ajuste fino.
- Riesgo de alucinacion en la generacion de texto estructurado no cuantificado; se recomienda verificar la imagen original y el cierre de etiquetas antes de usar la salida en produccion.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/multimodal-vision-ai/Wang-OvisOCR3-DocTags-0.8B-v2-ONNX
- Registro de validacion de componentes: validation/component_validation.json (dentro del repositorio)
- Transformers.js: no disponible en la informacion proporcionada
- ONNX Runtime Web: no disponible en la informacion proporcionada
