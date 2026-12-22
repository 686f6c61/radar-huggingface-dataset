# DewaCodes/svarupa-asr-0.6b-v1-sherpa-onnx-int8

## Resumen

Svarupa ASR 0.6B v1 en formato int8 ONNX para sherpa-onnx es una exportación cuantizada del modelo de reconocimiento automático del habla sampathlonka/svarupa_asr_0.6b_v1, un fine-tune de nvidia/nemotron-3.5-asr-streaming-0.6b orientado a hindi, inglés y hinglish (mezcla de hindi e inglés en una misma frase). El modelo original tiene 0,6 mil millones de parámetros y está diseñado para decodificación en streaming con arquitectura de transductor en línea (encoder, decoder y joiner), lo que permite transcripción incremental sobre audio de 16 kHz mono en fragmentos de 1120 ms.

Esta copia concreta, publicada por DewaCodes, no reentrena ni modifica los pesos: únicamente los exporta a ONNX con cuantización int8 para ejecutarse en teléfonos y CPU mediante sherpa-onnx. El repositorio ocupa 0,7 GB, con un encoder de aproximadamente 657 MB, un decoder de 34 MB y un joiner de 9,5 MB, todos en int8. Es relevante porque permite desplegar un modelo ASR multilingüe con code-switching hindi-inglés en dispositivos sin GPU, algo poco común en el ecosistema open source.

La licencia del modelo base Svarupa es Apache 2.0, mientras que el modelo original de NVIDIA se distribuye bajo OpenMDW 1.1. La exportación se realizó con el script oficial de sherpa-onnx para Nemotron 3.5, con dos ajustes menores para compatibilidad con Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor en línea (encoder, decoder y joiner) de tipo Nemotron 3.5 ASR streaming |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming con chunk de 1120 ms) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Hindi (hi), inglés (en) y hinglish (code-switching) |
| Licencia | Apache 2.0 (modelo Svarupa); modelo base NVIDIA bajo OpenMDW 1.1 |
| Formato de pesos | ONNX int8 (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) y tokens.txt |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de transductor en línea (online transducer) de NVIDIA Nemotron 3.5 ASR streaming 0.6B, compuesta por tres módulos: un encoder que procesa fragmentos de audio de 1120 ms a 16 kHz mono, un decoder que modela el contexto textual y un joiner que combina ambas representaciones para emitir tokens. Esta estructura permite decodificación incremental en streaming, con capacidad de cambiar el idioma por flujo entre `auto`, `hi` y `en`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card remite a la del modelo original para esos detalles. La innovación destacable de esta copia es la exportación a ONNX con cuantización int8 mediante el script de sherpa-onnx para Nemotron 3.5, con dos modificaciones para ejecutarse en Windows. El proceso requiere Python 3.12, NeMo desde git main, onnx, onnxruntime y onnxscript, y el archivo tokens.txt debe guardarse con finales de línea LF.

## Capacidades

- Reconocimiento automático del habla en streaming con chunk de 1120 ms y audio de 16 kHz mono.
- Soporte de code-switching hindi-inglés (hinglish) dentro de una misma frase.
- Selección de idioma por flujo: `auto`, `hi` o `en`; en modo `auto` escribe las palabras en hindi en escritura devanagari y las inglesas en alfabeto latino dentro de la misma oración.
- Decodificación incremental mediante la API `OnlineRecognizer` de sherpa-onnx.
- Ejecución en CPU y dispositivos móviles gracias a la cuantización int8.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción en tiempo real en aplicaciones móviles: el modelo puede integrarse en apps Android o iOS mediante sherpa-onnx para dictado o subtitulado en vivo, aprovechando su tamaño int8 de 0,7 GB y su decodificación por chunks de 1120 ms.
- Atención al cliente en centros de contacto de India: permite transcribir conversaciones bilingües hindi-inglés con code-switching frecuente, algo que los modelos monolingües no resuelven bien, y alimentar sistemas de análisis de llamadas.
- Subtitulado de vídeo y streaming: al ser un transductor en línea, puede generar subtítulos incrementales con latencia baja en plataformas de contenido en hindi o hinglish.
- Asistentes de voz embebidos: su ejecución en CPU sin GPU lo hace apto para dispositivos IoT o terminales de bajo coste que necesiten reconocimiento de voz local sin enviar audio a la nube.
- Transcripción de reuniones y notas de voz: con el relleno de silencio adecuado (0,5 s al inicio y 1,5 s al final), puede procesar locuciones completas para generar actas o resúmenes en entornos corporativos indios.
- Sistemas de accesibilidad: dictado por voz para personas con movilidad reducida en contextos donde se mezclan hindi e inglés, con privacidad al ejecutarse localmente.
- Pipelines de análisis de audio a gran escala en CPU: al no requerir GPU, permite procesar lotes de grabaciones en servidores convencionales con coste reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, el modelo int8 ocupa aproximadamente 0,7 GB de pesos, por lo que cabría en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU. En caso de usar GPU, cualquier modelo consumer como RTX 3060 o superior es más que suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer e incluso en dispositivos móviles.
- Opciones de despliegue: sherpa-onnx (API `OnlineRecognizer.from_transducer`), con soporte para Python y otros lenguajes; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; depende del hardware y del chunk de 1120 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Svarupa ASR 0.6B v1 (int8 ONNX) | 0,6B | Chunk 1120 ms, streaming | Hindi, inglés, hinglish | Apache 2.0 (base OpenMDW 1.1) | Hugging Face, sherpa-onnx |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | Streaming | Multilingüe (no detallado) | OpenMDW 1.1 | Hugging Face |
| sampathlonka/svarupa_asr_0.6b_v1 | 0,6B | Streaming | Hindi, inglés, hinglish | Apache 2.0 | Hugging Face (formato original) |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Al alimentar locuciones completas en lugar de un flujo en vivo, es necesario añadir aproximadamente 0,5 s de silencio al inicio para evitar perder las primeras palabras y 1,5 s al final para que no se retengan las últimas.
- El modelo está orientado a hindi, inglés y hinglish; no se garantiza un rendimiento adecuado en otros idiomas.
- No se han publicado métricas de precisión ni benchmarks en la información disponible, por lo que el rendimiento real no está verificado.
- La licencia del modelo base de NVIDIA es OpenMDW 1.1, distinta de la Apache 2.0 de Svarupa; es necesario revisar ambas para uso comercial.
- Esta copia se proporciona "tal cual", sin garantía, y no es una versión oficial de ninguno de los dos modelos.
- Riesgo de alucinación y sesgos: no se dispone de información específica; al ser un modelo ASR, los errores se manifiestan como transcripciones incorrectas, especialmente en code-switching o audio ruidoso.
- Requiere audio de 16 kHz mono; otras frecuencias o canales deben remuestrearse previamente.

## Enlaces

- Hugging Face: https://huggingface.co/DewaCodes/svarupa-asr-0.6b-v1-sherpa-onnx-int8
- Modelo base Svarupa: https://huggingface.co/sampathlonka/svarupa_asr_0.6b_v1
- Modelo original NVIDIA: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportación Nemotron 3.5: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/nemotron-3.5-asr-streaming-0.6b
