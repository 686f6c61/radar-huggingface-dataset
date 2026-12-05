# iapp/OpenThai2.1-ASR-Edge-20261205

## Resumen

OpenThai2.1 ASR Edge es un modelo de reconocimiento automático del habla (ASR) para tailandés desarrollado por iApp Technology, integrado en la familia OpenThai (anteriormente OpenThaiGPT). Se trata de un modelo compacto de 33,14 millones de parámetros basado en un encoder FastConformer con dos cabezas de salida (un transductor TDT y una cabeza CTC), diseñado específicamente para inferencia en CPU sin necesidad de GPU. Su relevancia radica en que ofrece transcripción de audio tailandés de alta calidad en hardware de consumo, con un archivo de pesos de solo 133 MB.

El modelo se entrenó desde pesos aleatorios sobre aproximadamente 4.500 horas de audio en tailandés y se distribuye bajo la OpenThai Community License 1.0, que permite uso comercial a organizaciones con ingresos anuales de hasta 10 millones de dólares. Procesa audio de 16 kHz mono con 80 bandas log-mel y genera texto tailandés sin puntuación, con números escritos como palabras.

Según la model card, en las seis categorías de la clasificación pública de ASR tailandés obtiene un 16,45 % de tasa de error de caracteres (CER) ponderada, frente al 22,70 % de Typhoon ASR Edge, un modelo abierto de tamaño y forma de red equivalentes. La mejora se concentra en reuniones, dialecto isan, habla leída y vídeo en línea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 16 capas, 256 de ancho, 4 cabezas de atención, un frame de salida cada 80 ms) con dos cabezas: TDT y CTC; clase NeMo `EncDecHybridRNNTCTCBPEModel` |
| Parámetros totales | 33,14 millones (encoder 26,13 M, red de predicción TDT 4,59 M, red conjunta 1,89 M, cabeza CTC 0,53 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo no streaming; procesa una utterance completa, recomendado cortar en pausas, ~30 s por fragmento) |
| Tipos de cuantización | no disponible (pesos en 32 bits; se distribuyen grafos ONNX sin cuantización indicada) |
| Idiomas soportados | tailandés (th) |
| Licencia | OpenThai Community License 1.0 |
| Formato de pesos | `.nemo` (133 MB, 32 bits, ambas cabezas) y ONNX (encoder 115 MB + decoder TDT 26 MB, o grafo CTC de 117 MB) |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer de 16 capas con dimensión 256 y 4 cabezas de atención, que produce un frame de salida cada 80 ms. Sobre el encoder se montan dos cabezas: un transductor Token-and-Duration (TDT) y una cabeza CTC, ambas gestionadas por la clase `EncDecHybridRNNTCTCBPEModel` de NeMo. Se trata de un modelo de utterance completa, no de streaming. El tokenizador es SentencePiece BPE con 2.048 piezas que cubren tailandés, letras latinas y dígitos.

El entrenamiento se realizó desde pesos aleatorios sobre aproximadamente 4.500 horas de audio en tailandés. La model card no detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no disponibles). La innovación principal es la doble cabeza de decodificación: la TDT ofrece mayor precisión (110× tiempo real en CPU Xeon con 8 hilos) y la CTC mayor velocidad (185× tiempo real en las mismas condiciones), permitiendo elegir el compromiso precisión/velocidad en despliegue. Con ONNX Runtime y un clip por núcleo se alcanzan 590× tiempo real en 8 núcleos.

## Capacidades

- Transcripción de voz a texto en tailandés con salida sin puntuación y números escritos como palabras.
- Decodificación con dos cabezas seleccionables: TDT (más precisa) y CTC (aproximadamente 1,7 veces más rápida, algo menos precisa).
- Procesamiento de audio de cualquier duración mediante corte en pausas con los scripts incluidos (`transcribe.py`).
- Inferencia en CPU sin GPU, tanto con NeMo como con ONNX Runtime (sin PyTorch).
- Soporte de audio de 16 kHz mono con 80 bandas log-mel.
- No es un modelo streaming; no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad monolingüe: solo tailandés.

## Casos de uso

- Transcripción de reuniones: el modelo obtiene un CER del 21,17 % con micrófonos cercanos y del 56,19 % con micrófonos lejanos, por lo que es adecuado para actas automáticas en salas con micrófono próximo, cortando el audio en pausas con `transcribe.py`.
- Subtitulado de vídeo en línea: con un CER del 12,60 % en GigaSpeech 2, puede generar subtítulos tailandeses para plataformas de vídeo en pipelines por lotes en CPU.
- Procesamiento de habla leída y locuciones: el CER del 8,06 % en TVSpeech lo hace apto para transcribir noticias, podcasts y contenido locutado.
- Reconocimiento de dialecto isan: con un CER del 5,58 %, cubre un nicho poco atendido por modelos genéricos de ASR tailandés.
- Transcripción de corpus académicos multilingües: el CER del 7,21 % en FLEURS permite procesar datasets de evaluación y investigación en tailandés sin GPU.
- Despliegue en dispositivos edge y portátiles: con 133 MB de pesos y unos 0,5 GB de memoria con ONNX Runtime, cabe en un MacBook Pro (60 minutos de audio en 21 segundos) o en servidores CPU de 8 hilos (una hora de audio en unos 33 segundos).
- Integración en servicios backend sin GPU: el runner ONNX solo requiere NumPy, ONNX Runtime, SentencePiece y soundfile, lo que simplifica el despliegue en contenedores ligeros.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, %), método de la clasificación pública de ASR tailandés, medición del autor:

| Grupo de test | OpenThai2.1 ASR Edge | Typhoon ASR Edge |
|---|---|---|
| FLEURS | 7,21 | no disponible |
| Isan | 5,58 | no disponible |
| TVSpeech | 8,06 | no disponible |
| GigaSpeech 2 | 12,60 | no disponible |
| Reuniones, micrófonos cercanos | 21,17 | no disponible |
| Reuniones, micrófonos lejanos | 56,19 | no disponible |
| Promedio ponderado | 16,45 | 22,70 |

Rendimiento en CPU (Intel Xeon Platinum 8468, 8 hilos, un clip a la vez): 110× tiempo real con TDT y 185× con CTC. Con ONNX Runtime y un clip por núcleo: 590× tiempo real en 8 núcleos. En los 900 clips de desarrollo, el CER con ONNX iguala al decodificado con NeMo (9,41 con TDT en ambos; 10,40 frente a 10,43 con CTC).

## Requisitos de hardware

- Memoria: aproximadamente 0,5 GB con ONNX Runtime (560 MB con cabeza TDT, 480 MB con cabeza CTC).
- GPU: no necesaria; el modelo está diseñado para CPU. No se han publicado requisitos de GPU.
- CPU: funciona en Apple silicon (macOS) y Linux; medido en Intel Xeon Platinum 8468 con 8 hilos.
- Cabe en cualquier portátil de consumo: un MacBook Pro transcribe 60 minutos de audio en 21 segundos.
- Despliegue: NeMo Speech (versión 3.1.0, commit `cf724ac`) con PyTorch 2.13.0 CPU, o ONNX Runtime con solo NumPy, SentencePiece, soundfile y huggingface_hub.
- Throughput: 110×–185× tiempo real con NeMo en 8 hilos; hasta 590× con ONNX Runtime y un clip por núcleo.
- No se indican requisitos para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER (promedio ponderado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1 ASR Edge | 33,14 M | utterance completa (no streaming) | 16,45 % | OpenThai Community License 1.0 | Hugging Face (iapp) |
| Typhoon ASR Edge | mismo tamaño y forma de red (según la model card) | no disponible | 22,70 % | no disponible | arXiv 2611.39339 |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica que ambos modelos corren a la misma velocidad y que en programas de entrevistas de televisión están igualados; la diferencia a favor de OpenThai2.1 se concentra en reuniones, dialecto isan, habla leída y vídeo en línea.

## Limitaciones y advertencias

- Solo soporta tailandés; no es multilingüe.
- No es un modelo streaming: requiere procesar utterances completas, cortando el audio en pausas para grabaciones largas.
- Rendimiento muy degradado con micrófonos lejanos (CER del 56,19 % en reuniones con micrófonos lejanos), lo que limita su uso en salas sin micrófono próximo.
- Salida sin puntuación y con números escritos como palabras; requiere postprocesado para texto formateado.
- Riesgo de alucinación y errores en nombres propios, siglas y términos técnicos no cubiertos por el tokenizador de 2.048 piezas.
- Licencia restrictiva para grandes empresas: el uso comercial es gratuito solo para organizaciones con ingresos anuales de hasta 10 millones de dólares; por encima se requiere licencia adicional.
- No se han publicado datos sobre sesgos demográficos ni sobre composición detallada del dataset de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados reportados por el autor.
- No se especifican tipos de cuantización disponibles ni soporte para frameworks de serving estándar (vLLM, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Paper de Typhoon ASR Edge (referencia comparativa): https://arxiv.org/abs/2611.39339
- Repositorio NeMo Speech (commit de referencia): https://github.com/NVIDIA-NeMo/Speech
- Script de transcripción incluido: `transcribe.py` en el repositorio del modelo
- Runner ONNX incluido: `onnx/edge_onnx.py` en el repositorio del modelo
- Licencia: archivo `LICENSE` en el repositorio del modelo
