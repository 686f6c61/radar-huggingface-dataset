# mmmhusto/TTS-husto

## Resumen

Regulus (publicado en el repositorio `mmmhusto/TTS-husto`) es un sistema de síntesis de voz (text-to-speech) de código y pesos abiertos desarrollado por el usuario `mmmhusto`, orientado a eslovaco e inglés y diseñado para ejecutarse íntegramente en local, sin claves de API ni envío de audio a servidores externos. Combina un modelo acústico de aproximadamente 42 millones de parámetros con un vocoder de unos 14 millones, exportados a ONNX para su uso con `onnxruntime` en CPU de servidor o portátil y con `onnxruntime-web` en navegador (WebGPU o WebAssembly).

Su principal valor diferencial es el tratamiento del eslovaco: incluye un frontend textual completo que resuelve números, fechas, horas, importes y porcentajes con las terminaciones de caso correctas, además de abreviaturas, asimilación de sonoridad entre palabras, acentuación, entonación interrogativa y pausas. El autor reporta una tasa de error de caracteres de aproximadamente el 1,3 % en frases no vistas. Para inglés ofrece dos voces (una femenina de estilo audiolibro y otra masculina conversacional) y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real.

El modelo se distribuye en un único repositorio con etiquetas de revisión por idioma: `main` para eslovaco (v5.1 con reglas de pronunciación actualizadas) y `v2.1` para inglés. El repo ocupa 2,0 GB e incluye los pesos en ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico con flow-matching (42 M de parámetros) más vocoder (14 M); exportado a ONNX. El paquete inglés usa además PyTorch y vocoder BigVGAN o Vocos |
| Parametros totales | 41.829.514 (metadatos del Hub); el autor desglosa ~42 M de modelo acústico + ~14 M de vocoder |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (síntesis por frases con streaming oración a oración) |
| Tipos de cuantizacion | no disponible (distribución en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un modelo acústico basado en flow-matching de unos 42 millones de parámetros con un vocoder neuronal de unos 14 millones. En eslovaco el pipeline se ejecuta con `onnxruntime` y depende solo de `numpy`, `onnxruntime` y `soundfile`; en inglés se ofrece una ruta PyTorch con vocoder Vocos (modo rápido en CPU) o BigVGAN (mayor calidad). El modelo genera audio a 24 kHz mono en formato float32 y soporta streaming por frases, de modo que la reproducción puede comenzar mientras se sintetiza el resto del texto.

Los datos de entrenamiento citados en la model card incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifica el número total de horas ni de tokens de entrenamiento, ni si se emplearon técnicas de ajuste por preferencias. La innovación destacable está en el frontend de texto eslovaco: normalización de números, fechas, horas, dinero y porcentajes con flexión de caso, expansión de abreviaturas, asimilación de sonoridad entre palabras, reglas de acentuación y entonación, y un diccionario de unos 360 nombres extranjeros con pronunciación adaptada al eslovaco (por ejemplo, Biden, Washington o Musk). También se menciona el manejo de etiquetas técnicas como «3D» y «3D-čko».

## Capacidades

- Síntesis de voz en eslovaco con frontend textual completo (números, fechas, horas, importes, porcentajes, abreviaturas y nombres extranjeros).
- Síntesis de voz en inglés con dos voces: `en_hifi_92_clean` (femenina, estilo audiolibro) y `en_dt_0` (masculina, conversacional).
- Modo rápido en CPU para inglés, aproximadamente 9 veces más rápido que el tiempo real, con decodificador de 2 pasos y vocoder Vocos.
- Streaming oración a oración mediante la API `tts.stream(...)`, que devuelve un fragmento por frase.
- Ejecución en dispositivo: `onnxruntime` en CPU de servidor o portátil y `onnxruntime-web` en navegador con WebGPU o WebAssembly.
- Salida de audio a 24 kHz mono como array NumPy float32 o fichero WAV.
- No se documentan capacidades de clonación de voz, control de emoción, tool calling ni razonamiento multimodal.

## Casos de uso

- Lectura de noticias y boletines en eslovaco: el frontend resuelve cifras, fechas y horas con las terminaciones de caso correctas, lo que permite generar locuciones de actualidad sin revisión manual de la normalización numérica.
- Audiolibros y contenido largo en inglés: el streaming por frases permite empezar la reproducción mientras se sintetiza el resto, y la voz `en_hifi_92_clean` está pensada para lectura de estilo audiolibro.
- Asistentes de voz en navegador sin backend: al ejecutarse con `onnxruntime-web` (WebGPU o WebAssembly), la síntesis ocurre en el dispositivo del usuario sin enviar texto ni audio a servidores, lo que simplifica el cumplimiento de privacidad.
- Sistemas de megafonía y avisos en transporte o comercio: la lectura correcta de horas, importes y porcentajes en eslovaco (por ejemplo, «Vlak odchádza o 7:45 z druhej koľaje») reduce errores en anuncios automatizados.
- Accesibilidad web: integración en lectores de pantalla o interfaces que requieran voz sintética offline en eslovaco e inglés sin coste por carácter ni dependencia de API externa.
- Generación de audio para prototipos y pruebas: el paquete eslovaco pesa unos 110 MB en la descarga mínima (`web/`) y solo requiere `numpy`, `onnxruntime` y `soundfile`, lo que facilita su inclusión en entornos de CI o contenedores ligeros.
- Locución de números y unidades en inglés: la model card documenta la expansión de números, dinero y unidades («Dr. Smith will see you at 9:30 on March 3rd; the visit costs $45.50»), útil en atención telefónica automatizada o avisos de pedidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MOS, MMLU u otros) en la informacion disponible. El autor reporta únicamente dos métricas propias:

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de error de caracteres (CER) en eslovaco | ~1,3 % | Frases no vistas, según el autor |
| Velocidad en CPU (inglés, modo rápido) | ~9x tiempo real | Decodificador de 2 pasos + vocoder Vocos |

No se proporcionan comparaciones numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo está pensado para ejecutarse en CPU. Con ~42 M de parámetros en el modelo acústico y ~14 M en el vocoder, el peso en memoria es reducido frente a modelos TTS de mayor tamaño.
- GPU recomendadas: no se especifican; el despliegue documentado es en CPU (`onnxruntime`) y en navegador (`onnxruntime-web` con WebGPU o WebAssembly).
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte de WebGPU o CUDA, aunque el autor no publica requisitos mínimos de VRAM.
- Opciones de despliegue: `onnxruntime` (servidor o portátil), `onnxruntime-web` (navegador, WebGPU o WebAssembly) y PyTorch para la ruta inglesa con vocoder Vocos o BigVGAN.
- Latencia y throughput: aproximadamente 9 veces más rápido que el tiempo real en CPU para inglés en modo rápido; no se publican cifras de latencia para eslovaco ni para GPU.
- Tamaño en disco: repositorio de 2,0 GB; descarga mínima del paquete eslovaco (`web/`) de unos 110 MB; ambos idiomas juntos ocupan aproximadamente 0,5 GB de ficheros según la model card.

## Comparativa con modelos similares

No se han publicado comparativas con otros sistemas TTS en la informacion disponible. A modo de referencia estructural, el modelo se sitúa en la categoría de TTS ligero y offline con soporte específico de eslovaco, un idioma con poca cobertura en modelos abiertos; no se dispone de datos de parámetros, contexto ni rendimiento de alternativas comparables dentro de la información proporcionada.

| Modelo | Parametros | Idiomas | Licencia | Ejecucion local | Datos de rendimiento |
|---|---|---|---|---|---|
| Regulus (mmmhusto/TTS-husto) | ~42 M acústico + ~14 M vocoder | sk, en | CC BY-SA 4.0 | Sí (ONNX, navegador) | CER ~1,3 % en sk; ~9x tiempo real en CPU (en) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia CC BY-SA 4.0 es copyleft: obliga a compartir obras derivadas bajo la misma licencia y a dar atribución, lo que puede condicionar el uso comercial en productos propietarios.
- Solo se soportan dos idiomas (eslovaco e inglés); no hay cobertura documentada de otras lenguas.
- No se documentan métricas objetivas de calidad perceptual (MOS) ni comparativas con otros sistemas, por lo que la calidad percibida debe validarse en el caso de uso concreto.
- El modo rápido en inglés usa un decodificador de 2 pasos y Vocos, lo que según el autor sacrifica calidad frente al vocoder BigVGAN; conviene elegir la ruta de mayor calidad cuando el rendimiento no sea crítico.
- La ruta inglesa requiere PyTorch, `g2p_en` y datos NLTK adicionales, además de la descarga de `g2p_en`; el paquete eslovaco es más ligero (`numpy`, `onnxruntime`, `soundfile`).
- El diccionario de nombres extranjeros cubre unos 360 nombres; nombres no incluidos pueden pronunciarse de forma incorrecta.
- No se detallan sesgos, riesgos de alucinación (poco aplicables en TTS) ni restricciones adicionales de uso distinto de la licencia.
- El repositorio se actualiza por etiquetas de revisión (`main` para eslovaco, `v2.1` para inglés); fijar la revisión es necesario para reproducibilidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mmmhusto/TTS-husto
- Demo en navegador (inglés y eslovaco): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio en eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestras de audio en inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Conjuntos de datos citados: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts`, `eustlb/dailytalk`
