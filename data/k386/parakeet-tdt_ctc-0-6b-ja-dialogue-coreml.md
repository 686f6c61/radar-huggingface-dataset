# k386/parakeet-tdt_ctc-0.6b-ja-dialogue-coreml

## Resumen

Parakeet TDT-CTC 0.6B (ja) dialogue — Core ML es una conversión al formato Core ML del modelo de reconocimiento automático de voz en japonés `dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue`, desarrollado originalmente por DeNA sobre el modelo `nvidia/parakeet-tdt_ctc-0.6b-ja` de NVIDIA. La conversión la firma el usuario k386 y su objetivo es habilitar la transcripción de voz japonesa completamente en local sobre Macs con Apple Silicon, sin enviar audio a ningún servidor. Se utiliza en la aplicación de escritorio Whisper Local del mismo autor.

El modelo base emplea la arquitectura FastConformer de NVIDIA (familia Parakeet) con un decodificador híbrido TDT (Token-and-Duration Transducer) y CTC, y un total de 0,6 mil millones de parámetros. Esta versión Core ML conserva los pesos originales sin reentrenamiento: solo cambia el formato (de NeMo `.nemo` a `.mlmodelc`) y cuantiza el encoder a 8 bits por canal. El decodificador CTC no se incluye, de modo que la inferencia se realiza exclusivamente mediante el decodificador TDT paso a paso.

La relevancia de esta ficha radica en que ilustra un patrón de despliegue muy concreto: llevar un modelo ASR de 0,6B a inferencia on-device en hardware de consumo (Apple Silicon) manteniendo la licencia permisiva CC BY 4.0. No es un modelo nuevo ni un fine-tune, sino un artefacto de distribución optimizado para un runtime específico (Core ML), con entradas de longitud fija de 15 segundos y un detector de actividad de voz (Silero VAD) incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + decodificador TDT (Token-and-Duration Transducer) con red de predicción LSTM; decoder CTC no incluido en la conversión |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio fija de 15 s = 240.000 muestras a 16 kHz mono) |
| Tipos de cuantizacion | Encoder en INT8 (cuantización lineal por canal); preprocesador log-mel en 32 bits |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`): Preprocessor, Encoder, Decoderv2, Jointerv2; vocabulario en `vocab.json` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Parakeet de NVIDIA: un encoder FastConformer (variante eficiente de Conformer con atención subsampleada) seguido de un decodificador híbrido TDT + CTC. La red de predicción del TDT es una LSTM que opera un paso por llamada, y la red joint emite por cada paso el token, su probabilidad y el número de frames de continuación. El modelo original de DeNA es un fine-tune del modelo japonés de NVIDIA (`nvidia/parakeet-tdt_ctc-0.6b-ja`), orientado específicamente a diálogo. No se dispone en la información proporcionada del número de tokens de entrenamiento ni de la composición del dataset.

La conversión a Core ML no introduce entrenamiento adicional: los pesos son los del modelo original. Los cambios técnicos son de formato y despliegue: (1) el encoder se cuantiza a 8 bits con cuantización lineal por canal; (2) la entrada se fija a una ventana de 15 segundos (240.000 muestras, 16 kHz, mono); (3) el decodificador TDT y la red joint se invocan un paso por llamada; (4) se omite el decodificador CTC. Los nombres y formas de entrada/salida siguen la convención de FluidAudio para su Parakeet japonés (`.tdtJa`), y el procedimiento de conversión se basa en el script `convert_coreml.py` del repositorio de Whisper Local, a su vez derivado del proyecto FluidInference/mobius (Apache-2.0). Se incluye además un detector de voz Silero VAD (versión 256 ms v6.2.1) convertido a Core ML.

## Capacidades

- Reconocimiento automático de voz (ASR) en japonés, con transcripción de audio a texto.
- Inferencia completamente on-device en Apple Silicon mediante Core ML, sin conexión a red.
- Detección de actividad de voz (VAD) integrada mediante Silero VAD para segmentar el audio antes de la transcripción.
- Decodificación TDT paso a paso, adecuada para streaming o procesamiento incremental por ventanas.
- Manejo de vocabulario japonés de 3.072 tokens SentencePiece.
- No incluye decodificador CTC, por lo que no ofrece el modo de decodificación CTC del modelo original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al japonés; no se documentan otros idiomas.

## Casos de uso

- Transcripción local de reuniones en japonés: la aplicación Whisper Local usa este modelo para convertir audio de diálogo en texto sin salir del Mac, aprovechando la ventana de 15 s y el VAD para segmentar intervenciones.
- Subtitulado de contenido audiovisual japonés: el modelo puede procesar pistas de audio por ventanas de 15 segundos y generar subtítulos en local, útil para editores que no quieren subir material a la nube.
- Notas de voz a texto en aplicaciones de productividad: integración en apps macOS nativas mediante Core ML para dictado o transcripción de grabaciones, con latencia baja al ejecutarse en el Neural Engine o GPU integrada.
- Análisis de llamadas de atención al cliente en japonés: transcripción por segmentos de voz para posterior análisis de calidad, siempre con revisión humana dado el riesgo de errores.
- Investigación en ASR japonés: banco de pruebas para comparar el rendimiento del decoder TDT en Core ML frente a implementaciones NeMo en CPU/GPU.
- Prototipado de asistentes de voz embebidos: combinación del modelo con un LLM local para pipelines de voz a texto más razonamiento, todo en el dispositivo.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con dificultades auditivas en entornos macOS, sin dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: el repositorio ocupa 0,6 GB; con encoder INT8 y pesos del decodificador, el modelo cabe holgadamente en la memoria unificada de un Mac con Apple Silicon (8 GB o más).
- GPU recomendadas: no aplica GPU discreta; el runtime es Core ML sobre Apple Silicon (Neural Engine, GPU integrada o CPU). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip de la familia M (M1 o posterior); no está pensado para GPUs NVIDIA.
- Opciones de despliegue: Core ML (`.mlmodelc`) a través de la app Whisper Local o de frameworks como FluidAudio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| k386/parakeet-tdt_ctc-0.6b-ja-dialogue-coreml | 0,6B | Ventana fija 15 s | Japonés | CC BY 4.0 | Core ML |
| dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue | 0,6B | no disponible | Japonés | CC BY 4.0 | NeMo (`.nemo`) |
| nvidia/parakeet-tdt_ctc-0.6b-ja | 0,6B | no disponible | Japonés | CC BY 4.0 | NeMo |

La comparación se limita a la cadena de derivación del propio modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas independientes en la información proporcionada.

## Limitaciones y advertencias

- Si una ventana de 15 segundos contiene varias frases, el modelo puede omitir alguna; se recomienda segmentar por intervalos de voz con el VAD incluido antes de reconocer.
- La salida mezcla numerales kanji y arábigos, y las letras latinas se transcriben en katakana, lo que puede requerir normalización posterior.
- El reconocimiento contiene errores; en usos donde un fallo tenga consecuencias graves (médico, legal, contractual) es obligatoria la revisión humana.
- No debe usarse para fines que infrinjan leyes o derechos de terceros, conforme a las condiciones del modelo original.
- El decoder CTC no está incluido, por lo que no se puede reproducir el modo de decodificación CTC del modelo base.
- El alcance lingüístico es únicamente japonés; no se documentan capacidades multilingües.
- La licencia CC BY 4.0 exige atribución a los autores originales (DeNA y NVIDIA) en usos derivados.
- No se dispone de datos de benchmarks, sesgos documentados ni métricas de latencia en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/k386/parakeet-tdt_ctc-0.6b-ja-dialogue-coreml
- Modelo base (DeNA): https://huggingface.co/dena-ai/parakeet-tdt_ctc-0.6b-ja-dialogue
- Modelo original (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Aplicación Whisper Local: https://k386.sub.jp/whisper/
- FluidAudio: https://github.com/FluidInference/FluidAudio
- FluidInference/mobius: https://github.com/FluidInference/mobius
- Silero VAD Core ML: https://huggingface.co/FluidInference/silero-vad-coreml
- Silero VAD: https://github.com/snakers4/silero-vad
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
