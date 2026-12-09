# hsilvosa/feishengmt-ONNX

## Resumen

feishengmt-ONNX es la exportación cuantizada a ONNX del modelo de traducción hsilvosa/feishengmt, un ajuste fino de tencent/Hy-MT2-1.8B orientado a la traducción de narrativa china de los géneros wuxia y xianxia. El paquete está pensado para ejecutarse íntegramente en el navegador mediante transformers.js y onnxruntime-web con aceleración WebGPU, sin necesidad de servidor ni backend de inferencia dedicado. La versión 2.0 del export emplea cuantización q4f16 (pesos int4, activaciones fp16) con un tamaño de pesos de 932,83 MB, un 13,2 % menos que la versión heredada v1.2.

El modelo base deriva de la arquitectura Hunyuan v1 dense, con 1.800 millones de parámetros, y está especializado en pares de traducción con el chino como origen o destino, cubriendo además inglés, francés, portugués, español, indonesio, japonés y coreano. La relevancia actual del paquete radica en que demuestra un flujo de despliegue de traducción neuronal de calidad en el cliente, con descarga inferior a 1 GB y ejecución en GPU del navegador, lo que habilita aplicaciones de lectura y traducción de novelas web sin infraestructura de servidor.

La ficha se centra en el artefacto ONNX publicado, aunque recoge las especificaciones del modelo base cuando la model card las referencia. Los detalles completos de entrenamiento, benchmarks y limitaciones se remiten a la model card del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Hunyuan v1 dense), exportado a ONNX |
| Parametros totales | 1.800 millones (modelo base Hy-MT2-1.8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en el export v2.0 (tablas RoPE recortadas a [8192, 64]); el modelo base declara una ventana mayor, no detallada en la informacion disponible |
| Tipos de cuantizacion | q4f16 (int4 con block_size=128, algo_config=k_quant, MatMulNBits asimétrico con zero-points); versiones heredadas con block_size=32 simétrico |
| Idiomas soportados | zh, en, fr, pt, es, id, ja, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model_q4f16.onnx + model_q4f16.onnx_data), tokenizer PreTrainedTokenizerFast con chat_template embebido |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan v1, con 1.800 millones de parámetros, ajustado por hsilvosa a partir de tencent/Hy-MT2-1.8B para traducción de narrativa wuxia y xianxia. La model card del export no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esa información se remite a la model card del modelo principal. El pipeline declarado es translation, con el chino como eje central y siete idiomas de destino u origen adicionales.

La innovación técnica relevante está en el proceso de exportación, no en el entrenamiento. El artefacto se genera con onnxruntime_genai.models.builder usando el perfil int4 y el backend webgpu, con cuantización asimétrica k_quant de block_size 128 y zero-points. Las tablas de caché RoPE se recortan de [262144, 64] a [8192, 64], un ahorro de 65,01 MB bit-exacto para contextos de hasta 8k tokens. La caché KV tiene dimensión de cabeza estática de 128 con 128 tensores de entrada y salida en fp16, y el grafo principal ocupa 0,39 MB con 518 tensores externos y cero referencias faltantes. La verificación incluyó paridad de esquema con v1.2 (67 entradas, 65 salidas, 16 operadores ONNX), decodificación greedy con onnxruntime 1.32.0 y una prueba end-to-end en WebGPU dentro del motor del navegador de feishengmt.com con los idiomas en y es y el glosario v2, sin errores de shader.

## Capacidades

- Traducción de texto entre chino e inglés, francés, portugués, español, indonesio, japonés y coreano, con el chino como idioma pivote habitual.
- Traducción especializada en narrativa wuxia y xianxia, con glosario de términos propios del género (por ejemplo, la conversión de 三个时辰 a six hours en el glosario v2).
- Procesamiento de párrafos completos de hasta aproximadamente 400 caracteres chinos por ventana, conservando las comillas originales.
- Generación de texto condicionada por plantilla de chat embebida en el tokenizer, con roles de usuario y asistente.
- Decodificación greedy determinista (do_sample desactivado) adecuada para traducción reproducible.
- Ejecución en navegador con WebGPU y soporte de shader-f16, sin backend remoto.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Lectura de novelas web chinas en el navegador: el modelo traduce párrafos de hasta 400 caracteres por ventana dentro de una extensión o lector web, con descarga de 932,83 MB y ejecución local en WebGPU, lo que evita enviar el texto a un servidor.
- Traducción de fan fiction y ficción serializada: el ajuste específico sobre wuxia y xianxia y el glosario v2 permiten mantener terminología consistente de cultivo, rangos y técnicas a lo largo de capítulos.
- Aplicaciones de traducción offline-first: al empaquetarse como ONNX con transformers.js, puede integrarse en una PWA que funcione tras la primera descarga y sin conexión posterior.
- Localización de guiones y subtítulos de dramas chinos: la ventana de 8k tokens del export permite procesar bloques de diálogo amplios en una sola pasada con decodificación greedy para resultados estables.
- Herramientas de estudio de idiomas: traducción zh→es o zh→en de textos literarios con contexto suficiente para resolver referencias entre frases, ejecutada en el propio dispositivo del estudiante.
- Prototipado rápido de pipelines de traducción: al no requerir GPU dedicada ni servidor, sirve para validar flujos de traducción multilingüe en demos y pruebas de concepto antes de escalar a un despliegue con vLLM o TGI sobre el modelo base.
- Traducción de documentación técnica y comunitaria entre chino e inglés: el par zh↔en es el mejor soportado según la model card, que recomienda este export para descargas pequeñas en ese par.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este export ONNX. La model card indica que la suite completa de seis pruebas COMET se midió sobre bf16 y GGUF del modelo base, no dentro del navegador, y remite a la model card de hsilvosa/feishengmt para los resultados. No se reproduce ninguna cifra para no inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos q4f16 ocupan 932,83 MB; con caché KV fp16 de cabeza 128 y contexto de hasta 8k tokens, el consumo total se sitúa en el entorno de 1,2 a 1,5 GB, aunque no se dispone de una medición oficial en la información proporcionada.
- GPU recomendadas: cualquier GPU con soporte de WebGPU y shader-f16 en el navegador; en servidor, el modelo base en bf16 requiere del orden de 4 GB de VRAM y encaja en A100, H100, L40S o RTX 4090.
- GPU de consumo: sí cabe en GPU de consumo recientes con WebGPU (por ejemplo, series RTX 30 y 40, Apple Silicon y GPUs integradas compatibles), al ser un modelo de 1.800 millones en int4.
- Opciones de despliegue: transformers.js con onnxruntime-web y device webgpu para navegador; para el modelo base, vLLM, TGI, llama.cpp u Ollama con los formatos correspondientes.
- Latencia y throughput: no disponibles. La model card solo confirma traducción end-to-end en vivo en WebGPU con onnxruntime-web 1.31.0-dev y cero errores de shader, sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| feishengmt-ONNX (v2.0) | 1,8 B | 8.192 tokens en el export | Apache-2.0 | Hugging Face, transformers.js/WebGPU | Especializado en wuxia y xianxia; pesos q4f16 de 932,83 MB |
| hsilvosa/feishengmt-v2-1.2B-ONNX | 1,2 B | no disponible | Apache-2.0 | Hugging Face, transformers.js/WebGPU | Descarga de 614,61 MB, un 42,8 % menor que v1.2; recomendado para zh→en |
| tencent/Hy-MT2-1.8B | 1,8 B | no disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste de género ni export de navegador |
| hsilvosa/feishengmt (modelo base) | 1,8 B | no disponible | Apache-2.0 | Hugging Face | Pesos completos en bf16 y GGUF; referencia para benchmarks COMET |

## Limitaciones y advertencias

- El export está recortado a 8.192 tokens de contexto mediante el slicing de las tablas RoPE; para contextos mayores debe usarse el modelo base sin recortar.
- La ventana práctica recomendada es de aproximadamente 400 caracteres chinos por párrafo, lo que limita la traducción de documentos largos en una sola llamada.
- Es un ajuste fino no oficial de Hy-MT2 y no está respaldado por Tencent, según declara el propio autor.
- Requiere un navegador con WebGPU y soporte de shader-f16; los entornos sin WebGPU no pueden ejecutar este artefacto.
- Los benchmarks COMET no se midieron dentro del navegador, por lo que el rendimiento real en WebGPU puede diferir del reportado en bf16 y GGUF.
- Riesgo de alucinación y de desviación terminológica en géneros distintos de wuxia y xianxia, para los que el ajuste no está especializado.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; deben asumirse los del modelo base y validarse en producción.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso NOTICE y la atribución a Hy-MT2 de Tencent.
- El rendimiento en pares distintos de zh↔en no está cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/feishengmt-ONNX
- Modelo base del ajuste: https://huggingface.co/hsilvosa/feishengmt
- Export ligero para zh→en: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-ONNX
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Aplicación web del autor: https://feishengmt.com
- Etiqueta de la versión actual: https://huggingface.co/hsilvosa/feishengmt-ONNX/tree/v2.0
- Etiqueta heredada v1.2 con glosario v2: https://huggingface.co/hsilvosa/feishengmt-ONNX/tree/v1.2-glossary-v2
