# douinc/choppli-cohere-transcribe-2-nano-sherpa

## Resumen

`douinc/choppli-cohere-transcribe-2-nano-sherpa` es un paquete en formato sherpa-onnx del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, de 450 millones de parámetros y licencia Apache 2.0. Lo relevante de este repositorio no es el modelo en sí, sino un parche de compatibilidad: el export original en formato sherpa-onnx provocaba un SIGSEGV en ONNX Runtime 1.28.2 al crear la sesión del decodificador, y este paquete reordena el grafo para evitarlo sin modificar ningún valor de tensor.

El fallo se debe a que los subgrafos `If` (prefill y step) del decodificador referencian inicializadores `MatMulNBits` (int4) del grafo padre. La solución copia esos inicializadores dentro de cada rama del `If`, lo que hace crecer `decoder.onnx.data` de 99 MB a 297 MB porque los pesos int4 quedan duplicados en ambas ramas. El paquete está pensado para runtimes que incluyen ORT 1.28.2 (sherpa-onnx 1.13.x y 2.0.x); ORT 1.29 carga el archivo original sin problemas.

El modelo base es un transcritor multilingüe (14 idiomas en el vocabulario de 16384 entradas), aunque este repositorio declara únicamente japonés (`ja`) en sus metadatos. El paquete ocupa unos 655 MB en total y está orientado a inferencia en dispositivo (se han medido RTF de 0,108 a 0,137 en un Pixel 6).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para ASR (transcritor tipo Cohere Transcribe), exportado a ONNX con grafo sherpa-onnx |
| Parametros totales | 450 M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible. La entrada de audio está limitada a ~35 s por llamada; se recomienda trocear con VAD |
| Tipos de cuantizacion | int4 (MatMulNBits) en el decodificador; el encoder se distribuye en el paquete tal cual, sin detalle de cuantización en la información disponible |
| Idiomas soportados | Vocabulario de 16384 entradas para 14 idiomas (modelo base); este repositorio declara `ja` (japonés) en sus metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con archivos `.onnx.data` externos), `tokens.txt` y `NOTICE.md`/`LICENSE` |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de tipo encoder-decoder. En el export a ONNX, el encoder recibe un espectrograma mel de forma `[1, 128, T]` y produce las claves y valores de atención cruzada (`cross_k`/`cross_v`); el decodificador, cuantizado a int4, implementa la interfaz de sherpa-onnx con dos subgrafos `If` (prefill y step) que gestionan el bucle de decodificación autorregresiva.

No se dispone de información sobre el conjunto de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La única innovación técnica documentada en este repositorio es el parche de compatibilidad: la duplicación de los inicializadores `MatMulNBits` dentro de cada rama del `If` del decodificador para evitar el SIGSEGV en ORT 1.28.2, a costa de triplicar el tamaño de `decoder.onnx.data` (de 99 MB a 297 MB). Los pesos no se han modificado.

## Capacidades

- Transcripción de voz a texto offline mediante sherpa-onnx, con soporte de decodificación en streaming por fragmentos de audio.
- Modo de transcripción limpia (`use_itn=true`, con normalización de texto inversa) y modo literal o verbatim (`use_itn=false`).
- Selección explícita de idioma por llamada (el idioma es obligatorio; no hay detección automática a través de esta interfaz).
- Procesamiento de audio de hasta ~35 s por llamada; audio más largo debe trocearse previamente con VAD.
- Ejecución en dispositivo con hilos configurables (`num_threads`), orientada a móvil y edge.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada distinto de voz, ni marcas de tiempo por palabra a través de la interfaz sherpa.

## Casos de uso

- Transcripción de reuniones en japonés en dispositivo: el modelo procesa audio de reuniones troceado con VAD y genera la transcripción localmente; en las mediciones del autor, una reunión real de 4 minutos en japonés obtuvo un CER del 14,9 % frente a las actas oficiales, ligeramente mejor que Whisper large-v3-turbo (15,4 %).
- Subtitulado y notas de voz en aplicaciones móviles Android: con RTF de 0,108 en un Pixel 6 a 4 hilos, la transcripción es más rápida que tiempo real y cabe en un presupuesto de memoria de 1,65 GB de PSS pico para audios de 61 minutos.
- Dictado offline en dispositivos sin conectividad: al ser un paquete ONNX de ~655 MB que se ejecuta con sherpa-onnx, no requiere red ni servicios en la nube, lo que lo hace adecuado para entornos con requisitos de privacidad.
- Pipelines de transcripción por lotes en servidores con ONNX Runtime 1.28.2: el paquete evita el crash del export original en runtimes que incluyen esa versión de ORT, permitiendo desplegar sin actualizar la dependencia.
- Integración en asistentes de voz con VAD previo: el flujo típico es VAD para segmentar en fragmentos de ≤20-35 s, seguido de llamadas al reconocedor con el idioma fijado, lo que evita la pérdida de contenido en audios largos.
- Evaluación comparativa de ASR en japonés: sirve como referencia ligera (450 M) frente a modelos mucho mayores, con métricas reproducibles de CER y RTF en hardware móvil.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Reunión real en japonés de 4 min (Pixel 6, Android, 4 hilos, VAD ≤20 s) | RTF 0,108; CER 14,9 % frente a actas oficiales | Whisper large-v3-turbo: CER 15,4 % |
| Audio de 61 min (mismo entorno) | RTF 0,137; PSS pico 1,65 GB; sin pérdida ni duplicación en los límites de fragmento | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, WER/CER sobre corpus públicos) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete pesa ~655 MB en disco (encoder 358 MB + decoder 297 MB + tokens); en las mediciones en Pixel 6 el PSS pico fue de 1,65 GB para un audio de 61 minutos, por lo que un presupuesto de memoria de ~2 GB es razonable en dispositivo.
- GPU recomendadas: no se documentan requisitos de GPU; el paquete está orientado a CPU y a ejecución en dispositivo (medido en Android arm64 y reproducido el fallo original en macOS arm64).
- Cabe en GPU de consumo: sí, por tamaño (450 M de parámetros, decodificador int4), aunque no hay datos de rendimiento en GPU en la información disponible.
- Opciones de despliegue: sherpa-onnx 2.0.3 (interfaz `OfflineRecognizer.from_cohere_transcribe`) sobre ONNX Runtime 1.28.2; también debería cargar en ORT 1.29, aunque en esa versión el archivo original ya funciona.
- Latencia y throughput: RTF 0,108 en Pixel 6 con 4 hilos para una reunión de 4 minutos; RTF 0,137 para un audio de 61 minutos. No hay datos de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Cohere Transcribe 2.0 Nano, sherpa-onnx int4, parche ORT 1.28) | 450 M | ~35 s por llamada (VAD recomendado) | CER 14,9 % en reunión japonesa de 4 min; RTF 0,108 en Pixel 6 | Apache 2.0 | Hugging Face (repo `douinc/...`) |
| `CohereLabs/cohere-transcribe-2.0-nano` (original) | 450 M | No disponible | No disponible en la información | Apache 2.0 | Hugging Face |
| `Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4` (export previo) | 450 M | ~35 s por llamada | Provoca SIGSEGV en ORT 1.28.2 al crear la sesión del decodificador | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo (referencia del autor) | No disponible | No disponible | CER 15,4 % en la misma reunión japonesa | No disponible | No disponible |

## Limitaciones y advertencias

- El audio está limitado a ~35 s por llamada; sin troceo previo con VAD el modelo pierde contenido.
- El idioma es obligatorio en la interfaz sherpa-onnx: no hay detección automática de idioma.
- No se ofrecen marcas de tiempo por palabra a través de esta interfaz.
- El paquete solo existe para resolver el crash en ORT 1.28.2; si el entorno usa ORT 1.29, el export original es preferible porque ocupa menos (99 MB frente a 297 MB de `decoder.onnx.data`).
- Los archivos `.onnx.data` deben mantenerse junto a sus `.onnx` correspondientes; no son autocontenidos.
- El repositorio declara únicamente japonés en sus metadatos, aunque el vocabulario del modelo base cubre 14 idiomas; no hay evidencia en la información disponible de que los demás idiomas funcionen correctamente con este paquete.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución; deben conservarse `NOTICE.md` y `LICENSE`. El repositorio no está afiliado ni respaldado por Cohere.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del parche.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/douinc/choppli-cohere-transcribe-2-nano-sherpa
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export sherpa-onnx int4 previo: https://huggingface.co/Sporer/sherpa-onnx-cohere-transcribe-2.0-nano-int4
- Conversión ONNX intermedia: https://huggingface.co/melser/cohere-transcribe-2.0-nano-onnx
- Conversión ONNX intermedia: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
