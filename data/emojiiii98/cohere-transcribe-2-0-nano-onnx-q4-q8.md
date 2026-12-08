# emojiiii98/cohere-transcribe-2.0-nano-onnx-q4-q8

## Resumen

Cohere Transcribe 2.0 Nano ONNX Q4/Q8 es una exportación cuantizada del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario emojiiii98. Se trata de una conversión a formato ONNX pensada específicamente para inferencia en navegador mediante ONNX Runtime Web con el backend WebGPU, con lo que el modelo puede ejecutarse del lado del cliente sin necesidad de servidores de transcripción.

La distribución combina dos esquemas de cuantización: pesos INT8 por canal para las convoluciones, el embedding compartido de tokens y la proyección de salida, y pesos Q4 originales para las multiplicaciones matriciales, conservando las escalas en FP32. El conjunto de seis ficheros de grafo ONNX y pesos externos suma 301,47 MB, a los que se añaden unos 2 MB de configuración, tokenizer y ficheros de frontend.

El modelo base lo desarrolla Cohere Labs bajo licencia Apache 2.0 y esta exportación se deriva de la conversión a ONNX realizada por whisperian y de la exportación directa publicada por melser. Es relevante para desarrolladores que necesitan transcripción de voz privada, de baja latencia y sin coste de infraestructura, aunque el repositorio no incluye información sobre el tamaño del modelo base, su arquitectura interna ni sus datos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR con encoder, decoder autorregresivo y caché de atención cruzada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 por canal (convoluciones, embedding de tokens y proyección de salida) y Q4 (pesos de matmul), escalas en FP32 |
| Idiomas soportados | no disponible en la model card; la validación cubre mandarín, inglés, japonés, coreano y un conjunto FLEURS de 11 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (seis grafos con ficheros `.onnx_data` externos), más `manifest.json`, `model_io.json`, `processor_config.json` y `frontend.f32` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de su naturaleza de ASR y del flujo de inferencia: un grafo `encoder_model`, un `cache_init_model` que inicializa la caché de atención cruzada y un `decoder_model` que decodifica token a token arrastrando la caché de autoatención. Esta separación en tres grafos (seis ficheros en total contando pesos externos) es típica de las exportaciones ONNX de modelos encoder-decoder con caché KV, optimizadas para ejecución incremental en el navegador.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO ni innovaciones técnicas del modelo original. La aportación de esta publicación es exclusivamente la receta de cuantización y exportación: INT8 por canal en las convoluciones y en las capas de embedding/proyección, manteniendo los pesos Q4 y las escalas FP32 en las matmuls, lo que reduce el peso total a 301,47 MB sin requerir recalibración completa del grafo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) sobre audio mono a 16 kHz.
- Decodificación autorregresiva con caché de atención cruzada y de autoatención, token a token.
- Ejecución en navegador mediante ONNX Runtime Web y WebGPU, sin backend remoto.
- Soporte multilingüe según los prompts de idioma listados en `manifest.json`; la validación reportada cubre mandarín, inglés, japonés, coreano y 11 idiomas de FLEURS.
- Decodificación greedy verbatim con idioma conocido.
- No produce alineamiento por palabra ni marcas de tiempo.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción privada en el navegador: el modelo procesa el audio localmente con WebGPU, de modo que el contenido de las grabaciones no sale del dispositivo del usuario; adecuado para aplicaciones de dictado o notas de voz con requisitos de privacidad.
- Subtitulado de reuniones en herramientas web: integrado en una aplicación de videoconferencia, transcribe el audio en tiempo real o por segmentos, aunque sin marcas de tiempo habrá que gestionar la sincronización en la capa de aplicación.
- Asistentes de voz en aplicaciones web progresivas: al pesar 301,47 MB, puede cargarse bajo demanda y mantenerse en caché del navegador para sesiones repetidas sin infraestructura de servidores.
- Accesibilidad en webs educativas: transcripción de clases o materiales audiovisuales para usuarios con discapacidad auditiva, ejecutándose en el cliente y evitando subir contenido sensible a terceros.
- Procesamiento por lotes en el borde: despliegue en entornos con conectividad limitada o con restricciones de envío de datos a la nube, usando el mismo artefacto ONNX en navegador o en otros runtimes compatibles.
- Prototipado y demos de ASR multilingüe: la inclusión de prompts de idioma en `manifest.json` y de 11 idiomas validados en FLEURS permite evaluar rápidamente la calidad en distintos idiomas antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

Resultados de validación reportados en la model card, sobre Chromium WebGPU con una NVIDIA GeForce RTX 4090, decodificación greedy verbatim con idioma conocido y comparación con transcripciones humanas en 60 clips de habla leída:

| Subconjunto | Métrica | Resultado |
|---|---|---|
| AISHELL-1 test, 16 hablantes de mandarín | CER | 6,59 % (17/258) |
| LibriSpeech test-clean, 16 hablantes de inglés | WER | 2,23 % (8/359) |
| FLEURS de Cohere, 11 idiomas | WER | 9,97 % (72/722) |
| FLEURS de Cohere, mandarín, japonés y coreano | CER | 15,68 % (61/389) |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- Peso total del artefacto: 301,47 MB de grafos ONNX y pesos externos, más unos 2 MB de configuración, tokenizer y frontend.
- Inferencia en navegador: requiere un navegador con soporte de WebGPU (validado en Chromium) y suficiente memoria de GPU para cargar los seis ficheros; no se especifica el consumo exacto de VRAM.
- GPU de validación: NVIDIA GeForce RTX 4090. No se documenta el comportamiento en GPUs de gama media o integradas.
- Despliegue: ONNX Runtime Web con WebGPU; el formato ONNX también permite otros runtimes compatibles, aunque no se han validado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño del artefacto | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emojiiii98/cohere-transcribe-2.0-nano-onnx-q4-q8 | ONNX Q4/INT8 | 301,47 MB | no disponible | Apache 2.0 | Hugging Face |
| whisperian/cohere-transcribe-2.0-nano-onnx | ONNX | no disponible | no disponible | Apache 2.0 (según modelo base) | Hugging Face |
| melser/cohere-transcribe-2.0-nano-onnx | ONNX | no disponible | no disponible | Apache 2.0 (según modelo base) | Hugging Face |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La exportación no genera alineamiento por palabra ni marcas de tiempo; cualquier funcionalidad de subtitulado sincronizado debe resolverse en la capa de aplicación.
- Los resultados de validación proceden de solo 60 clips de habla leída, con decodificación greedy y idioma conocido; el rendimiento en habla espontánea, ruido de fondo o cambio de idioma no está caracterizado.
- El CER del 15,68 % en mandarín, japonés y coreano es notablemente superior al WER en inglés, lo que sugiere un rendimiento desigual entre idiomas.
- No se documentan sesgos del modelo base ni tasas de alucinación en la model card; en ASR, las alucinaciones se manifiestan como texto insertado en segmentos de silencio o ruido.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `LICENSE` y `NOTICE.md` para confirmar la atribución de las conversiones intermedias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado evaluaciones independientes de esta cuantización.
- El rendimiento en navegadores distintos de Chromium y en GPUs sin WebGPU no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emojiiii98/cohere-transcribe-2.0-nano-onnx-q4-q8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión de whisperian: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
- Exportación directa de melser: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx/tree/8b08c53298bcb9277bd25bdc16f86126a27a9449
