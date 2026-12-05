# mmmhusto/Regulus

## Resumen

Regulus es un sistema de síntesis de voz (text-to-speech) desarrollado por el usuario independiente mmmhusto, orientado a eslovaco e inglés y diseñado para ejecutarse íntegramente en local, sin dependencia de APIs externas ni cuotas por carácter. El modelo combina una arquitectura de flow matching para la generación acústica con un vocoder neuronal, sumando en su conjunto unos 42 millones de parámetros en el modelo acústico y 14 millones en el vocoder, exportados a ONNX para su despliegue tanto en servidor como en navegador mediante onnxruntime-web (WebGPU o WebAssembly).

La propuesta diferencial es el frontend de texto eslovaco: el sistema resuelve números, fechas, horas, importes y porcentajes con las terminaciones de caso correctas, gestiona abreviaturas, asimilación de sonoridad entre palabras, acentuación y patrones entonativos de preguntas, y pronuncia aproximadamente 360 nombres extranjeros según la convención eslovaca. El autor declara una tasa de error de caracteres de en torno al 1,3 % sobre frases no vistas.

El modelo se distribuye en dos líneas versionadas: la etiqueta v5.1 para eslovaco (voz `sk_a`, paquete `tts_slovak` basado en onnxruntime) y la etiqueta v2.1 para inglés (voces `en_hifi_92_clean` y `en_dt_0`, paquete `tts_english` basado en PyTorch). Los pesos están publicados bajo licencia CC BY-SA 4.0, lo que permite uso comercial con atribución y obligación de compartir bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico con flow matching (decodificador de 2 pasos en modo rápido) más vocoder neuronal (Vocos o BigVGAN); exportado a ONNX |
| Parametros totales | 41.829.514 (modelo acústico ~42 M; vocoder adicional ~14 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa el texto por frases con streaming oración a oración) |
| Tipos de cuantizacion | No disponible explícitamente; el despliegue web usa ONNX con onnxruntime-web (WebGPU/WebAssembly) |
| Idiomas soportados | Eslovaco (sk) e inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors (paquete eslovaco en ONNX; paquete inglés en PyTorch/safetensors) |

## Arquitectura y entrenamiento

Regulus es un sistema TTS de dos etapas. La primera etapa es un modelo acústico de aproximadamente 42 millones de parámetros que emplea flow matching para generar representaciones acústicas intermedias a partir del texto; en modo rápido utiliza un decodificador de dos pasos para acelerar la inferencia en CPU. La segunda etapa es un vocoder neuronal de unos 14 millones de parámetros que convierte esas representaciones en audio a 24 kHz mono. El sistema completo se exporta a ONNX para su ejecución con onnxruntime en servidor y portátil, y con onnxruntime-web en navegador.

El entrenamiento se apoya en varios conjuntos de datos públicos y privados: streams-sro/trepal, vsisik/voice-dataset-lili, google/fleurs, sarulab-speech/commonvoice22_sidon, MikhailT/hifi-tts y eustlb/dailytalk. El autor no detalla en la información disponible el número total de horas ni la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO. La innovación técnica más destacada es el frontend de texto eslovaco, que resuelve morfología de casos para números y fechas, asimilación de sonoridad, acentuación y entonación interrogativa, así como la pronunciación de nombres extranjeros adaptada al eslovaco. El sistema también soporta streaming por frases, de modo que la reproducción puede comenzar mientras se sigue generando el resto del texto.

## Capacidades

- Síntesis de voz en eslovaco con frontend lingüístico completo: lectura correcta de números, fechas, horas, importes y porcentajes con terminaciones de caso adecuadas.
- Manejo de abreviaturas, asimilación de sonoridad entre palabras, acentuación, preguntas y pausas en eslovaco.
- Pronunciación adaptada de aproximadamente 360 nombres extranjeros según la convención eslovaca.
- Síntesis de voz en inglés con dos voces: `en_hifi_92_clean` (mujer, estilo audiolibro de estudio) y `en_dt_0` (hombre, conversacional).
- Modo rápido en CPU para inglés, aproximadamente 9 veces más rápido que tiempo real, con decodificador de 2 pasos y vocoder Vocos.
- Expansión de números, importes monetarios y unidades en inglés.
- Streaming oración a oración: permite iniciar la reproducción antes de terminar la síntesis del texto completo.
- Ejecución en servidor, portátil y navegador (WebGPU o WebAssembly) mediante ONNX.
- Capacidad de clonación de voz y de añadir una voz propia a partir de 5 minutos de habla (documentado en la página de la versión v2.1 para inglés).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Lectura de noticias y artículos en eslovaco: el frontend resuelve fechas, horas e importes con las terminaciones de caso correctas, lo que permite generar boletines de audio automáticos sin revisión manual de cifras.
- Asistentes de voz embebidos en aplicaciones móviles o de escritorio: al ejecutarse con onnxruntime en CPU y sin conexión, el audio no sale del dispositivo, lo que encaja en escenarios de privacidad y en entornos sin red.
- Audiolibros y contenido largo en inglés: el streaming por frases permite empezar la reproducción mientras se sintetiza el resto, y la voz `en_hifi_92_clean` está pensada para lectura de estudio.
- Accesibilidad web: integración mediante onnxruntime-web en el navegador para leer contenido en eslovaco o inglés sin instalar software ni enviar texto a servidores externos.
- Sistemas de anuncios y megafonía en transporte o comercio: la lectura correcta de horas, importes y nombres propios en eslovaco reduce errores en avisos automatizados.
- Generación de voces para vídeos y pódcast: la posibilidad de añadir una voz propia a partir de 5 minutos de habla (en la línea inglesa) permite crear una voz consistente para producción de contenido.
- Prototipado rápido de interfaces de voz: el paquete eslovaco solo requiere numpy, onnxruntime y soundfile, lo que simplifica la integración en pipelines de CI/CD y pruebas automatizadas.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de error de caracteres (eslovaco) | ~1,3 % | Sobre frases no vistas, según el autor |
| Velocidad en CPU (inglés, modo rápido) | ~9x tiempo real | Decodificador de 2 pasos + Vocos |
| Frecuencia de muestreo | 24 kHz mono | Salida de audio |

No se han publicado resultados de benchmarks comparativos con otros sistemas TTS (MOS, MCD, WER) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecución en CPU, por lo que no requiere GPU dedicada.
- GPU recomendadas: no se especifican; el despliegue web puede aprovechar WebGPU en el navegador.
- Cabe en GPU de consumo: sí, y también en CPU de portátil; el paquete eslovaco descarga solo unos 110 MB para la parte web.
- Tamaño del repositorio completo: 2,0 GB; ambos paquetes (eslovaco e inglés) ocupan juntos aproximadamente 0,5 GB de archivos.
- Opciones de despliegue: onnxruntime (servidor y portátil), onnxruntime-web con WebGPU o WebAssembly (navegador), PyTorch para la línea inglesa v2.1.
- Dependencias mínimas para eslovaco: numpy, onnxruntime y soundfile.
- Latencia y throughput: el modo rápido en inglés alcanza aproximadamente 9x tiempo real en CPU; no se detallan cifras de latencia para eslovaco.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| Regulus (mmmhusto) | ~42 M + ~14 M vocoder | sk, en | No aplica (streaming por frases) | CC BY-SA 4.0 | ONNX, navegador, CPU |
| Piper (rhasspy) | No disponible en la información | Múltiples | No aplica | MIT (según proyecto) | ONNX, CPU, embebido |
| Coqui TTS (XTTS) | No disponible en la información | Múltiples | No aplica | MPL 2.0 / CPML según modelo | PyTorch, GPU/CPU |
| Kokoro | No disponible en la información | Múltiples | No aplica | Apache 2.0 (según proyecto) | ONNX, CPU |

No se dispone de datos de benchmarks comparativos en la información proporcionada; la comparativa se limita a parámetros, licencia y opciones de despliegue conocidas de forma general, por lo que los datos de los modelos alternativos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Solo cubre eslovaco e inglés; no hay soporte documentado para otras lenguas.
- La tasa de error de caracteres del 1,3 % es una cifra declarada por el autor y no se acompaña de una evaluación independiente ni de métricas de naturalidad (MOS).
- El frontend eslovaco está optimizado para convenciones locales; textos con jerga, dialectos o nombres muy poco frecuentes pueden requerir revisión.
- La licencia CC BY-SA 4.0 permite uso comercial pero obliga a atribución y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios que no quieran liberar sus adaptaciones.
- El paquete inglés v2.1 depende de PyTorch y de g2p_en (con datos NLTK), lo que añade peso y pasos de instalación frente al paquete eslovaco.
- El modo rápido en inglés usa un decodificador de 2 pasos y Vocos, lo que puede degradar la calidad frente al vocoder BigVGAN.
- Riesgo de alucinación acústica o pronunciación incorrecta en palabras fuera del vocabulario o en secuencias numéricas ambiguas.
- No se documentan sesgos de género, acento o hablante más allá de las dos voces inglesas y la voz eslovaca disponibles.
- El repositorio tiene pocas descargas (337) y ningún "me gusta" en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmhusto/Regulus
- Demo en navegador: https://huggingface.co/spaces/mmmhusto/TTS-English-demo
- Página de la versión inglesa v2.1: https://huggingface.co/mmmhusto/Regulus/tree/v2.1
- onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- BigVGAN (NVIDIA): https://github.com/NVIDIA/BigVGAN
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset MikhailT/hifi-tts: https://huggingface.co/datasets/MikhailT/hifi-tts
- Dataset eustlb/dailytalk: https://huggingface.co/datasets/eustlb/dailytalk
