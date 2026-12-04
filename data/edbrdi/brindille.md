# edbrdi/brindille

## Resumen

Brindille es un modelo de síntesis de voz (text-to-speech) en francés desarrollado por edbrdi, diseñado para ejecutarse íntegramente en el navegador mediante WebAssembly. Con solo 93.734 parámetros (145 de ellos en el sintetizador), el modelo convierte texto en audio mono a 22.050 Hz sin necesidad de servidor ni de ONNX Runtime. La página completa, motor incluido, ocupa 2,2 MB (1,4 MB comprimidos), lo que lo convierte en una opción extremadamente ligera para aplicaciones web.

El modelo emplea una arquitectura de red neuronal que predice tono, sonoridad y envolventes espectrales, y un sintetizador armónico más ruido que renderiza la forma de onda, prescindiendo por completo de vocoder. Dispone de una única voz, Estelle, y está entrenado exclusivamente para francés. Su relevancia radica en demostrar que es posible obtener una inteligibilidad cercana a la de referencia (WER del 7,6 % frente al 7,2 % del audio de referencia) con un modelo de menos de 100.000 parámetros que cabe en cualquier navegador.

El modelo se distribuye bajo licencia Apache-2.0 y se ejecuta sobre el motor de inferencia Alkove, también de código abierto, compilado a WebAssembly (549 KB, 157 KB en brotli). Alcanza aproximadamente 65 veces el tiempo real en un solo hilo sobre un Apple M1 Max, lo que lo hace adecuado para aplicaciones interactivas en el cliente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal que predice tono, sonoridad y envolventes espectrales; sintetizador armónico más ruido (sin vocoder) |
| Parámetros totales | 93.734 (145 en el sintetizador) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos del decodificador en int8, codificador en float32 |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | Propietario del motor Alkove (`tts.alk`, 266 KB); sin ONNX ni pesos PyTorch |

## Arquitectura y entrenamiento

El modelo se compone de dos etapas: una red neuronal que predice tono, sonoridad y envolventes espectrales a partir del texto de entrada, y un sintetizador armónico más ruido que genera la forma de onda final a 22.050 Hz en mono. No utiliza vocoder neuronal, lo que reduce drásticamente el tamaño y el coste computacional. El motor de inferencia Alkove incluye el frontend de texto y el sintetizador, y se compila a WebAssembly para ejecutarse en el hilo de la página.

La arquitectura de red y sintetizador está basada en AuroraTTS-100K, de AuroraAI-Research (Apache-2.0). La voz Estelle procede de Pocket TTS, de Kyutai (CC BY 4.0), con la grabación original bajo CC0. El sistema de pronunciación se apoya en el diccionario francés del Montreal Forced Aligner (CC BY 4.0) y en Lex 1 (Apache-2.0), que cubre todas las palabras salvo las 2.277 excepciones incluidas en `fr.dict.bin`. Los géneros de sustantivos para la lectura de números en palabras provienen de Wiktionary (CC BY-SA 4.0). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en francés a partir de texto, con salida de audio mono a 22.050 Hz.
- Control de velocidad mediante el parámetro `speed` en la función `speak(text, speed)`.
- Normalización de texto integrada: números, fechas, horas, precios, unidades, fracciones y abreviaturas comunes se leen en palabras; las siglas se deletrean.
- Gestión de pausas entre frases según puntuación, longitud y saltos de párrafo.
- Ajuste de entonación que escala el contorno de tono suavizado de cada frase.
- Pronunciación de palabras extranjeras y nombres propios mediante el léxico Lex 1, con 2.277 excepciones específicas de esta voz.
- Procesamiento por frases: el texto completo se envía en una sola llamada y se sintetiza frase a frase.
- Ejecución íntegra en el navegador sin servidor, sin ONNX Runtime y sin dependencias de red.

## Casos de uso

- Accesibilidad web: lectura en voz alta de contenido para usuarios con discapacidad visual directamente en el navegador, sin enviar texto a un servidor y sin coste de infraestructura.
- Aplicaciones educativas de idiomas: reproducción de frases en francés con control de velocidad para ejercicios de comprensión auditiva o pronunciación.
- Asistentes conversacionales en el cliente: integración en aplicaciones web que necesitan respuestas habladas sin latencia de red ni exposición de datos a terceros.
- Lectura de notificaciones y alertas: síntesis de mensajes dinámicos en paneles de control o aplicaciones de productividad, con normalización automática de fechas, horas y cifras.
- Audiolibros ligeros o previsualizaciones: generación de audio para fragmentos de texto en aplicaciones de lectura, aprovechando el reducido tamaño del modelo (266 KB) y la velocidad de 65 veces el tiempo real.
- Prototipado de interfaces de voz: desarrollo de demos y pruebas de concepto de TTS en el navegador sin necesidad de backend, gracias a la licencia Apache-2.0 y al motor Alkove de código abierto.
- Kioscos o terminales sin conectividad: aplicaciones que requieren síntesis de voz offline en dispositivos con recursos limitados, al no depender de servicios en la nube.

## Benchmarks y rendimiento

Evaluación sobre 49 frases reservadas, transcritas con Whisper large-v3-turbo:

| Métrica | Brindille | Audio de referencia |
|---|---|---|
| WER | 7,6 % | 7,2 % |
| CER | 2,8 % | 2,7 % |
| DNSMOS OVR | 2,71 | 3,01 |

Los errores propios de Whisper en nombres y palabras poco frecuentes afectan a ambas filas. La velocidad de inferencia es de aproximadamente 65 veces el tiempo real en WebAssembly con un solo hilo sobre un Apple M1 Max (Node).

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en el navegador mediante WebAssembly, sin GPU dedicada.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier dispositivo con navegador moderno: el modelo pesa 266 KB y el motor WebAssembly 549 KB (157 KB en brotli).
- Opciones de despliegue: motor Alkove compilado a WebAssembly, cargado desde la página con `Tts.load('./')`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia: una frase de unos segundos se sintetiza en decenas de milisegundos; velocidad aproximada de 65 veces el tiempo real en un solo hilo.
- Throughput: no disponible más allá del dato de velocidad en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Brindille | 93.734 | No disponible | Francés | Apache-2.0 | WebAssembly en navegador |
| AuroraTTS-100K | ~100.000 (referencia arquitectónica) | No disponible | No disponible | Apache-2.0 | No disponible |
| Pocket TTS (Kyutai) | No disponible | No disponible | No disponible | CC BY 4.0 (voz) | No disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada. La comparativa se limita a los modelos citados como fuente arquitectónica y de voz.

## Limitaciones y advertencias

- Solo admite francés y una única voz (Estelle); no permite clonación de voz.
- El texto pasa por las reglas de Alkove: las abreviaturas no contempladas se leen tal cual, por lo que conviene normalizar el texto de entrada en aplicaciones reales.
- Los nombres propios y palabras extranjeras dependen de Lex 1, que puede fallar en algunos casos.
- Las liaison solo siguen reglas para las palabras más comunes.
- Las palabras dichas de forma aislada suenan rápidas.
- El sonido es ligeramente zumbante y apagado en comparación con habla natural (DNSMOS 2,71 frente a 3,01 de referencia).
- Riesgo de alucinación no aplica directamente a TTS, pero sí puede haber errores de pronunciación en términos no cubiertos por el léxico.
- La licencia Apache-2.0 cubre el modelo, el módulo WebAssembly, `tts.js` y la página; `fr.dict.bin` incorpora material bajo CC BY 4.0 y CC BY-SA 4.0, cuyas condiciones deben respetarse.
- No se dispone de información sobre sesgos demográficos o lingüísticos más allá de la limitación a una sola voz y un solo idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edbrdi/brindille
- Demo: https://huggingface.co/spaces/edbrdi/brindille
- Motor Alkove: https://github.com/alkove-ai/alkove
- Lex 1: https://huggingface.co/alkove-ai/alkove-lex-1
- AuroraTTS-100K: https://huggingface.co/AuroraAI-Research/AuroraTTS-100K
- Pocket TTS (Kyutai): https://github.com/kyutai-labs/pocket-tts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Montreal Forced Aligner: https://github.com/MontrealCorpusTools/mfa-models
- Wiktionary: https://en.wiktionary.org
- kaikki.org: https://kaikki.org
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
