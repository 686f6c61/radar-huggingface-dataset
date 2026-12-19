# joeleaver/cohere-transcribe-2-nano-onnx

## Resumen

`joeleaver/cohere-transcribe-2-nano-onnx` es una exportación a ONNX con cuantización int8 del modelo de reconocimiento automático del habla Cohere Transcribe 2 Nano, desarrollado originalmente por Cohere y Cohere Labs. La ficha corresponde a la variante publicada por el usuario joeleaver, que además mantiene la aplicación de dictado beardictate, cuyo flujo de trabajo descarga esta exportación cuando el usuario selecciona el modelo Nano como transcriptor.

El modelo resuelve la transcripción de audio en inglés convirtiendo una señal de 16 kHz mono en una secuencia de tokens de texto, con soporte para puntuación y modo verbatim. Su relevancia radica en que ofrece una alternativa ligera y ejecutable en local mediante ONNX Runtime, con pesos cuantizados a int8 que reducen el tamaño del repositorio a 1,0 GB y permiten su despliegue en equipos de consumo sin GPU dedicada.

La arquitectura es un modelo secuencia-a-secuencia de tipo transformer con un encoder que procesa características log-Mel y un decoder autorregresivo con caché de autoatención y atención cruzada, exportado en dos módulos ONNX independientes (`encoder.int8.onnx` y `decoder.int8.onnx`). La licencia Apache 2.0 del modelo original se mantiene en esta exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) para ASR |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (QUInt8, unsigned, una escala por tensor) |
| Idiomas soportados | en (solo inglés verificado) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, vocab.txt) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2 Nano, un sistema de reconocimiento automático del habla con arquitectura encoder-decoder. El encoder incluye un frontend log-Mel y procesa la señal de audio de entrada (`wav` de forma `[1, n]`, 16 kHz mono, float32) hasta generar las claves y valores de atención cruzada (`cross_k`, `cross_v` con forma `[4, 1, 8, s, 128]`) para cada capa del decoder. El decoder ejecuta un paso autorregresivo con caché de autoatención (`self_k`, `self_v` con forma `[4, b, 4, p, 128]`), recibiendo tokens en formato int64 y un desplazamiento escalar que indica la longitud de la caché menos uno, y produce logits de tamaño `[b, 16384]` para la última posición junto con las nuevas claves y valores de autoatención.

La exportación se realizó con `torch.onnx.export` en opset 17, reexpresando el modelo en dos módulos y reutilizando los pesos de transformers. Las convoluciones puntuales del encoder se convirtieron en capas lineales para que la cuantización las cubriera. Posteriormente se aplicó `onnxruntime.quantization.quantize_dynamic` sobre los pesos de MatMul con cuantización QUInt8 (sin signo) y una escala por tensor. La primera subida empleó pesos con signo (QInt8) y falló en un equipo Windows con AMD Ryzen 7 7800X3D, donde solo producía ". . . ."; el cambio a pesos sin signo alineó la exportación con los kernels de onnxruntime usados por los modelos int8 de sherpa-onnx.

El vocabulario (`vocab.txt`) contiene las piezas del tokenizador en formato `id<TAB>piece`, correspondiente a SentencePiece BPE con byte fallback. Para transcribir inglés con puntuación se debe alimentar el prompt `▁ <|startofcontext|> <|startoftranscript|> <|pnc|> <|verbatim|> <|en|>` (ids 13764, 7, 4, 5, 221, 62) y decodificar hasta `<|endoftext|>` (id 3). La caché de autoatención comienza con una ranura ficticia (`p = 1`, ceros) porque ONNX Runtime rechaza tensores de longitud cero, y la máscara siempre la oculta.

## Capacidades

- Transcripción de voz a texto en inglés a partir de audio de 16 kHz mono en float32.
- Soporte de puntuación mediante el prompt de control `<|pnc|>`.
- Modo verbatim mediante el token de control `<|verbatim|>`.
- Decodificación greedy y beam search (implementadas en el decoder Rust de ejemplo de beardictate).
- Sesgo hacia palabras especiales o vocabulario personalizado (bias towards special words) en la decodificación.
- Tokenizador SentencePiece BPE con byte fallback incluido en `vocab.txt`.
- No dispone de soporte multilingüe verificado: solo se ha comprobado inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Aplicaciones de dictado en escritorio: el modelo se integra en beardictate como transcriptor local cuando el usuario elige Nano, procesando audio de micrófono en tiempo real con un decoder en Rust que gestiona la caché de autoatención y el tokenizador.
- Transcripción offline en equipos sin GPU: al estar cuantizado a int8 y exportado a ONNX, puede ejecutarse con ONNX Runtime en CPU, lo que permite transcribir grabaciones en portátiles o estaciones de trabajo convencionales.
- Subtitulado y actas de reuniones en inglés: el modo con puntuación (`<|pnc|>`) y el modo verbatim permiten generar transcripciones legibles o fieles al habla original según el requisito del producto.
- Procesamiento por lotes de archivos de audio: los dos módulos ONNX aceptan lotes (`b`) en el decoder, lo que facilita transcribir múltiples clips en pipelines automatizados.
- Integración en aplicaciones de accesibilidad: el tamaño reducido (1,0 GB de repositorio) y la licencia Apache 2.0 permiten incorporar el transcriptor en herramientas de voz a texto de código abierto.
- Reconocimiento con vocabulario especializado: el sesgo hacia palabras especiales del decoder de ejemplo permite mejorar la precisión en dominios con términos técnicos o nombres propios.
- Evaluación comparativa de cuantización: los scripts de exportación en `scripts/nano-export/` sirven como referencia para reproducir el proceso de cuantización dinámica QUInt8 en otros modelos ASR.

## Benchmarks y rendimiento

Los datos disponibles comparan la exportación con el modelo original en transformers (fp32) sobre LibriSpeech:

| Condición | Exportación con signo (QInt8) | Original fp32 | Exportación sin signo (QUInt8) |
|---|---|---|---|
| Habla limpia (WER) | 1,49 % | 1,49 % | 0,24 % frente a 0,19 % (comparación greedy sobre 500 clips) |
| Ruido de ventilador a +5 dB (WER) | 2,30 % | 2,18 % | 0,58 % frente a 0,53 % |
| Audio de campo lejano (WER) | 2,04 % | 2,04 % | 0,23 % en ambos |

La comparación de la exportación sin signo frente a la exportación con signo, decodificando de forma greedy sobre 500 clips, difiere como máximo en 2 palabras de aproximadamente 4.200. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB en disco con pesos int8, por lo que la huella en memoria es del orden de 1 GB o inferior en CPU.
- GPU recomendadas: no disponible; el formato ONNX con ONNX Runtime permite ejecución en CPU y en GPU compatibles con los proveedores de ejecución de ONNX Runtime.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria libre, aunque no se documentan pruebas específicas.
- Opciones de despliegue: ONNX Runtime (requerido), con un bucle de decodificación propio alrededor del decoder; el ejemplo de referencia es el decoder Rust de beardictate en `crates/bd-asr/src/nano/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joeleaver/cohere-transcribe-2-nano-onnx | no disponible | no disponible | WER 1,49 % en LibriSpeech limpio (con signo); 0,24 % sin signo frente a 0,19 % del original | apache-2.0 | Hugging Face, ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | WER 1,49 % en LibriSpeech limpio (fp32) | apache-2.0 | Hugging Face, transformers |
| Modelos int8 de sherpa-onnx | no disponible | no disponible | no disponible | no disponible | sherpa-onnx |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas concretas más allá del modelo base y la referencia a los modelos int8 de sherpa-onnx mencionada en la model card.

## Limitaciones y advertencias

- Solo se ha verificado el idioma inglés; no hay garantía de funcionamiento en otros idiomas.
- El prompt de decodificación debe seguir el formato exacto con los ids 13764, 7, 4, 5, 221 y 62 para obtener puntuación y modo verbatim; un prompt incorrecto degrada la salida.
- Los archivos ONNX no son un transcriptor completo: requieren un bucle de decodificación externo que gestione la caché de autoatención, el tokenizador y la parada en `<|endoftext|>`.
- La caché de autoatención necesita una ranura ficticia inicial (`p = 1`, ceros) por una limitación de ONNX Runtime con tensores de longitud cero; la máscara debe ocultarla siempre.
- La primera revisión con pesos QInt8 falló en un equipo Windows con AMD Ryzen 7 7800X3D produciendo solo ". . . ."; se recomienda usar la revisión con pesos QUInt8 sin signo.
- El rendimiento con ruido de ventilador a +5 dB empeora respecto al original (2,30 % frente a 2,18 % en la versión con signo).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta exportación no incluyen garantías de precisión en dominios específicos.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/joeleaver/cohere-transcribe-2-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio beardictate: https://github.com/joeleaver/beardictate
- Decoder Rust de ejemplo: https://github.com/joeleaver/beardictate/tree/main/crates/bd-asr/src/nano/
- Scripts de exportación: https://github.com/joeleaver/beardictate/tree/main/scripts/nano-export/
