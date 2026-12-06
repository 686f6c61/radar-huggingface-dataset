# kywood/pieceplay-m2m100

## Resumen

PiecePlay M2M100 es una conversión optimizada del modelo de traducción `facebook/m2m100_418M` de Meta AI, publicada por el usuario kywood para su uso en la aplicación Android PiecePlay. El modelo original es un transformer encoder-decoder multilingüe de 418 millones de parámetros, diseñado para traducción automática entre 100 idiomas. Esta versión concreta se ha adaptado para ejecución local en dispositivos móviles mediante cuantización de 4 bits y exportación a ONNX, eliminando la dependencia de servidores externos.

El cambio principal respecto al modelo base es la poda del vocabulario compartido, que pasa de 128.104 a 54.676 tokens, conservando únicamente los necesarios para inglés como entrada y diez idiomas de salida: coreano, indonesio, vietnamita, español, portugués, hindi, tailandés, japonés y chino. Esta reducción, junto con la cuantización de pesos a 4 bits y la fusión de los dos decodificadores en uno solo, permite que el modelo ocupe aproximadamente 0,2 GB en disco y se ejecute en un teléfono móvil.

El modelo es relevante para desarrolladores que necesitan traducción multilingüe en el dispositivo, sin conexión a internet y con requisitos de hardware mínimos. La licencia MIT del modelo base se mantiene, lo que facilita su integración en aplicaciones comerciales. Todo el procesamiento se realiza localmente, lo que elimina preocupaciones sobre privacidad y latencia de red.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100) |
| Parámetros totales | 418 millones (modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | 4 bits (MatMulNBits y GatherBlockQuantized, bloque 128, simétrico) |
| Idiomas soportados | en, ko, id, vi, es, pt, hi, th, ja, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (con archivos binarios auxiliares para embeddings cuantizados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo M2M100 de Meta AI, un transformer encoder-decoder con atención multi-cabeza estándar, diseñado específicamente para traducción multilingüe many-to-many. El modelo original fue entrenado con datos de traducción de múltiples pares de idiomas y utiliza un vocabulario compartido entre todos los idiomas. En esta conversión, el vocabulario se ha reducido de 128.104 a 54.676 tokens, seleccionando los tokens utilizados por inglés como entrada y los diez idiomas de salida, según conteos derivados del corpus público OPUS OpenSubtitles v2018 (primeras 1,4 millones de líneas por idioma).

La innovación técnica principal de esta versión es la exportación a ONNX mediante Optimum con la tarea `text2text-generation-with-past` y opset 17. Los dos decodificadores del modelo original se fusionan en un único archivo `decoder_merged.onnx`. Los pesos se cuantizan a 4 bits usando las operaciones contribuidas de ONNX Runtime MatMulNBits y GatherBlockQuantized, lo que requiere ONNX Runtime 1.23 o superior. Además, el embedding compartido se almacena una sola vez en formato cuantizado (`shared_embed_q4.bin` y `shared_embed_q4_scales.bin`) y se reutiliza en el encoder, el decoder y la capa de salida, reduciendo aún más el tamaño. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Traducción automática multilingüe: inglés como idioma de entrada y diez idiomas de salida (coreano, indonesio, vietnamita, español, portugués, hindi, tailandés, japonés y chino).
- Traducción many-to-many entre los idiomas soportados, aunque la poda del vocabulario está optimizada para entrada en inglés.
- Generación de texto secuencia a secuencia con decodificación greedy.
- Ejecución local en dispositivos móviles mediante ONNX Runtime, sin necesidad de conexión a red.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a los diez idiomas listados; no se garantiza soporte para otros idiomas del modelo base original.

## Casos de uso

- Traducción de subtítulos en una aplicación Android: el modelo se integra en la app PiecePlay para traducir subtítulos generados por IA directamente en el teléfono, sin enviar datos a un servidor, gracias a su tamaño reducido (0,2 GB) y su capacidad de ejecución local con ONNX Runtime.
- Traducción offline en dispositivos con recursos limitados: al estar cuantizado a 4 bits y ocupar menos de 1 GB en memoria, puede ejecutarse en teléfonos de gama media sin GPU dedicada, ofreciendo traducción entre inglés y los diez idiomas soportados.
- Procesamiento de contenido audiovisual en tiempo real: la baja latencia de la inferencia local permite traducir subtítulos mientras se reproduce el vídeo, sin depender de servicios en la nube.
- Aplicaciones de privacidad sensible: al no requerir conexión, es adecuado para entornos donde los datos no pueden salir del dispositivo, como traducción de documentos personales o comunicaciones confidenciales.
- Integración en pipelines de traducción por lotes: el formato ONNX permite ejecutar el modelo en servidores con ONNX Runtime para traducir grandes volúmenes de texto entre inglés y los diez idiomas soportados, con un consumo de recursos moderado.
- Prototipado rápido de sistemas de traducción: la licencia MIT y el tamaño compacto facilitan la experimentación y el despliegue en entornos de desarrollo con recursos limitados, sin necesidad de infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una prueba cualitativa: en 10 frases de inglés a coreano comparadas con el modelo original en fp32, 5 de 10 fueron idénticas y la similitud de caracteres fue de 0,926, con diferencias principalmente en terminaciones de frase y orden de palabras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 0,2 GB, lo que sugiere un consumo de memoria muy bajo, adecuado para dispositivos móviles.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU de teléfonos Android mediante ONNX Runtime.
- Cabe en GPU consumer: sí, por su tamaño reducido (0,2 GB), cabe en cualquier GPU consumer e incluso en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime 1.23 o superior (requerido por las operaciones contribuidas MatMulNBits y GatherBlockQuantized). No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PiecePlay M2M100 (este) | 418M (base) | No disponible | 10 (en + 10 salida) | MIT | ONNX 4-bit |
| facebook/m2m100_418M | 418M | No disponible | 100 | MIT | PyTorch |
| facebook/m2m100_1.2B | 1,2B | No disponible | 100 | MIT | PyTorch |
| Helsinki-NLP/opus-mt-en-es | ~77M | No disponible | 1 par | CC-BY-4.0 | PyTorch |

La comparativa se limita a modelos de la misma familia o categoría de traducción. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario podado reduce el soporte a diez idiomas de salida y entrada en inglés; no se garantiza un rendimiento adecuado para otros idiomas del modelo base.
- La prueba de calidad es muy limitada (10 frases, solo inglés-coreano), por lo que el rendimiento en otros pares de idiomas es incierto.
- Riesgo de alucinación y errores de traducción inherentes a los modelos de traducción automática, especialmente en dominios especializados o textos ambiguos.
- La cuantización a 4 bits puede introducir degradación adicional en la calidad de traducción respecto al modelo original en fp32.
- La licencia MIT permite uso comercial, pero se recomienda verificar las licencias de los datos de entrenamiento originales (OPUS OpenSubtitles) si se utiliza en producción.
- Requiere ONNX Runtime 1.23 o superior, lo que puede limitar la compatibilidad con entornos más antiguos.
- No se proporcionan datos sobre sesgos conocidos, pero al derivar del modelo M2M100, puede heredar sesgos presentes en los datos de entrenamiento originales.

## Enlaces

- [Hugging Face: kywood/pieceplay-m2m100](https://huggingface.co/kywood/pieceplay-m2m100)
- [Modelo base: facebook/m2m100_418M](https://huggingface.co/facebook/m2m100_418M)
- [Repositorio PiecePlay (scripts de conversión en `program/tools/m2m100`)](https://github.com/kywood/pieceplay) (enlace inferido de la model card, no confirmado)
- [Corpus OPUS OpenSubtitles v2018](https://opus.nlpl.eu/OpenSubtitles-v2018.php) (mencionado como fuente para el conteo de tokens)
