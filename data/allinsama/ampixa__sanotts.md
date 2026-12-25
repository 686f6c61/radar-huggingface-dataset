# Allinsama/ampixa__sanoTTS

## Resumen

sanoTTS es una familia de voces neuronales de síntesis de voz (text-to-speech) extremadamente pequenas, desarrollada por Allinsama (Ampixa Labs). El nombre "sano" proviene del nepalí y significa "pequeno". La familia cubre un rango de 104.215 a 2.272.145 parámetros, con voces individuales que ocupan desde aproximadamente 53 KB hasta 8,7 MB, y estan disenadas para ejecutarse en tiempo real sin nube ni NPU: desde un microcontrolador ESP32-S3 de unos 3 dolares hasta el navegador mediante WebAssembly.

El modelo resuelve el problema de la sintesis de voz de baja latencia y huella minima en entornos con recursos muy limitados. La variante `heart-nano` (200.726 parámetros en total, incluyendo un modelo G2P de 96.511 parámetros) alcanza un tiempo hasta el primer audio de 2,1 ms p50 y 2,8 ms p95 en la categoria de streaming en CPU del Open TTS Leaderboard, con un WER compuesto del 0,92 %, UTMOS de 3,88 y RTFx de 173. La familia soporta 30 idiomas en la demo en vivo.

La relevancia actual radica en que demuestra que la sintesis neuronal de voz de calidad utilizable cabe en microcontroladores de bajo coste y en el navegador sin servidor, lo que habilita aplicaciones de voz embebida, dispositivos IoT y accesibilidad offline que antes requerian infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (streaming) con modelo G2P opcional; decodificador armonico-mas-ruido en float16 en la variante `heart` 0.7.0 |
| Parametros totales | Rango de la familia: 104.215 a 2.272.145 (metadatos del Hub: 294.279); `heart-nano`: 200.726 (104.215 de voz + 96.511 de G2P); `en-hfc-26k`: 26.435; `heart` 0.7.0: 888.097; `heart-2p27m`: 2.272.145 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona formato GGUF en las etiquetas) |
| Idiomas soportados | 30 idiomas: ingles, nepalí, hindi, vietnamita, indonesio, chino, aleman, frances, espanol, italiano, portugues, ruso, checo, rumano, turco, arabe, polaco, neerlandes, tamil, bengali, telugu, ucraniano, japones, griego, marati, hebreo, coreano, sueco, urdu y persa |
| Licencia | GPL-3.0 (nucleo de ejecucion en Python con licencia MIT) |
| Formato de pesos | No disponible explicitamente; el repo ocupa 0,3 GB y se menciona GGUF en las etiquetas; carpetas por voz (por ejemplo `en-hfc-26k/`, `heart-dsp/`) |

## Arquitectura y entrenamiento

sanoTTS es una familia de modelos de sintesis de voz neuronales de tipo streaming. Cada voz combina un modelo de sintesis acustica con, en algunos casos, un modelo G2P (grafema a fonema) para palabras que los diccionarios no cubren. En `heart-nano`, la voz de 104.215 parámetros se acompana de un modelo G2P de 96.511 parámetros, sumando 200.726 parámetros para pasar de texto a audio a 24 kHz en NumPy sobre un solo hilo de CPU.

La variante `heart` 0.7.0 introduce un decodificador armonico-mas-ruido (harmonic-plus-noise) de 75.218 parámetros en float16 que sustituye al decodificador neuronal de 1,46 millones de parámetros, reduciendo el modelo a 888.097 parámetros y 3,44 MB manteniendo el streaming. Las etiquetas del modelo indican destilacion (distillation) y compatibilidad con Piper. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en streaming a 24 kHz con latencia muy baja (2,1 ms p50 hasta el primer audio en CPU).
- Conversion grafema-fonema (G2P) integrada para palabras fuera de diccionario.
- Ejecucion en microcontroladores (ESP32-S3) con salida por GPIO a un amplificador LM386.
- Ejecucion en el navegador mediante WebAssembly y JavaScript, sin servidor ni subida de datos.
- Soporte multilingue: 30 idiomas en la demo en vivo, con 64 voces (32 voces nano insignia de ~110k) en el selector.
- Voces de distintos tamanos para un mismo idioma (por ejemplo `en-hfc-26k`, `hfc-nano` y `hfc`).
- Integracion con Piper mediante el extra opcional `sanotts[piper]` para fonemizacion con espeak-ng.
- Biblioteca Arduino 0.2.0 (`SanoTTSTiny`) y codigo C99 (`mcu/src/snt_tiny.c`) para despliegue embebido.
- No se menciona soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Dispositivos IoT y embebidos con voz: el modelo cabe en un ESP32-S3 de unos 3 dolares y sintetiza en tiempo real con salida por GPIO a un LM386, lo que permite interfaces de voz offline en electrodomesticos, juguetes o sensores sin conexion a la nube.
- Asistentes de voz en el navegador sin servidor: mediante WebAssembly, la demo en vivo sintetiza texto localmente sin subir datos, adecuado para aplicaciones de privacidad o entornos sin conectividad.
- Accesibilidad en dispositivos de bajo coste: lectura de texto en voz alta para personas con discapacidad visual en hardware de gama muy baja, aprovechando la huella de 53 KB a 8,7 MB por voz.
- Sistemas de anuncios y avisos en tiempo real: la latencia de 2,1 ms p50 hasta el primer audio en CPU permite avisos hablados inmediatos en paneles, transporte o industria.
- Aplicaciones multilingues de bajo consumo: con 30 idiomas y voces de ~110k parámetros, se pueden ofrecer avisos hablados en varios idiomas en un mismo dispositivo sin almacenar modelos grandes.
- Prototipado rapido de interfaces de voz: la CLI `sanotts say` y el paquete `sanotts` permiten generar audio en local con una sola linea de comando para pruebas y demos.
- Educacion y aprendizaje de idiomas offline: voces en 30 idiomas ejecutandose en el navegador sin red, utiles en aulas o zonas con conectividad limitada.

## Benchmarks y rendimiento

| Modelo / variante | Parametros | WER (200 frases retenidas) | UTMOS | Tiempo hasta primer audio (CPU streaming) | RTFx |
|---|---|---|---|---|---|
| `heart-nano` (sanotts 0.5.7) | 200.726 | 0,92 % (compuesto) | 3,88 | 2,1 ms p50 / 2,8 ms p95 | 173 |
| `en-hfc-26k` | 26.435 | 4,23 % (texto plano) | 3,69 | No disponible | No disponible |
| `hfc-nano` | 110.143 | 3,89 % (texto plano) | 4,19 | No disponible | No disponible |
| `heart` (0.7.0, `heart-dsp/`) | 888.097 | 2,83 % / 6,23 % (plano / con simbolos) | 4,05 / 4,09 | No disponible | No disponible |
| `heart-2p27m` (`heart/`) | 2.272.145 | 3,27 % / 6,48 % (plano / con simbolos) | 3,27 / 3,29 | No disponible | No disponible |

Los datos de `heart-nano` provienen de la ejecucion de los mantenedores con sanotts 0.5.7 (PR #69 del Open TTS Leaderboard). Las cifras de WER y UTMOS de las demas variantes usan las mismas 200 frases retenidas y los mismos evaluadores.

## Requisitos de hardware

- Huella por voz: aproximadamente 53 KB (`en-hfc-26k`) hasta 8,7 MB; el repositorio completo ocupa 0,3 GB.
- Ejecucion en microcontrolador: ESP32-S3 (unos 3 dolares), salida por GPIO a un LM386 y altavoz, en tiempo real.
- Ejecucion en CPU: `heart-nano` corre en NumPy sobre un solo hilo de CPU con RTFx de 173.
- Navegador: WebAssembly y JavaScript, sin servidor.
- VRAM estimada para inferencia: no aplica en el caso base (ejecucion en CPU y microcontrolador); no disponible para despliegue en GPU.
- GPU recomendadas: no disponible (el modelo esta orientado a CPU, microcontroladores y navegador).
- Opciones de despliegue: paquete Python `sanotts` (con extra `sanotts[piper]`), `sanotts-web`, biblioteca Arduino 0.2.0 (`SanoTTSTiny`), codigo C99 (`mcu/src/snt_tiny.c`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,1 ms p50 y 2,8 ms p95 hasta el primer audio en CPU streaming; RTFx de 173 para `heart-nano`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanoTTS (`heart-nano`) | 200.726 | No disponible | WER 0,92 %, UTMOS 3,88, TTFA 2,1 ms p50, RTFx 173 | GPL-3.0 (nucleo MIT) | Hugging Face, demo web, Arduino, C99 |
| Piper | No disponible | No disponible | No disponible | No disponible | Integrado como fonemizador opcional en sanoTTS |
| Otros modelos TTS de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos TTS en la informacion proporcionada; la unica referencia cruzada es Piper, usado como fonemizador via espeak-ng.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial requiere atencion a las obligaciones copyleft; el autor indica consultas comerciales a Ampixa Labs (ashish@ampixa.com).
- El polaco es solo de demo: sus pesos no estan alojados todavia en el repositorio de Hugging Face.
- El repositorio conserva una voz china antigua por compatibilidad; el selector en vivo usa su reemplazo (Xiaoya).
- Las cifras de `heart-nano` en el leaderboard son de sanotts 0.5.7; los clips publicados son de 0.5.8 con un modelo G2P mas pequeno, por lo que pueden diferir.
- La variante `en-hfc-26k` tiene un WER notablemente mayor (4,23 %) que `hfc-nano` (3,89 %) y UTMOS inferior (3,69 frente a 4,19).
- En `heart` 0.7.0 el WER con simbolos sube a 6,23 % frente a 2,83 % en texto plano.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (aplicable a TTS como errores de pronunciacion o prosodia) ni limites de contexto.
- Requiere el extra `sanotts[piper]` para la fonemizacion con espeak-ng en Python.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; es un lanzamiento reciente (creado el 25 de diciembre de 2026).

## Enlaces

- Hugging Face: https://huggingface.co/Allinsama/ampixa__sanoTTS
- Demo en vivo: https://tts.ampixa.com/sanoTTS
- Sitio del proyecto: https://ampixa.com/sanotts/
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?streaming-cpu=
- PR #69 del leaderboard: https://github.com/huggingface/open-tts-leaderboard/pull/69
- Repositorio en GitHub: https://github.com/Ampixa/sanoTTS
- Carpeta `en-hfc-26k`: https://huggingface.co/ampixa/sanoTTS/tree/main/en-hfc-26k
- Imagen del proyecto: https://raw.githubusercontent.com/Ampixa/sanoTTS/master/docs/assets/saanotts-mcu-hero.png
- Contacto comercial: ashish@ampixa.com
