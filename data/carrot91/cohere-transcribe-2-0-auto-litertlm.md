# carrot91/cohere-transcribe-2.0-auto-litertlm

## Resumen

Cohere Transcribe 2.0 auto es una conversión a LiteRT-LM y MediaPipe de los modelos de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0 (2B parámetros) y CohereLabs/cohere-transcribe-2.0-nano (450M parámetros), realizada por el usuario carrot91. El repositorio empaqueta cada variante en un único archivo `.litertlm` listo para el runtime de transcripción de LiteRT-LM y el componente `AudioTranscriber` de MediaPipe, con detección automática de idioma en la propia decodificación (el prompt del decodificador termina en `<|unklang|>`).

El modelo resuelve la transcripción de voz en local, sin conexión y sobre CPU, con puntuación y detección automática entre los 14 idiomas soportados por los modelos originales. Cada archivo cubre los 14 idiomas, por lo que no hace falta cargar un modelo distinto por idioma. La variante de 2B se cuantiza a 4 bits (pesos channelwise int4, activaciones float32) y ocupa 1,09 GB; la nano se cuantiza a 8 bits y ocupa 451 MB.

Es relevante porque demuestra que un ASR multilingüe de calidad puede ejecutarse en dispositivos de consumo y en el borde con un único archivo portable, a velocidades de 3,6 a 8,4 veces el tiempo real en CPU, manteniendo tasas de error competitivas en inglés, japonés y vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de reconocimiento automático del habla (ASR) basado en transformer, exportado a TFLite y empaquetado como LiteRT-LM; front end log-mel NeMo |
| Parametros totales | 2B (variante `cohere-transcribe-2.0-auto-int4`) y 450M (variante `cohere-transcribe-2.0-nano-auto-int8`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos por transcripción |
| Tipos de cuantizacion | 2B: `dynamic_wi4_afp32` (pesos int4 channelwise, activaciones float32, cómputo entero); nano: `dynamic_wi8_afp32` (8 bits) |
| Idiomas soportados | 14: en, ja, vi, ar, de, el, es, fr, it, ko, nl, pl, pt, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe); el flujo de conversión genera un `.tflite` intermedio |

## Arquitectura y entrenamiento

La ficha corresponde a una conversión y cuantización de los modelos originales de CohereLabs, no a un entrenamiento nuevo. El proceso parte de los `model.safetensors` de `CohereLabs/cohere-transcribe-2.0` (revisión `e7a14c47621a0b2f905fe22e42f601ac0e218201`) y de `CohereLabs/cohere-transcribe-2.0-nano` (revisión `d99838e261282b5198596c33d7a106ca66230ff0`), y usa el conversor `hf-to-litertlm` (commit `1cf1c308078921d092ca67ad8dc9e3ecbbef1baa`), la misma ruta que produjo `litert-community/cohere-transcribe-2.0` para inglés. El script `asr/export_cohere_asr_v2.py` con `--language auto` genera el `.tflite` en float32.

La cuantización del 2B emplea la receta `dynamic_wi4_afp32` del AI Edge Quantizer mediante `quantize_model` de litert-torch 0.9.4, mientras que la nano usa la receta `dynamic_wi8_afp32` de la ruta original. El empaquetado final lo realiza `asr/pack_speech2text.py` (litert-lm-builder 0.19.0), que integra el `.tflite`, el `tokenizer.json` del modelo fuente y los metadatos Speech2Text: front end log-mel NeMo, prompt `▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|unklang|>` y token de parada `<|endoftext|>`. El prompt incluye `<|pnc|>` (puntuación) y `<|verbatim|>`, y termina en `<|unklang|>` para activar la detección automática de idioma. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los modelos fuente.

## Capacidades

- Transcripción de voz a texto con puntuación automática (`<|pnc|>`) y modo verbatim (`<|verbatim|>`).
- Detección automática de idioma entre 14 idiomas: inglés, japonés, vietnamita, árabe, alemán, griego, español, francés, italiano, coreano, neerlandés, polaco, portugués y chino.
- Procesamiento en ventanas de audio de 30 segundos por llamada de transcripción.
- Ejecución en local sobre CPU mediante MediaPipe `AudioTranscriber` o el runtime speech-to-text de LiteRT-LM.
- Un único archivo `.litertlm` sirve para los 14 idiomas, sin selección manual de idioma.
- No se exportan las cabezas de timestamps del modelo fuente, por lo que no hay marcas de tiempo por palabra.
- No dispone de tool calling, modo de razonamiento ni capacidades de visión o audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en dispositivos de consumo: el archivo de 451 MB (nano, 8 bits) cabe en memoria de un portátil o móvil y transcribe en CPU a 7,5–8,4 veces el tiempo real, suficiente para procesar grabaciones largas por ventanas de 30 segundos.
- Subtitulado y transcripción de contenido multilingüe: con detección automática entre 14 idiomas y un solo archivo, se puede transcribir audio en inglés, japonés, español o vietnamita sin configurar el idioma, útil en plataformas de vídeo o podcasts con audiencia internacional.
- Asistentes de voz sin conexión en el borde: al ejecutarse sobre LiteRT-LM y MediaPipe en CPU, el modelo permite dictado y comandos de voz en aplicaciones móviles o embebidas sin enviar audio a la nube, reduciendo latencia y cumpliendo requisitos de privacidad.
- Atención al cliente telefónica o por voz: la variante 2B, con 6,09 % de WER en inglés y 2,94 % de CER en japonés en FLEURS, es adecuada para transcribir llamadas o mensajes de voz antes de pasarlos a un sistema de análisis o a un LLM de respuesta.
- Archivado y búsqueda de audio en archivos corporativos: la transcripción con puntuación y detección de idioma permite indexar grabaciones históricas en 14 idiomas y hacerlas buscables por texto, procesando en local lotes de audio a 3,6–4,0 veces el tiempo real con el modelo 2B.
- Accesibilidad en tiempo real: integrado en aplicaciones de subtitulado en directo, la nano a 7,5–8,4 veces el tiempo real ofrece margen para transcribir flujos de audio continuos por ventanas de 30 segundos en hardware sin GPU.
- Evaluación y prototipado de pipelines ASR: el repositorio incluye dos puntos de operación (2B int4 y nano int8) con métricas medidas, lo que facilita comparar precisión frente a velocidad antes de elegir variante para producción.

## Benchmarks y rendimiento

Mediciones realizadas con MediaPipe 1.2.0 `AudioTranscriber` (Python) sobre la CPU de un AMD Ryzen 9 9900X (Linux), el 2026-12-20, con 40 frases distintas por idioma de los conjuntos de test de FLEURS (en_us, ja_jp, vi_vn), una llamada `transcribe` por clip y idioma detectado por el modelo. Las tasas de error se calcularon tras una normalización simple (NFKC, minúsculas, puntuación eliminada; japonés puntuado por carácter), más estricta que la de Cohere, por lo que las filas deben compararse entre sí y no con cifras publicadas.

| Archivo | Tamano | Memoria pico | Velocidad (x tiempo real) | en WER | ja CER | vi WER |
|---|---|---|---|---|---|---|
| `cohere-transcribe-2.0-auto-int4` (2B, 4 bits) | 1,09 GB | 2,6 GB | 3,6–4,0 | 6,09 % | 2,94 % | 3,42 % |
| 2B, 8 bits (misma ruta, no en este repo) | 2,15 GB | 4,8 GB | 3,7–3,8 | 6,56 % | 3,04 % | 3,08 % |
| `cohere-transcribe-2.0-nano-auto-int8` (nano, 8 bits) | 451 MB | 1,5 GB | 7,5–8,4 | 7,03 % | 4,56 % | 5,14 % |

Con 40 clips por idioma, las versiones 4 bits y 8 bits del 2B están dentro del ruido estadístico. El 2B comete entre un tercio y dos quintos menos de errores en japonés y vietnamita que la nano, mientras que la nano es aproximadamente el doble de rápida.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,6 GB de memoria pico para el 2B int4 (archivo de 1,09 GB) y 1,5 GB para la nano int8 (archivo de 451 MB), medidos en CPU.
- GPU recomendadas: no disponible; las pruebas publicadas se hicieron solo en CPU (AMD Ryzen 9 9900X).
- Cabe en GPU de consumo: no hay datos de ejecución en GPU; por tamaño de archivo, ambas variantes caben holgadamente en cualquier GPU de consumo, pero no está verificado.
- Opciones de despliegue: MediaPipe `AudioTranscriber` (Python) y runtime speech-to-text de LiteRT-LM; el flujo de conversión usa litert-torch 0.9.4 y litert-lm-builder 0.19.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,6–4,0 veces el tiempo real con el 2B int4 y 7,5–8,4 veces con la nano int8, en CPU del Ryzen 9 9900X; no se publican latencias absolutas por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 auto int4 (este repo) | 2B, 4 bits | 30 s de audio | en WER 6,09 %, ja CER 2,94 %, vi WER 3,42 % (FLEURS, 40 clips) | Apache 2.0 | Hugging Face, `.litertlm` |
| Cohere Transcribe 2.0 nano auto int8 (este repo) | 450M, 8 bits | 30 s de audio | en WER 7,03 %, ja CER 4,56 %, vi WER 5,14 % | Apache 2.0 | Hugging Face, `.litertlm` |
| CohereLabs/cohere-transcribe-2.0 (fuente) | 2B | 30 s de audio | Referencia de precisión del repo; métricas propias no incluidas en la información disponible | Apache 2.0 | Hugging Face, safetensors |
| litert-community/cohere-transcribe-2.0 | 2B (ruta de conversión en inglés) | 30 s de audio | Solo inglés; sin métricas en la información disponible | Apache 2.0 | Hugging Face, `.litertlm` |

La comparativa se limita a variantes del mismo modelo fuente, ya que la información proporcionada no incluye otros sistemas ASR comparables.

## Limitaciones y advertencias

- No se exportan las cabezas de timestamps del modelo fuente: no hay marcas de tiempo por palabra.
- La detección automática de idioma es más débil en clips de menos de aproximadamente 4 segundos y en habla que cambia de idioma, según la model card del modelo fuente.
- Solo se ha probado en CPU; no hay validación publicada en GPU ni en otros aceleradores.
- En LiteRT-LM hay que dejar el idioma de la sesión sin definir, porque el prompt se lee del propio archivo.
- La normalización usada en las métricas publicadas es más estricta que la de Cohere (no normaliza números), por lo que las cifras no son directamente comparables con las publicadas por el autor original.
- Al ser una conversión cuantizada, puede haber pérdida de precisión frente a los pesos originales en float32; en las pruebas, la diferencia entre 4 y 8 bits del 2B quedó dentro del ruido.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada sobre sesgos del modelo fuente ni sobre tasas de alucinación en ASR.
- Restricciones de licencia: Apache 2.0, igual que los modelos fuente; los archivos son formas modificadas (convertidas y cuantizadas) de esos modelos, por lo que se deben conservar los avisos de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-19, por lo que no hay validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/carrot91/cohere-transcribe-2.0-auto-litertlm
- Modelo fuente 2B: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo fuente nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Conversión previa en inglés: https://huggingface.co/litert-community/cohere-transcribe-2.0
- Conversor hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
