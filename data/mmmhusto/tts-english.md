# mmmhusto/TTS-English

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) de código abierto desarrollado por el usuario mmmhusto, publicado en Hugging Face bajo el identificador `mmmhusto/TTS-English`. El modelo está diseñado para funcionar íntegramente en local, sin claves de API ni tarifas por carácter, y cubre dos idiomas: eslovaco (con un frontend de texto completo para números, fechas, horas, monedas y porcentajes) e inglés (con dos voces: una femenina de estilo audiolibro y otra masculina conversacional).

La arquitectura combina un modelo acústico de 42 millones de parámetros con un vocoder de 14 millones, exportado a ONNX para ejecutarse con `onnxruntime` en CPU de servidor o portátil, y con `onnxruntime-web` en el navegador (WebGPU o WebAssembly). El modelo emplea flow-matching y soporta streaming frase a frase, lo que permite iniciar la reproducción mientras se genera el resto del texto. Con aproximadamente 41,8 millones de parámetros totales según los metadatos del Hub y un tamaño de repositorio de 2,0 GB, es una opción ligera para despliegues en dispositivo.

Su relevancia actual radica en que ofrece TTS de calidad medida (alrededor de un 1,3 % de tasa de error de caracteres en frases no vistas en eslovaco) con pesos abiertos bajo licencia CC BY-SA 4.0, sin dependencia de servicios en la nube, lo que lo hace adecuado para aplicaciones con requisitos de privacidad o entornos sin conectividad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico flow-matching (42 M parámetros) + vocoder (14 M parámetros), exportado a ONNX |
| Parametros totales | 41.829.514 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |
| Frecuencia de muestreo | 24 kHz, mono |
| Librería | onnx (onnxruntime, onnxruntime-web) |
| Tamaño del repositorio | 2,0 GB |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El sistema se compone de dos módulos principales: un modelo acústico de 42 millones de parámetros basado en flow-matching, que convierte la entrada de texto (procesada por un frontend específico por idioma) en representaciones acústicas intermedias, y un vocoder de 14 millones de parámetros que sintetiza la forma de onda final a 24 kHz. Ambos módulos están exportados a ONNX para permitir inferencia en CPU y en navegador mediante `onnxruntime` y `onnxruntime-web`. Para inglés se ofrece además la opción de usar el vocoder BigVGAN (de mayor calidad) o Vocos (modo rápido en CPU, aproximadamente 9 veces más rápido que el tiempo real con un decodificador de 2 pasos).

El entrenamiento se realizó sobre varios conjuntos de datos públicos y propios, según la model card: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifica el número total de horas de audio ni de tokens de entrenamiento. El frontend de texto para eslovaco incorpora reglas específicas para la lectura de números, fechas, horas, monedas y porcentajes con las terminaciones de caso correctas, asimilación de sonoridad entre palabras, acentuación, preguntas y pausas, además de un diccionario de aproximadamente 360 nombres extranjeros con pronunciación adaptada al eslovaco. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Síntesis de voz en eslovaco con frontend de texto completo: números, fechas, horas, monedas, porcentajes, abreviaturas, asimilación de sonoridad, acentuación y pausas.
- Pronunciación adaptada de aproximadamente 360 nombres extranjeros en eslovaco (por ejemplo, Biden, Washington, Musk).
- Síntesis de voz en inglés con dos voces: `en_hifi_92_clean` (femenina, estilo audiolibro) y `en_dt_0` (masculina, conversacional).
- Expansión de números, monedas y unidades en inglés.
- Modo rápido en CPU para inglés (decodificador de 2 pasos + vocoder Vocos), aproximadamente 9 veces más rápido que el tiempo real.
- Streaming frase a frase: permite reproducir la primera frase mientras se generan las siguientes.
- Ejecución en dispositivo: servidor o portátil con `onnxruntime`, y navegador con `onnxruntime-web` (WebGPU o WebAssembly).
- Salida de audio a 24 kHz, mono, en formato WAV mediante `soundfile`.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend de texto procesa correctamente fechas, horas, cifras y monedas con las terminaciones de caso adecuadas, lo que permite generar audio de boletines informativos sin postprocesado manual.
- Asistentes de voz para aplicaciones en navegador: gracias a `onnxruntime-web` con WebGPU o WebAssembly, el modelo puede integrarse en una aplicación web que sintetice voz localmente sin enviar texto a un servidor, útil para requisitos de privacidad.
- Audiolibros y narración en inglés: la voz `en_hifi_92_clean` (femenina, estilo audiolibro) es adecuada para narrar historias y textos largos, con streaming frase a frase para iniciar la reproducción antes de completar la síntesis.
- Sistemas de atención al cliente con voz en inglés: la voz `en_dt_0` (masculina, conversacional) permite generar respuestas habladas en aplicaciones de soporte, con expansión correcta de números y unidades en la respuesta.
- Lectura de documentos técnicos y etiquetas en eslovaco: el frontend maneja etiquetas técnicas, unidades de frecuencia y nombres extranjeros como Zürich, lo que facilita la lectura automática de documentación.
- Aplicaciones offline en dispositivos con recursos limitados: el modelo acústico de 42 M parámetros y el vocoder de 14 M pueden ejecutarse en CPU de portátil o en el navegador, sin conexión a internet ni claves de API.
- Generación de audio para accesibilidad: conversión de texto a voz para lectores de pantalla o interfaces accesibles en eslovaco e inglés, con licencia abierta que permite redistribución bajo las condiciones de CC BY-SA 4.0.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de error de caracteres (eslovaco, frases no vistas) | ~1,3 % |
| Velocidad en CPU (inglés, modo rápido) | ~9x tiempo real |
| Frecuencia de muestreo | 24 kHz, mono |

No se han publicado resultados de benchmarks estandarizados (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible. La única métrica de calidad reportada es la tasa de error de caracteres del frontend de texto en eslovaco.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está pensado para ejecutarse en CPU con `onnxruntime`, y el paquete eslovaco (`web/`) ocupa aproximadamente 110 MB.
- GPU recomendadas: no se especifican; el despliegue principal es en CPU de servidor o portátil, y en navegador mediante WebGPU o WebAssembly.
- Cabe en GPU de consumo: sí, por el tamaño reducido (41,8 M parámetros totales), aunque la model card no detalla requisitos de VRAM.
- Opciones de despliegue: `onnxruntime` (Python, servidor o portátil), `onnxruntime-web` (navegador, WebGPU o WebAssembly), paquete `tts_slovak` para eslovaco y paquete `tts_english` (PyTorch) para inglés.
- Latencia y throughput: en inglés, el modo rápido en CPU es aproximadamente 9 veces más rápido que el tiempo real; no se reportan cifras de latencia para eslovaco.
- Dependencias: el paquete eslovaco requiere solo `numpy`, `onnxruntime` y `soundfile`; el inglés requiere `torch`, `numpy`, `soundfile`, `huggingface_hub`, `safetensors` y `g2p_en`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Regulus (mmmhusto/TTS-English) | 41,8 M | sk, en | CC BY-SA 4.0 | ONNX, CPU y navegador | Flow-matching, streaming, frontend eslovaco completo |
| Piper | No disponible | Multiidioma | MIT (según proyecto) | ONNX, CPU | TTS ligero en ONNX, sin frontend eslovaco tan específico |
| Coqui TTS (XTTS) | No disponible | Multiidioma | MPL 2.0 / CPML | PyTorch | Clonación de voz, mayor peso computacional |
| Kokoro | No disponible | Inglés y otros | Apache 2.0 | ONNX, CPU | TTS ligero en ONNX, enfoque en inglés |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada; la comparativa se basa en características generales conocidas de cada proyecto.

## Limitaciones y advertencias

- La licencia CC BY-SA 4.0 exige atribución y compartir las obras derivadas bajo la misma licencia; puede ser restrictiva para uso comercial propietario.
- El modelo está orientado a dos idiomas (eslovaco e inglés); no se garantiza calidad en otros idiomas.
- No se han publicado métricas de calidad subjetiva (MOS) ni comparativas con otros sistemas TTS en la información disponible.
- El riesgo de alucinación en TTS se manifiesta como errores de pronunciación o prosodia; la tasa de error de caracteres reportada (~1,3 % en eslovaco) es solo del frontend de texto, no de la calidad acústica.
- El modo rápido en inglés usa Vocos en lugar de BigVGAN, lo que puede reducir la calidad del audio respecto al modo de mayor calidad.
- El repositorio tiene 2,0 GB, aunque el paquete eslovaco descargable es de aproximadamente 110 MB; el inglés requiere PyTorch y dependencias adicionales.
- No se especifican sesgos conocidos ni limitaciones de contexto (no aplica a un modelo TTS).
- Para producción, conviene validar la pronunciación de nombres propios y términos técnicos no cubiertos por el diccionario de ~360 nombres extranjeros.

## Enlaces

- Hugging Face: https://huggingface.co/mmmhusto/TTS-English
- Demo en el navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Repositorio Regulus (referenciado en la model card): https://huggingface.co/mmmhusto/Regulus
- Muestras de audio en eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestras de audio en inglés: https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Conjuntos de datos citados: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts`, `eustlb/dailytalk` (disponibles en Hugging Face)
