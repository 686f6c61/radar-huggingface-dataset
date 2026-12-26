# mmmhusto/TTS-English

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) open source desarrollado por el usuario mmmhusto, orientado a inferencia local y en navegador. Combina un modelo acústico de 42 millones de parámetros con un vocoder de 18 millones, exportados a ONNX para ejecutarse con `onnxruntime` en CPU (servidor o portátil) y con `onnxruntime-web` en el navegador mediante WebGPU o WebAssembly. No requiere clave de API ni envía audio fuera del dispositivo.

El modelo cubre eslovaco (con un frontend de texto completo que resuelve números, fechas, horas, importes, porcentajes, abreviaturas, asimilación de sonoridad entre palabras, énfasis y ~360 nombres extranjeros) e inglés con dos voces fijas y clonación de voz a partir de 10-30 segundos de habla desde la versión v2.2. La arquitectura emplea flow matching para la generación acústica y decodificación por frases, con un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real.

El repositorio `mmmhusto/TTS-English` corresponde a la línea de inglés (etiquetas `v2.1`/`v2.2`), mientras que la rama `main` y `v5.2` sirven el paquete eslovaco (`tts_slovak`). Su relevancia radica en ofrecer TTS de calidad medida con pesos abiertos (CC BY-SA 4.0), código abierto, despliegue offline y un tamaño lo bastante reducido (repo de 2,1 GB, paquete web de ~150 MB) para ejecutarse en dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico + vocoder con flow matching (exportado a ONNX) |
| Parametros totales | 41.829.514 (metadatos del Hub); ~42 M acustico + ~18 M vocoder segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases, sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (repositorio TTS-English); eslovaco en la linea principal/v5.2 |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

Regulus es un sistema TTS en dos etapas: un modelo acustico de ~42 M de parametros basado en flow matching que genera representaciones de audio, seguido de un vocoder de ~18 M parametros (Regulus 5 por defecto; BigVGAN en la version v5.1). El conjunto se exporta a ONNX para su ejecucion con `onnxruntime` (CPU) y `onnxruntime-web` (WebGPU/WASM en navegador). Incluye decodificacion por frases que permite iniciar la reproduccion mientras se sigue generando el resto del texto, y un modo rapido en CPU con decodificador de 2 pasos + Vocos, aproximadamente 9 veces mas rapido que el tiempo real.

Los datos de entrenamiento declarados incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifica el numero total de horas de audio ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. El frontend de texto eslovaco incorpora reglas linguisticas explicitas (casos, sonoridad, enfasis, preguntas y pausas), con una tasa de error de caracteres de ~1,3 % en frases no vistas. Para ingles el paquete usa `g2p_en` como frontend de grafema a fonema.

## Capacidades

- Sintesis de voz en eslovaco e ingles, con salida a 24 kHz mono en float32 (numpy array o WAV).
- Frontend de texto eslovaco que resuelve numeros, fechas, horas, importes, porcentajes, abreviaturas, unidades de frecuencia, etiquetas tecnicas y ~360 nombres extranjeros.
- Dos voces fijas en ingles: `en_hifi_92_clean` (mujer, estilo audiolibro de estudio) y `en_dt_0` (hombre, conversacional).
- Clonacion de voz en ingles a partir de 10-30 segundos de habla (v2.2), con consentimiento del propietario de la voz.
- Modo rapido en CPU (~9x tiempo real) con decodificador de 2 pasos y vocoder Vocos.
- Streaming por frases: permite reproducir la primera frase mientras se sintetizan las siguientes.
- Ejecucion offline en dispositivo y en navegador (WebGPU o WebAssembly) sin API externa.
- Vocoder seleccionable: Regulus 5 (por defecto, ~13x mas rapido que BigVGAN en CPU) o BigVGAN (v5.1).
- No se declaran capacidades de tool calling, agentes ni vision; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de noticias y articulos en eslovaco: el frontend convierte fechas, horas, importes y porcentajes con las terminaciones de caso correctas ("Dňa 3. mája o 14:30 prišlo 250 ľudí"), lo que evita preprocesar el texto a mano.
- Audiolibros y narracion en ingles: la voz `en_hifi_92_clean` de estilo estudio y el streaming por frases permiten iniciar la reproduccion mientras se sigue sintetizando el resto del capitulo.
- Asistentes de voz offline en aplicaciones de escritorio o moviles: el paquete web de ~150 MB y la ejecucion con `onnxruntime` (solo `numpy`, `onnxruntime` y `soundfile` en eslovaco) permiten integrar TTS sin conexion a red ni costes por caracter.
- Accesibilidad web: `onnxruntime-web` con WebGPU o WebAssembly permite leer contenido de una pagina directamente en el navegador del usuario, sin enviar texto a servidores de terceros.
- Atencion al cliente y locuciones dinamicas en ingles: con la voz conversacional `en_dt_0` y el modo rapido en CPU (~9x tiempo real) se pueden generar respuestas habladas en tiempo casi real en hardware modesto.
- Personalizacion de voz con clonacion: a partir de 10-30 segundos de audio grabado con consentimiento se genera una voz propia para podcasts, avisos internos o interfaces de marca en ingles.
- Sistemas de anuncios y avisos en transporte o comercio: el streaming por frases y el bajo coste de inferencia en CPU permiten emitir mensajes por megafonia o pantallas mostrando horas e importes correctamente vocalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos (MMLU, MOS, etc.) en la informacion disponible. La model card si reporta metricas internas:

| Metrica | Valor |
|---|---|
| Tasa de error de caracteres (eslovaco, frases no vistas) | ~1,3 % |
| Velocidad en CPU modo rapido (ingles) | ~9x tiempo real |
| Regulus 5 vs BigVGAN en CPU (vocoder) | ~13x mas rapido, calidad medida similar |
| Velocidad global del modelo con Regulus 5 | ~2x mas rapido que con BigVGAN |

No hay comparativa publicada frente a otros sistemas TTS.

## Requisitos de hardware

- VRAM/CPU para inferencia: el modelo acustico (~42 M) mas el vocoder (~18 M) caben en CPU sin GPU; la model card no aporta requisitos de VRAM especificos ni por cuantizacion.
- GPU recomendadas: no se especifica ninguna; el diseno esta orientado a CPU (servidor o portatil) y a navegador con WebGPU.
- Caben en GPU de consumo: si, dado el tamano (~60 M de parametros totales), aunque no se documentan probado modelos concretos.
- Opciones de despliegue: `onnxruntime` en Python (paquetes `tts_slovak` y `tts_english`), `onnxruntime-web` en navegador (WebGPU/WASM); para ingles se usa PyTorch con `g2p_en`, `safetensors` y `soundfile`.
- Latencia y throughput: ~9x tiempo real en CPU con el modo rapido en ingles; ~13x mas rapido que BigVGAN con Regulus 5 frente a BigVGAN; sin cifras de latencia absoluta publicadas.
- Tamano en disco: repositorio de 2,1 GB; paquete web eslovaco ~150 MB; paquetes de ambos idiomas ~0,5 GB.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se han incluido parametros, contexto ni rendimiento de alternativas como Piper, Coqui XTTS o Kokoro).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Regulus (mmmhusto/TTS-English) | ~60 M (42 M + 18 M) | no disponible | ~9x tiempo real en CPU (modo rapido) | CC BY-SA 4.0 | Hugging Face, ONNX, navegador |
| Alternativas de la categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingue limitada: el repositorio `TTS-English` cubre ingles; el eslovaco vive en la linea `main`/`v5.2` y en el paquete `tts_slovak`, por lo que es necesario gestionar dos revisiones por separado.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a que las obras derivadas (incluidos los modelos reentrenados o adaptados) se distribuyan bajo la misma licencia.
- Clonacion de voz: requiere el consentimiento del propietario de la voz; el uso indebido puede derivar en problemas legales o eticos.
- Riesgo de errores en la lectura de texto: aunque el frontend eslovaco reduce los fallos (1,3 % CER), numeros, siglas o nombres extranjeros no contemplados pueden leerse incorrectamente.
- Calidad en ingles medida en dos voces fijas; la clonacion de voz depende de la cantidad y calidad del audio de referencia (10-30 s).
- No hay datos publicados de comparativas objetivas (MOS) ni de robustez multilingue ni de sesgos.
- Despliegue en navegador limitado por el soporte de WebGPU/WASM del navegador del usuario.
- No es un modelo de proposito general: no genera texto, no hace razonamiento ni tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mmmhusto/TTS-English
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Modelo relacionado (linea Regulus, eslovaco/ingles): https://huggingface.co/mmmhusto/Regulus
- Muestras de audio (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/streams-sro/trepal
  - https://huggingface.co/datasets/vsisik/voice-dataset-lili
  - https://huggingface.co/datasets/google/fleurs
  - https://huggingface.co/datasets/sarulab-speech/commonvoice22_sidon
  - https://huggingface.co/datasets/MikhailT/hifi-tts
  - https://huggingface.co/datasets/eustlb/dailytalk
