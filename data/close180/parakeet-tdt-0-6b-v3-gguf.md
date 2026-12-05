# Close180/parakeet-tdt-0.6b-v3-gguf

## Resumen

`Close180/parakeet-tdt-0.6b-v3-gguf` es una conversión al formato GGUF con cuantización Q8_0 del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, desarrollado originalmente por NVIDIA. El autor de esta copia, Close180, la publica para su uso dentro de la aplicación de escritorio Close180 Desktop. No hay reentrenamiento ni modificación de los pesos más allá de la conversión de formato y la cuantización.

El modelo resuelve la transcripción de voz a texto en 25 idiomas europeos, con 627.052.166 parámetros y una arquitectura basada en el esquema TDT (Token-and-Duration Transducer) de NVIDIA, una variante de los transductores RNN que predice conjuntamente tokens y duraciones para acelerar la decodificación. Su relevancia actual radica en que permite desplegar un ASR multilingüe de calidad en entornos locales mediante GGUF, lo que facilita su integración en aplicaciones de escritorio y pipelines sin depender de servicios en la nube.

La ficha se centra en la información disponible en la model card y en los metadatos del repositorio. Los datos sobre entrenamiento, benchmarks y requisitos de hardware del modelo original no están incluidos en la información proporcionada y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), según el modelo base nvidia/parakeet-tdt-0.6b-v3 |
| Parametros totales | 627.052.166 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (única incluida en este repositorio) |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (archivo `parakeet-tdt-0.6b-v3-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un transductor TDT (Token-and-Duration Transducer) de NVIDIA, una familia de arquitecturas de ASR que combina un encoder de audio con un predictor y un joint network, y que predice simultáneamente tokens y duraciones para reducir el número de pasos de decodificación. El repositorio indica que esta copia conserva los pesos originales convertidos a GGUF y cuantizados a Q8_0, sin reentrenamiento ni ajuste fino posterior.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones adicionales del modelo original. El hash SHA-256 del archivo GGUF es `5859f77944efcd8eafa23a6350731960b2b55b2203df51f319665c807d802cc7`.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) en 25 idiomas europeos.
- Transcripción multilingüe con cobertura de lenguas germánicas, eslavas, románicas, bálticas, ugrofinesas y griego.
- Inferencia local mediante el formato GGUF, orientada a aplicaciones de escritorio.
- Integración prevista en la aplicación Close180 Desktop.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio en texto en 25 idiomas, adecuado para herramientas de productividad que necesitan funcionar sin conexión.
- Subtitulado de vídeo multilingüe: permite generar subtítulos en lenguas europeas a partir de pistas de audio, con la ventaja de ejecutarse en local.
- Dictado por voz en aplicaciones de escritorio: su formato GGUF y su tamaño de 0,6B parámetros lo hacen manejable para integrarse en apps nativas como Close180 Desktop.
- Atención al cliente con transcripción de llamadas: permite convertir conversaciones telefónicas en texto para su análisis posterior o para alimentar sistemas de QA.
- Archivado y búsqueda de contenido audiovisual: transcripción masiva de grabaciones para indexación y búsqueda por texto en archivos de audio.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en cualquiera de los 25 idiomas soportados.
- Investigación lingüística: análisis de corpus orales multilingües con un modelo único que cubre un amplio conjunto de lenguas europeas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,7 GB, lo que sugiere que la cuantización Q8_0 es compacta, pero no se confirma el consumo real en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del archivo (0,7 GB) es compatible con GPUs de consumo en términos de almacenamiento, pero no se documenta el soporte.
- Opciones de despliegue: el formato GGUF es compatible con runtimes de inferencia GGUF, aunque la model card no especifica qué motores concretos (llama.cpp, Ollama u otros) soportan esta arquitectura TDT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo base `nvidia/parakeet-tdt-0.6b-v3` es la alternativa directa en formato safetensors, mientras que esta copia GGUF Q8_0 está pensada para despliegue local en la aplicación Close180 Desktop. Otras alternativas de ASR multilingüe no están documentadas en la información disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo original ni de esta conversión.
- Riesgo de alucinación en transcripciones: no se aportan métricas de fiabilidad ni tasas de error (WER) en la información disponible.
- Solo se incluye la cuantización Q8_0; no hay variantes Q4, Q5 u otras que permitan reducir más el tamaño.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar la autoría original de NVIDIA y la conversión de Close180.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no cuenta con validación comunitaria.
- No se especifican los motores de inferencia compatibles con esta arquitectura TDT en formato GGUF, lo que puede limitar su adopción fuera de la aplicación Close180 Desktop.
- No se documentan limitaciones de contexto ni de idioma más allá de la lista de 25 lenguas soportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Close180/parakeet-tdt-0.6b-v3-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
