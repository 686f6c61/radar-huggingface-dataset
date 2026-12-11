# espnet/acesinger_esp2_gan_svs_training_visinger2

## Resumen

El modelo `espnet/acesinger_esp2_gan_svs_training_visinger2` es un sistema de síntesis de voz cantada (singing voice synthesis, SVS) desarrollado por el equipo de ESPnet, concretamente empaquetado por el usuario `jjiang4` dentro del ecosistema ESPnet3. Resuelve el problema de generar audio cantado a partir de una partitura simbólica (notas con tono MIDI, letra y fonemas) y una secuencia de etiquetas fonéticas con sus tiempos, produciendo una forma de onda de audio a 44,1 kHz.

El modelo emplea la arquitectura VISinger2, una variante de VITS adaptada a la síntesis cantada que combina un encoder de texto, un encoder posterior, un flujo normalizador y un decodificador con generador armónico de 64 componentes. Con 107.319.495 parámetros (todos entrenables, en float32) y un tamaño de bundle de 429,28 MB, es un modelo compacto orientado a inferencia, no a generación de texto.

Es relevante en el contexto de la investigación en síntesis musical open source porque forma parte del corpus ACESinger (en mandarín) y se distribuye como un bundle reproducible de receta ESPnet3, lo que facilita su replicación y su uso en pipelines de investigación de voz cantada. La licencia CC-BY-NC-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VISinger2 (VITS adaptado a SVS): encoder de texto, encoder posterior, flujo y decodificador con generador armónico |
| Parametros totales | 107.319.495 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | zh (mandarín) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | bundle `model_pack` de ESPnet3 (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura VISinger2, una evolución de VITS para síntesis de voz cantada. El generador incluye un encoder de texto con 6 bloques, atención relativa, estilo macaron y activación swish (192 canales ocultos, 2 cabezas de atención, expansión FFN de 4), un encoder posterior convolucional de 8 capas, un flujo de 4 capas y un decodificador con escalas de sobremuestreo [8, 8, 4, 2] y 64 armónicos. El discriminador es de tipo VISinger2 con una escala y pooling de downsample promedio. La extracción de características usa fbank de 80 mels (n_fft 2048, hop 512, fmin 80, fmax 22050) a 44,1 kHz, con normalización global MVN y extracción de pitch mediante DIO (rango 80-810 Hz).

El entrenamiento se realizó sobre el corpus ACESinger con 4 dispositivos en un nodo, usando la tarea `GANSVSTask` de ESPnet3 y la receta `egs3/acesinger/esp2_gan_svs`. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables habitualmente en SVS). El bundle se generó copiando las salidas del experimento `training_visinger2` e incluyendo assets extra de la receta.

## Capacidades

- Síntesis de voz cantada a partir de partitura simbólica: recibe notas con tiempos de inicio/fin, letra, pitch MIDI y fonemas, más una secuencia de etiquetas fonéticas con timestamps.
- Generación de audio a 44,1 kHz en formato float32.
- Soporte multihablante: el parámetro `spks` está configurado a 31, por lo que el modelo contempla hasta 31 identidades de cantante (se selecciona mediante `sids`).
- Control de prosodia y entonación a través del pitch MIDI y los tiempos de las notas.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al mandarín (zh).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Investigación en síntesis cantada: reproducción de experimentos de la receta ACESinger con ESPnet3 para comparar variantes de VISinger2 y medir f0corr, MCD y SingMOS sobre el conjunto de test.
- Generación de demos musicales: a partir de una partitura MIDI con letra y fonemas en pinyin, el modelo produce una pista vocal cantada que puede mezclarse en maquetas.
- Prototipado de voces para videojuegos o aplicaciones interactivas: el soporte de 31 hablantes permite asignar timbres distintos a personajes sin reentrenar.
- Evaluación de métricas objetivas de SVS: el modelo sirve como baseline reproducible (f0corr 0,679, MCD 5,763) para comparar nuevos sistemas.
- Docencia y formación: ejemplo didáctico de pipeline completo ESPnet3 desde datos hasta inferencia con `InferenceModel.from_pretrained`.
- Adaptación a nuevos corpus: la receta y el bundle sirven de punto de partida para fine-tuning sobre otros corpus cantados en mandarín.
- Análisis de calidad perceptual: uso del SingMOS reportado (4,38) como referencia en estudios de percepción musical.

## Benchmarks y rendimiento

| Dataset | f0corr | f0rmse | MCD | SingMOS |
|---|---|---|---|---|
| test | 0,679 | 59,291 | 5,763 | 4,381 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en float32 dado el tamaño del bundle (429 MB) y los buffers (18 MB); el consumo real depende del tamaño del batch y de la longitud del audio generado.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; se entrenó con 4 dispositivos, pero la inferencia es ligera.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: el paquete `espnet3.publication.InferenceModel` de ESPnet3; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acesinger_esp2_gan_svs_training_visinger2 | 107,3 M | no aplica | f0corr 0,679; MCD 5,763; SingMOS 4,381 | CC-BY-NC-4.0 | Hugging Face (ESPnet) |
| Otros modelos SVS de ESPnet (p. ej. variantes VITS/DiffSinger en el mismo ecosistema) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Modelos SVS comerciales (p. ej. Synthesizer V, Vocaloid) | no disponible | no aplica | no disponible | propietaria | comercial |

No se dispone de datos verificables de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier despliegue en producto requiere autorización expresa.
- Idioma limitado al mandarín (zh); no se garantiza un rendimiento adecuado en otras lenguas.
- Riesgo de artefactos y alucinaciones acústicas: como todo modelo generativo de audio, puede producir ruidos, desafinaciones o inestabilidades en notas largas o transiciones complejas.
- Dependencia de la calidad de la partitura y de los fonemas de entrada: errores en los timestamps o en la transcripción fonética degradan la salida.
- Sesgos del corpus ACESinger: el timbre, el estilo y el registro reflejan la distribución del corpus de entrenamiento; puede no generalizar a otros estilos musicales.
- El modelo no es determinista en sentido estricto si se muestrea; la reproducibilidad depende de la configuración de inferencia.
- No se documentan limitaciones de longitud máxima de audio; conviene validar con fragmentos largos antes de producción.
- El bundle está pensado para ESPnet3; requiere esa librería y sus dependencias, lo que limita la portabilidad frente a formatos estándar como ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/espnet/acesinger_esp2_gan_svs_training_visinger2
- Repositorio ESPnet (origen del fork): https://github.com/Ting-Justin-Jiang/espnet
- Receta ACESinger en ESPnet3: `egs3/acesinger/esp2_gan_svs` (dentro del repositorio ESPnet)
- Documentación de ESPnet3: no disponible en la información proporcionada
- Paper de VISinger2: no disponible en la información proporcionada
- Paper de ACESinger: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
