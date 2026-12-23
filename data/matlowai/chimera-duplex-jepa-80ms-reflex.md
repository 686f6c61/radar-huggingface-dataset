# MATLOWAI/chimera-duplex-jepa-80ms-reflex

## Resumen

Chimera Duplex-JEPA 80ms Reflex es un conjunto de dos "organos" neuronales de audio directo desarrollados por MATLOWAI, disenados para funcionar como capa de reflejos upstream de cualquier LLM de texto en sistemas de voz full-duplex. El modelo base declarado es OpenMOSS-Team/MOSS-Audio-8B-Instruct, sobre cuyas representaciones internas se construyen dos cabezales ligeros: Duplex-JEPA v5 (387,29 KB, 323,7k parametros), que resuelve la deteccion de turnos de palabra en cinco estados conversacionales, y un Speech Activity Detector (SAD) detached de 20 ms (1,265 MB, 662,1k parametros), que actua como puerta causal frente a musica de fondo densa.

La propuesta aborda dos problemas clasicos de los asistentes de voz: la latencia de los VAD tradicionales (que esperan 500-800 ms de silencio o disparan falsos positivos con musica) y la penalizacion de alineacion de 80 ms de los esquemas de polling neuronal. La solucion combina un micro-onset causal de 20 ms (50 Hz) con representaciones asincronas de 80 ms extraidas de MOSS-0.6B y MOSS-Audio-8B-Instruct, logrando un barge-in de cuatro fases en 63,8 ms de media y cero falsos positivos sobre 24 pistas FLAC instrumentales a 0 dB no vistas durante el entrenamiento.

Es relevante ahora porque los pipelines de voz agente (interrupcion natural, backchannel, turn-taking) exigen latencias por debajo de los 100 ms sin sacrificar robustez acustica, y este repositorio publica los pesos bajo Apache-2.0 con un diseno de inferencia estrictamente causal y sin etapa de speech-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezales neuronales ligeros (Duplex-JEPA v5 y SAD detached) sobre representaciones congeladas de MOSS-0.6B y MOSS-Audio-8B-Instruct; doble reloj 20 ms / 80 ms |
| Parametros totales | 323,7k (Duplex-JEPA v5) + 662,1k (SAD) = aprox. 985,8k en los dos organos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por tramas de 20 ms / 50 Hz) |
| Tipos de cuantizacion | No disponible; el SAD se publica en BF16 puro |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los dos organos leen representaciones neuronales continuas de audio sin etapa intermedia de reconocimiento de voz. Duplex-JEPA v5 combina un cabezal de micro-onset causal de 20 ms (50 Hz, 0,39 ms por tick en GPU) con caracteristicas asincronas de 80 ms extraidas de MOSS-0.6B (capas [B8, B16, B24, B31]) y MOSS-Audio-8B-Instruct (capas [L2, L7, L15, L35]), fusionadas sobre cinco estados conversacionales: IDLE, WAIT, YIELD_SPEAK, BACKCHANNEL y BARGE_IN. El SAD detached es un detector de actividad de voz estrictamente causal con stop-gradient, ventana deslizante de 50 Hz sobre MOSS-0.6B [8, 16, 24, 31] mas 24 dimensiones de DSP rapido, con umbral tau_sad = 0,4798.

El entrenamiento se evalua con tres semillas sobre un conjunto Suite A no visto (93,1% de exactitud en la clasificacion de cinco vias, AUROC zero-shot de 0,8281 en Wait/Yield) y con pruebas de estres sobre 24 pistas musicales FLAC/BabySlakh a 0 dB sin fuga de datos de entrenamiento. El diseño de doble reloj evita la penalizacion de alineacion de 80 ms del polling neuronal clasico: el micro-onset de 20 ms detecta la interrupcion dentro de la trama y el SAD filtra musicas densas sin anadir latencia. No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Deteccion de actividad de voz (SAD) estrictamente causal a 50 Hz con supresion de falsos positivos sobre musica instrumental densa a 0 dB.
- Clasificacion de turnos de palabra en cinco estados conversacionales: IDLE, WAIT, YIELD_SPEAK, BACKCHANNEL y BARGE_IN.
- Deteccion de barge-in (interrupcion del usuario) en cuatro fases con latencia media de 63,8 ms y jitter de ±6,50 ms.
- Micro-onset sub-trama de 20 ms para alinear interrupciones que caen a mitad de bin de 80 ms.
- Backchannel y yield speaking como estados diferenciados, utiles para agentes conversacionales naturales.
- Procesamiento de audio directo (direct neural audio) sin transcripcion intermedia.
- Inferencia en GPU con tick combinado de 1,11 ms p50 (0,63 ms SAD + 0,48 ms fast-tick).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision ni tool calling: el modelo es exclusivamente un modulo de reflejos acusticos.

## Casos de uso

- Agentes de voz full-duplex con interrupcion natural: el sistema detecta barge-in en 40-60 ms (segun configuracion de 1 o 2 ticks de histeresis) y permite que el usuario corte al asistente sin esperar ventanas de silencio de 500-800 ms.
- Atencion al cliente telefonica automatizada: el SAD detached mantiene 0/24 falsos positivos sobre musica de fondo a 0 dB, lo que evita que el bot se active por hilo musical o ruido ambiental en llamadas reales.
- Asistentes de voz en entornos con musica (coches, auriculares, altavoces inteligentes): la supresion de falsos positivos sobre FLAC instrumental permite operar en escenarios donde los VAD clasicos disparan continuamente.
- Turn-taking en sistemas multiagente de voz: los cinco estados (IDLE, WAIT, YIELD_SPEAK, BACKCHANNEL, BARGE_IN) permiten coordinar cuando el asistente debe callar, ceder el turno o emitir un backchannel.
- Preprocesado upstream de LLMs de texto: los organos se colocan antes de cualquier LLM sin modificar sus pesos, de modo que un pipeline existente puede ganar reflejos de voz sin reentrenar el modelo principal.
- Deteccion de inicio de habla en pipelines de transcripcion en streaming: el micro-onset de 20 ms reduce la latencia de arranque frente a esquemas de polling de 80 ms, mejorando la alineacion de marcas temporales.
- Sistemas de grabacion y diarizacion en tiempo real: el SAD causal con stop-gradient sirve como puerta de actividad para segmentar audio antes de enviarlo a un ASR o a un modelo de audio mayor.

## Benchmarks y rendimiento

| Arm / Configuracion (histéresis) | FP musica 0 dB (FLAC / BSlakh) | FP IDLE | BARGE_IN humano limpio (p50 · pre-FP) | BARGE_IN sobre FLAC 0 dB (p50 · pre-FP) | Tick GPU combinado p50 |
|---|---:|---:|---|---|---:|
| Duplex-JEPA v5 sin guarda (2 ticks, 40 ms) | 24/24 (16/16 · 8/8) | 2/16 | 16/16 (40,0 ms · 16 pre-FP) | 16/16 (20,0 ms · 16 pre-FP) | 0,48 ms |
| SAD causal de referencia 80 ms (2 ticks) | 1/24 (1/16 · 0/8) | 0/16 | 16/16 (120,0 ms · 0 pre-FP) | 16/16 (120,0 ms · 0 pre-FP) | No disponible |
| SAD 20 ms + Duplex-JEPA v5 (2 ticks, 40 ms, por defecto) | 0/24 (0/16 · 0/8) | 0/16 | 16/16 (60,0 ms · 0 pre-FP) | 16/16 (60,0 ms · 0 pre-FP) | 1,11 ms |
| SAD 20 ms + Duplex-JEPA v5 (1 tick, 20 ms, baja latencia) | 0/24 (0/16 · 0/8) | 0/16 | 16/16 (40,0 ms · 0 pre-FP) | 16/16 (40,0 ms · 0 pre-FP) | 1,11 ms |

Otros resultados reportados en la model card: 93,1% de exactitud en Suite A no vista con tres semillas, AUROC zero-shot de 0,8281 en Wait/Yield, KL exacto de 0,00000000 con fast_gate=0, y significacion estadistica p = 5,96e-8 para la supresion de falsos positivos sobre musica. Los controles negativos (SAD invertido y SAD con orden aleatorio) degradan el rendimiento, lo que respalda que la senal proviene del organo y no de un artefacto.

## Requisitos de hardware

- Los organos suman menos de 1 MB de parametros (323,7k + 662,1k), por lo que el coste de VRAM de los cabezales es despreciable.
- El coste real proviene de las representaciones congeladas de MOSS-0.6B y MOSS-Audio-8B-Instruct que alimentan los cabezales; la VRAM necesaria depende del modelo base y de su cuantizacion, dato no disponible en la informacion proporcionada.
- GPU recomendadas: no se especifican modelos concretos; el tick combinado de 1,11 ms p50 se reporta en GPU.
- No se confirma compatibilidad con GPU de consumo; el modelo base de 8B sugiere que se requiere al menos una GPU con VRAM suficiente para MOSS-Audio-8B-Instruct, pero no hay cifras publicadas.
- Opciones de despliegue: libreria `custom` con safetensors; la model card referencia `matlowai/KVDeck` y `matlowai/hyperflare-inference` como stack de inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tick GPU combinado de 1,11 ms p50 (0,63 ms SAD + 0,48 ms fast-tick); Duplex-JEPA v5 solo, 0,39 ms p50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimera Duplex-JEPA 80ms Reflex (MATLOWAI) | 323,7k + 662,1k en cabezales | No disponible (tramas de 20 ms) | 0/24 FP musica 0 dB, 63,8 ms barge-in, 93,1% Suite A | Apache-2.0 | Hugging Face (37 descargas) |
| SAD causal de referencia 80 ms (mencionado en la model card) | No disponible | No disponible | 1/24 FP musica 0 dB, 120,0 ms barge-in | No disponible | No disponible |
| VAD clasicos (mencionados como linea base) | No disponible | No disponible | 24/24 FP sobre FLAC 0 dB, 500-800 ms de espera | No disponible | No disponible |

No se dispone de datos de otros modelos comparables con cifras verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un modulo de reflejos acusticos, no un LLM: no genera texto, no razona ni soporta tool calling por si mismo.
- Requiere las representaciones internas de MOSS-0.6B y MOSS-Audio-8B-Instruct; no es autonomo y su despliegue depende de esos modelos base.
- No se documentan sesgos conocidos ni evaluaciones multilingues; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion no aplica en el sentido clasico, pero si existe riesgo de falsos positivos o negativos en condiciones acusticas fuera de la distribucion de evaluacion (musica 0 dB, FLAC, BabySlakh).
- La evaluacion se limita a conjuntos Suite A, FLAC no vistos y BabySlakh; no hay datos publicados sobre ruido de fondo no musical, reverberacion, codecs telefonicos o audio de baja calidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base (MOSS-0.6B y MOSS-Audio-8B-Instruct) antes de produccion.
- El recuento de parametros de la ficha de Hugging Face aparece sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.
- El repositorio tiene 37 descargas y 0 likes, por lo que no hay validacion externa de la comunidad.
- La libreria es `custom`, lo que implica integracion manual con el stack `KVDeck` / `hyperflare-inference` y no un despliegue estandar.

## Enlaces

- Hugging Face: https://huggingface.co/MATLOWAI/chimera-duplex-jepa-80ms-reflex
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Instruct
- Repositorio KVDeck: https://github.com/matlowai/KVDeck
- Repositorio hyperflare-inference: https://github.com/matlowai/hyperflare-inference
- PlatoEar v5: https://huggingface.co/MATLOWAI/platoear-moss-to-qwen4-35b
- SteerSpeech-CH3v5b y JELAR v4: https://huggingface.co/MATLOWAI/chimera-qsa-self-gated-adapter-qwen4-35b
- PlatoKey / PlatoKey-VL: https://huggingface.co/MATLOWAI/platokey-qwen4-35b-to-h3
