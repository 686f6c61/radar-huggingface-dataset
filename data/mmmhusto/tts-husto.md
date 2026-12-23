# mmmhusto/TTS-husto

## Resumen

Regulus (publicado en el repositorio `mmmhusto/TTS-husto`) es un sistema de síntesis de voz (text-to-speech) de código y pesos abiertos desarrollado por el usuario mmmhusto, orientado a eslovaco e inglés. El modelo combina un modelo acústico de aproximadamente 42 millones de parámetros con un vocoder de unos 18 millones, exportado a ONNX para ejecutarse en CPU de servidor, portátil o directamente en navegador mediante `onnxruntime-web` (WebGPU o WebAssembly), sin claves de API ni envío de audio a servicios externos.

Su rasgo diferencial es un frontend de texto específico para eslovaco que resuelve números, fechas, horas, importes y porcentajes con las terminaciones de caso correctas, asimilación de sonoridad entre palabras, acentuación, preguntas y pausas, además de unos 360 nombres extranjeros pronunciados según la convención eslovaca. El autor declara una tasa de error de caracteres de aproximadamente el 1,3 % en frases no vistas. Para inglés ofrece dos voces (femenina de estilo audiolibro y masculina conversacional) y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real.

El modelo se distribuye bajo licencia CC BY-SA 4.0, con un tamaño de repositorio de 2,0 GB y alrededor de 41,8 millones de parámetros totales según los metadatos del Hub. La generación es por frases, lo que permite iniciar la reproducción mientras se sintetiza el resto del texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo acústico con flow matching (42 M de parámetros) más vocoder (18 M de parámetros); exportado a ONNX |
| Parámetros totales | 41.829.514 (metadatos del Hub); el model card indica 42 M acústicos + 18 M de vocoder |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (síntesis por frases, sin ventana de contexto declarada) |
| Tipos de cuantización | No disponible (pesos ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La arquitectura se compone de un modelo acústico basado en flow matching de unos 42 millones de parámetros y un vocoder de unos 18 millones. El autor menciona dos vocoders: Regulus 5 (por defecto, aproximadamente 13 veces más rápido que BigVGAN en CPU con calidad sonora medida casi equivalente) y el BigVGAN de la versión v5.1, seleccionable mediante el parámetro `vocoder="bigvgan"`. Para inglés existe un modo rápido en CPU que emplea un decodificador de 2 pasos junto con Vocos.

El entrenamiento se apoyó en varios conjuntos de datos públicos citados en la model card: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifican en la información disponible el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El frontend de texto eslovaco (normalización de números, fechas, horas, dinero, porcentajes, abreviaturas, asimilación de sonoridad, acentuación y nombres extranjeros) constituye la innovación técnica más destacada del sistema.

## Capacidades

- Síntesis de voz en eslovaco con frontend textual completo: números, fechas, horas, importes y porcentajes con terminaciones de caso correctas.
- Manejo de abreviaturas, asimilación de sonoridad entre palabras, acentuación, entonación de preguntas y pausas.
- Pronunciación de unos 360 nombres extranjeros según la convención eslovaca (Biden, Washington, Musk).
- Síntesis en inglés con dos voces: `en_hifi_92_clean` (femenina, estilo audiolibro) y `en_dt_0` (masculina, conversacional).
- Normalización de números, dinero y unidades en inglés.
- Modo rápido en CPU para inglés (decodificador de 2 pasos + Vocos), aproximadamente 9 veces más rápido que el tiempo real.
- Streaming por frases: permite reproducir la primera frase mientras se sintetiza el resto del texto.
- Ejecución en dispositivo: `onnxruntime` en servidor o portátil y `onnxruntime-web` en navegador (WebGPU o WebAssembly), sin conexión ni claves de API.
- Salida de audio a 24 kHz, mono, en array NumPy float32.
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend convierte fechas, horas e importes con las terminaciones correctas ("Dňa 3. mája o 14:30 prišlo 250 ľudí"), lo que evita postprocesado manual de texto antes de la síntesis.
- Asistentes de voz offline en aplicaciones de escritorio o móviles: el modelo corre con `onnxruntime` en CPU sin enviar audio a la nube, adecuado para entornos con requisitos de privacidad.
- Síntesis en navegador mediante `onnxruntime-web`: integrable en aplicaciones web para leer contenido en voz alta en el propio dispositivo, con WebGPU o WebAssembly como backend.
- Audiolibros y narración de contenidos largos: el streaming por frases permite iniciar la reproducción de inmediato y mantener la latencia percibida baja en textos extensos.
- Atención al cliente y avisos automatizados en eslovaco: la lectura correcta de horas, importes y porcentajes reduce errores en mensajes transaccionales (recordatorios de cita, estado de pedidos, tarifas).
- Accesibilidad web: lectura de páginas y documentos para usuarios con discapacidad visual, ejecutándose localmente en el navegador sin depender de servicios externos.
- Generación de contenido en inglés con dos perfiles de voz: narración de audiolibros con la voz femenina de estudio y diálogos o contenido conversacional con la voz masculina.
- Prototipado y pruebas en CPU: el modo rápido en inglés (aproximadamente 9 veces más rápido que el tiempo real) permite generar lotes de audio en portátiles sin GPU.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Tasa de error de caracteres (eslovaco) | ~1,3 % | Frases no vistas, según el autor |
| Velocidad del modo rápido en inglés | ~9x tiempo real | CPU |
| Velocidad del vocoder Regulus 5 | ~13x más rápido que BigVGAN | CPU, calidad sonora medida casi equivalente |
| Velocidad global del modelo | ~2x más rápido | CPU, con Regulus 5 frente a BigVGAN |

No se han publicado resultados de benchmarks estándar (MOS, WER, MCD u otros) en la información disponible.

## Requisitos de hardware

- Modelo acústico de ~42 M de parámetros más vocoder de ~18 M: huella muy reducida, apto para CPU sin GPU.
- El paquete eslovaco (`web/`) ocupa aproximadamente 150 MB; el repositorio completo, 2,0 GB.
- Ejecución en CPU de servidor o portátil mediante `onnxruntime`; dependencias mínimas para eslovaco: `numpy`, `onnxruntime` y `soundfile`.
- Ejecución en navegador mediante `onnxruntime-web` con WebGPU o WebAssembly.
- Para inglés se usa PyTorch (`tts_english`) con `torch`, `numpy`, `soundfile`, `safetensors` y `g2p_en`.
- No se especifican GPU recomendadas ni VRAM estimada; el diseño está orientado a CPU y ejecución en dispositivo.
- Throughput declarado: modo rápido en inglés aproximadamente 9 veces más rápido que el tiempo real en CPU; el vocoder Regulus 5 es aproximadamente 13 veces más rápido que BigVGAN en CPU.
- Opciones de despliegue: `onnxruntime`, `onnxruntime-web`, PyTorch (inglés) y descarga vía `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Ejecución en dispositivo | Disponibilidad |
|---|---|---|---|---|---|
| Regulus (`mmmhusto/TTS-husto`) | ~42 M acústicos + ~18 M vocoder | sk, en | CC BY-SA 4.0 | Sí (ONNX, navegador y CPU) | Hugging Face, demo en Space |
| Piper (referencia TTS neuronal ligero) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Coqui XTTS v2 (referencia TTS multilingüe) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos detallados de modelos alternativos en la información proporcionada; la comparativa se limita a señalar la categoría (TTS neuronal ligero y ejecutable en dispositivo) sin cifras verificadas.

## Limitaciones y advertencias

- Solo cubre eslovaco e inglés; no hay soporte declarado para otras lenguas.
- La métrica de calidad publicada (~1,3 % CER en eslovaco) es una cifra del autor y no se acompaña de benchmarks estándar como MOS o WER comparativos.
- No se detallan sesgos conocidos ni el impacto de la voz sintética en contextos sensibles (suplantación, desinformación).
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para productos comerciales cerrados.
- El modo rápido en inglés emplea un decodificador de 2 pasos y Vocos, lo que puede implicar menor calidad que el modo por defecto; no se cuantifica la diferencia.
- El paquete de inglés depende de PyTorch y de `g2p_en` (con datos NLTK), a diferencia del paquete eslovaco, más ligero.
- No se especifican límites de longitud de texto por petición; el streaming es por frases, no por tokens.
- El repositorio aloja varias revisiones (`main`, `v5.2`, `v5.1`, `v2.1`) con paquetes distintos; usar la revisión incorrecta puede provocar incompatibilidades.
- No se documentan mecanismos de marcado de audio sintético ni de detección de deepfakes.

## Enlaces

- Hugging Face: https://huggingface.co/mmmhusto/TTS-husto
- Demo en navegador (inglés y eslovaco): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio eslovaco (v5.1): https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/
- Muestras de audio inglés (v2.1): https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/
- Repositorio referenciado en la model card: https://huggingface.co/mmmhusto/Regulus
- Datasets citados: `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts`, `eustlb/dailytalk` (en Hugging Face)
