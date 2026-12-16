# mmmhusto/TTS-husto

## Resumen

Regulus (publicado en el repositorio `mmmhusto/TTS-husto`) es un sistema de síntesis de voz (text-to-speech) desarrollado por el usuario `mmmhusto`, orientado a eslovaco e inglés y diseñado para ejecutarse íntegramente en hardware propio, sin claves de API ni envío de audio a servidores externos. El modelo combina un modelo acústico de aproximadamente 42 millones de parámetros con un vocoder de unos 14 millones, exportados a ONNX para su uso con `onnxruntime` en servidor o portátil y con `onnxruntime-web` en el navegador (WebGPU o WebAssembly).

Su principal valor diferencial es el frontend de texto para eslovaco, que resuelve números, fechas, horas, importes y porcentajes con las terminaciones de caso correctas, además de abreviaturas, asimilación de sonoridad entre palabras, énfasis, preguntas y pausas, con una tasa de error de caracteres declarada de aproximadamente el 1,3 % en frases no vistas. Para inglés ofrece dos voces (una femenina de estilo audiolibro y otra masculina conversacional) y un modo rápido en CPU aproximadamente nueve veces más rápido que el tiempo real.

El modelo es relevante porque cubre un hueco poco atendido: TTS de calidad para eslovaco con pesos abiertos, licencia CC BY-SA 4.0 y despliegue offline, con streaming frase a frase que permite iniciar la reproducción mientras se genera el resto del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico de flow matching (42 M) + vocoder (14 M), exportado a ONNX |
| Parametros totales | 41.829.514 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS; procesa texto por frases) |
| Tipos de cuantizacion | No disponible (pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El sistema sigue un esquema en dos etapas: un modelo acústico de unos 42 millones de parámetros basado en flow matching que convierte la representación textual (fonemas y prosodia) en características acústicas, y un vocoder de unos 14 millones de parámetros que sintetiza la forma de onda a 24 kHz mono. La versión eslovaca se distribuye como paquete `tts_slovak` sobre `onnxruntime` (con dependencias mínimas: `numpy`, `onnxruntime` y `soundfile`), mientras que la versión inglesa se ofrece como paquete `tts_english` en PyTorch, con opción de vocoder Vocos (modo rápido en CPU) o BigVGAN (mayor calidad). El repositorio incluye además un paquete web (`web/`, unos 110 MB) para ejecución en navegador.

Los datos de entrenamiento citados en la model card incluyen los conjuntos `streams-sro/trepal`, `vsisik/voice-dataset-lili`, `google/fleurs`, `sarulab-speech/commonvoice22_sidon`, `MikhailT/hifi-tts` y `eustlb/dailytalk`. No se especifica el número total de horas de audio ni si hubo etapas de ajuste fino con preferencias humanas. Como innovaciones técnicas destacables, la model card menciona el frontend lingüístico eslovaco (con unos 360 nombres extranjeros adaptados a la pronunciación eslovaca), el streaming frase a frase y un decodificador de dos pasos para el modo rápido en CPU.

## Capacidades

- Síntesis de voz en eslovaco con frontend textual completo: números, fechas, horas, importes y porcentajes con terminaciones de caso correctas, abreviaturas, asimilación de sonoridad, énfasis, preguntas y pausas.
- Pronunciación adaptada de nombres extranjeros en eslovaco (por ejemplo, Biden, Washington, Musk).
- Síntesis de voz en inglés con dos voces: `en_hifi_92_clean` (femenina, estilo estudio) y `en_dt_0` (masculina, conversacional).
- Expansión de números, importes y unidades en inglés.
- Modo rápido en CPU (decodificador de dos pasos con vocoder Vocos), aproximadamente 9 veces más rápido que el tiempo real.
- Streaming frase a frase: permite reproducir la primera frase mientras se genera el resto.
- Ejecución offline en servidor, portátil y navegador (WebGPU o WebAssembly mediante `onnxruntime-web`).
- Salida de audio a 24 kHz, mono, en arrays NumPy float32 o ficheros WAV.
- No se mencionan capacidades de clonación de voz, control de emoción, tool calling ni razonamiento multi-paso.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend convierte fechas, horas e importes con las terminaciones correctas, de modo que un lector de noticias puede generar audio fiel sin preprocesado manual del texto.
- Asistentes de voz offline en dispositivos: al ejecutarse con `onnxruntime` y un paquete de unos 110 MB para la variante web, puede integrarse en aplicaciones de escritorio o navegador sin conexión y sin coste por carácter.
- Accesibilidad y lectura de pantalla: el streaming frase a frase reduce la latencia percibida al leer documentos largos, ya que la reproducción comienza antes de completar la síntesis.
- Audiolibros y contenido narrado en inglés: la voz `en_hifi_92_clean` de estilo estudio es adecuada para narración de ficción y material formativo, con expansión automática de números y unidades.
- Atención al cliente y avisos automatizados: la voz conversacional `en_dt_0` y el modo rápido en CPU permiten generar respuestas habladas en tiempo casi real sobre infraestructura sin GPU.
- Sistemas de megafonía y anuncios públicos en eslovaco: la lectura correcta de horas, importes y números de línea o andén (por ejemplo, "Vlak odchádza o 7:45 z druhej koľaje") encaja con anuncios de transporte y comercio.
- Prototipado en navegador: la demo en Hugging Face Spaces y el paquete `web/` permiten probar la síntesis localmente en el cliente antes de integrarla en producción.

## Benchmarks y rendimiento

La model card declara una tasa de error de caracteres de aproximadamente el 1,3 % en frases no vistas para eslovaco, y un modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real para inglés. No se han publicado resultados de benchmarks estandarizados (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 41,8 M de parámetros totales, el modelo cabe holgadamente en memoria de CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el diseño está pensado para CPU (`onnxruntime`) y navegador (WebGPU/WebAssembly), por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, con margen amplio, aunque el caso de uso principal es CPU.
- Opciones de despliegue: `onnxruntime` (paquete `tts_slovak`), `onnxruntime-web` en navegador, PyTorch con vocoder Vocos o BigVGAN (paquete `tts_english`), y descarga mediante `huggingface_hub`.
- Latencia y throughput estimados: modo rápido en CPU aproximadamente 9 veces más rápido que el tiempo real (inglés); no se detallan cifras para eslovaco ni para GPU.
- Tamaño del repositorio: 2,0 GB; el paquete web de eslovaco ocupa unos 110 MB y el conjunto de ambos idiomas ronda los 0,5 GB de ficheros.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Ejecucion en navegador | Notas |
|---|---|---|---|---|---|
| Regulus (mmmhusto/TTS-husto) | 41,8 M | sk, en | CC BY-SA 4.0 | Si (onnxruntime-web) | Frontend eslovaco completo, streaming por frases |
| Piper | No disponible | Multiples | MIT (segun proyecto) | Parcial | TTS ligero en ONNX; no disponible en la informacion proporcionada |
| Coqui TTS / XTTS | No disponible | Multiples | MPL 2.0 / CPML | No | Clonacion de voz; no disponible en la informacion proporcionada |
| Kokoro | No disponible | Multiples | Apache 2.0 | Si | TTS ligero; no disponible en la informacion proporcionada |

Los datos de los modelos alternativos no proceden de la información proporcionada y se incluyen solo como referencia de categoría; no se dispone de comparación cuantitativa directa.

## Limitaciones y advertencias

- Cobertura lingüística limitada a eslovaco e inglés; no se mencionan otros idiomas.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar el uso comercial de productos derivados.
- No se documentan sesgos de voz, cobertura de acentos ni comportamiento con texto fuera de dominio (jerga, código, idiomas mezclados).
- Riesgo de alucinación o pronunciación incorrecta en nombres propios y términos técnicos no cubiertos por el frontend; la tasa de error declarada (1,3 % CER) corresponde a frases no vistas en eslovaco y no garantiza el mismo rendimiento en todos los dominios.
- No se especifican requisitos de memoria ni latencia para eslovaco, ni datos de calidad subjetiva (MOS).
- La versión inglesa depende de `g2p_en` y de datos NLTK adicionales, lo que añade pasos de instalación frente a la variante eslovaca.
- El repositorio ocupa 2,0 GB, aunque las descargas parciales por revisión reducen el espacio necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/TTS-husto
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Muestras de audio eslovaco: https://huggingface.co/mmmhusto/Regulus/resolve/main/samples/sk_a_spravy.wav
- Muestras de audio inglés: https://huggingface.co/mmmhusto/Regulus/resolve/v2.1/samples/story_92.wav
- Repositorio de código (BigVGAN, referenciado en la model card): https://github.com (enlace incompleto en la información disponible)
