# corygong/stt_en_conformer_ctc_small

## Resumen

El modelo `stt_en_conformer_ctc_small` es un sistema de reconocimiento automático del habla (ASR) en inglés basado en la arquitectura Conformer con función de pérdida CTC, distribuido a través del ecosistema NVIDIA NeMo. Lo publica el usuario `corygong` en Hugging Face y se trata de una variante de tamano "small" de la familia de modelos Conformer-CTC de NVIDIA, reempaquetada o redistribuida bajo la librería NeMo. Su proposito es convertir audio de voz en texto transcrito para aplicaciones de dictado, subtitulado y procesamiento de voz en tiempo real.

El modelo trabaja con audio mono a 16 kHz y devuelve una cadena de texto como salida. Su tamano reducido (repo de 0,1 GB) lo hace adecuado para despliegues con recursos limitados o para tareas de prototipado rapido, a costa de una precision inferior a la de los modelos Conformer de mayor tamano. La model card esta practicamente sin completar en las secciones de arquitectura, entrenamiento y limitaciones, por lo que buena parte de los detalles tecnicos no estan documentados por el autor.

La relevancia actual del modelo es limitada: se trata de una redistribucion de un checkpoint conocido, con solo 44 descargas y sin likes en el momento de la consulta, lo que sugiere un uso marginal. Aun asi, sirve como ejemplo de integracion con NeMo y como punto de partida para fine-tuning en dominios especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (Transformer con convoluciones), CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ASR por utterance, sin ventana declarada) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch/NeMo; no se listan variantes GGUF/ONNX) |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | checkpoint NeMo (PyTorch, `.nemo`/`.ckpt`); no se declaran safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un Conformer, es decir, un transformer que combina bloques de auto-atencion con capas convolucionales para capturar dependencias locales y globales en la secuencia de audio. La cabeza de salida es CTC (Connectionist Temporal Classification), lo que permite alinear audio y transcripcion sin necesidad de alineamientos forzados y facilita la decodificacion greedy o con beam search.

La model card no documenta el numero de parametros, el numero de tokens o horas de audio de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplicables en ASR). Los datasets listados en los metadatos son LibriSpeech, Common Voice 7.0, VCTK, Fisher Corpus, Switchboard-1, WSJ-0, WSJ-1 y National Singapore Corpus (partes 1 y 6), aunque el autor no detalla que splits ni que proporcion de cada uno se uso. Tampoco se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio mono a 16 kHz.
- Decodificacion CTC, con opcion de greedy o beam search segun la configuracion de NeMo.
- Inferencia por utterance y procesamiento por lotes de multiples ficheros de audio mediante `transcribe_speech.py`.
- Uso como checkpoint preentrenado para fine-tuning en otros dominios o acentos.
- No se declaran capacidades de traduccion, diarizacion, deteccion de idioma, tool calling ni agentes.
- No se declaran capacidades multimodales (vision, audio mas alla de la entrada de voz).

## Casos de uso

- Prototipado rapido de ASR: al ser un modelo "small" y ligero (repo de 0,1 GB), permite validar pipelines de transcripcion en local antes de escalar a modelos mayores.
- Subtitulado de videos en ingles: se puede integrar en un script de NeMo que recorra un directorio de audios y genere transcripciones por utterance.
- Fine-tuning en dominios especificos: sirve como punto de partida para adaptar el modelo a jerga tecnica, acentos o vocabulario propio con un conjunto de datos etiquetado.
- Dictado en aplicaciones de escritorio: su bajo coste computacional permite ejecutarlo en maquinas sin GPU dedicada, siempre que se acepte una precision moderada.
- Preprocesado de corpus de voz: transcripcion masiva de grabaciones para construir datasets de texto a partir de audio.
- Investigacion en ASR: comparacion de arquitecturas Conformer-CTC pequenas frente a variantes mayores o a modelos basados en attention encoder-decoder.

## Benchmarks y rendimiento

| Dataset | Metrica | Valor | Verificado |
|---|---|---|---|
| LibriSpeech (clean), test | WER | 8,1 | No (declarado por el autor) |

No se han publicado otros resultados de benchmarks en la informacion disponible. El unico dato es el WER de 8,1 en LibriSpeech clean, marcado como no verificado en el model-index.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamano del repo (0,1 GB) el checkpoint cabe holgadamente en GPUs consumer, aunque la VRAM real depende del lote y de la longitud de audio.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de tarjetas modernas; tambien es viable en CPU para volumentes bajos.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit['all']`), con scripts `transcribe_speech.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR NeMo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `corygong/stt_en_conformer_ctc_small` | no disponible | no disponible | 8,1 (no verificado) | CC-BY-4.0 | Hugging Face (NeMo) |
| `nvidia/stt_en_conformer_ctc_small` | no disponible | no disponible | no disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |
| `nvidia/stt_en_conformer_ctc_large` | no disponible | no disponible | no disponible en esta ficha | CC-BY-4.0 | Hugging Face (NeMo) |

No se dispone de datos verificados de los modelos comparables en la informacion proporcionada; la comparativa se limita a la familia Conformer-CTC de NVIDIA, de la que este modelo parece derivar.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado ni documentado.
- Entrenado con datasets publicos de voz, por lo que puede degradarse con jerga tecnica, vernacular o acentos no representados.
- Riesgo de alucinacion en la transcripcion: CTC puede producir sustituciones o palabras fuera de vocabulario en audio ruidoso.
- La model card esta sin completar en arquitectura, entrenamiento y limitaciones; el autor no aporta detalles sobre sesgos.
- El WER de 8,1 no esta verificado por un tercero.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos de los datasets de origen (algunos como Switchboard o Fisher tienen condiciones propias).
- No se declaran pesos en formatos alternativos (GGUF, ONNX, safetensors), lo que limita el despliegue fuera de NeMo.
- El modelo tiene un uso marginal en Hugging Face (44 descargas, 0 likes), lo que reduce la probabilidad de soporte o mantenimiento.

## Enlaces

- [Hugging Face: corygong/stt_en_conformer_ctc_small](https://huggingface.co/corygong/stt_en_conformer_ctc_small)
- [NVIDIA NeMo Toolkit (GitHub)](https://github.com/NVIDIA/NeMo)
