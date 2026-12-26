# blackorbs/sravaani-1.5-sherpa-onnx

## Resumen

SraVaani 1.5 para sherpa-onnx es una conversión a ONNX con cuantización int8 del modelo de reconocimiento automático del habla SraVaani-1.5, desarrollado originalmente por ARTPARK-IISc. Se trata de un modelo FastConformer con decodificación TDT (Token-and-Duration Transducer) orientado a las lenguas de la India, publicado por el usuario blackorbs como réplica sin cambios de una conversión previa de SumanthBolle.

El paquete contiene los tres componentes propios de un transductor NeMo (encoder, decoder y joiner) más el vocabulario en `tokens.txt`, con un total de aproximadamente 0,5 GB en pesos int8. Está pensado para integrarse en sherpa-onnx como `model_type = nemo_transducer`, con 128 características a 16 kHz y búsqueda greedy, y se distribuye para dar soporte de subtítulos en bengalí, telugu, marathi, kannada y malayo en la aplicación AI Subtitle Video Player.

Su relevancia radica en que ofrece reconocimiento de voz para ocho idiomas indios con un coste de inferencia bajo (int8, formato ONNX portable) y unas tasas de error sustancialmente menores que Whisper Small en esas lenguas según las mediciones del propio autor del paquete.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer TDT (NeMo transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio recomendada: fragmentos de hasta 10 s; con 30 s se producen omisiones) |
| Tipos de cuantizacion | int8 (cuantización dinámica, sin reentrenamiento posterior) |
| Idiomas soportados | bengalí (bn), hindi (hi), tamil (ta), telugu (te), marathi (mr), kannada (kn), malayo (ml), panyabí (pa) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |

## Arquitectura y entrenamiento

El modelo base es SraVaani-1.5 de ARTPARK-IISc, descrito en la model card como un FastConformer TDT para las lenguas de la India. La arquitectura es, por tanto, un transductor NeMo con codificador FastConformer y decodificación Token-and-Duration (TDT), que predice tanto el token como su duración, lo que permite emitir varios tokens por paso de decodificación y reduce la latencia frente a un transductor clásico.

Los ficheros publicados en este repositorio son una copia sin modificaciones de la conversión a ONNX y cuantización int8 realizada por SumanthBolle (revisión `871128932345eabad1e0510a98e61f3cc154f896`). No hubo entrenamiento adicional tras la cuantización: se aplicó cuantización dinámica sobre los pesos de encoder, decoder y joiner. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de técnicas de ajuste como RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en ocho lenguas de la India: bengalí, hindi, tamil, telugu, marathi, kannada, malayo y panyabí.
- Decodificación en streaming por fragmentos, con detección de voz (Silero) y corte en pausas; el autor recomienda fragmentos de hasta 10 segundos.
- Integración nativa con sherpa-onnx mediante `model_type = nemo_transducer`, 128 características a 16 kHz y búsqueda greedy.
- Ejecución en formato ONNX con pesos int8, apta para CPU y dispositivos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento explícito.

## Casos de uso

- Subtitulado automático de vídeo en lenguas indias: el modelo se integra en sherpa-onnx como transductor NeMo y genera subtítulos para bengalí, telugu, marathi, kannada y malayo, que es precisamente el uso para el que se empaquetó en AI Subtitle Video Player.
- Transcripción de reuniones y notas de voz en hindi o marathi: con fragmentos de 10 segundos y detección de voz previa, el modelo produce transcripciones con tasas de error de carácter bajas (16,8 % en hindi, 7,6 % en marathi según las pruebas del autor).
- Procesado por lotes de archivos de audio en servidores sin GPU: al ser ONNX int8 de unos 0,5 GB, puede ejecutarse en CPU con sherpa-onnx sin dependencias de CUDA.
- Generación de índices de búsqueda sobre archivos de audio en bibliotecas multimedia: la transcripción permite indexar contenido hablado en varias lenguas indias y habilitar búsqueda textual.
- Sistemas de accesibilidad para contenidos en lenguas regionales: conversión de audio a texto en tiempo casi real en aplicaciones de escritorio o móviles con sherpa-onnx.
- Evaluación comparativa de ASR multilingüe: el paquete sirve como referencia portable para comparar FastConformer TDT int8 frente a Whisper u otros modelos en lenguas indias.

## Benchmarks y rendimiento

El autor del paquete publica tasas de error de palabra (y de carácter entre paréntesis) sobre 30 frases de test de FLEURS por idioma, con el idioma indicado, fragmentos de hasta 10 segundos cortados en pausas por Silero y comparación frente a Whisper Small (q8_0) en whisper.cpp:

| Idioma | Whisper Small (WER/CER) | SraVaani 1.5 (WER/CER) |
|---|---|---|
| Bengalí | 99,8 (99,9) | 33,1 (24,1) |
| Tamil | 76,8 (34,7) | 34,0 (14,5) |
| Telugu | 100 (96,5) | 28,8 (11,3) |
| Marathi | 101 (90,4) | 19,0 (7,6) |
| Kannada | 100 (95,3) | 25,3 (14,3) |
| Malayo | 99,6 (no disponible) | 37,9 (17,2) |
| Panyabí | 99,7 (99,9) | 34,2 (27,8) |
| Hindi | 76,5 (51,1) | 18,6 (16,8) |

En fragmentos de hasta 30 segundos el modelo omite frases completas (en tamil el WER sube a 73,5 frente a 34,0), por lo que se recomienda mantener los fragmentos cortos. En grabaciones reales no guionizadas también omitió líneas completas en tamil (22 de 78) y panyabí (18 de 79). En esas mismas grabaciones, el bengalí obtuvo el mejor resultado entre los modelos probados (45,6 de WER, 34,9 de CER, frente a 78,3 y 59,8 de Dolphin, que derivaba a otros alfabetos).

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,5 GB en disco; el encoder int8 pesa 476,4 MB, el decoder 13,8 MB y el joiner 11,6 MB, por lo que la inferencia cabe holgadamente en memoria de CPU o en GPUs de gama baja.
- GPU recomendadas: no se documentan; al ser un modelo int8 de menos de 1 GB, cualquier GPU con soporte ONNX Runtime (incluidas RTX 3060 o superiores) es suficiente, y no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre; también funciona en CPU.
- Opciones de despliegue: sherpa-onnx (formato nativo del paquete, `model_type = nemo_transducer`), ONNX Runtime; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible. El autor recomienda fragmentos de hasta 10 segundos y búsqueda greedy.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas indios | Cuantización/formato | Licencia | Rendimiento (WER, FLEURS 30 frases) |
|---|---|---|---|---|---|
| SraVaani 1.5 (este paquete) | FastConformer TDT | 8 lenguas | int8 / ONNX | MIT | 18,6-37,9 según idioma |
| Whisper Small (q8_0) | Transformer encoder-decoder | multilingüe general | q8_0 / GGML | MIT | 76,5-101 en lenguas indias |
| Dolphin Small | no disponible | orientado a lenguas indias | no disponible | no disponible | 78,3 (59,8) en bengalí real |

## Limitaciones y advertencias

- Con fragmentos de audio de 30 segundos o más, el modelo omite frases completas; en tamil el WER pasa de 34,0 a 73,5. Hay que segmentar en trozos de 10 segundos o menos.
- En grabaciones reales no guionizadas se documentaron líneas omitidas en tamil (22 de 78) y panyabí (18 de 79); por ese motivo la aplicación que lo usa recurre a Dolphin Small para esos dos idiomas.
- Escribe los préstamos del inglés en alfabeto latino, lo que penaliza las métricas de error de carácter.
- Si no se indica el idioma, transcribe urdu en devanagari.
- Es un modelo de ASR, no un modelo de lenguaje: no ofrece tool calling, agentes ni razonamiento multi-paso.
- La cuantización int8 es dinámica y sin reentrenamiento, por lo que puede introducir pérdidas de precisión no cuantificadas en la model card.
- Licencia MIT: permite uso comercial con atribución; todo el crédito del modelo corresponde a ARTPARK-IISc.
- No se dispone de información sobre sesgos por idioma o dominio, ni de evaluación fuera de los conjuntos citados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/blackorbs/sravaani-1.5-sherpa-onnx
- Modelo base (ARTPARK-IISc): https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Conversión original int8 de SumanthBolle: https://huggingface.co/SumanthBolle/SraVaani-1.5-sherpa-onnx-int8 (revisión `871128932345eabad1e0510a98e61f3cc154f896`)
