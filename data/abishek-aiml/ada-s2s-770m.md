# abishek-aiml/ada-s2s-770m

## Resumen

ADA-S2S 770M es un sistema de traducción de voz a voz (speech-to-speech) para el par de idiomas tamil-inglés, desarrollado por el usuario abishek-aiml. No es un modelo único entrenado de extremo a extremo, sino una orquestación de seis modelos propios de la familia ADA que suman aproximadamente 770 millones de parámetros: reconocimiento de voz en tamil (244M), un corrector de texto para inglés hablado (93M), dos traductores de 200M (tamil→inglés e inglés→tamil) y dos modelos TTS (28M para tamil-inglés y 4,5M para inglés).

Su relevancia radica en que funciona íntegramente en CPU, sin GPU ni PyTorch, con el formato CTranslate2, y tras la descarga inicial opera de forma offline en un portátil convencional. Según la model card, obtiene 50,7 y 52,4 chrF++ en FLEURS test en las direcciones tamil→inglés e inglés→tamil respectivamente, superando a SeamlessM4T v2 large (2,3B) con diferencias estadísticamente significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de seis componentes (ASR + corrector de texto + traducción NMT + TTS), no un transformer único de extremo a extremo |
| Parametros totales | ~770M en el conjunto de los seis modelos (244M ASR + 93M corrector + 200M traductor ta→en + 200M traductor en→ta + 28M TTS + 4,5M TTS) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en detalle; los pesos se distribuyen en formato CTranslate2 |
| Idiomas soportados | Tamil (ta) e inglés (en), en ambas direcciones |
| Licencia | CC BY 4.0 |
| Formato de pesos | CTranslate2 (librería ctranslate2); pesos alojados en las páginas de cada modelo componente, no en este repo |

## Arquitectura y entrenamiento

ADA-S2S 770M es un sistema compuesto: encadena un modelo de reconocimiento de voz (ada-stt-tamil-244m) con un corrector de texto para inglés hablado (ada-text-fixer), dos traductores especializados (ada-translate-ta-en-200m y ada-translate-en-ta-200m) y dos sintetizadores de voz (ada-tts-tamil-english-28m y ada-tts-english-4.5m). La inferencia se ejecuta con CTranslate2, lo que permite correr en CPU sin dependencias de PyTorch.

La model card no detalla la arquitectura interna de cada componente (tipo de transformer, atención, etc.) ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). El único dato de entrenamiento tangible es que la evaluación se realizó sobre grabaciones FLEURS test (336 en tamil→inglés y 350 en inglés→tamil). Tampoco se documenta si los componentes usan decodificación especulativa u otras optimizaciones.

## Capacidades

- Traducción de voz a voz en ambas direcciones: tamil→inglés e inglés→tamil.
- Reconocimiento automático de voz en tamil.
- Corrección de texto para inglés hablado (ada-text-fixer) antes de la traducción.
- Síntesis de voz en inglés y tamil.
- Procesamiento por frases (streaming a nivel de oración mediante `Interpreter.interpret`).
- Modo micrófono en directo (`ada-s2s --mic --to en`), con opción `--headphones` para escucha simultánea mientras habla la voz sintetizada.
- Ejecución en CPU y uso offline tras la descarga inicial.
- No dispone de tool calling, function calling, ni capacidades de agente.

## Casos de uso

- Interpretación en directo en atención presencial: usar el modo micrófono en un portátil para traducir conversaciones con hablantes de tamil en oficinas de servicios públicos o clínicas, con latencia de 2,6-3,1 s por oración en 4 hilos de CPU.
- Traducción offline de grabaciones: procesar ficheros de audio con `ada-s2s talk.wav --to en -o talk-en.wav` en entornos sin conectividad, útil para ONGs o trabajo de campo.
- Subtitulado y doblaje de material audiovisual en tamil: extraer el texto traducido por frases con `Interpreter.interpret` para generar subtítulos o pistas dobladas.
- Prototipado en investigación de traducción de voz de bajos recursos: usar el sistema como baseline reproducible en CPU para comparar con modelos más pesados como SeamlessM4T.
- Integración embebida en dispositivos sin GPU: al no requerir PyTorch ni GPU, puede desplegarse en portátiles estándar, raspberry-like o porteros electrónicos con capacidad de cómputo limitada.
- Evaluación de calidad de cada componente del pipeline: al ser modular, permite sustituir el ASR, la traducción o el TTS de forma independiente para medir su impacto en chrF++.

## Benchmarks y rendimiento

chrF++ sobre el texto traducido en grabaciones FLEURS test (cuanto más alto, mejor):

| Entrada hablada | Grabaciones | ADA-S2S 770M | SeamlessM4T v2 large (2.3B) |
|---|---|---|---|
| Tamil → inglés | 336 | 50,7 | 48,1 |
| Inglés → tamil | 350 | 52,4 | 50,9 |

La model card indica que las diferencias son claras con intervalos de confianza al 95 % que excluyen el 0 (+1,4 a +3,7 y +0,6 a +2,6). Se advierte que la tabla evalúa el texto traducido, no la calidad de la voz. Tras el test se modificó un ajuste para oraciones largas en tamil con el fin de evitar retardos de hasta 30 s; en 120 grabaciones de práctica el cambio no alteró la puntuación y el test no se repitió.

Latencia (portátil con 4 hilos de CPU, mediana de 15 frases leídas por dirección): 2,6 s desde tamil y 3,1 s desde inglés hasta obtener la voz traducida; en modo en vivo se añade aproximadamente medio segundo para detectar la pausa de fin de frase.

## Requisitos de hardware

- VRAM estimada: no aplica, el sistema funciona en CPU sin GPU; el requisito es RAM del sistema, no VRAM, aunque la cifra concreta no está publicada.
- GPU recomendadas: ninguna; la model card enfatiza "on a CPU" y "no GPU".
- ¿Cabe en consumer GPU? No es el objetivo; puede ejecutarse en portátiles con procesador estándar.
- Opciones de despliegue: librería `ada-speech` de PyPI (`pip install -U "ada-speech[s2s]"`), API de Python `from ada.s2s import Interpreter` y CLI `ada-s2s`. Los pesos están en formato CTranslate2.
- Latencia y throughput estimados: 2,6 s (ta→en) y 3,1 s (en→ta) por frase en 4 hilos de CPU según la model card; ~0,5 s adicionales en modo micrófono.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Ejecución offline en CPU | chrF++ FLEURS (ta→en / en→ta) |
|---|---|---|---|---|---|
| ADA-S2S 770M | ~770M (pipeline de 6 modelos) | Tamil, inglés | CC BY 4.0 | Sí | 50,7 / 52,4 |
| SeamlessM4T v2 large | 2,3B | Multilingüe | No detallado en la fuente | No detallado | 48,1 / 50,9 |
| Otras alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se dispone de la comparativa con SeamlessM4T v2 large aportada por el autor; no hay datos de otros sistemas de traducción de voz tamil-inglés en la información disponible.

## Limitaciones y advertencias

- Cobertura lingüística restringida a tamil e inglés; no admite otros idiomas.
- Licencia CC BY 4.0: requiere atribución en usos comerciales y derivados.
- Riesgo de alucinación y errores de traducción inherente al pipeline de 6 componentes; los errores del ASR y del corrector se propagan.
- La evaluación de la model card es sobre texto traducido con chrF++, no sobre MOS ni inteligibilidad subjetiva de la voz sintetizada.
- Cambio no reevaluado: tras el test se alteró el ajuste para frases largas en tamil para evitar retrasos de hasta 30 s; el test FLEURS no se repitió.
- El modo `--headphones` es obligatorio para no traducir la propia voz del sistema; con altavoces abiertos el modelo se realimenta.
- Sin tool calling, agentes, ni contextos largos documentados.
- Metadatos del repositorio escasos: 0 descargas, 0 likes y tamaño de repo 0,0 GB (los pesos viven en las páginas de cada componente).
- No se documentan sesgos conocidos, pero es razonable esperar los del ASR/MT entrenados para tamil y FLEURS.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-s2s-770m
- Perfil del autor: https://huggingface.co/abishek-aiml
- Paquete PyPI: https://pypi.org/project/ada-speech/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Componente ASR: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Corrector de texto: https://huggingface.co/abishek-aiml/ada-text-fixer
- Traductor ta→en: https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Traductor en→ta: https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- TTS tamil-inglés: https://huggingface.co/abishek-aiml/ada-tts-tamil-english-28m
- TTS inglés: https://huggingface.co/abishek-aiml/ada-tts-english-4.5m
- Muestras de audio: https://huggingface.co/abishek-aiml/ada-s2s-770m/resolve/main/samples/ta-en-1-in.wav , https://huggingface.co/abishek-aiml/ada-s2s-770m/resolve/main/samples/en-ta-1-in.wav
