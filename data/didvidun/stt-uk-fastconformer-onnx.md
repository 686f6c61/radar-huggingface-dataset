# DidVidun/stt-uk-fastconformer-onnx

## Resumen

El modelo `DidVidun/stt-uk-fastconformer-onnx` es una conversion a ONNX de un sistema de reconocimiento automatico del habla (ASR) en ucraniano, basado en la arquitectura FastConformer con decodificacion CTC. El modelo original es `nvidia/stt_ua_fastconformer_hybrid_large_pc`, desarrollado por NVIDIA, y ha sido convertido por NeonIH mediante NeMo Toolkit y ONNX Runtime para su uso con el runtime sherpa-onnx, lo que permite inferencia offline sin dependencias de Python en produccion.

Se trata de un modelo mono-idioma (ucraniano, uk-UA) entrenado sobre aproximadamente 153 horas de habla ucraniana, con un WER reportado de en torno al 5,65 % sobre MCV12. Su relevancia reside en que ofrece una alternativa ligera (437 MB en ONNX) y desplegable en CPU para transcripcion de audio en ucraniano, un idioma con cobertura limitada en modelos ASR multilingues, y con soporte de puntuacion y vocabulario de 1025 tokens.

El repositorio tiene un tamano de 0,5 GB y esta publicado bajo licencia CC-BY-4.0, heredada del modelo original de NVIDIA. La informacion disponible sobre arquitectura interna, datos de entrenamiento detallados y benchmarks es limitada y se circunscribe a lo declarado en la model card del autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer con subsampling) + cabeza CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float, sin variantes cuantizadas declaradas) |
| Idiomas soportados | ucraniano (uk-UA) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`model.onnx`, 437 MB) + `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura es un encoder FastConformer, una variante eficiente del Conformer que reduce el coste computacional mediante subsampling de la secuencia de entrada (factor de subsampling declarado: 8) y atencion con pooling por bloques. Sobre el encoder se situa una cabeza de decodificacion CTC, lo que permite decodificacion no autorregresiva y streaming offline sencillo. La normalizacion de features es `per_feature`, y el vocabulario consta de 1025 tokens (1024 en `tokens.txt` mas el token CTC blank).

El entrenamiento original corresponde a NVIDIA sobre aproximadamente 153 horas de audio en ucraniano, segun declara la model card. No se detalla la composicion exacta del dataset, el numero de pasos, ni si hubo etapas de fine-tuning adicionales o aumentacion de datos. La conversion a ONNX se realizo con NeMo Toolkit y ONNX Runtime, y el modelo se integra con sherpa-onnx bajo el tipo `nemo_ctc`.

## Capacidades

- Reconocimiento automatico del habla en ucraniano (transcripcion de audio a texto).
- Funcionamiento offline, sin necesidad de conexion a internet.
- Soporte de puntuacion en la salida transcrita.
- Modelo mono-idioma: no realiza traduccion ni reconocimiento de otros idiomas.
- Inferencia en CPU con latencia declarada de aproximadamente 400 ms por frase corta.
- Integracion mediante sherpa-onnx en Python y C# (API `OfflineRecognizer`).
- No dispone de tool calling, agentes, vision ni capacidades multimodales.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ucraniano: el modelo convierte audio a texto con puntuacion, adecuado para generar actas o resumenes posteriores en entornos donde no se permite enviar audio a servicios en la nube.
- Subtitulado de contenido audiovisual ucraniano: al ejecutarse offline y en CPU, puede integrarse en pipelines de postproduccion para generar subtitulos preliminares que luego se revisan manualmente.
- Asistentes de voz embebidos: su tamano compacto (437 MB) y su inferencia en CPU lo hacen viable en dispositivos de borde o servidores sin GPU para comandos y dictado en ucraniano.
- Atencion al cliente en ucraniano: transcripcion de llamadas o mensajes de voz para su analisis, clasificacion o enrutamiento, aprovechando el soporte de puntuacion para mejorar la legibilidad del texto generado.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala de audio ucraniano para construir o anotar corpus, con la ventaja de no depender de APIs externas.
- Aplicaciones de accesibilidad: dictado por voz para personas con movilidad reducida en entornos ucranianos, ejecutandose localmente y sin latencia de red.
- Digitalizacion de archivos de audio historicos o administrativos en ucraniano, donde el WER declarado (~5,65 % en MCV12) es suficiente para tareas de indexacion y busqueda.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| WER en MCV12 (ucraniano) | ~5,65 % | Dato declarado en la model card, heredado del modelo original de NVIDIA |
| Latencia (CPU, frase corta) | ~400 ms | Dato declarado por el autor de la conversion |

No se han publicado resultados adicionales de benchmarks (por ejemplo, sobre otros conjuntos como FLEURS o Common Voice distintas de MCV12) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU; en GPU, el modelo ONNX de 437 MB requiere aproximadamente 1-2 GB de memoria considerando overhead de runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no se requiere hardware de gama alta. Funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050 o superior, RTX 20/30/40, etc.).
- Opciones de despliegue: sherpa-onnx (Python, C#, C++, Java, etc.) con proveedor CPU o CUDA; tambien es posible usar ONNX Runtime directamente.
- Latencia y throughput: aproximadamente 400 ms por frase corta en CPU con 4 hilos, segun la model card; no se dispone de datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| DidVidun/stt-uk-fastconformer-onnx | no disponible | no aplica | uk | CC-BY-4.0 | ONNX |
| nvidia/stt_ua_fastconformer_hybrid_large_pc | no disponible | no aplica | uk | CC-BY-4.0 | NeMo (.nemo) |
| Whisper large-v3 (OpenAI) | ~1550 M | 30 s de audio | multilingue (incluye uk) | MIT | safetensors, GGML, etc. |
| Vosk uk models | no disponible | no aplica | uk | Apache 2.0 (modelos) | Kaldi/ONNX |

La comparativa con Whisper large-v3 es relevante porque Whisper cubre ucraniano de forma multilingue, pero con mayor tamano y menor especializacion. El modelo de NVIDIA es el origen directo de esta conversion y comparte arquitectura y pesos, diferenciandose en el formato (NeMo frente a ONNX). Los modelos Vosk ofrecen alternativas ligeras para ucraniano, aunque con arquitecturas y calidades no directamente comparables segun la informacion disponible.

## Limitaciones y advertencias

- Modelo mono-idioma: solo transcribe ucraniano; el audio en otros idiomas producira salidas incorrectas o vacias.
- Riesgo de alucinacion o transcripciones erroneas en audio con ruido, acentos marcados o vocabulario tecnico no visto en entrenamiento.
- El WER del ~5,65 % procede de MCV12 y puede no generalizar a dominios como llamadas telefonicas, audio medico o jerga.
- La model card no detalla sesgos demograficos ni geograficos del corpus de entrenamiento; se desconoce su comportamiento en variedades dialectales del ucraniano.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero exige mantener la atribucion a NVIDIA y al autor de la conversion; conviene revisar los terminos exactos antes de su integracion en productos.
- No se distribuyen pesos en otros formatos (GGUF, safetensors) ni variantes cuantizadas, lo que limita optimizaciones adicionales de despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una conversion reciente y poco validada por la comunidad.
- No se especifican requisitos de version de ONNX Runtime ni de sherpa-onnx, lo que puede causar incompatibilidades en entornos antiguos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DidVidun/stt-uk-fastconformer-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/stt_ua_fastconformer_hybrid_large_pc
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx
- Perfil del autor de la conversion: https://huggingface.co/NeonIH
