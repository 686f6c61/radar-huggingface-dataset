# cstr/tiny-voca-GGUF

## Resumen

Tiny-Voca GGUF es la conversion a formato GGUF/ggml del modelo TTS `oddadmix/tiny-voca-arabic-code-switching`, realizada por el usuario de Hugging Face `cstr` para el backend `tiny-voca` de CrispASR. El modelo resuelve sintesis de voz (text-to-speech) en arabe estandar moderno con palabras en ingles intercaladas (code-switching), como ocurre al hablar de trabajo o tecnologia (`اجتماع الـ team على Zoom`). Es relevante porque permite inferencia TTS ligera en CPU con un modelo de solo 4,54 millones de parametros, salida mono a 24 kHz y dos voces seleccionables (`arcs_male` y `arcs_female`).

La arquitectura no es VITS, sino Tiny-Voca v2: un transformer feed-forward con modulos de encoder, prosodia y acustica, mas una cabeza source-filter guiada por pitch con pulso armonico en el dominio STFT. El modelo se entreno desde cero sobre aproximadamente 133 horas de habla sintetica y soporta un inventario de 86 simbolos IPA arabe + ingles con lexico ingles de 124.926 palabras y glosario vocalico arabe de 19.829 palabras. Se publican tres variantes GGUF (F16, F32 y una etiquetada como q4_0 que en realidad conserva F32 en casi todos los tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny-Voca v2 (transformer feed-forward con head source-filter guiada por pitch, no VITS) |
| Parametros totales | 4.539.211 (4,54 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS por frames; hop 256 muestras, 10,67 ms por frame) |
| Tipos de cuantizacion | F32 (referencia), F16 (por defecto), q4_0 (etiquetado asi pero con tensores principalmente F32) |
| Idiomas soportados | Arabe estandar moderno (ar) e ingles (en), con code-switching entre ambos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF / ggml (184 tensores); origen en `model.safetensors` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Tiny-Voca v2 definida por Muhammed Nazeem (`n4ze3m/tiny-voca`, Apache-2.0) y entrenada por `oddadmix`. Consta de 4 bloques de encoder, 2 de prosodia y 5 acusticos con atencion rotatoria, convolucion depthwise y FFN (192 canales, 4 cabezas, FF de 640), con un hop de 256 muestras (10,67 ms por frame). La cabeza de sintesis es source-filter: genera un tren de pulsos armonicos de banda limitada y ruido gaussiano, moldeados en el dominio STFT mediante filtros de cepstrum complejo variables en el tiempo (FFT de sintesis 512/128, ruido 256/64, cepstra 80+16/32, `voicing_gate=true`, `pulsed_noise=false`). Los parametros de geometria y el front-end de texto (86 simbolos, 2 voces, lexico ingles de 124.926 palabras derivado de CMUdict y glosario vocalico arabe de 19.829 palabras derivado de CATT) estan embebidos en el GGUF.

El entrenamiento se realizo desde cero sobre el dataset `oddadmix/tiny-voca-arabic-code-switching-dataset`, con aproximadamente 133 horas de habla sintetica. No se indica en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La conversion a GGUF se hizo con `models/convert-tiny-voca-to-gguf.py` de CrispASR desde la revision `3b44d63ef4e4c81ba412dbeb81afed1ea909e807` de `model.safetensors`, con verificacion bit-a-bit de los 184 tensores frente a los pesos F32 originales (diferencias maximas de 1,43e-06 en encoder, 4,77e-06 en prosodia y 9,06e-06 en acustica frente a PyTorch).

## Capacidades

- Sintesis de voz (text-to-speech) en arabe estandar moderno con palabras inglesas intercaladas (code-switching).
- Dos voces seleccionables: `arcs_male` (indice 0, por defecto) y `arcs_female` (indice 1), ambas sinteticas.
- Control de velocidad mediante `--tts-speed` (reescala duraciones) y de tono mediante `--tts-pitch-shift` (suma al log F0).
- Reproducibilidad bit-exacta con `--seed` fijo (mismo seed, mismo audio).
- Salida mono a 24 kHz en float32.
- Front-end integrado con inventario de 86 simbolos IPA, lexico ingles CMUdict y glosario vocalico arabe CATT.
- No se indica soporte de tool calling, razonamiento multi-paso, vision ni audio como entrada en la informacion disponible.

## Casos de uso

- Asistentes de voz en empresas arabo-parlantes que mezclan terminos tecnicos en ingles: el modelo sintetiza frases como `اجتماع الـ team على Zoom` de forma natural gracias a su entrenamiento especifico en code-switching ar/en con 133 h de datos sinteticos.
- Generacion de audiolibros o noticias en arabe con insercion de nombres propios y terminos en ingles: el inventario IPA de 86 simbolos y el lexico ingles de 124.926 palabras permiten pronunciar correctamente prestamos lexicos.
- Sistemas de atencion al cliente con voz masculina o femenina intercambiable: las dos voces `arcs_male` y `arcs_female` cubren escenarios de genero sin reentrenar.
- Integracion en aplicaciones embebidas o de bajo consumo: con 4,54 M de parametros y solo 13 MB en F16, cabe en dispositivos con CPU ARM y no requiere GPU.
- Prototipado rapido de TTS en entornos de desarrollo con CrispASR: la CLI (`crispasr --backend tiny-voca -m auto --tts "..."`) permite sintetizar sin montar un stack Python/PyTorch.
- Doblaje y locucion de contenido tecnico en video: el control de `--tts-speed` y `--tts-pitch-shift` permite ajustar ritmo y tono al metraje.
- Investigacion en modelos TTS pequenos y code-switching: el modelo sirve como referencia reproducible (verificacion bit-a-bit de tensores frente a PyTorch, seed determinista).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un modelo TTS. La model card reporta verificaciones cualitativas y de paridad numerica:

| Prueba | Resultado |
|---|---|
| Paridad F32 GGUF vs PyTorch (encoder) | 1,43e-06 max abs |
| Paridad F32 GGUF vs PyTorch (prosodia) | 4,77e-06 max abs |
| Paridad F32 GGUF vs PyTorch (acustica) | 9,06e-06 max abs |
| Verificacion de 184 tensores en conversion | bit-a-bit correcta |
| Reproducibilidad de los 3 ficheros GGUF | byte-a-byte desde `model.safetensors` |
| Prueba ASR cruzada (Moonshine-tiny EN, Jais-ASR AR) | reportada en docs de CrispASR, sin cifras en la informacion proporcionada |
| Latencia y throughput | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo en F16 ocupa 13,2 MB y en F32 22,2 MB.
- GPU recomendadas: no necesarias; al ser un modelo de 4,54 M de parametros funciona en CPU.
- Dispositivos de consumo: cabe en Apple M1 (validado en la model card), CPUs ARM y cualquier x86 moderna.
- Opciones de despliegue: backend `tiny-voca` de CrispASR (`crispasr-cli` con `--backend tiny-voca` y `-m auto`, `tiny-voca-f16`, `tiny-voca-q4_0` o `tiny-voca-f32`).
- Latencia y throughput: no disponible en numeros absolutos; el aviso de validacion reporta el probe de 177 frames / 45.312 muestras en CPU Apple M1, pero no se ofrecen tiempos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-Voca Arabic code-switching GGUF (este) | 4,54 M | Transformer + source-filter | ar + en (code-switching) | Apache-2.0 | HF (`cstr/tiny-voca-GGUF`) |
| Tiny-Voca base (`n4ze3m/tiny-voca`) | no disponible | Tiny-Voca (original) | no disponible | Apache-2.0 | HF |
| Tiny-Voca Arabic code-switching (upstream `oddadmix/...`) | 4,54 M | Tiny-Voca v2 | ar + en | Apache-2.0 | HF (formato safetensors) |

El modelo upstream en PyTorch y esta conversion comparten pesos; la diferencia esta en el formato (safetensors vs GGUF), el runtime (PyTorch vs CrispASR) y la verificacion bit-a-bit de la conversion. Frente al Tiny-Voca original de `n4ze3m`, esta variante esta especializada en code-switching arabe-ingles con dos voces.

## Limitaciones y advertencias

- Voces sinteticas: el GGUF lleva `crispasr.voice.speaker_identity = synthetic`, por lo que no debe asumirse la existencia de personas reales detras de las voces.
- Dataset de entrenamiento sintetico (aproximadamente 133 h de habla sintetica): el comportamiento en voces humanas reales no esta documentado en la informacion disponible.
- Soporte unicamente de arabe estandar moderno e ingles, con code-switching. No se indica soporte de dialectos arabes, otros idiomas ni entonacion expresiva.
- La variante etiquetada `q4_0` no contiene realmente tensores Q4_0: la model card indica que la receta de cuantizacion conserva F32 en casi todos los pesos, por lo que no debe esperarse el ahorro de memoria ni la degradacion tipica de esa cuantizacion.
- No hay benchmarks estandar publicados que permitan comparar calidad subjetiva de voz frente a otros TTS.
- El sistema depende del front-end de CrispASR (lexico CMUdict con licencia propia documentada en `phonemizer/LICENSE.cmudict` y glosario CATT, Apache-2.0).
- La licencia Apache-2.0 permite uso comercial, pero cualquier redistribucion debe mantener los avisos y la licencia upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cstr/tiny-voca-GGUF
- Modelo base: https://huggingface.co/oddadmix/tiny-voca-arabic-code-switching
- Dataset: https://huggingface.co/datasets/oddadmix/tiny-voca-arabic-code-switching-dataset
- Codigo y backend CrispASR: https://github.com/CrispStrobe/CrispASR
- Tiny-Voca de referencia (n4ze3m): https://huggingface.co/n4ze3m/tiny-voca
- Documento de validacion F32 vs PyTorch: https://github.com/CrispStrobe/CrispASR/blob/main/docs/validation/tiny-voca-20261231.md
- JSON de cuantizacion: https://github.com/CrispStrobe/CrispASR/blob/main/docs/validation/tiny-voca-quant-20261231.json
