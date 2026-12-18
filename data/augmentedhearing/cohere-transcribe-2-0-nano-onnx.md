# AugmentedHearing/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario AugmentedHearing. Se trata de un modelo encoder-decoder con atención cruzada, orientado a transcripción de voz en 14 idiomas, y este repositorio ofrece una versión cuantizada a 8 bits en pesos para su despliegue con ONNX Runtime sin necesidad de PyTorch en producción.

La relevancia de esta ficha radica en que el paquete incluye el pipeline completo en ONNX: preprocesador de audio (log-mel de NeMo), encoder con head de detección de límites de palabra y decoder autorregresivo con caché explícita de clave/valor. Con un tamaño de repositorio de 0,7 GB y licencia Apache 2.0, es una opción ligera para integrar transcripción multilingüe en aplicaciones locales, edge o servidores sin GPU dedicada.

El modelo base fue desarrollado por Cohere Labs; esta conversión no modifica los pesos más allá de la cuantización weight-only a 8 bits y mantiene la misma salida en los 28 clips de prueba del repositorio original, según indica la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atención cruzada (cross-attention) y head de límites de palabra |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del encoder; frames de 10 ms) |
| Tipos de cuantización | Pesos en int8 (weight-only, bloques de 32, simétrico, accuracy level 4); activaciones en float32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17): `preprocessor.onnx`, `encoder.int8.onnx`, `decoder.int8.onnx`, `vocab.txt` |

## Arquitectura y entrenamiento

La conversión mantiene la arquitectura del modelo base de Cohere Labs: un encoder que procesa características log-mel de NeMo (128 dimensiones, ventana de 16 kHz, frames de 10 ms) y produce las claves y valores de atención cruzada, junto con logits de un head de límites de palabra (`word_starts`). El decoder es autorregresivo de un paso sobre una caché explícita de clave/valor (`past_k`, `past_v`), con vocabulario de 16 384 tokens.

El prompt de decodificación utiliza tokens especiales como `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, `<|verbatim|>` y `<|unklang|>` (o un token de idioma concreto), seguido de decodificación greedy hasta `<|endoftext|>`. La conversión se realizó con `torch.onnx` (opset 17) y cuantización weight-only a 8 bits mediante `MatMulNBitsQuantizer` de ONNX Runtime (bloques de 32, simétrico, accuracy level 4). No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni técnicas de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Transcripción automática de voz (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Detección de límites de palabra mediante el head `word_starts` (logits por frame de 10 ms), útil para alineación temporal y segmentación.
- Control de idioma mediante token explícito o modo `<|unklang|>` para detección automática.
- Modos de puntuación y capitalización (`<|pnc|>`) y transcripción literal (`<|verbatim|>`).
- Decodificación greedy con caché KV explícita, adecuada para inferencia por pasos.
- Ejecución en ONNX Runtime (probado con la versión 1.28.2) sin dependencia de PyTorch.
- No se mencionan capacidades de traducción, diarización de hablantes ni tool calling en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones de escritorio: el pipeline ONNX completo (preprocesador, encoder y decoder) puede ejecutarse localmente con ONNX Runtime, sin GPU dedicada, gracias a los pesos int8 y al tamaño de 0,7 GB del repositorio.
- Subtitulado y generación de transcripciones con marcas temporales: el head `word_starts` proporciona logits de límites de palabra por frame de 10 ms, lo que permite alinear el texto con el audio para generar subtítulos sincronizados.
- Atención al cliente multilingüe: con soporte para 14 idiomas y modo `<|unklang|>` para detección automática, el modelo puede transcribir llamadas o mensajes de voz de usuarios en distintos idiomas sin configurar el idioma manualmente.
- Procesamiento por lotes en servidores sin GPU: al estar en ONNX con cuantización int8, puede desplegarse en CPUs con ONNX Runtime, reduciendo costes de infraestructura frente a modelos en float32 con PyTorch.
- Integración en aplicaciones móviles o edge: el formato ONNX y el tamaño reducido permiten empaquetar el modelo en apps nativas o dispositivos con recursos limitados para dictado y búsqueda por voz.
- Accesibilidad y documentación de audio: transcripción de contenido audiovisual en archivos, podcasts o clases grabadas, con soporte de modo literal (`<|verbatim|>`) para preservar el texto tal como se pronuncia.
- Pipelines de análisis de audio en investigación: la separación en módulos ONNX (preprocesador, encoder, decoder) facilita la inspección de características intermedias (log-mel, `cross_k`/`cross_v`, `word_starts`) para experimentos de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que, en los 28 clips de prueba del repositorio original, la versión ONNX int8 decodifica los mismos tokens que el modelo float32 de transformers.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio ocupa 0,7 GB; con pesos int8 y activaciones float32, la huella en memoria es inferior a 1 GB en la mayoría de configuraciones, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible; al ser un modelo pequeño en ONNX, puede ejecutarse en GPUs consumer (RTX 3060, RTX 4090) y en CPU.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,7 GB) y la cuantización int8.
- Opciones de despliegue: ONNX Runtime (versión probada 1.28.2); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinación del modelo base; deben consultarse en la ficha de CohereLabs/cohere-transcribe-2.0-nano.
- El modelo está orientado exclusivamente a ASR; no se documentan capacidades de traducción, diarización ni comprensión de audio no verbal.
- La cuantización int8 weight-only puede introducir pequeñas diferencias numéricas frente al modelo float32, aunque la model card afirma paridad de tokens en los 28 clips de prueba.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de Cohere Labs.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que su validación comunitaria es limitada.
- No se especifica la longitud máxima de audio soportada ni el comportamiento en audios largos o con múltiples hablantes.
- El decoder requiere gestionar manualmente la caché KV y el prompt de tokens especiales; no se ofrece un wrapper de alto nivel en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AugmentedHearing/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revisión del modelo base referenciada: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
