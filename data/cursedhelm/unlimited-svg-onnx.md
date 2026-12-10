# cursedhelm/unlimited-svg-onnx

## Resumen

Unlimited-SVG es un modelo de conversion de imagen a SVG desarrollado originalmente por Baidu, construido sobre la arquitectura de DeepSeek-OCR. Con 3,3 mil millones de parametros totales en una configuracion MoE (mixture of experts) con aproximadamente 0,5 mil millones de parametros activos por token, el modelo transforma imagenes raster (logos, diagramas, graficos, fotografias) en codigo SVG vectorial. La version aqui descrita es una conversion a ONNX realizada por el usuario cursedhelm, optimizada para ejecutarse integramente en el navegador mediante onnxruntime-web y WebGPU.

La relevancia de esta conversion radica en su naturaleza browser-ready: elimina la dependencia de infraestructura de servidor GPU, permitiendo vectorizacion de imagenes en el cliente. El repositorio pesa 2,9 GB e incluye un codificador visual (SAM ViT-B combinado con CLIP-L) y un decodificador MoE cuantizado a int4/int8. La licencia MIT facilita su integracion en productos comerciales.

El modelo base emplea la arquitectura DeepSeek-V2 como decodificador, con atencion de tipo GroupQueryAttention y capas MoE con 64 expertos y seleccion top-6. El contexto es de 32.768 tokens, suficiente para generar SVG complejos de forma autoregresiva. Esta ficha se centra en la conversion ONNX, pero describe tambien las capacidades heredadas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V2) con codificador visual SAM ViT-B + CLIP-L |
| Parametros totales | 3,3 mil millones (modelo base) |
| Parametros activos | Aproximadamente 0,5 mil millones por token (MoE top-6 de 64 expertos) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | int4 (bloque 32, expertos MoE), int8 (atencion, capa densa, expertos compartidos, lm_head), fp16 (codificador visual con Cast a fp32) |
| Idiomas soportados | No disponible (la salida es codigo SVG, no texto natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (vision_encoder_f16w.onnx, decoder_q4f16.onnx con ficheros .onnx_data externos) |

## Arquitectura y entrenamiento

La conversion ONNX mantiene la estructura del modelo original: un codificador visual que procesa imagenes de 2048x2048 pixeles en formato RGBA y produce 1057 embeddings de 1280 dimensiones, seguido de un decodificador de lenguaje basado en DeepSeek-V2. El codificador combina SAM ViT-B (para atencion global con 16384 tokens procesados en slabs de query) y CLIP-L, con proyeccion lineal a 2048. Las interpolaciones de embeddings posicionales estan precalculadas para la entrada fija de 2048, y el sesgo de posicion relativa descompuesto evita materializar un tensor de 13 GB.

El decodificador emplea operadores especializados en ONNX: MatMulNBits para capas int8, QMoE para los 64 expertos con SwiGLU intercalado y cuantizacion int4 con busqueda MSE por bloque, GroupQueryAttention con RoPE fusionado (theta 10000, rotate-half) y SimplifiedLayerNormalization. El modelo conserva KV cache para generacion autoregresiva. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La precision reportada es alta: 191/200 coincidencias top-1 con PyTorch fp32 en teacher-forcing, y las conversiones greedy completas renderizan igual que la salida bf16 original.

## Capacidades

- Conversion de imagen a SVG: transforma logos, diagramas, graficos y fotografias en codigo SVG vectorial.
- Generacion autoregresiva de codigo: produce SVG token a token hasta la etiqueta de cierre `` o EOS.
- Procesamiento de imagenes de alta resolucion: entrada fija de 2048x2048 con padding gestionado internamente.
- Ejecucion en navegador: inferencia completa en onnxruntime-web con WebGPU, sin servidor.
- Decodificacion configurable: greedy (temperatura 0) recomendada para logos, diagramas y graficos; muestreo a 0,6 para fotografias.
- Soporte de KV cache: permite generacion eficiente de secuencias largas dentro del contexto de 32.768 tokens.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso.
- No dispone de capacidades multilingues de texto natural; la salida es codigo SVG.
- No dispone de modo thinking, vision adicional ni audio.

## Casos de uso

- Vectorizacion de logos en herramientas de diseno web: el modelo convierte un logo raster en SVG editable directamente en el navegador, eliminando la necesidad de subir la imagen a un servidor y reduciendo la latencia percibida por el usuario.
- Generacion de diagramas tecnicos en documentacion: a partir de capturas de diagramas de flujo o arquitectura, el modelo produce SVG escalable que puede insertarse en paginas web o wikis internas con decodificacion greedy para maxima fidelidad.
- Conversion de graficos estadisticos a formato vectorial: graficos de barras, lineas o sectores capturados como imagen se transforman en SVG que mantiene la estructura visual, util para publicaciones y presentaciones.
- Integracion en aplicaciones de edicion vectorial: la app Vectorizer de aderpy ya lo utiliza; desarrolladores pueden embeberlo en editores SVG online que permitan al usuario importar una imagen y obtener trazos editables sin backend.
- Procesamiento por lotes en el cliente: con 40-53 tokens por segundo en una RTX 4090 bajo Chrome y WebGPU, es viable vectorizar decenas de imagenes pequenas en una sesion de navegador para catalogos o inventarios visuales.
- Prototipado rapido de assets para desarrollo frontend: un desarrollador puede convertir iconos o ilustraciones a SVG directamente en su entorno local sin depender de APIs externas, agilizando la iteracion de diseno.
- Educacion y demostraciones tecnicas: al ejecutarse integramente en el navegador, sirve para talleres o demos donde no se permite enviar datos a servidores externos.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Coincidencia top-1 teacher-forced (logo, 200 tokens) vs PyTorch fp32 | 191/200 |
| Coincidencia top-1 con cuantizacion todo-int8 | 200/200 |
| Coincidencia top-1 con cuantizacion todo-int4 | 184/200 |
| Similitud coseno del codificador visual vs PyTorch fp32 | 0,999999 |
| Similitud coseno con computo fp16 en WebGPU | 0,855 (deriva inaceptable) |
| Tiempo de codificador en RTX 4090 (Chrome, WebGPU) | Aproximadamente 1,2 s |
| Tiempo de prefill | Menos de 1 s |
| Velocidad de decodificacion | 40-53 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es un LLM de proposito general sino un modelo especializado de imagen a SVG.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo pesa 2,9 GB; el codificador ocupa 801 MiB y el decodificador 1,93 GiB. En ejecucion con KV cache y activaciones, se estima un uso de VRAM en el rango de 3-5 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: RTX 4090 (mediciones oficiales de velocidad), asi como GPUs con soporte WebGPU en Chrome. Para servidor, A100 o H100 si se ejecuta via onnxruntime con CUDA en lugar de WebGPU.
- Cabe en GPU de consumo: si, en GPUs con al menos 4-6 GB de VRAM efectiva y soporte WebGPU (por ejemplo, RTX 3060 en adelante). No se especifican requisitos para GPUs integradas.
- Opciones de despliegue: onnxruntime-web con WebGPU (objetivo principal), onnxruntime nativo con CUDA o CPU, y potencialmente transformers.js segun los tags del repositorio.
- Latencia y throughput: en RTX 4090 bajo Chrome con WebGPU, codificador aproximadamente 1,2 s, prefill menos de 1 s y decodificacion de 40-53 tokens/s. No se dispone de datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| cursedhelm/unlimited-svg-onnx (este) | 3,3 B (0,5 B activos) | 32.768 | Imagen a SVG, ONNX WebGPU | MIT | Si (onnxruntime-web) |
| baidu/Unlimited-SVG | 3,3 B (0,5 B activos) | 32.768 | Imagen a SVG, PyTorch | MIT | No (requiere servidor GPU) |
| DeepSeek-OCR | No disponible en la informacion | No disponible | OCR multimodal base | No disponible | No disponible |

La comparativa con alternativas especializadas en vectorizacion (como potrace, VTracer o AutoTrace) no esta disponible en la informacion proporcionada, aunque conviene senalar que estos ultimos son algoritmos deterministas de trazado, no modelos neuronales, y no se benefician de comprension semantica de la imagen.

## Limitaciones y advertencias

- Modelo especializado: no es un LLM de proposito general; no responde a preguntas, no genera texto libre ni codigo fuera del formato SVG.
- Prompt fijo: la entrada debe seguir el formato `<image> SVG:` con los 1060 ids exactos; no admite instrucciones adicionales ni personalizacion del prompt.
- Resolucion de entrada fija: la imagen debe ajustarse al esquema de padding de 2048x2048 con fondo gris 127; imagenes con transparencias mal gestionadas pueden degradar la salida.
- Riesgo de alucinacion visual: como modelo generativo, puede inventar trazos o simplificar en exceso detalles finos, especialmente en fotografias.
- Deriva numerica en fp16: el computo fp16 nativo en WebGPU produce una similitud coseno de 0,855, inaceptable; la conversion usa fp16 en almacenamiento con Cast a fp32 para evitarlo, lo que limita optimizaciones adicionales.
- Dependencia de WebGPU: el rendimiento optimo requiere un navegador con soporte WebGPU estable (Chrome en la actualidad); en otros navegadores la ejecucion puede ser mas lenta o no funcionar.
- Idiomas: no aplica texto natural; la salida SVG puede contener texto embebido pero no se documenta soporte multilingue.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor de la conversion no ofrece garantias sobre el modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion por parte de la comunidad; la validacion se limita a las pruebas del autor.
- Fecha de creacion futura (2026-12-10): el repositorio presenta metadatos anomalos en la fecha, lo que puede indicar un error de registro o una publicacion programada; conviene verificar la integridad de los ficheros antes de usarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cursedhelm/unlimited-svg-onnx
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Scripts de conversion: `utils/svg/` en el repositorio aderpy (no se proporciona URL directa en la informacion disponible)
- Aplicacion Vectorizer de aderpy: no disponible URL en la informacion proporcionada
