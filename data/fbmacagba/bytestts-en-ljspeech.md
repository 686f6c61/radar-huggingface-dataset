# fbmacagba/bytestts-en-ljspeech

## Resumen

BytesTTS voice en-ljspeech es un modelo de sintesis de voz (text-to-speech) de un solo hablante para ingles estadounidense, empaquetado en formato ONNX. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos de Coqui TTS `tts_models/en/ljspeech/vits` (release `v0.6.1_models`) al formato ONNX, realizada por el autor fbmacagba para el proyecto BytesTTS. El modelo resuelve el problema de desplegar TTS de calidad en entornos ligeros sin depender del stack original de PyTorch, con un unico fichero `model.onnx` de aproximadamente 114 MB.

La arquitectura subyacente es VITS (paper arXiv:2106.06103), un modelo generativo condicional de extremo a extremo que combina un encoder de texto, un predictor de duraciones y un decoder basado en normalizing flows y GAN, con salida de audio a 22.050 Hz mono. El modelo es fonema-dependiente: requiere espeak-ng 1.52.0 para la conversion de texto a fonemas, lo que condiciona su integracion en pipelines.

Su relevancia practica es acotada pero clara: ofrece una voz inglesa de dominio publico (entrenada con LJ Speech, licencia Apache-2.0) con verificacion criptografica SHA-256 de los ficheros y un manifiesto `voice.json` que fija licencias y atribucion. Es una opcion util para prototipado rapido, lectura de texto y aplicaciones embebidas donde el tamano y la portabilidad del formato ONNX priman sobre la expresividad o el multilingueismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada limitada por el texto a sintetizar, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (se distribuye un unico `model.onnx` de 114.265.684 bytes) |
| Idiomas soportados | ingles (`en`, variante estadounidense) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) + `config.json` + manifiesto `voice.json` |
| Frecuencia de muestreo | 22.050 Hz, mono, 16 bits |
| Hablantes | 1 (single-speaker) |
| Dependencia externa | espeak-ng 1.52.0 (fonemizacion) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es una conversion de pesos, no un reentrenamiento. La arquitectura original es VITS, un sistema de sintesis de extremo a extremo que integra en un unico modelo un encoder de texto condicionado por fonemas, un predictor de duraciones (con alineamiento monotono) y un decoder generativo que combina normalizing flows con un discriminador adversarial en entrenamiento. La salida es audio crudo a 22.050 Hz sin vocoder externo separado. El paper de referencia es arXiv:2106.06103.

El proceso de conversion documentado por el autor es notablemente riguroso: el checkpoint original de Coqui TTS se abrio exclusivamente dentro de un sandbox aislado sin red, tras un escaneo de pickle, usando `torch.load(weights_only=True)`. Cada peso se verifico contra un port en PyTorch de VITS propio de BytesTTS y despues se exporto a ONNX desde safetensors. La validacion reporta que el port coincide con la salida de Coqui TTS con duraciones identicas y una relacion senal-error de al menos 60 dB, y que el modelo ONNX coincide con el port con duraciones identicas y al menos 50 dB. No se documentan datos sobre volumen de tokens de entrenamiento ni sobre fases de RLHF o DPO, ya que el modelo hereda el entrenamiento original de Coqui sobre LJ Speech.

## Capacidades

- Sintesis de voz (text-to-speech) de un unico hablante en ingles estadounidense a partir de texto.
- Salida de audio WAV mono a 22.050 Hz, 16 bits.
- Control de velocidad de sintesis (el ejemplo de la model card usa `speed 1.0`).
- Carga mediante API Python (`BytesTTS.load`) o desde directorio local (`BytesTTS.load_path`), con verificacion SHA-256 de cada fichero contra `voice.json`.
- Uso por linea de comandos (`bytestts say ... --voice en-ljspeech -o hello.wav`).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Lectura de texto a voz en aplicaciones de accesibilidad: el modelo convierte articulos o contenido web en audio WAV a 22.050 Hz, adecuado para lectores de pantalla ligeros que no requieren expresividad emocional.
- Prototipado rapido de interfaces conversacionales: al cargarse como ONNX con una unica dependencia (espeak-ng), permite validar flujos de voz en pocos minutos sin montar el stack completo de Coqui TTS.
- Generacion de avisos y locuciones pregrabadas: para sistemas de megafonia, tutoriales o contenido educativo en ingles donde se necesita una voz consistente y de dominio publico con atribucion clara.
- Integracion en aplicaciones de escritorio o moviles con runtime ONNX: el fichero de 114 MB y la ausencia de dependencia de PyTorch facilitan el despliegue en entornos con recursos limitados.
- Pipeline de generacion de audiolibros o podcasts en ingles: sintesis por lotes de parrafos con velocidad ajustable, aunque sin control de prosodia avanzado.
- Verificacion de integridad en produccion: el manifiesto `voice.json` con SHA-256 permite auditar que los pesos desplegados no han sido alterados, util en entornos regulados.
- Base para experimentacion con TTS en ONNX: sirve como referencia para comparar calidad de conversion frente al modelo original de Coqui.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la conversion: relacion senal-error de al menos 60 dB entre el port PyTorch y Coqui TTS, y de al menos 50 dB entre el modelo ONNX y el port, con duraciones identicas en ambos casos. No hay datos de MOS, WER ni comparativas objetivas de calidad de sintesis.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX ocupa 114.265.684 bytes, por lo que la huella en memoria es del orden de cientos de MB incluyendo buffers de activacion.
- GPU recomendadas: no disponible; el modelo es lo bastante pequeno para ejecutarse en CPU, y no se documentan requisitos de GPU especificos.
- Cabe en GPU consumer: si, con margen amplio, aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime ONNX (via la libreria BytesTTS), con dependencia obligatoria de espeak-ng 1.52.0 para la fonemizacion. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| BytesTTS en-ljspeech (este) | no disponible | no aplica | en | Apache-2.0 | ONNX | Conversion de Coqui VITS LJSpeech; 1 hablante |
| Coqui TTS `tts_models/en/ljspeech/vits` | no disponible | no aplica | en | Apache-2.0 | PyTorch | Modelo original del que deriva; requiere stack Coqui |
| Piper (voces en_US) | no disponible | no aplica | en (multi) | MIT (segun voces) | ONNX | TTS ligero en ONNX con espeak-ng; orientado a embebido |
| Kokoro TTS | no disponible | no aplica | multi | Apache-2.0 | ONNX/PyTorch | TTS reciente con multiples voces; no comparable en calidad sin datos |

Los datos de parametros y rendimiento de las alternativas no estan disponibles en la informacion proporcionada; la comparativa se limita a licencia, formato y naturaleza del modelo.

## Limitaciones y advertencias

- Modelo de un solo hablante: solo reproduce la voz del hablante de LJ Speech (Linda Johnson); no permite cambio de voz ni estilo.
- Solo ingles estadounidense: no soporta otros idiomas ni acentos.
- Dependencia critica de espeak-ng 1.52.0: sin esta version la fonemizacion puede fallar o producir artefactos; es un requisito de despliegue no trivial en algunos entornos.
- Riesgo de uso indebido: la model card advierte explicitamente de no usar la voz para enganar a personas; al ser una voz sintetica de una persona real (Linda Johnson), existe riesgo de suplantacion.
- Sin benchmarks de calidad: no hay datos de MOS ni comparativas objetivas, por lo que la calidad percibida no esta cuantificada.
- Alucinacion en sentido estricto no aplica (no es un modelo de lenguaje), pero puede producir prosodia incorrecta o pronunciaciones erroneas en palabras fuera de vocabulario o nombres propios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero exige mantener la atribucion indicada en la model card (Coqui, Eren Golge, y el dataset LJ Speech de Keith Ito y Linda Johnson).
- Conversion, no reentrenamiento: cualquier mejora de calidad requeriria reentrenar el modelo original, no este ONNX.
- Fecha de creacion del repositorio (2026-11-18) posterior a la fecha actual de referencia; verificar disponibilidad y vigencia antes de integrar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fbmacagba/bytestts-en-ljspeech
- Repositorio BytesTTS: https://github.com/jared0565/bytesTTS
- Documentacion de instalacion de espeak-ng: https://github.com/jared0565/bytesTTS/blob/main/docs/knowledge-base/espeak-ng.md
- Paper VITS: https://arxiv.org/abs/2106.06103
- Dataset LJ Speech: https://keithito.com/LJ-Speech-Dataset/
- Proyecto espeak-ng: https://github.com/espeak-ng/espeak-ng
- Coqui TTS (origen de los pesos): https://github.com/coqui-ai/TTS
