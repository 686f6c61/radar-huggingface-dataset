# abishek-aiml/ada-translate-ta-en-200m

## Resumen

ADA-Translate Paalam (tamil a inglés, 200M) es un modelo de traducción automática neuronal especializado en el par tamil-inglés, desarrollado por abishek-aiml y publicado bajo licencia MIT. Se trata de un ajuste fino (fine-tune) del modelo IndicTrans2 200M de AI4Bharat, convertido a CTranslate2 en cuantización int8 para ejecutarse en CPU sin GPU ni conexión a internet tras la primera descarga.

El modelo está diseñado específicamente para texto procedente de sistemas de reconocimiento automático del habla (speech-to-text), donde faltan signos de puntuación y los números aparecen escritos en palabras, aunque también funciona correctamente con texto escrito estándar. Con 200 millones de parámetros y un peso de 223 MB, compite en calidad con modelos mucho mayores como NLLB-200 (600M y 1,3B), MADLAD-400 3B o SeamlessM4T v2 (2,3B) en las pruebas publicadas por el autor.

Su relevancia actual radica en ofrecer traducción tamil-inglés de calidad competitiva en hardware de consumo (portátil con CPU), con una latencia media de 64 ms por frase en 4 hilos, lo que lo hace adecuado para aplicaciones en tiempo real de transcripción y traducción de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2, ajustado y convertido a CTranslate2) |
| Parámetros totales | 200M |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (CTranslate2) |
| Idiomas soportados | Tamil (ta) y inglés (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `source_vocabulary.json`, `target_vocabulary.json`, `model.SRC`) |

## Arquitectura y entrenamiento

El modelo parte de IndicTrans2 200M (`ai4bharat/indictrans2-indic-en-dist-200M`), un transformer encoder-decoder entrenado por AI4Bharat para traducción entre lenguas índicas e inglés. Sobre esa base se realizó un ajuste fino con 233.844 pares de frases tamil-inglés traducidas por humanos, procedentes de la porción humana del dataset AI4Bharat BPCC (Bharat Parallel Corpus Collection).

La innovación principal del modelo no reside en la arquitectura, sino en el enfoque de entrenamiento y despliegue: el ajuste se orienta a robustez frente a las características del texto generado por ASR (ausencia de puntuación, números escritos en palabras, palabras mal transcritas) y la conversión a CTranslate2 int8 permite inferencia en CPU con pérdida mínima de calidad (según el autor, dentro de 0,5 chrF++ respecto a la versión en GPU). Se distribuye como paquete `ada-translate` que detecta automáticamente la dirección de traducción según el alfabeto de entrada.

## Capacidades

- Traducción automática tamil a inglés, orientada a texto de ASR y texto escrito estándar.
- Detección automática de dirección en el paquete `ada-translate` (tamil o inglés como entrada).
- Ejecución en CPU sin GPU y sin dependencias de PyTorch ni transformers.
- Funcionamiento offline tras la primera descarga de pesos.
- Integración con el modelo de reconocimiento de voz ADA-STT Tamil (`ada-stt-tamil-244m`) para pipelines de voz a texto traducido.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio nativo.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Subtitulado y transcripción de vídeo en tamil: combinado con ADA-STT, se puede transcribir audio en tamil y traducirlo al inglés en tiempo real en un portátil, con 64 ms por frase en CPU, suficiente para subtítulos casi en directo.
- Atención al cliente en centros de llamadas en tamil: el modelo procesa transcripciones de voz con puntuación ausente y números en palabras, y las convierte en inglés para agentes o sistemas de registro, sin requerir GPU en el puesto de trabajo.
- Traducción de contenido web y redes sociales en tamil: artículos, publicaciones y comentarios se traducen al inglés con un modelo de 223 MB desplegable en un servidor modesto o incluso en el navegador mediante WASM con CTranslate2.
- Archivado y búsqueda de documentación en tamil: digitalización de corpus en tamil y traducción al inglés para indexación y búsqueda semántica en inglés, con coste de cómputo mínimo.
- Investigación lingüística y evaluación de sistemas ASR: el modelo sirve como traductor de referencia ligero para medir calidad de transcripciones tamil y comparar variantes de ASR.
- Aplicaciones móviles o de borde (edge): por su tamaño de 223 MB y su ejecución sin GPU, puede embeberse en aplicaciones de viaje o asistencia a hablantes de tamil en dispositivos con recursos limitados.
- Traducción por lotes de grandes volúmenes de frases tamil: con 0,064 s por frase en 4 hilos, un millón de frases se traduciría en aproximadamente 18 horas en un solo portátil, viable para pipelines nocturnos.

## Benchmarks y rendimiento

Los resultados se publican en chrF++ (mayor es mejor) con intervalos de confianza bootstrap del 95% (1000 remuestreos), evaluados en texto limpio y en copias «estilo voz» (sin puntuación, números en palabras, inglés en minúsculas).

Comparación con el modelo base IndicTrans2 200M:

| Test | Entrada | ADA | IndicTrans2 200M | Diferencia |
|---|---|---|---|---|
| FLORES-200 devtest | limpia | 59,25 | 59,26 | -0,01 [-0,33, +0,28] igual |
| FLORES-200 devtest | estilo voz | 57,30 | 55,72 | +1,58 [+1,19, +1,98] |
| IN22-Gen | limpia | 58,41 | 57,92 | +0,49 [+0,18, +0,82] |
| IN22-Gen | estilo voz | 56,15 | 53,50 | +2,65 [+2,24, +3,06] |
| IN22-Conv | limpia | 46,20 | 45,77 | +0,43 [+0,04, +0,73] |
| IN22-Conv | estilo voz | 44,61 | 43,55 | +1,06 [+0,63, +1,50] |

Comparación con modelos mayores (chrF++):

| Test | Entrada | ADA (200M) | NLLB-200 (1,3B) | NLLB-200 (600M) | MADLAD-400 (3B) | SeamlessM4T v2 (2,3B) |
|---|---|---|---|---|---|---|
| FLORES devtest | limpia | 59,25 | 59,05 = | 55,83 | 56,14 | 57,88 |
| FLORES devtest | estilo voz | 57,30 | 55,76 | 52,47 | 54,17 | 54,48 |
| IN22-Gen | limpia | 58,41 | 56,82 | 53,35 | 54,51 | 54,82 |
| IN22-Gen | estilo voz | 56,15 | 51,86 | 48,21 | 51,85 | 50,59 |
| IN22-Conv | limpia | 46,20 | 45,67 = | 43,79 | 44,01 | 45,45 |
| IN22-Conv | estilo voz | 44,61 | 43,73 | 41,82 | 43,46 | 43,85 |

Resultados en voz real (591 clips de Google FLEURS en tamil transcritos con ADA-STT y traducidos):

| Tarea | ADA | IndicTrans2 200M | Diferencia |
|---|---|---|---|
| Voz tamil a inglés | 52,27 | 50,72 | +1,55 [+1,11, +2,01] |

En COMET (`Unbabel/wmt22-comet-da`), el modelo es mejor o igual que IndicTrans2 200M, NLLB-200 600M, MADLAD-400 y SeamlessM4T v2 en las 6 pruebas; solo pierde frente a NLLB-200 1,3B en FLORES con texto limpio (0,8707 frente a 0,8736).

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 223 MB en disco en int8 y su huella en RAM es del orden de unos cientos de megabytes.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU. Puede ejecutarse en GPU mediante CTranslate2, pero no es el caso de uso previsto.
- CPU: funciona en cualquier portátil moderno; el autor reporta 0,064 s por frase de media en 4 hilos (Intel i7-13645HX), percentil 90 de 0,109 s y máximo de 0,172 s.
- Cabe en cualquier GPU de consumo y en CPU sin GPU dedicada.
- Opciones de despliegue: CTranslate2 (formato nativo del repo), paquete `ada-translate` (Python, sin PyTorch ni transformers), y despliegue offline tras la descarga inicial.
- Latencia y throughput: 64 ms por frase en 4 hilos; aproximadamente 15,6 frases por segundo en ese hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Contexto | Rendimiento (FLORES limpio, chrF++) | Disponibilidad |
|---|---|---|---|---|---|---|
| ADA-Translate ta-en 200M | 200M | ta-en | MIT | No disponible | 59,25 | Hugging Face, CTranslate2 int8 |
| IndicTrans2 200M (base) | 200M | índicas-inglés | No disponible en la información | No disponible | 59,26 | Hugging Face |
| NLLB-200 distilled 600M | 600M | 200 idiomas | No disponible en la información | No disponible | 55,83 | Hugging Face |
| NLLB-200 1,3B | 1,3B | 200 idiomas | No disponible en la información | No disponible | 59,05 | Hugging Face |
| MADLAD-400 3B | 3B | 400+ idiomas | No disponible en la información | No disponible | 56,14 | Hugging Face |
| SeamlessM4T v2 | 2,3B | multilingüe, voz y texto | No disponible en la información | No disponible | 57,88 | Hugging Face |

ADA-Translate destaca por su tamaño reducido (entre 3 y 15 veces menor que los modelos comparados) con rendimiento igual o superior en las pruebas del autor, especialmente en texto estilo ASR.

## Limitaciones y advertencias

- Solo cubre el par tamil-inglés; no traduce otras lenguas índicas ni pares distintos.
- La longitud máxima de contexto no está documentada en la información disponible.
- Riesgo de alucinación y errores en nombres propios, terminología técnica y expresiones culturales específicas del tamil, habitual en modelos de traducción de 200M.
- El ajuste se centró en texto de ASR; en dominios muy especializados (legal, médico, técnico) la calidad puede degradarse respecto a modelos mayores.
- Los benchmarks publicados son del propio autor; no hay evaluación independiente externa en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de la licencia del modelo base IndicTrans2 (no indicada en la información disponible).
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción todavía muy baja; conviene validar en producción antes de depender de él.
- La cuantización int8 introduce una pérdida de hasta 0,5 chrF++ respecto a la versión en GPU, según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Modelo en dirección inversa (inglés a tamil): https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- Modelo de reconocimiento de voz ADA-STT Tamil: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Dataset de evaluación: https://huggingface.co/datasets/abishek-aiml/ada-tamil-translate-bench
- Dataset de entrenamiento (BPCC): https://huggingface.co/datasets/ai4bharat/BPCC
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
