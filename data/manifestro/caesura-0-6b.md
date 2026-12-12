# manifestro/caesura-0.6B

## Resumen

Caesura es un modelo de lenguaje de habla (speech language model) orientado a síntesis de voz (text-to-speech) que genera habla conversacional natural, con pausas, muletillas y vacilaciones producidas por el propio modelo en lugar de insertadas mediante reglas o reescritura del texto por un LLM. Lo desarrolla el autor independiente manifestro (Bagzhan Karl) y se distribuye con licencia Apache 2.0. El modelo tiene aproximadamente 620 millones de parámetros (620.573.184 según los pesos en safetensors) y está entrenado únicamente en inglés.

La propuesta diferencial es el control explícito del grado de "viveza" del habla mediante un dial de tres niveles (0 calmado, 1 animado, 2 muy animado), junto con una guía de texto (`text_strength`) que reduce palabras omitidas o mal leídas. La versión 0.3, publicada junto con el paquete `caesura-tts` 0.3.0, mantiene el mismo tamaño y arquitectura que la 0.2 pero mejora la limpieza acústica, el cierre de las locuciones y añade generación en streaming.

Es relevante para desarrolladores que necesitan voces sintéticas con prosodia conversacional realista (asistentes, audiolibros informales, doblaje de contenido espontáneo) sin depender de servicios propietarios, y para investigadores interesados en el preentrenamiento de habla conversacional frente al habla leída, tema central del paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de lenguaje de habla; usa codecs Mimi para el audio) |
| Parametros totales | 620.573.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), voces en `.npy` (codigos Mimi) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna; remite al repositorio de GitHub y al paper "Learning to Speak Before Learning to Read: Conversational Speech Pretraining for Text-to-Speech" (arXiv:2612.05410) para la descripcion completa. Lo que si se explicita es el uso de codecs Mimi: el audio se representa mediante libros de codigos Mimi, y la generacion separa el contenido (libros 0) del detalle acustico (libros 1 a 7), que se muestrea con temperatura 0.5 y top-k 50 para evitar artefactos metalicos.

El entrenamiento se basa en conversacion real no guionizada, de modo que las muletillas y pausas emergen del modelo. En la version 0.3 se aplico un ajuste fino con el texto oculto de forma ocasional, lo que habilita la guia de texto en inferencia (`text_strength`, 1.5 por defecto). Tambien se introdujo un mecanismo de rechazo triple del final de habla antes de detener la generacion, para no cortar la ultima palabra. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz en ingles a 24 kHz mono, con salida en WAV.
- Generacion de habla conversacional con muletillas, pausas y vacilaciones propias del modelo.
- Control de expresividad mediante tres niveles: 0 (calmado), 1 (animado) y 2 (muy animado).
- Guia de texto (`text_strength`) para reducir omisiones y errores de lectura.
- Normalizacion de lectura: horas, anos y fechas se leen como lo haria una persona; `;` y `:` se interpretan como pausas; se conservan apostrofes dentro de palabras.
- Cuatro voces integradas: `leo` (masculina, por defecto), `arthur` (masculina), `ivy` (femenina) y `nora` (femenina).
- Generacion en streaming mediante `tts.stream(...)`, que emite audio mientras se sintetiza.
- Interfaz de linea de comandos (`caesura-say`) y API de Python (`Caesura.from_pretrained()`, `say`, `save`).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz conversacionales: el modelo genera muletillas y pausas de forma nativa, lo que produce turnos mas humanos en dialogos con el usuario sin postprocesado.
- Audiolibros y narracion informal: el nivel 0 ofrece lectura limpia (0 muletillas insertadas por 100 palabras, WER 0.007) adecuada para texto largo, mientras que los niveles 1 y 2 aportan espontaneidad en generos mas cercanos.
- Doblaje y locucion de contenido espontaneo: para videos, podcasts o entrevistas simuladas donde se busca una entonacion viva; el dial de nivel permite ajustar la energia segun el fragmento.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install -U caesura-tts` y una llamada a `say` permiten integrar TTS en demos y pruebas de UX sin infraestructura propia.
- Generacion en tiempo real en aplicaciones interactivas: el streaming (`tts.stream`) permite empezar a reproducir audio antes de completar la sintesis, util en chats de voz y agentes telefonicos.
- Contenido educativo y de accesibilidad: lectura de fechas, horas y anos con normalizacion correcta, lo que reduce errores en materiales con cifras y calendarios.
- Investigacion en habla conversacional: el modelo y el paper sirven como base reproducible (Apache 2.0) para estudiar preentrenamiento conversacional frente a habla leida.

## Benchmarks y rendimiento

Evaluacion del autor sobre 30 textos reservados, voz `leo`, una toma por texto, valores por defecto del paquete (guia de nivel 3, guia de texto 1.5). Muletillas insertadas por 100 palabras medidas sobre transcripcion literal con Whisper large-v3; WER con Whisper large-v3; UTMOS22.

| Nivel | Muletillas insertadas / 100 palabras | WER | UTMOS | 0.2: muletillas / WER / UTMOS |
|---|---|---|---|---|
| 0 calmado | 0.0 | 0.007 | 4.28 | 0.0 / 0.022 / 4.09 |
| 1 animado | 3.8 | 0.015 | 4.24 | 3.4 / 0.079 / 3.95 |
| 2 muy animado | 7.7 | 0.013 | 4.17 | 9.0 / 0.078 / 3.99 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de TTS como MMLU, HumanEval o GSM8K (no aplicables), ni comparaciones con otros sistemas de sintesis.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 620 millones de parametros en float32 los pesos ocupan aproximadamente 2,5 GB, a lo que hay que sumar el overhead del runtime y del codec Mimi.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU consumer con 8 GB o mas deberia ser suficiente, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si, dado el tamano, pero no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: paquete oficial `caesura-tts` (PyPI) con API de Python y CLI `caesura-say`; tambien hay una demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor afirma que la version 0.3 mantiene la misma velocidad que la 0.2 porque todas las guias se ejecutan en un solo lote.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de sintesis de voz ni datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue documentado.
- Riesgo de alucinacion de habla: el modelo inserta muletillas de forma nativa (hasta 7,7 por 100 palabras en nivel 2), lo que puede ser indeseable en contextos formales o de lectura literal.
- El WER aumenta con el nivel de expresividad (0.007 en nivel 0 frente a 0.015 en nivel 1), por lo que en aplicaciones sensibles a la fidelidad del texto conviene usar niveles bajos y guia de texto.
- La evaluacion se limita a 30 textos, una voz (`leo`) y una toma por texto; la variabilidad entre tomas y voces no se cuantifica.
- No se documentan sesgos demograficos, acentos ni comportamiento fuera del ingles.
- Pesos en float32 (aproximadamente 2,5 GB) y repo de 7,5 GB; no se publican versiones cuantizadas oficiales.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el paper y el repositorio para condiciones adicionales sobre las voces integradas.
- No se especifican requisitos de atribucion mas alla de la licencia; la cita academica se ofrece en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manifestro/caesura-0.6B
- Paper: https://arxiv.org/abs/2612.05410
- Demo en Spaces: https://huggingface.co/spaces/manifestro/caesura
- Pagina del autor con muestras: https://manifestro.io/models/caesura
- Repositorio GitHub: https://github.com/Manifestro/caesura
- Paquete PyPI: https://pypi.org/project/caesura-tts/
