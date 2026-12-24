# hiteshluke/odelam-tts

## Resumen
Odelam TTS es un modelo de síntesis de voz (text-to-speech) derivado de Supertonic 3 de Supertone Inc., desarrollado por Zyot Lab (publicado bajo el usuario hiteshluke). No es un entrenamiento desde cero: se trata de un estimador vectorial destilado que sustituye al del modelo original y reduce la inferencia a 2 o 4 pasos de difusión, además de incorporar 9 voces nuevas sobre las 10 originales.

El modelo se distribuye como un artefacto ONNX (repo de 0,3 GB) con la librería `onnx` y el pipeline `text-to-speech`. Su relevancia actual radica en que permite ejecutar TTS de calidad comparable a Supertonic 3 en muchos menos pasos de muestreo, lo que abarata la inferencia y facilita el despliegue local en CPU o GPU de gama media.

Soporta 30 idiomas (entre ellos castellano, inglés, alemán, francés, japonés y coreano) y se publica bajo licencia Open RAIL-M con términos adicionales de Odelam que limitan el uso comercial gratuito a 100.000 clientes. El modelo base es Supertone/supertonic-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estimador vectorial de difusion destilado (modelo base: Supertone/supertonic-3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye ya como artefacto ONNX) |
| Idiomas soportados | 30: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | odelam-openrail-m (BigScience Open RAIL-M + terminos adicionales Odelam) |
| Formato de pesos | ONNX (archivo `odelam_vector_estimator_2_4step.onnx`) |

## Arquitectura y entrenamiento
Odelam TTS es un derivado modificado del estimador vectorial de Supertonic 3. El cambio principal es la destilación: el estimador vectorial generado permite sintetizar voz en 2 pasos (velocidad) o 4 pasos (calidad), frente a los 4 a 32 pasos del modelo original. El archivo proveniente del modelo base que se reemplaza es `onnx/vector_estimator.onnx`, con las mismas entradas y salidas, de modo que el pipeline de Supertonic 3 funciona sin cambios en la interfaz.

En cuanto a datos de entrenamiento, la información disponible indica que se usaron 40 frases cortas de inglés no incluidas en el entrenamiento para evaluar la calidad, y que el resto de idiomas se empleó en el entrenamiento pero no se puntuó en esta versión. No se detallan el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Las voces adicionales (9 nuevas) provienen de grabaciones de personas reales liberadas como dominio público o CC0 (LibriVox y una grabación CC0). No se especifica si el entrenamiento empleó decodificación especulativa u otras innovaciones técnicas.

## Capacidades
- Generación de voz a partir de texto (text-to-speech) en 30 idiomas, con especial atención a la calidad en inglés y varios idiomas europeos y asiáticos.
- Doble modo de inferencia: 2 pasos (priorizando velocidad) y 4 pasos (priorizando calidad).
- 19 voces disponibles: 9 voces nuevas de Odelam (2 femeninas, 7 masculinas) y 10 voces originales de Supertonic (F1–F5, M1–M5).
- Estilos de voz separados (`voice_styles/`) intercambiables en el pipeline de Supertonic 3.
- Formato ONNX portable, compatible con el pipeline de texto a voz de Supertonic 3 tras sustituir el estimador vectorial.
- No consta soporte de clonación de voz a partir de audio de referencia, tool calling, agentes ni modalidades distintas al texto a voz.

## Casos de uso
- Lectura de artículos y documentos en castellano o inglés: con 30 idiomas y 19 voces, puede convertirse en locución automática de noticias, boletines o resúmenes.
- Audiolibros y narración de ficción: la destilación a 2 pasos abarata la generación de horas de audio, y las voces masculinas LibriVox permiten narrativas cortas con estilos variados.
- Asistentes de voz locales para aplicaciones de escritorio o móviles: el artefacto ONNX ligero (0,3 GB en el repo) encaja en entornos de inferencia en dispositivo sin gran GPU.
- Doblaje y subtitulado multilingüe de vídeo: los 30 idiomas permiten generar pistas de audio para locales de bajo tráfico sin depender de un TTS en la nube.
- Sistemas de accesibilidad (lectura de pantalla para personas con discapacidad visual): ejecutable offline con ONNX y sin costes de API, usando el modo de 2 pasos para baja latencia.
- Integración en pipelines de contenido generado por IA (resúmenes de noticias, alertas, chatbots telefónicos), siempre que se cumpla la obligación de declarar que el audio es generado por IA.

## Benchmarks y rendimiento

Resultados de calidad medidos como tasa de error de palabras (WER) con Whisper-small, 12 frases retenidas por idioma (lower is better):

| Idioma | 2 pasos (WER) | 4 pasos (WER) |
|---|---|---|
| Alemán | 0,209 | 0,196 |
| Francés | 0,558 (una frase atípica) | 0,146 |
| Vietnamita | 0,353 | 0,226 |
| Ucraniano | 0,145 | 0,163 |
| Esloveno | 0,323 | 0,235 |
| Eslovaco | 0,372 | 0,268 |
| Letón (el más débil) | 0,568 | 0,524 |
| Japonés + coreano + español | 0,135 | 0,102 |

Comparativa en inglés (40 frases cortas no vistas en entrenamiento, WER):

| Modelo | Pasos | WER | Frases con >20 % de error |
|---|---|---|---|
| Supertonic 3 (original) | 2 | 0,109 | 7 de 40 |
| Supertonic 3 (original) | 4 | 0,009 | 0 |
| Supertonic 3 (original) | 8 | 0,009 | 0 |
| Supertonic 3 (original) | 32 | 0,009 | 0 |
| Odelam | 2 | 0,009 | 0 |
| Odelam | 4 | 0,009 | 0 |

El autor advierte que las muestras son pequeñas, las frases cortas y fáciles, y que la velocidad real de inferencia no se ha medido. No hay cifras de latencia ni de throughput publicadas.

## Requisitos de hardware
- VRAM estimada: no disponible en la información proporcionada; el repo completo ocupa 0,3 GB en ONNX y el archivo relevante es el estimador vectorial sustituido.
- GPU recomendadas: no se publican; por el formato ONNX y el peso del artefacto, se puede ejecutar en CPU y en GPU de gama media o consumidor, pero no se concreta ningún modelo (A100, H100, RTX 4090, etc.).
- Cabida en GPU consumidor: por el tamaño del artefacto ONNX es esperable que sí, aunque el autor no lo especifica.
- Opciones de despliegue: el propio paquete ONNX sustituyendo `onnx/vector_estimator.onnx` en el pipeline de Supertonic 3; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a TTS de difusión en ONNX).
- Latencia y throughput estimados: no disponibles; el autor indica explícitamente que no ha medido el tiempo de reloj.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Odelam TTS | TTS por difusión destilada (ONNX) | no disponible | no disponible | odelam-openrail-m (gratis hasta 100.000 clientes) | Hugging Face, pipeline ONNX |
| Supertonic 3 | TTS por difusión (modelo base) | no disponible | no disponible | Open RAIL-M | Hugging Face |
| Otros TTS open source (p. ej. Piper, Coqui, Kokoro) | TTS | no disponible en la información | no disponible | variables | no disponible |

La única comparación con datos publicados por el autor es la siguiente: frente a Supertonic 3, Odelam iguala el WER de 0,009 en inglés con 2 pasos (la original lo requiere con 4 pasos o más) y con 4 pasos. No hay comparativas con otros sistemas TTS en la información disponible.

## Limitaciones y advertencias
- El modelo es un derivado modificado de Supertonic 3; no está respaldado ni avalado por Supertone Inc.
- Licencia Odelam: uso comercial gratuito solo hasta 100.000 clientes; incluye ingresos por publicidad en el cómputo de clientes. Por encima, requiere licencia de pago.
- La salida de voz debe declararse como generada por IA.
- Los sistemas de voz se han construido a partir de grabaciones de personas reales en dominio público/CC0; no deben presentarse como esa persona ni sugerir que avalan ningún producto.
- Las 10 voces originales de Supertonic 3 se mantienen bajo Open RAIL-M; los términos adicionales de Odelam no se les aplican, aunque el motor Odelam sí queda bajo los términos de Odelam con cualquier voz.
- El letón es el idioma más débil (WER 0,568 en 2 pasos y 0,524 en 4 pasos); el francés en 2 pasos tiene un caso atípico con WER 0,558.
- Las métricas son indicativas: 12 frases por idioma, con Whisper-small, y no hay mediciones de latencia o velocidad real.
- No hay información sobre sesgos, tendencia a alucinaciones (aplicable a modelos de texto, no tanto a TTS) ni límites de contexto.
- El resto de idiomas del entrenamiento no está puntuado en esta versión, así que la calidad fuera de los idiomas medidos es desconocida.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hiteshluke/odelam-tts
- Modelo base Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- Licencia Odelam: https://huggingface.co/hiteshluke/odelam-tts/blob/main/ODELAM_LICENSE.md
