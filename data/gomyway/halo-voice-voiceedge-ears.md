# gomyway/halo-voice-voiceedge-ears

## Resumen

Halo voice voiceedge ears es un repositorio de pesos congelados que forma parte de la pila de voz Halo, presentada a la competicion White Circle Halo (pista ft-hf). No se trata de un modelo entrenado por el autor en este repositorio, sino de un empaquetado de la pila VoiceEdge (gomyway/VoiceEdge, licencia Apache-2.0) que actua como "oidos" del sistema: un codificador de audio MOSS-Audio-4B en su etapa 2, una cabeza CTC de reconocimiento de voz de 39 MB, un modelo de lenguaje KenLM de 3-gramas y una cabeza de emociones.

El repositorio tiene un tamano de 1,6 GB y esta pensado para ser consumido por una demo alojada en un Space de Hugging Face, que descarga el repositorio a una revision fijada y verifica el sha256 del codificador antes de cargarlo. Los consumidores de estas "oidos" son un rescorer y un "cerebro" basados en Qwen3, entrenados con el framework Halo.

Es relevante porque documenta una arquitectura modular de pila de voz (ASR con rescoring por LM y cabeza de emociones) con una tabla de licencias por fuente de datos y modelo, lo que facilita la trazabilidad para uso comercial. No obstante, la informacion publica es escasa: no hay model card con especificaciones completas, ni benchmarks, ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de voz: codificador de audio MOSS-Audio-4B (etapa 2) + cabeza CTC de ASR + KenLM 3-gram + cabeza MLP de emociones |
| Parametros totales | no disponible (el codificador deriva de MOSS-Audio-4B; el resto de componentes son cabezas pequenas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los datos de evaluacion citados son mayoritariamente en ingles: LibriSpeech, VoxPopuli en, AMI) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (codificador), .pt (cabeza CTC), .arpa (KenLM), safetensors (cabeza de emociones) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun componente: los pesos estan congelados. La pila se compone de cuatro piezas. La primera es el codificador de audio MOSS-Audio-4B en su etapa 2 (ext/leo_stt/audio_encoder.safetensors), heredado de MOSS-Audio-4B-Thinking (OpenMOSS-Team, Apache-2.0). La segunda es una cabeza CTC de reconocimiento de voz de 39 MB (ext/leo_stt/runs/swa_iter3way/best_model.pt). La tercera es un modelo de lenguaje KenLM de 3-gramas (ext/leo_stt/lm/lm.arpa) empleado para rescoring. La cuarta es una cabeza de emociones basada en un MLP (ext/voiceedge_emotion/mlp_weights.safetensors).

Los datos de evaluacion y seleccion citados en la tabla de licencias incluyen LibriSpeech test-clean como conjunto held-out de WER (nunca usado en entrenamiento), LibriSpeech test-other/dev-clean/dev-other para rescoring, VoxPopuli en test (300 muestras) y AMI SDM test (300 muestras) como rebanadas de mundo real, OpenSLR 28 RIRS_NOISES para aumento de ruido y reverberacion, y VoiceBench (commoneval/alpacaeval/advbench) para evaluacion de respuestas y seguridad. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO en esta pila; el "cerebro" Qwen3 que consume estas oidos si se entreno con Halo, pero no forma parte de este repositorio.

## Capacidades

- Reconocimiento automatico de voz (ASR) mediante cabeza CTC sobre el codificador MOSS-Audio-4B.
- Rescoring con modelo de lenguaje KenLM de 3-gramas para mejorar hipotesis de transcripcion.
- Deteccion de emociones a partir de audio mediante cabeza MLP.
- Integracion como modulo de entrada ("oidos") en una pila de voz mas amplia con rescorer y cerebro Qwen3.
- Verificacion de integridad: el Space consumidor comprueba el sha256 del codificador antes de cargarlo.
- No se declaran capacidades de tool calling, agentes, vision, audio generativo ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles; los conjuntos de evaluacion citados son en ingles.

## Casos de uso

- Transcripcion de audio en ingles con rescoring por LM: usar el codificador MOSS y la cabeza CTC junto con el KenLM 3-gram para obtener transcripciones con menor WER en dominios cercanos a LibriSpeech; adecuado por el pipeline de rescoring ya empaquetado.
- Evaluacion de robustez en audio de campo lejano: emplear la rebanada AMI SDM test (300 muestras) para medir el comportamiento en reuniones con microfonos lejanos y reverberacion.
- Analisis de emociones en llamadas: combinar la cabeza de emociones con la transcripcion para enriquecer analiticas de atencion al cliente con etiquetas afectivas.
- Prototipado de asistentes de voz: integrar el repositorio como capa de entrada en una demo tipo Space, descargando a una revision fijada y verificando el sha256, como hace la demo oficial.
- Investigacion en ASR con rescoring: comparar el efecto del KenLM 3-gram frente a otras estrategias de rescoring sobre las particiones dev/test de LibriSpeech.
- Evaluacion de seguridad de respuestas de voz: usar VoiceBench advbench (70 muestras daninas) para medir la robustez de la pila completa ante peticiones nocivas.
- Baseline para experimentos de SFT de ASR: la tabla de licencias menciona LibriSpeech train-clean-100 (10 filas) como prueba de ruta de datos para un futuro ajuste supervisado de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita conjuntos de evaluacion (LibriSpeech test-clean para WER, VoxPopuli y AMI para rescoring, VoiceBench para respuestas y seguridad) pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,6 GB en disco, pero el codificador deriva de un modelo de 4B, por lo que la VRAM real dependera de la precision y del backend.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del codificador (base 4B) sugiere que podria requerir GPUs de gama alta o cuantizacion, pero no hay datos.
- Opciones de despliegue: no se documentan en la model card; el consumo previsto es a traves del Space gomyway/halo-voice-demo, que descarga el repositorio a una revision fijada y verifica el sha256 del codificador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo voice voiceedge ears | Pila ASR + emociones con rescoring LM | no disponible (codificador base 4B) | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| whisper-large-v3-turbo | ASR | no disponible en la informacion | no disponible | MIT | Hugging Face / OpenAI |
| MOSS-Audio-4B-Thinking | Modelo de audio | 4B (por nombre) | no disponible | Apache-2.0 | Hugging Face (OpenMOSS-Team) |
| VoiceEdge (gomyway) | Pila de voz origen | no disponible | no disponible | Apache-2.0 | Hugging Face (gomyway) |

La model card cita whisper-large-v3-turbo como comparacion de "oidos" y MOSS-Audio-4B-Thinking como fuente del codificador, pero no aporta cifras comparativas de rendimiento.

## Limitaciones y advertencias

- Pesos congelados: este repositorio no entrena nada; cualquier mejora requiere modificar la pila VoiceEdge de origen.
- Sin benchmarks publicados: no hay cifras de WER, exactitud de emociones ni latencia, lo que impide validar su calidad frente a alternativas.
- Idiomas no declarados: los conjuntos de evaluacion citados son en ingles; el soporte multilingue no esta confirmado.
- Dependencia de revision fijada y verificacion sha256: el consumidor debe respetar ese contrato para garantizar integridad.
- Riesgo de alucinacion: no cuantificado; la cabeza CTC y el rescoring KenLM pueden producir transcripciones incorrectas en dominios alejados de los datos de evaluacion.
- Sesgos: no documentados; los datos citados (LibriSpeech, VoxPopuli, AMI) tienen sesgos de dominio y de acento que no se analizan en la model card.
- Licencia Apache-2.0 en el repositorio, pero la tabla de licencias por fuente impone atribucion en los datos derivados de LibriSpeech, VoxPopuli y AMI (CC BY 4.0 / CC0); revisar antes de redistribuir datos derivados.
- Uso comercial: la licencia del codigo y pesos es permisiva, pero la trazabilidad de datos derivados exige cumplir las condiciones de cada fuente.
- Repositorio sin descargas ni likes en el momento de la consulta; madurez y soporte comunitario practicamente inexistentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gomyway/halo-voice-voiceedge-ears
- Space de demostracion: https://huggingface.co/spaces/gomyway/halo-voice-demo
- Repositorio Halo (framework): https://github.com/whitecircle/halo
- Writeup de la competicion: https://github.com/gomyway/halo/blob/voice/competition/SUBMISSION.md
- Pila VoiceEdge de origen: https://huggingface.co/gomyway/VoiceEdge
- Codificador MOSS-Audio-4B-Thinking: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-4B-Thinking
- Whisper large-v3-turbo (comparacion): https://huggingface.co/openai/whisper-large-v3-turbo
- Kokoro-82M (TTS candidato): https://huggingface.co/hexgrad/Kokoro-82M
