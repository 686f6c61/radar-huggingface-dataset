# Kelsey1217/LTX-Video-2B-0.9.8-distilled-T2V-I2V-NPU-BFP16

## Resumen

LTX-Video 2B 0.9.8 distilled para NPU es una conversión de los pesos del modelo de generación de vídeo LTX-Video de Lightricks, empaquetada por Kelsey1217 para ejecutarse en la unidad de procesamiento neuronal (NPU) de los PC con AMD Ryzen AI mediante el runtime VigenFlow. El paquete cubre tanto text-to-video (T2V) como image-to-video (I2V), e incluye los 92 tensores del codificador VAE necesarios para convertir una imagen de entrada en el primer fotograma del vídeo. No es un modelo nuevo: es una distribución de pesos en formato BFP16 (8 bits) optimizada para aceleradores NPU.

El modelo subyacente es un transformer de difusión de aproximadamente 2.000 millones de parámetros (el repositorio declara 19.991.198.828 parámetros totales en safetensors, cifra que incluye todos los componentes empaquetados: denoiser, VAE, upscaler y codificador de texto T5-XXL). Genera clips de hasta 121 fotogramas (4 segundos a 30 fps) con resoluciones múltiplo de 32 por lado, como 1216 × 704, y en una Ryzen AI 9 HX 370 tarda del orden de 70-73 segundos por clip. La relevancia actual está en que permite inferencia local de vídeo generativo en hardware de consumo x86 con NPU, sin GPU dedicada.

La licencia es la LTXV Open Weights License 0.X de Lightricks, con restricciones específicas para uso comercial por parte de entidades con ingresos anuales iguales o superiores a 10 millones de dólares, que requieren un acuerdo aparte. El codificador T5 y su tokenizador son Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion multi-escala (denoiser) con VAE y upscaler espacial; codificador de texto T5-XXL |
| Parametros totales | 19.991.198.828 (todo el paquete en safetensors); el denoiser LTX-Video es de ~2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; sin ventana de contexto de texto) |
| Tipos de cuantizacion | BFP16 (8 bits) para NPU; pesos BF16 en origen; T5 con 168 pesos lineales en BFP |
| Idiomas soportados | no disponible (prompts en lenguaje natural; sin lista oficial) |
| Licencia | ltxv-open-weights-0.x (LTXV Open Weights License 0.X); T5 en Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,6 GiB / ~20,0 GB), con manifiesto y SHA256SUMS |

## Arquitectura y entrenamiento

El paquete contiene el denoiser de difusión de LTX-Video, un transformer que se comparte entre las dos pasadas del modelo multi-escala, junto con un VAE de 224 tensores BF16 (132 de decodificador y 92 de codificador), un upscaler espacial latente y estadísticas latentes por canal. El codificador de texto es T5-XXL en BF16, del que se extraen 168 pesos lineales en BFP para la NPU. La conversión a BFP16 de 8 bits es la innovación práctica del repositorio: reduce el coste de memoria y cómputo para que el modelo quepa y corra en la NPU de un Ryzen AI.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos pertenecen al modelo original de Lightricks y no se reproducen aquí. El paquete incluye `prepare_manifest.json` con los commits de origen, los digests SHA-256 de los checkpoints fuente y la lista de ficheros, lo que permite verificar la procedencia. Los pesos provienen de la revisión `8984fa2` de Lightricks/LTX-Video y del componente T5 de FLUX.1-schnell.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con prompts descriptivos en lenguaje natural.
- Generación de vídeo a partir de una imagen (image-to-video): la imagen se recorta al centro según la relación de aspecto del vídeo y se usa como primer fotograma.
- Salida de hasta 121 fotogramas (4 s a 30 fps) con resoluciones múltiplo de 32 por lado (por ejemplo, 1216 × 704).
- Acepta imágenes de entrada de cualquier tamaño.
- Ejecución local en NPU de AMD Ryzen AI mediante VigenFlow.
- No se documentan tool calling, function calling, razonamiento multi-paso, modo thinking ni capacidades de audio en la información disponible.

## Casos de uso

- Prototipado de vídeo generativo en portátiles con Ryzen AI: un desarrollador puede generar clips de 4 s a 1216 × 704 en unos 70 s sin GPU dedicada, útil para iterar prompts y estilos antes de escalar a hardware mayor.
- Animación de imágenes fijas para marketing: a partir de una foto de producto se genera un clip corto con movimiento, usando la ruta image-to-video y el recorte automático al formato de vídeo.
- Creación de contenido para redes sociales: clips de 4 s a 30 fps con resolución 1216 × 704 encajan en formatos de vídeo corto y se generan localmente sin subir material a la nube.
- Previsualización de storyboards: convertir bocetos o frames clave en animáticas rápidas para validar una secuencia antes de producirla.
- Demos y pruebas de concepto en ferias o entornos sin conectividad: al correr en NPU local, no depende de servicios externos ni de una GPU.
- Investigación sobre difusión de vídeo en aceleradores NPU: el paquete BFP16 y el manifiesto con digests permiten reproducir y comparar la calidad frente a la versión BF16 en GPU.
- Automatización de material de archivo: generar variaciones de una imagen base (por ejemplo, un paisaje) para rellenar huecos en edición, con control por prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es empírico: un clip de 1216 × 704, 4 s a 30 fps, tarda aproximadamente 73 s en image-to-video y 70 s en text-to-video sobre una Ryzen AI 9 HX 370.

## Requisitos de hardware

- NPU de AMD Ryzen AI (probado en Ryzen AI 9 HX 370); el runtime es VigenFlow, que aporta el worker y los programas de NPU.
- Espacio en disco: unos 20,0 GB (18,6 GiB) para los cuatro shards; se descomprimen en `all_model_weights/ltx_video_2B/`.
- Memoria: no se especifica el consumo de RAM/NPU en la información disponible.
- No se documenta soporte para GPU NVIDIA, CUDA, vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es exclusivamente VigenFlow sobre NPU.
- Latencia estimada: ~70-73 s por clip de 4 s a 1216 × 704 en Ryzen AI 9 HX 370.
- Para desempaquetar sin el descargador de VigenFlow se necesita Python 3 con `numpy` y `safetensors`, y verificar con `sha256sum -c SHA256SUMS`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| LTX-Video 2B 0.9.8 distilled NPU BFP16 (este) | ~2B denoiser (paquete ~20B en safetensors) | Vídeo hasta 121 frames, 4 s a 30 fps | LTXV Open Weights 0.X | Hugging Face, vía VigenFlow |
| Lightricks/LTX-Video (original) | ~2B | Igual que el anterior | LTXV Open Weights 0.X | Hugging Face |
| Kelsey1217/LTX-Video-2B-0.9.8-distilled-NPU-BFP16 (T2V) | ~2B | Solo text-to-video | LTXV Open Weights 0.X | Hugging Face |

La comparación con modelos de vídeo de mayor tamaño o de otros proveedores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de pesos, no un modelo entrenado desde cero; hereda sesgos y limitaciones del LTX-Video original, que no se detallan en la información disponible.
- Riesgo de alucinación visual y de incoherencias temporales inherente a los modelos de difusión de vídeo; no se documentan métricas de fidelidad.
- Duración máxima de 4 s (121 frames a 30 fps) y resolución limitada a múltiplos de 32; no apto para vídeo largo sin concatenación externa.
- Dependencia fuerte de VigenFlow y de la NPU de AMD Ryzen AI; sin soporte documentado para GPU NVIDIA u otros runtimes.
- La licencia LTXV Open Weights 0.X incluye restricciones del párrafo 4 y del Anexo A; los redistribuidores deben propagarlas, entregar la licencia, mantener la atribución e identificar modificaciones.
- Uso comercial por entidades con ingresos anuales de 10 millones de dólares o más requiere acuerdo separado con Lightricks.
- El paquete contiene solo pesos; el worker y los programas de NPU los aporta la release de VigenFlow, por lo que no es autónomo.
- Idiomas soportados no documentados; los prompts de ejemplo están en inglés.

## Enlaces

- Hugging Face: https://huggingface.co/Kelsey1217/LTX-Video-2B-0.9.8-distilled-T2V-I2V-NPU-BFP16
- Paquete T2V relacionado: https://huggingface.co/Kelsey1217/LTX-Video-2B-0.9.8-distilled-NPU-BFP16
- VigenFlow en GitHub: https://github.com/jia1217/vigenflow
- README de VigenFlow: https://github.com/jia1217/vigenflow#readme
- Modelo base Lightricks/LTX-Video (revisión empaquetada): https://huggingface.co/Lightricks/LTX-Video/tree/8984fa25007f376c1a299016d0957a37a2f797bb
- Componente T5 de FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell/tree/741f7c3ce8b383c54771c7003378a50191e9efe9/text_encoder_2
