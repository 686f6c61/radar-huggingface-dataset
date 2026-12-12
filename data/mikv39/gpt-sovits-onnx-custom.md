# mikv39/gpt-sovits-onnx-custom

## Resumen

GPT-SoVITS v2Pro ONNX for CPU es un conjunto de pesos convertidos y cuantizados del modelo de sintesis de voz GPT-SoVITS v2Pro, empaquetados en formato ONNX para su ejecucion en CPU sin GPU. Lo publica el usuario mikv39 en Hugging Face y esta pensado para el runtime en Rust GPT-SoVITS ONNX RS, construido sobre ONNX Runtime. El modelo resuelve el problema de desplegar clonacion de voz zero-shot de calidad en entornos sin acelerador grafico, incluyendo dispositivos Android arm64.

El repositorio incluye dos variantes: `quality/` (2,45 GB, dirigida a CPU de escritorio, con BERT y G2PW en INT8 y T2S/VITS en FP32) y `mobile/` (1,95 GB, para Android arm64, con frontend de texto y T2S cuantizados, decodificador T2S en INT4 y KV cache compartida). Ambas sintetizan voz a 32 kHz mono a partir de un WAV de referencia y su transcripcion, y soportan sintesis en streaming adaptativo o por utterance completa.

La relevancia actual reside en que permite clonar una voz con 3-10 segundos de audio de referencia en hardware de consumo, sin dependencia de CUDA, con latencias medidas de 396 ms hasta el primer PCM en un Galaxy S25 Ultra. El modelo base es lj1995/GPT-SoVITS, y los pesos convertidos se distribuyen bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS v2Pro (T2S autoregresivo + VITS + SSL + speaker encoder + frontend de texto BERT/G2PW) exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (sintesis por utterance; streaming adaptativo por bloques) |
| Tipos de cuantizacion | INT8 (BERT y G2PW en `quality/`), INT4 (decodificador T2S en `mobile/`), FP32 (T2S y VITS en `quality/`) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos convertidos); modelo base con licencia declarada MIT |
| Formato de pesos | ONNX (grafos `vits.onnx`, `vits_non_streaming.onnx`, `vits_ref.onnx`, mas frontend, T2S, SSL, speaker encoder y G2P) |

## Arquitectura y entrenamiento

El modelo es una conversion a ONNX del GPT-SoVITS v2Pro original, que combina un modulo T2S (texto a tokens semanticos) de tipo autoregresivo con un decodificador VITS que genera la forma de onda, apoyado por un modelo SSL y un speaker encoder para la condicion de voz de referencia. Cada bundle incluye grafos separados para el frontend de texto, el T2S, el SSL, el speaker encoder, el G2P de ingles y la sintesis de onda. Se ofrecen tres grafos VITS: `vits.onnx` para streaming adaptativo (emite PCM mientras se decodifican los tokens semanticos), `vits_non_streaming.onnx` para sintesis completa y `vits_ref.onnx` para condicionamiento de referencia con entrada `ge` cacheada.

Los pesos proceden de los checkpoints oficiales `s1v3.ckpt` y `v2Pro/s2Gv2Pro.pth` del repositorio lj1995/GPT-SoVITS. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; se trata de un modelo de TTS, por lo que el ajuste fino por preferencias no es el mecanismo habitual. La innovacion tecnica destacable es la cuantizacion selectiva por modulo (INT8 solo en BERT y G2PW, INT4 solo en el decodificador T2S en movil) y el diseno de streaming adaptativo con KV cache compartida para reducir latencia en CPU.

## Capacidades

- Sintesis de voz (text-to-speech) a 32 kHz mono con clonacion de voz zero-shot a partir de un WAV de referencia y su transcripcion exacta.
- Streaming adaptativo: emision de PCM mientras se decodifican los tokens semanticos, con time to first PCM bajo.
- Sintesis por utterance completa mediante el grafo no streaming.
- Soporte bilingue chino e ingles, con frontend de texto dedicado (BERT y G2PW para el chino, G2P especifico para el ingles).
- Ejecucion en CPU sin GPU, incluyendo dispositivos Android arm64.
- Condicionamiento de referencia mediante speaker encoder y grafos VITS con entrada `ge` cacheada.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Clonacion de voz en aplicaciones de escritorio sin GPU: usando el bundle `quality/` y el runtime GPT-SoVITS ONNX RS, se puede generar voz personalizada a partir de una grabacion de 3-10 segundos, adecuado para prototipos y demos en equipos sin CUDA.
- Audiolibros y narracion automatizada: la sintesis a 32 kHz mono y el soporte de utterance completa permiten generar locuciones largas en lote en CPU de servidor, sin coste de GPU.
- Asistentes de voz en Android: el bundle `mobile/` con decodificador T2S en INT4 y streaming adaptativo (RTF 0,265 y 396 ms hasta el primer PCM en un Galaxy S25 Ultra) encaja en apps moviles que necesitan respuesta hablada de baja latencia.
- Localizacion de contenido zh-en: el frontend bilingue con G2PW y G2P de ingles permite doblar o narrar contenido en chino e ingles con una misma voz de referencia.
- Accesibilidad y lectura de pantalla: integracion en lectores de pantalla o sistemas de asistencia que requieren TTS local, offline y con voz personalizable.
- Investigacion en TTS y evaluacion de cuantizacion: los grafos ONNX separados por modulo permiten medir el impacto de INT8 e INT4 en calidad y latencia, y comparar streaming frente a no streaming.
- Integracion en pipelines Rust: el runtime es una libreria Rust sobre ONNX Runtime, lo que facilita incorporar el TTS en servicios backend ya escritos en Rust.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son mediciones de latencia del bundle `mobile` en un Galaxy S25 Ultra con ONNX Runtime 1.30.0 y pool de CPU compartido de cuatro hilos, tres ejecuciones en caliente con semilla fija 42 y primer bloque de 16 tokens:

| Metrica | Valor |
|---|---|
| Time to first PCM (mediana) | 396 ms |
| RTF de sintesis (mediana) | 0,265 |
| Plataforma de medida | Galaxy S25 Ultra, Android arm64, CPU |
| Runtime | ONNX Runtime 1.30.0, 4 hilos |

No se han publicado resultados de benchmarks de calidad (MOS, similitud de hablante, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para inferencia en CPU.
- Almacenamiento: 2,45 GB para `quality/` y 1,95 GB para `mobile/` (directorio sin comprimir en el dispositivo).
- CPU de escritorio: bundle `quality/`, con BERT y G2PW en INT8 y T2S/VITS en FP32; no se especifican requisitos minimos de nucleos.
- Android arm64: bundle `mobile/`, validado en Galaxy S25 Ultra con cuatro hilos de CPU.
- GPU: no requerida; no se documenta soporte de aceleracion por GPU en la informacion disponible.
- Despliegue: runtime GPT-SoVITS ONNX RS (revision `b0f2c5a` o posterior) sobre ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: mediana de 396 ms hasta el primer PCM y RTF de 0,265 en el dispositivo movil de referencia; no hay datos de throughput para escritorio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Despliegue CPU |
|---|---|---|---|---|---|---|
| GPT-SoVITS v2Pro ONNX (este) | TTS zero-shot con clonacion | no disponible | no aplica | zh, en | Apache-2.0 (convertidos) / MIT (base) | Si, ONNX Runtime en escritorio y Android |
| GPT-SoVITS v2Pro original (lj1995) | TTS zero-shot con clonacion | no disponible | no aplica | zh, en, ja, ko, yue (segun version) | MIT declarada | Requiere conversion; orientado a PyTorch/CUDA |
| XTTS v2 (Coqui) | TTS zero-shot multilingue | no disponible | no aplica | multilingue | Coqui Public Model License (no comercial) | Posible via exportacion, no es el objetivo |
| Piper | TTS ligero por voces | no disponible | no aplica | multiples voces | MIT | Si, orientado a CPU y dispositivos embebidos |

La comparativa se limita a caracteristicas generales porque no hay datos de benchmarks de calidad compartidos en la informacion disponible. Frente a Piper, este modelo ofrece clonacion de voz zero-shot en lugar de voces preentrenadas fijas; frente a XTTS v2, la licencia Apache-2.0 de los pesos convertidos facilita el uso comercial, aunque la licencia del modelo base debe verificarse.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se documentan otros idiomas.
- Requiere un WAV de referencia mono PCM16 y su transcripcion exacta; transcripciones imprecisas degradan la clonacion.
- No hay datos publicados de calidad (MOS, similitud de hablante) ni de robustez ante ruido en la referencia.
- El bundle `mobile` usa INT4 en el decodificador T2S, lo que puede reducir la calidad frente al bundle `quality` en FP32.
- Depende de un runtime especifico (GPT-SoVITS ONNX RS, revision `b0f2c5a` o posterior) y de ONNX Runtime; no es compatible directamente con otros motores de inferencia habituales.
- La licencia del modelo base figura como MIT en su model card, pero los modelos auxiliares conservan sus terminos upstream; conviene revisarlos antes de uso comercial.
- Riesgo de uso indebido de clonacion de voz: no se documentan mecanismos de consentimiento ni marcas de agua en la informacion disponible.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, por lo que la validacion por la comunidad es muy limitada.
- No se documentan sesgos linguisticos especificos ni tasas de alucinacion; en TTS el riesgo analogo es la mala pronunciacion o prosodia inadecuada.

## Enlaces

- Hugging Face: https://huggingface.co/mikv39/gpt-sovits-onnx-custom
- Runtime GPT-SoVITS ONNX RS: https://github.com/bailu-dev/gpt-sovits-onnx-rs
- Guia de compilacion y uso en Android: https://github.com/bailu-dev/gpt-sovits-onnx-rs#android-真机构建与使用
- Metodologia de benchmark del motor: https://github.com/bailu-dev/gpt-sovits-onnx-rs/blob/main/doc/perf_record.md
- Pesos preentrenados GPT-SoVITS: https://huggingface.co/lj1995/GPT-SoVITS
- Repositorio upstream GPT-SoVITS: https://github.com/RVC-Boss/GPT-SoVITS
