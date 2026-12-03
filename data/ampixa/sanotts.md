# ampixa/sanoTTS

## Resumen

sanoTTS es una familia de voces neuronales de síntesis de habla (text-to-speech) de tamano extremadamente reducido, desarrollada por ampixa. El nombre proviene del nepalí *sano* (सानो), que significa "pequeño", y describe con precision su propuesta: modelos de entre 104.215 y 2.272.145 parametros que sintetizan voz en tiempo real sin necesidad de nube ni NPU, incluyendo su ejecucion en un microcontrolador ESP32-S3 de unos 3 dolares o directamente en el navegador mediante WebAssembly.

El modelo resuelve el problema de desplegar TTS neuronal en entornos con recursos minimos: dispositivos embebidos, navegadores sin backend y sistemas sin aceleracion hardware. La variante `heart-nano` completa el pipeline texto-a-audio de 24 kHz en 200.726 parametros (104.215 para la voz en streaming y 96.511 para el modelo G2P), ejecutandose en NumPy sobre un unico hilo de CPU.

El repositorio, con 559.535 descargas y 90 likes, aloja 31 voces en 17 idiomas, con pesos en formato GGUF y safetensors, licencia GPL-3.0 y una huella por voz de entre 337 KB y 8,7 MB. Es relevante ahora porque demuestra que la sintesis neuronal de voz de calidad aceptable cabe en presupuestos de computo de tres ordenes de magnitud por debajo de los modelos TTS convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz en streaming con modelo G2P separado (familia sanoTTS) |
| Parametros totales | 294.279 (dato del repo en safetensors); rango de la familia: 104.215 – 2.272.145 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (carpeta `heartnano-f16/`); GGUF como formato de distribucion |
| Idiomas soportados | 17: en, ne, hi, vi, id, zh, de, fr, es, it, pt, ru, cs, ro, tr, ar, pl |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors, GGUF, bundles WebAssembly para navegador |
| Frecuencia de muestreo de audio | 24 kHz |
| Huella por voz | 337 KB – 8,7 MB |
| Dependencias | cero (fonemizador espeak-ng incluido) |
| Libreria | sanotts (Python >= 0.3.0), sanotts-web (>= 0.3.0) |

## Arquitectura y entrenamiento

sanoTTS es una familia de modelos TTS neuronales de arquitectura compacta orientada a streaming, disenada para producir audio de 24 kHz con latencia minima. Cada voz combina un modelo acustico de sintesis en streaming con un modelo G2P (grafema-a-fonema) que resuelve las palabras no cubiertas por los diccionarios. En `heart-nano`, el modelo acustico tiene 104.215 parametros y el G2P 96.511, sumando 200.726 parametros de texto a audio. El pipeline incluye el fonemizador espeak-ng sin dependencias externas.

El entrenamiento emplea destilacion (tag `distillation`) hacia modelos de muy baja capacidad, aunque la model card no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la eficiencia extrema: la inferencia corre en NumPy sobre un unico hilo de CPU, lo que permite ejecucion en un ESP32-S3 (salida por GPIO hacia un LM386 y altavoz) y en el navegador via WebAssembly sin servidor. La version 0.5.8 de `heart-nano` reduce el tamano del modelo G2P respecto a la 0.5.7 evaluada en el leaderboard.

## Capacidades

- Sintesis de voz texto-a-habla en 17 idiomas: ingles, nepalí, hindi, vietnamita, indonesio, chino, aleman, frances, espanol, italiano, portugues, ruso, checo, rumano, turco, arabe y polaco.
- Generacion de audio a 24 kHz con sintesis en streaming, apta para tiempo real.
- Conversion grafema-a-fonema integrada para palabras fuera de diccionario (nombres propios, toponimos, cifras y fechas).
- Ejecucion en microcontroladores (ESP32-S3) y en navegador mediante WebAssembly, sin servidor ni subida de datos.
- Inferencia en CPU pura con NumPy en un solo hilo, sin NPU ni GPU.
- Multiples voces por idioma con distintos tamanos de modelo (31 voces en el selector de la demo).
- Manejo de texto con cifras, horas y nombres extranjeros, segun los ejemplos de la model card.
- No dispone de tool calling, capacidades de agente, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en un ESP32-S3 de ~3 dolares y sintetiza en tiempo real por GPIO, lo que permite interfaces habladas en electrodomesticos, wearables o sensores sin conexion a la nube.
- Accesibilidad web sin backend: integrado via sanotts-web en WebAssembly, lee contenido en voz alta en el navegador sin enviar texto a ningun servidor, lo que preserva la privacidad del usuario.
- Lectura de notificaciones y alertas en sistemas de bajo consumo: la huella de 337 KB a 8,7 MB por voz y la latencia de milisegundos lo hacen adecuado para avisos en tiempo real en hardware limitado.
- Juguetes y dispositivos interactivos: la combinacion de coste minimo de hardware y sintesis multilingue permite productos con voz en varios idiomas sin coste recurrente de API.
- Sistemas de megafonia o anuncios en transporte publico: la sintesis local con manejo de cifras, horas y toponimos (segun los ejemplos de la model card) encaja en anuncios automatizados de paradas y horarios.
- Prototipado rapido de interfaces de voz: con `pip install sanotts` y una linea de comando se genera audio WAV, lo que agiliza la validacion de conceptos antes de invertir en modelos TTS mayores.
- Educacion y aprendizaje de idiomas en entornos sin conectividad: 17 idiomas disponibles en local permiten practicar pronunciacion en escuelas o zonas con red limitada.

## Benchmarks y rendimiento

Resultados publicados en la model card para `heart-nano` (sanotts 0.5.7, segun PR #69 del Open TTS Leaderboard, categoria CPU streaming):

| Metrica | Valor |
|---|---|
| Tiempo hasta el primer audio (p50) | 2,1 ms |
| Tiempo hasta el primer audio (p95) | 2,8 ms |
| WER compuesto | 0,92 % |
| UTMOS | 3,88 |
| RTFx | 173 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que el modelo no es un LLM. Tampoco hay datos de SCOREQ para `heart-nano`; la voz `heart` (2,27 M parametros) registra SCOREQ 3,48.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia corre en CPU con NumPy en un unico hilo.
- Memoria por voz: entre 337 KB y 8,7 MB de pesos, mas el modelo G2P y el fonemizador espeak-ng.
- Microcontrolador: ESP32-S3 (~3 dolares) con salida GPIO hacia LM386 y altavoz, en tiempo real.
- Navegador: cualquier navegador con soporte WebAssembly, sin servidor.
- GPU recomendadas: no aplica; no se beneficia de aceleracion GPU en la configuracion descrita.
- Opciones de despliegue: paquete Python `sanotts` (>= 0.3.0), paquete JS `sanotts-web` (>= 0.3.0), CLI `sanotts say`, bundles WASM; los pesos se descargan del repo de Hugging Face con fallback a GitHub Releases o GitHub Pages.
- Latencia: 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en CPU streaming; RTFx 173.
- Cache local: los paquetes Python se almacenan en `~/.cache/sanotts/`; la variable `SANOTTS_VOICE_SOURCE=hf|github` fija el host de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| sanoTTS (heart-nano) | 200.726 (texto a audio) | no disponible | 17 | GPL-3.0 | CPU, ESP32-S3, WASM |
| Piper | no disponible en la informacion | no disponible | varios | no disponible en la informacion | CPU, embebido |
| Modelos TTS neuronales convencionales | ordenes de magnitud superiores | no disponible | variable | variable | GPU/CPU |

La model card cita Piper entre sus tags y como referencia de la categoria de TTS ligero, pero no se proporcionan datos comparativos de parametros, latencia ni calidad frente a el. No hay informacion suficiente para comparar con alternativas concretas mas alla de la referencia cualitativa.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial implica obligaciones de copyleft; conviene revisar la compatibilidad con productos propietarios antes de integrarlo.
- La voz polaca solo esta disponible en la demo; sus pesos no estan alojados en el repositorio de Hugging Face.
- El repositorio conserva una voz china antigua por compatibilidad; la demo usa el reemplazo Chinese Xiaoya, lo que puede generar confusion sobre que pesos corresponden a cada variante.
- Al ser modelos de destilacion de muy baja capacidad, la calidad prosodica y la naturalidad son inferiores a las de modelos TTS de mayor tamano; UTMOS 3,88 es un valor moderado.
- Riesgo de errores de pronunciacion en palabras fuera de diccionario, mitigado por el G2P pero no eliminado.
- No se detallan en la informacion disponible los sesgos de los datos de entrenamiento ni la composicion del dataset.
- La sintesis depende de la descarga de pesos desde Hugging Face, con fallback a GitHub; en despliegues air-gapped hay que preaprovisionar los pesos.
- No es un modelo de lenguaje: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ampixa/sanoTTS
- Demo en vivo: https://tts.ampixa.com/sanoTTS
- Bundles para navegador: https://huggingface.co/ampixa/sanoTTS/tree/main/web/voices
- Voz Chinese Xiaoya: https://huggingface.co/ampixa/sanoTTS/tree/main/web/voices/chinese-xiaoya
- Pesos heart-nano f16: https://huggingface.co/ampixa/sanoTTS/tree/main/heartnano-f16
- Pesos heart: https://huggingface.co/ampixa/sanoTTS/tree/main/heart
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?streaming-cpu=
- PR #69 del leaderboard: https://github.com/huggingface/open-tts-leaderboard/pull/69
- Repositorio GitHub: https://github.com/Ampixa/sanoTTS
