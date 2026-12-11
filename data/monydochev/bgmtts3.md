# monydochev/bgmtts3

## Resumen

bgmtts3 es un modelo de síntesis de voz (text-to-speech) desarrollado por el autor monydochev en el marco del proyecto Glas BG, una iniciativa de BRAIN++ y colaboradores para crear modelos abiertos y gratuitos para el búlgaro. El modelo convierte texto en audio para búlgaro e inglés, incluyendo frases que mezclan palabras de ambos idiomas en un mismo enunciado, y está diseñado para ejecutarse en CPU convencional mediante onnxruntime, sin necesidad de GPU.

Se trata de una versión temprana (0.1.1) y entrenada de forma separada respecto a su predecesor bgmtts2 (0.4.9). Frente a este, añade una sexta voz (`мъж3`), pronunciación inglesa real (requiere `espeak-ng`), un parámetro `melody` para controlar la expresividad de la entonación y nuevas reglas de pronunciación del búlgaro (ensordecimiento de preposiciones, simplificación de grupos consonánticos y asignación de acentos en palabras compuestas y monosílabos léxicos).

El modelo es muy ligero: el paquete principal ocupa 52 MB (18 MB en la variante `small`), más un modelo auxiliar de acentuación de 18 MB. La arquitectura concreta no se detalla en la información disponible; la model card describe un pipeline de tres grafos (texto con duraciones y plan de melodía a nivel de frase, palabra y sílaba; prosodia de tono; y audio) y una velocidad de inferencia de aproximadamente 15 a 25 veces el tiempo real en un portátil con CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de tres grafos: texto/duraciones y plan de melodía, prosodia de tono y síntesis de audio) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa por frases; streaming oración a oración) |
| Tipos de cuantizacion | No disponible (formato ONNX; variante `small` de menor tamaño) |
| Idiomas soportados | Búlgaro (bg) e inglés (en), incluido texto mixto en una misma frase |
| Licencia | MIT |
| Formato de pesos | ONNX (ejecución con onnxruntime en CPU) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna ni el volumen o composición de los datos de entrenamiento. La model card sí describe el flujo de inferencia: tres grafos encadenados. El primero procesa el texto y produce duraciones y un plan de melodía a nivel de frase, palabra y sílaba; el segundo genera la prosodia (curva de tono); el tercero sintetiza la forma de onda. El modelo incorpora además un modelo auxiliar de acentuación de 18 MB compartido con bgmtts2 0.4.9, que asigna la marca de acento a cada palabra tras la normalización de números, fechas, unidades de medida y abreviaturas.

Entre las innovaciones destacables están el control de expresividad mediante el parámetro `melody` (valor 1 mantiene la melodía predicha; valores superiores producen una entonación más viva) y un conjunto ampliado de reglas de pronunciación del búlgaro: las preposiciones «с» y «к» se sonorizan ante consonante sonora («с брат» → [з брат], «к гара» → [г гара]), el grupo «стн» se pronuncia «сн» («вестник» → [весник]) y las palabras compuestas pueden recibir dos o tres acentos. No se indica si hubo RLHF, DPO ni otras etapas de ajuste.

## Capacidades

- Síntesis de voz en búlgaro con seis voces seleccionables mediante etiquetas entre corchetes (`жена`, `мъж`, `жена2`, `мъж2`, `жена3`, `мъж3`).
- Pronunciación inglesa de palabras y frases completas dentro de un texto búlgaro (requiere `espeak-ng` instalado).
- Normalización de texto: números, fechas, unidades de medida y abreviaturas.
- Acentuación automática del búlgaro mediante un modelo auxiliar dedicado de 18 MB.
- Control de expresividad de la entonación con el parámetro `melody`.
- Streaming de audio oración a oración mediante la opción `stream`.
- Variante `small=True` con calidad de audio casi idéntica y menor tamaño (18 MB).
- Ejecución en CPU sin GPU mediante onnxruntime, y demostración en navegador.
- No dispone de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente texto a voz.

## Casos de uso

- Lectura de artículos y documentos en búlgaro: el modelo normaliza números, fechas y abreviaturas y aplica acentuación automática, lo que permite convertir textos periodísticos o técnicos en audio sin preprocesado manual.
- Interfaces de voz para aplicaciones en búlgaro: con seis voces y streaming oración a oración, se puede construir un lector de noticias o un asistente hablado que empiece a reproducir audio antes de sintetizar el texto completo.
- Contenido mixto búlgaro-inglés: menús, ajustes de software y términos técnicos en inglés («Settings», «Privacy») se pronuncian con fonética inglesa dentro de una frase búlgara, útil para tutoriales y manuales de producto.
- Publicidad y locuciones comerciales: el parámetro `melody` permite elevar la expresividad de la entonación para anuncios, y las voces `жена3` y `мъж3` aportan timbres adicionales para distintos formatos.
- Audiolibros y narración de ficción: el control de melodía y la variedad de voces permiten alternar narrador y diálogos (por ejemplo, `мъж2` para narración y `жена2` para diálogos), con streaming para frases largas.
- Accesibilidad y lectura de pantalla en entornos sin GPU: al ejecutarse en CPU a 15-25 veces el tiempo real, puede integrarse en equipos de sobremesa o portátiles modestos para lectores de pantalla y sistemas de accesibilidad.
- Prototipado y demos en navegador: la variante `small` y la demo pública en Hugging Spaces permiten probar la síntesis sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta datos de velocidad: aproximadamente 15-25 veces el tiempo real en un portátil con CPU, frente a 20-25 veces en bgmtts2.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU con onnxruntime.
- Tamaño en disco: 52 MB el modelo principal, 18 MB la variante `small`, más 18 MB del modelo auxiliar de acentuación.
- GPU: no necesaria. No se documentan requisitos de GPU para este modelo.
- CPU: cualquier CPU convencional; la model card cita un portátil como referencia de rendimiento.
- Despliegue: onnxruntime en CPU, demo en navegador mediante Hugging Spaces. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: aproximadamente 15-25 veces el tiempo real en CPU de portátil; el modo `stream` emite audio oración a oración.
- Dependencia adicional: `espeak-ng` para la pronunciación inglesa.

## Comparativa con modelos similares

| Modelo | Idiomas | Voces | Tamaño | Ejecución | Licencia |
|---|---|---|---|---|---|
| bgmtts3 (0.1.1) | bg, en | 6 | 52 MB (18 MB `small`) + 18 MB acentuador | CPU (ONNX) | MIT |
| bgmtts2 (0.4.9) | bg, en aproximado | 5 | 45 MB (15 MB `small`) + 18 MB acentuador | CPU (ONNX) | MIT |
| Otros modelos TTS multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación más directa es con su predecesor bgmtts2, del mismo autor y licencia. bgmtts3 añade una voz, pronunciación inglesa real, control de melodía y nuevas reglas de pronunciación, a costa de un mayor tamaño (52 frente a 45 MB) y de perder las opciones `eq` y `word_gap`. bgmtts2, en cambio, hace streaming en fragmentos más pequeños dentro de la oración, por lo que emite sonido antes en frases largas. No se dispone de información sobre otros modelos TTS comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Versión temprana (0.1.1): el propio autor la etiqueta como «early release» y recomienda comparar las muestras con bgmtts2 antes de adoptarla.
- Cobertura lingüística limitada a búlgaro e inglés; no se documenta soporte para otras lenguas.
- La pronunciación inglesa depende de `espeak-ng`; sin esta dependencia, el inglés se leería con fonética búlgara aproximada.
- No incluye las opciones `eq` y `word_gap` presentes en bgmtts2, lo que limita el ajuste fino del audio de salida.
- El streaming es oración a oración, más grueso que el streaming por fragmentos de bgmtts2, lo que puede retrasar el inicio del audio en frases largas.
- No se documentan sesgos, tasas de alucinación ni evaluación objetiva de calidad (MOS u otras métricas) en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar las licencias de las dependencias externas (`espeak-ng`, onnxruntime).
- Al ser un modelo de voz, existe riesgo de uso indebido para suplantación; la model card no menciona mecanismos de marca de agua ni de detección de audio sintético.
- No se especifican límites de longitud de texto por petición; el procesamiento es por frases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/monydochev/bgmtts3
- Modelo predecesor bgmtts2: https://huggingface.co/monydochev/bgmtts2
- Demo en el navegador: https://huggingface.co/spaces/monydochev/bgmtts3-demo
- Proyecto Glas BG (BRAIN++): https://brainplusplus.bg/bg/glas-bg/
- Muestras de audio: https://huggingface.co/monydochev/bgmtts3/resolve/main/samples/story.wav, https://huggingface.co/monydochev/bgmtts3/resolve/main/samples/six_voices.wav, https://huggingface.co/monydochev/bgmtts3/resolve/main/samples/ad.wav
