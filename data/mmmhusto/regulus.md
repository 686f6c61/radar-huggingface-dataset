# mmmhusto/Regulus

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) open source desarrollado por el usuario mmmhusto, orientado a eslovaco e inglés. Combina un modelo acústico de 42 millones de parámetros con un vocoder de 14 millones, exportados a ONNX para ejecutarse en CPU de servidor, portátil o directamente en el navegador mediante `onnxruntime` y `onnxruntime-web` (WebGPU o WebAssembly). Su propuesta principal es ofrecer TTS de calidad sin API de pago, sin envío de audio a terceros y con funcionamiento completamente offline.

El punto fuerte es el eslovaco: incluye un frontend de texto completo que resuelve números, fechas, horas, dinero y porcentajes con las terminaciones de caso correctas, además de abreviaturas, asimilación de sonoridad entre palabras, acentuación, entonación interrogativa y unos 360 nombres extranjeros pronunciados según la convención eslovaca. El autor reporta aproximadamente un 1,3 % de tasa de error de caracteres en frases no vistas. Para inglés ofrece dos voces (una femenina de estilo audiolibro y otra masculina conversacional), una modalidad rápida en CPU unas 9 veces más rápida que tiempo real, y expansión de números, moneda y unidades.

El modelo se publica bajo licencia CC BY-SA 4.0, con pesos abiertos, código abierto y un demo en Hugging Face Spaces. La generación se hace por frases, de modo que la reproducción puede empezar mientras el resto del texto sigue sintetizándose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico flow-matching (42 M parámetros) + vocoder (14 M parámetros), exportado a ONNX |
| Parametros totales | 41.829.514 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (TTS por frases; sin ventana de contexto declarada) |
| Tipos de cuantizacion | No disponible (pesos ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |
| Frecuencia de muestreo | 24 kHz, mono, float32 |
| Librería | onnx (onnxruntime, onnxruntime-web) |
| Tamaño del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

Regulus se compone de dos etapas: un modelo acústico de 42 millones de parámetros basado en flow-matching que convierte texto (a través de un frontend de normalización y fonemización) en representaciones acústicas, y un vocoder de 14 millones de parámetros que las transforma en audio a 24 kHz. Para inglés se ofrecen dos vocoders: Vocos (modo rápido en CPU) y BigVGAN (mayor calidad). Todo el pipeline está exportado a ONNX para inferencia con `onnxruntime` en servidor o portátil, y con `onnxruntime-web` en navegador sobre WebGPU o WebAssembly.

El entrenamiento se apoya en varios conjuntos de datos listados en la model card: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se detallan en la información disponible el número total de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica más destacable es el frontend de texto para eslovaco (normalización de números, fechas, horas, moneda, porcentajes, abreviaturas, asimilación de sonoridad, acentuación y nombres extranjeros) y la capacidad de streaming por frases.

## Capacidades

- Síntesis de voz en eslovaco con frontend de texto completo: números, fechas, horas, dinero y porcentajes con terminaciones de caso correctas, abreviaturas, asimilación de sonoridad entre palabras, acentuación, preguntas y pausas.
- Pronunciación de unos 360 nombres extranjeros según la convención eslovaca (Biden, Washington, Musk, Zúrich).
- Síntesis de voz en inglés con dos voces: `en_hifi_92_clean` (femenina, estilo audiolibro) y `en_dt_0` (masculina, conversacional).
- Expansión de números, moneda y unidades en inglés.
- Modo rápido en CPU (decodificador de 2 pasos + Vocos), aproximadamente 9 veces más rápido que tiempo real.
- Streaming por frases: un fragmento por oración, permitiendo reproducir la primera mientras se genera el resto.
- Ejecución offline en dispositivo: servidor, portátil o navegador (WebGPU/WebAssembly), sin API key ni envío de audio fuera del dispositivo.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso (es un modelo TTS).

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend normaliza fechas, horas, cifras y moneda con las terminaciones correctas, por lo que un pipeline de noticias puede convertir titulares y cuerpo de texto en audio sin preprocesado manual.
- Audiolibros y contenido editorial en inglés: la voz `en_hifi_92_clean` de estilo audiolibro y el streaming por frases permiten empezar la reproducción antes de terminar de sintetizar capítulos largos.
- Asistentes de voz offline en navegador: con `onnxruntime-web` sobre WebGPU o WebAssembly, la síntesis ocurre en el cliente sin enviar texto ni audio a servidores, útil para aplicaciones de privacidad.
- Accesibilidad y lectura de pantalla: integración en aplicaciones de escritorio o web para leer contenido en eslovaco e inglés con pronunciación correcta de nombres propios y cifras.
- Sistemas de megafonía y avisos automatizados: anuncios de transporte o comercio con horas, importes y fechas ("Vlak odchádza o 7:45 z druhej koľaje") generados localmente en CPU.
- Generación de audio para vídeo y podcasts: producción de narraciones en lote en CPU de servidor con `onnxruntime`, sin coste por carácter ni dependencia de servicios externos.
- Prototipado y demos interactivas: el paquete eslovaco solo requiere `numpy`, `onnxruntime` y `soundfile`, lo que facilita desplegar demos ligeras (~110 MB para `web/`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MOS, WER, etc.) en la información disponible. El autor reporta una tasa de error de caracteres de aproximadamente 1,3 % en frases eslovacas no vistas y una velocidad en modo rápido en CPU de unas 9 veces tiempo real para inglés. No hay comparativas numéricas con otros sistemas TTS en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo acústico (42 M) y el vocoder (14 M) son pequeños y están pensados para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el diseño prioriza CPU (`onnxruntime`) y navegador (WebGPU/WebAssembly). Cualquier GPU con soporte WebGPU o CUDA puede acelerar la inferencia, pero no hay datos de rendimiento por GPU.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (41,8 M en total), aunque no se documentan requisitos concretos por modelo de tarjeta.
- Opciones de despliegue: `onnxruntime` (servidor/portátil), `onnxruntime-web` (navegador, WebGPU o WebAssembly), paquete `tts_slovak` para eslovaco y `tts_english` (PyTorch) para inglés; vocoder Vocos o BigVGAN en inglés.
- Latencia y throughput: modo rápido en CPU aproximadamente 9 veces más rápido que tiempo real (inglés); no se dan cifras de latencia para eslovaco ni para GPU.
- Almacenamiento: repositorio de 2,0 GB; el paquete eslovaco descarga solo `web/` (~110 MB) con `SlovakTTS.from_pretrained()`; ambos idiomas juntos ocupan ~0,5 GB de archivos según la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia cualitativa de la categoría (TTS open source multilingüe ejecutable en local), podrían considerarse alternativas como Piper, Coqui XTTS o Kokoro, pero no hay en la información disponible cifras que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia frente a Regulus.

| Modelo | Parámetros | Idiomas | Licencia | Ejecución local | Datos comparativos |
|---|---|---|---|---|---|
| Regulus | 41,8 M (42 M acústico + 14 M vocoder) | sk, en | CC BY-SA 4.0 | ONNX, CPU y navegador | CER ~1,3 % en eslovaco (reportado por el autor) |
| Piper | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Coqui XTTS | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| Kokoro | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre dos idiomas (eslovaco e inglés); no hay soporte documentado para otras lenguas.
- No se han publicado benchmarks estandarizados (MOS, WER) ni evaluaciones independientes; la cifra de 1,3 % de CER es reportada por el autor.
- La licencia CC BY-SA 4.0 es copyleft: obliga a atribución y a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de productos derivados.
- El paquete eslovaco y el inglés usan revisiones distintas del repositorio (`main` frente a `v2.1`); mezclar revisiones requiere cuidado para mantener coherencia de voces y pesos.
- El modo rápido en CPU usa un decodificador de 2 pasos y Vocos, con menor calidad que BigVGAN; para máxima calidad en inglés hay que instalar BigVGAN.
- El inglés depende de `g2p_en` y de los datos NLTK, que se descargan en la primera ejecución.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación (al ser un modelo TTS, el riesgo principal es de pronunciación incorrecta en texto fuera de dominio o nombres no cubiertos por la lista de ~360 nombres).
- No hay información sobre cuantizaciones ni sobre rendimiento en GPU, por lo que las estimaciones de despliegue en producción deben validarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/Regulus
- Demo en navegador (inglés y eslovaco): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio eslovaco (`sk_a`): https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestras de audio inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Repositorio de BigVGAN (vocoder de mayor calidad para inglés): https://github.com (enlace incompleto en la model card; no disponible la URL exacta)
