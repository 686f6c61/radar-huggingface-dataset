# Lernex/Aura-1.0-Teacher

## Resumen

Aura 1.0 Teacher es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por Lernex, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de la variante de 1B parámetros que sirve de base al modelo más pequeño Aura 1.0, orientada a generación de voz expresiva con clonación zero-shot a partir de una grabación corta de referencia.

El modelo combina 12 voces predefinidas con control de entrega mediante indicaciones entre corchetes (por ejemplo, `[whisper]`, `[amused]`, `[calm]`, `[dramatic]`), y produce audio mono a 44,1 kHz en clips de hasta unos 30 segundos. Su relevancia radica en que ofrece clonación de voz y TTS expresivo ejecutándose en local, sin enviar texto ni grabaciones a servidores externos, con un peso en disco de aproximadamente 2,3 GB.

La arquitectura se basa en flow matching, según las etiquetas del repositorio, y se distribuye tanto como pesos en el repositorio de Hugging Face como en forma de wheel de Python (`lernex_aura`) y a través de la herramienta de línea de comandos Dromos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (detalle de bloques no disponible) |
| Parametros totales | 1B (aproximadamente 1.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (genera clips de hasta ~30 segundos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del repositorio de Hugging Face (~2,32 GB) y wheel de Python (`lernex_aura-1.0.2-py3-none-any.whl`) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo con `flow-matching`, lo que indica un enfoque de generación basado en modelos de flujo para la síntesis de audio, en lugar de un TTS autoregresivo clásico o un simple difusor. El modelo cuenta con 1B parámetros y genera audio mono a 44,1 kHz. El repositorio no detalla la composición interna de bloques (encoder de texto, backbone, decoder de audio), el número de tokens de entrenamiento ni la composición del dataset.

No se documenta en la información disponible si hubo ajuste con RLHF, DPO u otras técnicas de alineación, ni detalles sobre el proceso de entrenamiento de la clonación zero-shot. Sí se especifica que las demos de la voz se generaron con 24 pasos de inferencia y un valor de guidance de 1,8, parámetros que el usuario puede ajustar.

## Capacidades

- Síntesis de voz en inglés a 44,1 kHz en formato WAV mono.
- 12 voces predefinidas: Owen, Audrey, Cole (anteriormente Claire), Evelyn (voz por defecto), Julian, Nora, Margaret, Arthur y otras no listadas íntegramente en la información disponible.
- Control de entrega expresiva mediante indicaciones entre corchetes en el texto: `[whisper]`, `[amused]`, `[calm]`, `[dramatic]` y `[laughs]`.
- Clonación de voz zero-shot a partir de una grabación corta de referencia.
- Generación reproducible mediante semilla (`--seed`), lo que permite repetir una toma concreta.
- Funcionamiento totalmente local y opción `--offline` para ejecutar desde caché una vez descargados los pesos.
- Clips de hasta aproximadamente 30 segundos; los textos más largos deben dividirse en frases.
- Interfaz de línea de comandos (`aura-tts`), API de Python y la herramienta Dromos.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada distinto de la grabación de referencia para clonación.

## Casos de uso

- Audiolibros y narración: dividiendo el texto en frases de menos de 30 segundos, se puede generar narración con voces consistentes (por ejemplo, Evelyn o Arthur) y controlar el tono con indicaciones como `[calm]` o `[dramatic]`.
- Prototipado de asistentes de voz: la clonación zero-shot permite generar respuestas con la voz del propio equipo o de un personaje definido a partir de unos segundos de grabación, sin depender de servicios en la nube.
- Doblaje y postproducción de contenido corto: las indicaciones de entrega (`[whisper]`, `[amused]`, `[laughs]`) permiten ajustar la interpretación de cada línea en vídeos, podcasts o piezas de marketing.
- Accesibilidad y lectura de contenido: conversión de artículos, correos o documentación a audio en local, manteniendo el texto en el dispositivo del usuario, algo relevante para datos sensibles.
- Videojuegos y aplicaciones interactivas: 12 voces predefinidas y generación reproducible con semilla facilitan diálogos de PNJ con tomas estables entre ejecuciones.
- Generación de datasets de audio sintético: producción de clips en inglés a 44,1 kHz con semillas controladas para entrenar o evaluar sistemas de reconocimiento de voz o de detección de audio sintético.
- Pruebas de integración continua: el paquete wheel y la CLI permiten ejecutar `aura-tts` en pipelines para verificar regresiones de calidad de voz entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Peso de los pesos: aproximadamente 2,32 GB en disco según la model card (el repositorio ocupa 2,3 GB).
- VRAM estimada para inferencia: no disponible de forma explícita; con 1B parámetros en precisión estándar se espera que la carga completa quepa en GPUs de consumo, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponible. La model card no especifica GPU concretas (A100, H100, RTX 4090 u otras).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del modelo es compatible con tarjetas de gama media-alta, pero no hay cifras oficiales.
- Opciones de despliegue: CLI `aura-tts` (paquete `lernex_aura`), la herramienta Dromos (`python -m pip install -U dromos`), y el script `inference.py` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican o no están soportados según la documentación.
- Latencia y throughput: no disponibles. La model card indica que el resultado puede variar según el dispositivo.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. No obstante, por categoría y tamaño (TTS en inglés de ~1B parámetros con clonación zero-shot y licencia permisiva) podría compararse con alternativas como XTTS v2 (Coqui) o F5-TTS, aunque no se dispone de cifras verificadas para esta ficha.

| Modelo | Parametros | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Aura 1.0 Teacher | 1B | Clips de hasta ~30 s | Apache 2.0 | Hugging Face y CLI local |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Los clips están limitados a unos 30 segundos; textos más largos requieren segmentación manual en frases, lo que puede introducir discontinuidades de prosodia entre segmentos.
- La clonación de voz plantea riesgos de uso indebido (suplantación, deepfakes); aunque la licencia Apache 2.0 permite uso comercial, conviene aplicar salvaguardas y consentimiento de la voz clonada.
- El modelo puede heredar sesgos de los datos de entrenamiento en cuanto a acentos, género o edad de las voces; no se documenta la composición del dataset.
- Riesgo de artefactos o inestabilidad en la prosodia con indicaciones de entrega poco frecuentes o textos ambiguos.
- La salida puede variar según el dispositivo, por lo que la reproducibilidad con la misma semilla no está garantizada entre máquinas distintas.
- Es un modelo orientado a docencia/base (`Teacher`) del que deriva una versión más pequeña; el proyecto es reciente (diciembre de 2026) y cuenta con 90 descargas, por lo que la comunidad y el soporte son muy limitados.
- Apache 2.0 no impone restricciones de uso comercial, pero el usuario asume la responsabilidad legal sobre el contenido generado y las voces clonadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lernex/Aura-1.0-Teacher
- Herramienta Dromos: https://github.com/lernex/dromos
- Demos de audio (WAV):
  - Clonación de voz: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-whisper.wav
  - Clara (amused): https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-laugh.wav
  - Owen: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-owen.wav
  - Audrey: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-audrey.wav
  - Cole: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-claire.wav
  - Evelyn: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-evelyn.wav
  - Julian: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-julian.wav
  - Nora: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-nora.wav
  - Margaret: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-margaret.wav
  - Arthur: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/demo-arthur.wav
- Paquete Python: https://huggingface.co/Lernex/Aura-1.0-Teacher/resolve/main/lernex_aura-1.0.2-py3-none-any.whl
