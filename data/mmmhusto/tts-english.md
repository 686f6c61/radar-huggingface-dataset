# mmmhusto/TTS-English

## Resumen

Regulus es un sistema de texto a voz (TTS) open source desarrollado por el usuario mmmhusto, publicado en Hugging Face bajo el identificador `mmmhusto/TTS-English`. El modelo está diseñado para generar voz natural en eslovaco e inglés completamente en local, sin claves de API, sin costes por carácter y sin enviar audio a servidores externos. La arquitectura combina un modelo acústico de aproximadamente 42 millones de parámetros con un vocoder de unos 18 millones, exportados a ONNX para su ejecución con `onnxruntime` en CPU de servidor o portátil y con `onnxruntime-web` en navegador (WebGPU o WebAssembly).

El punto fuerte del proyecto es el frontend de texto para eslovaco, que resuelve números, fechas, horas, importes y porcentajes con las terminaciones de caso correctas, además de asimilación de sonoridad entre palabras, acentuación, preguntas, pausas y unos 360 nombres extranjeros pronunciados según la convención eslovaca. El autor reporta aproximadamente un 1,3 % de tasa de error de caracteres en frases no vistas. Para inglés ofrece dos voces (una femenina de estilo audiolibro y otra masculina conversacional) y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real.

El modelo es relevante porque demuestra que un TTS de calidad razonable puede ejecutarse íntegramente en el dispositivo, con pesos abiertos (CC BY-SA 4.0), streaming por frases y un tamaño de repositorio de 2,0 GB. La generación utiliza flow matching y el proyecto está etiquetado con `onnx`, `onnxruntime-web`, `on-device`, `offline` y `browser`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico flow-matching (42 M parámetros) + vocoder (18 M parámetros), exportado a ONNX |
| Parametros totales | 41.829.514 (metadatos del Hub); el texto de la model card indica 42 M acústicos + 18 M de vocoder |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por frases; streaming oración a oración) |
| Tipos de cuantizacion | No disponible (pesos ONNX y safetensors) |
| Idiomas soportados | Inglés (en) e eslovaco (sk); la etiqueta de idioma del Hub solo lista `en` |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |
| Frecuencia de muestreo de salida | 24 kHz, mono (según el ejemplo de código de la model card) |
| Librería | onnx |
| Pipeline | text-to-speech |
| Tamaño del repositorio | 2,0 GB |
| Descargas / likes | 455 descargas, 3 likes |
| Fecha de creación / actualización | 2026-11-14 / 2026-12-22 |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas: un modelo acústico de aproximadamente 42 millones de parámetros basado en flow matching y un vocoder de unos 18 millones de parámetros. Ambos se exportan a ONNX para inferencia con `onnxruntime` (servidor o portátil) y `onnxruntime-web` (navegador, con WebGPU o WebAssembly). El proyecto mantiene una línea de versiones etiquetadas: `main`/`v5.2` para eslovaco, con la voz `sk_a` y un vocoder propio denominado Regulus 5 (aproximadamente 13 veces más rápido que BigVGAN en CPU con calidad medida casi idéntica), y `v2.1` para inglés, con las voces `en_hifi_92_clean` (femenina, estilo estudio) y `en_dt_0` (masculina, conversacional). La opción `vocoder="bigvgan"` reproduce las muestras originales de la versión 5.1.

El frontend de texto eslovaco es una pieza destacada: normaliza números, fechas, horas, dinero y porcentajes con las terminaciones de caso adecuadas, gestiona abreviaturas, asimilación de sonoridad entre palabras, acentuación, entonación de preguntas y pausas, y pronuncia alrededor de 360 nombres extranjeros según la convención eslovaca. El autor reporta una tasa de error de caracteres de aproximadamente 1,3 % en frases no vistas. Para inglés, el texto normaliza números, dinero y unidades, y el modo rápido emplea un decodificador de 2 pasos junto con Vocos, alcanzando aproximadamente 9 veces el tiempo real en CPU.

Los datos de entrenamiento citados en la model card incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifica el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de voz natural en eslovaco e inglés, con salida a 24 kHz mono.
- Frontend de texto eslovaco completo: números, fechas, horas, importes, porcentajes, abreviaturas, asimilación de sonoridad, acentuación, preguntas y pausas.
- Pronunciación de unos 360 nombres extranjeros según la convención eslovaca (Biden, Washington, Musk, Zúrich).
- Dos voces en inglés: `en_hifi_92_clean` (femenina, estilo audiolibro) y `en_dt_0` (masculina, conversacional).
- Modo rápido en CPU para inglés, aproximadamente 9 veces más rápido que el tiempo real, con decodificador de 2 pasos y vocoder Vocos.
- Streaming por frases: permite iniciar la reproducción mientras se sigue generando el resto del texto.
- Ejecución en el dispositivo con `onnxruntime` (servidor o portátil) y `onnxruntime-web` (navegador con WebGPU o WebAssembly).
- Funcionamiento completamente offline, sin claves de API ni costes por carácter.
- No se menciona soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend convierte fechas, horas, importes y porcentajes con las terminaciones de caso correctas, lo que permite locutar titulares y cuerpo de noticias sin postprocesado manual.
- Audiolibros y narración larga en inglés: la voz `en_hifi_92_clean` está pensada para lectura de estilo estudio y el streaming por frases permite empezar la reproducción antes de terminar de generar el capítulo.
- Asistentes de voz en navegador: al ejecutarse con `onnxruntime-web` (WebGPU o WebAssembly), la síntesis ocurre en el cliente, sin enviar texto ni audio a un servidor, lo que simplifica el cumplimiento de privacidad.
- Accesibilidad web: lectura en voz alta de contenido dinámico en aplicaciones web para usuarios con discapacidad visual, con la ventaja de funcionar offline y sin coste por carácter.
- Sistemas de megafonía y avisos en transporte o comercio: anuncios de horarios, precios y fechas en eslovaco con pronunciación correcta de números y unidades, ejecutables en CPU de bajo coste.
- Integración en pipelines de CI/CD para pruebas de regresión de audio: el modelo es pequeño (42 M + 18 M parámetros) y determinista en formato ONNX, lo que facilita comparar muestras generadas entre versiones.
- Aplicaciones de escritorio o móviles con requisitos de privacidad: el paquete de eslovaco solo necesita `numpy`, `onnxruntime` y `soundfile`, y el paquete web ocupa unos 150 MB.
- Generación de voces para vídeo y podcasts en inglés con dos timbres distintos (femenino de estudio y masculino conversacional) sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor reporta métricas propias:

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de error de caracteres (eslovaco) | ~1,3 % | Frases no vistas |
| Velocidad del vocoder Regulus 5 frente a BigVGAN | ~13x más rápido en CPU | Calidad medida casi idéntica |
| Velocidad del modo rápido en inglés | ~9x tiempo real en CPU | Decodificador de 2 pasos + Vocos |
| Velocidad global del modelo con Regulus 5 | ~2x más rápido | Frente a la versión con BigVGAN |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está diseñado para ejecutarse en CPU, por lo que la VRAM no es un requisito crítico.
- GPU recomendadas: no se especifican; el proyecto prioriza CPU con `onnxruntime` y navegador con `onnxruntime-web` (WebGPU o WebAssembly).
- Cabe en GPU de consumo: sí, por tamaño (42 M + 18 M parámetros); no se detallan modelos concretos.
- Opciones de despliegue: `onnxruntime` en servidor o portátil, `onnxruntime-web` en navegador, y el paquete Python `tts_slovak` para eslovaco; para inglés se menciona `tts_english` con PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el modo rápido en inglés alcanza aproximadamente 9 veces el tiempo real en CPU; el vocoder Regulus 5 es aproximadamente 13 veces más rápido que BigVGAN en CPU. No se dan cifras absolutas de latencia.
- Almacenamiento: repositorio de 2,0 GB; el paquete web de eslovaco ocupa unos 150 MB; ambos paquetes juntos, aproximadamente 0,5 GB de archivos según la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos TTS en la información proporcionada. La model card menciona BigVGAN como vocoder de referencia de la versión 5.1, pero no ofrece una comparativa de parámetros, contexto, rendimiento ni licencia frente a alternativas. Por tanto, la comparativa con modelos similares se considera no disponible.

## Limitaciones y advertencias

- La etiqueta de idioma del Hub solo lista `en`, aunque la model card y las etiquetas declaran soporte de eslovaco (`sk`); conviene verificar el comportamiento real en ambos idiomas.
- La licencia CC BY-SA 4.0 exige atribución y compartir igual: cualquier obra derivada (incluidos audios generados que se distribuyan) debe mantener la misma licencia, lo que puede ser restrictivo para uso comercial propietario.
- El modelo está orientado a TTS; no se documentan capacidades de razonamiento, tool calling, agentes ni visión.
- No se especifican sesgos conocidos, tasas de alucinación ni limitaciones de contexto, al no tratarse de un modelo generativo de texto.
- El frontend de texto eslovaco está muy especializado; su precisión en otros idiomas o en texto muy técnico no está documentada.
- El modo rápido en inglés usa un decodificador de 2 pasos y Vocos, lo que puede implicar una ligera pérdida de calidad frente al modo por defecto; no se cuantifica.
- El proyecto tiene una adopción reducida (455 descargas, 3 likes) y una fecha de creación reciente (2026-11-14), por lo que la madurez en producción no está contrastada.
- La model card menciona que el paquete de inglés requiere `g2p_en` y descargar datos de NLTK, lo que añade una dependencia externa en el primer uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-English
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Repositorio Regulus (referenciado en la model card): https://huggingface.co/mmmhusto/Regulus
- Muestras de audio de eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_comparison.wav
- Muestras de audio de inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Datasets citados: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts`, `eustlb/dailytalk`
