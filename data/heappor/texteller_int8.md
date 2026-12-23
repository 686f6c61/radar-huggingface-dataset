# HeaPPor/TexTeller_int8

## Resumen

TexTeller int8 es una exportación a ONNX con cuantización dinámica INT8 del modelo OleehyO/TexTeller, un sistema de reconocimiento óptico de fórmulas matemáticas (math-OCR) que convierte imágenes de ecuaciones en código LaTeX. El modelo original pertenece a OleehyO y esta variante cuantizada ha sido publicada por HeaPPor para su uso en la aplicación Android de KJ Labs AI, orientada a reconocimiento de fórmulas en dispositivo (on-device).

La arquitectura sigue un esquema encoder-decoder: un encoder de tipo ViT que procesa la imagen y un decoder de estilo RoBERTa con caché KV que genera la secuencia LaTeX token a token. El repositorio ocupa 0,4 GB e incluye dos ficheros ONNX cuantizados (encoder de ~89 MB y decoder fusionado de ~279 MB) más un vocabulario BPE de 15.000 tokens. Su relevancia radica en ofrecer inferencia local ligera en dispositivos móviles sin necesidad de GPU ni conexión a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (ViT encoder + decoder estilo RoBERTa con KV cache) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamica (QInt8, per-channel, MatMul/Gemm) en formato ONNX |
| Idiomas soportados | no disponible (la salida es codigo LaTeX) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged.onnx`) + `tokens.json` |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder para image-to-text. El encoder es un Vision Transformer (ViT) que recibe la imagen preprocesada a 448×448 en escala de grises y produce representaciones visuales. El decoder es de estilo RoBERTa y genera la secuencia LaTeX autoregresivamente utilizando caché KV. La exportación se realizó con `optimum-cli export onnx --task image-to-text-with-past`, cuantizando por separado `decoder_model` y `decoder_with_past_model` con `onnxruntime.quantization.quantize_dynamic` y fusionándolos después con `optimum.onnx.merge_decoders`.

No se ha realizado reentrenamiento: los pesos derivan íntegramente del modelo original OleehyO/TexTeller. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento óptico de fórmulas matemáticas: convierte imágenes de ecuaciones en código LaTeX.
- Pipeline image-to-text con preprocesado específico (escala de grises, recorte de bordes blancos, redimensionado y normalización).
- Generación autoregresiva con caché KV para acelerar la decodificación.
- Ejecución en dispositivo mediante ONNX Runtime, sin dependencia de GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general ni multilingüismo más allá de la salida LaTeX.

## Casos de uso

- Digitalización de apuntes matemáticos en móvil: la aplicación integra el modelo para capturar una foto de una fórmula escrita a mano o impresa y obtener el LaTeX correspondiente sin conexión, gracias a su tamaño reducido (~0,4 GB) y formato ONNX.
- Edición de documentos científicos: conversión de recortes de papers a LaTeX editable para su inclusión en manuscritos o wikis técnicas.
- Accesibilidad educativa: transcripción de material matemático impreso a texto estructurado para lectores de pantalla o plataformas de aprendizaje.
- Creación de bancos de ejercicios: extracción masiva de fórmulas de libros o exámenes escaneados para construir bases de datos de problemas.
- Integración en pipelines de OCR documental: combinación con OCR de texto general para reconstruir documentos técnicos completos con ecuaciones correctamente codificadas.
- Aplicaciones offline en campo: uso en entornos sin conectividad donde se requiere reconocimiento de fórmulas en tiempo real sobre dispositivos de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en inferencia, dado el tamaño de los ficheros cuantizados (~89 MB encoder + ~279 MB decoder).
- GPU recomendadas: no requiere GPU; está diseñado para CPU y ejecución on-device en Android mediante ONNX Runtime.
- Cabe en cualquier GPU consumer y en dispositivos móviles de gama media.
- Opciones de despliegue: ONNX Runtime (incluido en Android), con soporte de ejecución en CPU y aceleración opcional por NNAPI o GPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| TexTeller int8 (este) | no disponible | no disponible | Math-OCR a LaTeX | Apache 2.0 | ONNX INT8 |
| OleehyO/TexTeller (original) | no disponible | no disponible | Math-OCR a LaTeX | Apache 2.0 | safetensors (no confirmado) |
| Otros modelos math-OCR | no disponible | no disponible | Math-OCR a LaTeX | no disponible | no disponible |

La única comparación directa disponible es con el modelo base OleehyO/TexTeller, del que esta variante deriva por cuantización y exportación a ONNX. No se dispone de datos de parámetros, contexto ni rendimiento para establecer comparativas cuantitativas con alternativas.

## Limitaciones y advertencias

- Al ser una cuantización dinámica INT8 sin reentrenamiento, puede producirse una degradación de precisión frente al modelo original, especialmente en fórmulas complejas o ambiguas.
- Riesgo de alucinación en la generación de LaTeX cuando la imagen es borrosa, tiene baja resolución o contiene símbolos poco frecuentes.
- El preprocesado es estricto (escala de grises, recorte de bordes, redimensionado a 448×448 con normalización específica); desviarse de él degrada la calidad de la salida.
- La gestión manual de la caché KV del encoder en el decoder fusionado es un requisito de inferencia; un uso incorrecto produce resultados erróneos.
- Licencia Apache 2.0 permite uso comercial, pero los derechos del modelo original pertenecen a sus autores.
- No se documentan idiomas soportados ni limitaciones de contexto; la salida es exclusivamente LaTeX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/HeaPPor/TexTeller_int8
- Modelo base: https://huggingface.co/OleehyO/TexTeller
