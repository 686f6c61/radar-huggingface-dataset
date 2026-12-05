# AfriSpeech/africa-female-vc

## Resumen

africa-female-vc es un modelo de conversion de voz (voice conversion) desarrollado por AfriSpeech, construido sobre Seed-VC. Su funcion es transformar una grabacion de voz en una voz femenina africana sintetica preservando el contenido linguistico original, es decir, las palabras pronunciadas se mantienen intactas mientras cambia la identidad vocal. El modelo se distribuye como un checkpoint de Seed-VC afinado sobre un subconjunto limpio de 60 minutos del dataset africa-female-speech-v2.

El modelo resuelve un problema concreto: la escasez de voces sinteticas de calidad para lenguas africanas en sistemas TTS y de doblaje. A diferencia de un TTS convencional, no genera habla desde texto, sino que convierte audio en audio, lo que permite reutilizar grabaciones existentes en cualquier idioma y dotarlas de una voz africana consistente. La model card indica que el modelo funciona con habla en cualquier lengua, incluidas lenguas que nunca vio durante el entrenamiento, y ofrece 21 voces integradas en su libreria de inferencia.

El checkpoint se apoya en la arquitectura de Seed-VC (DiT con encoder Whisper small y decoder vocoder Wavenet/BigVGAN) y se publica con licencia GPL-3.0. El repositorio ocupa 0,4 GB y no incluye pesos en formato safetensors ni GGUF estandar, sino el formato propio de Seed-VC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seed-VC: DiT (Diffusion Transformer) con encoder Whisper small y decoder vocoder Wavenet + BigVGAN pruned |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo audio-audio; los clips de evaluacion son de 4-12 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Cualquier idioma en entrada (entrenado con 21 lenguas africanas; evaluado en 41) |
| Licencia | GPL-3.0 |
| Formato de pesos | formato propio de Seed-VC (checkpoint `.pth`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `DiT_seed_v2_uvit_whisper_small_wavenet_bigvgan_pruned.pth` de Plachta/Seed-VC, con la configuracion `config_dit_mel_seed_uvit_whisper_small_wavenet.yml`. Seed-VC es un sistema de conversion de voz zero-shot que combina un encoder de contenido basado en Whisper small, un Diffusion Transformer (DiT) que modela el espectrograma mel y un vocoder Wavenet con BigVGAN podado para reconstruir la forma de onda. La conversion se realiza por difusion, con un numero de pasos configurable (la evaluacion usa 50 pasos).

El afinado se realizo sobre el dataset AfriSpeech/africa-female-speech-v2-best60, descrito como los 60 minutos mas limpios de africa-female-speech-v2. La model card no detalla el numero total de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo poco habitual en modelos de conversion de voz. La innovacion principal es que el ajuste fino transfiere a lenguas no vistas: segun la model card, el modelo supera a Seed-VC zero-shot en 27 de 37 lenguas no presentes en el entrenamiento.

## Capacidades

- Conversion de voz audio-a-audio: transforma una grabacion en una voz femenina africana manteniendo el contenido linguistico.
- Independencia de idioma en la entrada: acepta habla en cualquier lengua, incluidas lenguas no vistas durante el entrenamiento.
- 21 voces integradas en la libreria, no ligadas a idiomas concretos: cualquier voz funciona con habla en cualquier lengua.
- Preservacion de contenido medida con ASR (CER) frente a la transcripcion original.
- Interfaz de linea de comandos y libreria instalable via pip (`africa-female-vc convert-file`).
- Demo publica en Hugging Face Spaces.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada distinto de voz.

## Casos de uso

- Doblaje y localizacion de contenido: convertir las voces de grabaciones originales en una voz femenina africana consistente para series, documentales o material educativo, manteniendo las palabras y el sincronismo aproximado.
- Produccion de audiolibros y narracion: transformar lecturas grabadas por un narrador en una de las 21 voces integradas, reduciendo la necesidad de contratar locutoras para cada proyecto.
- Generacion de voces sinteticas para TTS y asistentes: usar la conversion como paso previo o complementario para dotar de timbre africano a corpus de voz existentes destinados a entrenar sistemas de sintesis.
- Preservacion y documentacion de lenguas africanas: convertir grabaciones de campo en una voz de referencia uniforme para materiales de aprendizaje, respetando el contenido original.
- Prototipado de personajes en videojuegos y medios interactivos: asignar una voz femenina africana a un personaje a partir de grabaciones de prueba, con 21 opciones de timbre.
- Investigacion en conversion de voz multilingue: evaluar la transferencia a lenguas no vistas, ya que la model card publica resultados en 41 lenguas y permite reproducir el protocolo de CER.
- Accesibilidad y adaptacion de contenido: adaptar grabaciones existentes a una voz mas clara o consistente para materiales de aprendizaje de idiomas.

## Benchmarks y rendimiento

La model card publica resultados de preservacion de contenido medidos como CER de omniASR-CTC-300M-v2 (sherpa-onnx) sobre el audio convertido frente a la transcripcion fuente. El conjunto de evaluacion es de 105 clips (5 por lengua) del split de validacion de v2, convertidos a una voz de referencia no vista de la misma lengua con 50 pasos de difusion. El suelo (floor) es el mismo ASR sobre el audio original sin convertir.

| Sistema | CER | Sobre el suelo |
|---|---:|---:|
| Grabaciones reales (floor) | 15,02 | - |
| Seed-VC zero-shot (`seed-uvit-whisper-small-wavenet`) | 22,57 | +7,55 |
| africa-female-vc | 18,73 | +3,71 |

Resultados fuera de dominio sobre AfriSpeech/youversion-african-speech (4 clips de 4-12 s por lengua, cada uno convertido a una voz integrada distinta):

| Grupo | Lenguas | Floor | Zero-shot | africa-female-vc | Mejor en |
|---|---:|---:|---:|---:|---:|
| Fuera de dominio (nunca entrenadas) | 37 | 20,85 | 34,96 (+14,1) | 30,98 (+10,1) | 27/37 |
| Control (lenguas de entrenamiento, fuente nueva) | 4 | 16,27 | 31,73 (+15,5) | 25,37 (+9,1) | 3/4 |

Por lengua en el conjunto de validacion (5 clips cada una), el modelo mejora el CER respecto a zero-shot en la mayoria de casos; destacan Amharic (16,7 frente a 20,8), Oromo (12,7 frente a 22,0), Sepedi (15,5 frente a 27,4) y Shona (14,1 frente a 24,2). En cambio, empeora en Chichewa (11,7 frente a 11,2), Hausa (21,2 frente a 19,9), Tsonga (20,2 frente a 19,7) y Yoruba (50,7 frente a 37,1). En el conjunto fuera de dominio, las lenguas mas debiles son Tashelhayt, Mankanya, Fon, Dan y Shilluk (+20 a +42 sobre el suelo), varias de ellas fuertemente tonales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 0,4 GB, lo que sugiere un modelo de tamano moderado, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. Por la arquitectura (Whisper small + DiT + vocoder) es plausible que quepa en GPU de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; no se especifica.
- Opciones de despliegue: libreria propia `africa-female-vc` (pip, con CLI) y el repositorio Seed-VC. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo audio-audio.
- Latencia y throughput: no disponibles. La evaluacion usa 50 pasos de difusion, lo que condiciona el coste de inferencia, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CER en el conjunto de validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| africa-female-vc | Conversion de voz (Seed-VC) | no disponible | audio-audio | 18,73 | GPL-3.0 | Hugging Face + pip |
| Seed-VC zero-shot (`seed-uvit-whisper-small-wavenet`) | Conversion de voz | no disponible | audio-audio | 22,57 | segun Seed-VC | GitHub Plachtaa/Seed-VC |
| Modelos TTS comerciales multilingues | Texto a voz | no disponible | no aplica | no comparable | propietaria | APIs comerciales |

La comparativa directa solo es posible frente a Seed-VC zero-shot, del que este modelo es un afinado. No se dispone de datos de otros sistemas de conversion de voz especificos para lenguas africanas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion; conviene revisar la compatibilidad con el producto antes de integrarlo.
- Riesgo de perdida de contenido: el CER sube respecto al audio original en todas las lenguas evaluadas; en Yoruba el CER convertido (50,7) es peor que el original (48,5) y que zero-shot (37,1).
- Lenguas debiles: Tashelhayt, Mankanya, Fon, Dan y Shilluk muestran degradaciones de +20 a +42 puntos de CER; Tarifit, Luba-Lulua y Kikuyu no son informativas porque el propio ASR falla en el audio real.
- Sesgo de dominio: el modelo se entreno con 60 minutos de voz femenina africana; puede no generalizar bien a otros registros, edades, acentos o condiciones acusticas.
- Evaluacion limitada: 5 clips por lengua en el conjunto de validacion y 4 clips por lengua fuera de dominio; la propia model card advierte que diferencias de uno o dos puntos son ruido.
- No hay datos publicados sobre sesgos demograficos, alucinacion de contenido (insercion de palabras no presentes) ni comportamiento en audio ruidoso.
- No se documentan requisitos de hardware ni latencia, lo que dificulta planificar despliegues en produccion.
- El formato de pesos es propio de Seed-VC, no estandar (safetensors/GGUF), lo que limita la portabilidad a otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AfriSpeech/africa-female-vc
- Repositorio y libreria: https://github.com/AfriSpeech/africa-female-vc
- Demo: https://huggingface.co/spaces/AfriSpeech/africa-female-vc-demo
- Seed-VC (base): https://github.com/Plachtaa/seed-vc
- Dataset de entrenamiento: https://huggingface.co/datasets/AfriSpeech/africa-female-speech-v2-best60
- Dataset de validacion: https://huggingface.co/datasets/AfriSpeech/africa-female-speech-v2
- Dataset fuera de dominio: https://huggingface.co/datasets/AfriSpeech/youversion-african-speech
