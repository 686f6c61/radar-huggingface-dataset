# abishek-aiml/ada-translate-ta-en-200m

## Resumen

ADA-Translate Paalam (tamil a inglés, 200M) es un modelo de traducción automática neuronal especializado en el par tamil-inglés, desarrollado por abishek-aiml como parte del proyecto ADA-Translate. Se trata de un ajuste fino de IndicTrans2 200M (ai4bharat/indictrans2-indic-en-dist-200M) convertido a CTranslate2 en int8, pensado para ejecutarse en CPU de portátil sin GPU ni dependencias de PyTorch o transformers. El repositorio ocupa 0,2 GB y el modelo pesa 223 MB en cuantización int8.

Su relevancia radica en que está optimizado para texto procedente de reconocimiento automático del habla (sin puntuación, números escritos con palabras y errores de transcripción), un escenario donde los modelos genéricos pierden calidad. Según la model card, supera a su modelo base en 5 de 6 pruebas y nunca empeora, y también iguala o supera a modelos de hasta 3B parámetros (NLLB-200 600M y 1.3B, MADLAD-400 3B, SeamlessM4T v2) en todas las pruebas, con un coste computacional mucho menor.

El modelo forma parte de una pareja bidireccional junto a `ada-translate-en-ta-200m`, se publica bajo licencia MIT y se acompaña de un paquete Python (`ada-translate`) y de una integración con ADA-STT Tamil para traducir directamente audio a texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base IndicTrans2) convertido a CTranslate2 |
| Parametros totales | 200M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (CTranslate2) |
| Idiomas soportados | tamil (ta) y ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`model.bin`, `config.json`, `source_vocabulary.json`, `target_vocabulary.json`, `model.SRC` de SentencePiece) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de IndicTrans2 200M (familia IndicTrans2 de AI4Bharat), una arquitectura transformer encoder-decoder especializada en traducción entre lenguas índicas e inglés. Tras el ajuste fino, los pesos se convirtieron a CTranslate2 en cuantización int8 para inferencia eficiente en CPU. Según la model card, la versión int8 en CPU queda a menos de 0,5 puntos de chrF++ respecto a los resultados medidos en GPU.

Los datos de entrenamiento y ajuste no están detallados en la información disponible; la model card menciona el dataset ai4bharat/BPCC como fuente y el conjunto propio abishek-aiml/ada-tamil-translate-bench para evaluación. Tampoco se especifican el número total de tokens ni si se empleó RLHF o DPO. La innovación principal declarada es el ajuste específico para texto speech-style (sin puntuación, números como palabras, minúsculas) con el objetivo de mejorar la traducción de salidas de sistemas STT.

## Capacidades

- Traducción automática de tamil a inglés, tanto sobre texto escrito como sobre texto procedente de reconocimiento del habla.
- Manejo de entradas sin puntuación y con números escritos con palabras (entradas típicas de STT).
- Funcionamiento en CPU sin GPU, sin PyTorch y sin transformers; descarga única con inferencia offline posterior.
- Integración con ADA-STT Tamil (abishek-aiml/ada-stt-tamil-244m) para construir un pipeline completo de audio en tamil a texto traducido en inglés.
- Uso dentro de un paquete bidireccional (`ada-translate`) que detecta el alfabeto de entrada (tamil o latino) y enruta cada frase al modelo correspondiente; este repositorio cubre la dirección tamil a inglés.
- Elevada velocidad en CPU: 0,064 s por frase de media en int8 con 4 hilos (p90 de 0,109 s, máximo de 0,172 s en 200 frases aisladas).
- No dispone de tool calling, agentes, visión, audio nativo ni modo de razonamiento (etiquetas think): es exclusivamente un modelo de traducción.

## Casos de uso

- Subtitulado automático de vídeo o audio en tamil: transcribir con ADA-STT Tamil y traducir con este modelo para generar subtítulos en inglés con latencia baja, ya que el pipeline completo funciona sin GPU.
- Atención al cliente en centros de llamadas con hablantes de tamil: transcribir y traducir en tiempo casi real llamadas o mensajes de voz, y entregar el texto en inglés al agente o al registro CRM.
- Asistentes de voz para dispositivos con recursos limitados: el modelo funciona en una CPU de portátil con 0,064 s por frase, lo que permite despliegue local sin conexión en hardware modesto.
- Procesamiento por lotes de notas de voz o reuniones grabadas en tamil: traducción offline de horas de transcripción en un portátil, sin coste de cloud ni GPU.
- Herramientas de accesibilidad y documentación: traducir al inglés comunicados, instrucciones y documentación redactada en tamil, incluyendo texto informal o sin puntuación.
- Investigación en traducción de bajo recurso: reproducción de resultados con el dataset de evaluación público ada-tamil-translate-bench, con todas las salidas de los modelos disponibles para comparación.
- Preprocesado para modelos de lenguaje: normalizar y traducir corpus tamiles a inglés antes de alimentar pipelines de búsqueda, indexación semántica o análisis de sentimiento.

## Benchmarks y rendimiento

Resultados de chrF++ (mayor es mejor) con intervalos de confianza bootstrap al 95 % (1000 remuestreos), sobre texto limpio y sobre copias speech-style. Datos de la model card:

| Prueba | Entrada | ADA (200M) | IndicTrans2 200M | Diferencia |
|---|---|---|---|---|
| FLORES-200 devtest | limpio | 59,25 | 59,26 | -0,01 [-0,33, +0,28] igual |
| FLORES-200 devtest | speech-style | **57,30** | 55,72 | +1,58 [+1,19, +1,98] |
| IN22-Gen | limpio | **58,41** | 57,92 | +0,49 [+0,18, +0,82] |
| IN22-Gen | speech-style | **56,15** | 53,50 | +2,65 [+2,24, +3,06] |
| IN22-Conv | limpio | **46,20** | 45,77 | +0,43 [+0,04, +0,73] |
| IN22-Conv | speech-style | **44,61** | 43,55 | +1,06 [+0,63, +1,50] |

Comparación con modelos de mayor tamaño (chrF++):

| Prueba | Entrada | ADA (200M) | NLLB-200 (1.3B) | NLLB-200 (600M) | MADLAD-400 (3B) | SeamlessM4T v2 (2.3B) |
|---|---|---|---|---|---|---|
| FLORES devtest | limpio | 59,25 | 59,05 = | 55,83 | 56,14 | 57,88 |
| FLORES devtest | speech-style | **57,30** | 55,76 | 52,47 | 54,17 | 54,48 |
| IN22-Gen | limpio | **58,41** | 56,82 | 53,35 | 54,51 | 54,82 |
| IN22-Gen | speech-style | **56,15** | 51,86 | 48,21 | 51,85 | 50,59 |
| IN22-Conv | limpio | 46,20 | 45,67 = | 43,79 | 44,01 | 45,45 |
| IN22-Conv | speech-style | **44,61** | 43,73 | 41,82 | 43,46 | 43,85 |

Otras métricas de la model card:

| Metrica | Resultado |
|---|---|
| COMET (Unbabel/wmt22-comet-da) | Igual o mejor que IndicTrans2 200M, NLLB-200 600M, MADLAD-400 y SeamlessM4T v2 en las 6 pruebas; una única derrota frente a NLLB-200 1.3B en FLORES texto limpio (0,8707 frente a 0,8736) |
| Habla real (FLEURS test, 591 clips, vía ADA-STT) | ADA 52,27 frente a IndicTrans2 200M 50,72 (+1,55 [+1,11, +2,01]) |
| Habla real con transcripción perfecta | 59,31 frente a 59,08 (prácticamente igual) |
| Juicio ciego lado a lado (50 clips, ambas direcciones) | ADA mejor en 23, igual en 18, modelo base mejor en 9 |

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para CPU. Tamaño en disco del artefacto int8: 223 MB (repositorio de 0,2 GB).
- GPU recomendadas: no se requiere ninguna; no hay datos publicados de rendimiento en GPU para la versión CTranslate2 (la model card indica que la int8 en CPU queda a menos de 0,5 chrF++ del modelo evaluado en GPU).
- Cabe en cualquier CPU consumer: la medición publicada se hizo en un Intel i7-13645HX de portátil con 4 hilos.
- Opciones de despliegue: CTranslate2 (librería nativa), paquete `ada-translate` (instalación con `pip install -U ada-translate`), o uso programático mediante `Translator()`. CTranslate2 también permite despliegue como servidor, aunque no se detalla en la información disponible.
- Latencia y throughput: 0,064 s de media por frase, p90 de 0,109 s y máximo de 0,172 s, en int8 con 4 hilos de CPU procesando 200 frases de una en una.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Licencia | Contexto | Rendimiento (chrF++ FLORES limpio / speech-style) |
|---|---|---|---|---|---|
| ADA-Translate Paalam 200M | 200M | ta a en | MIT | no disponible | 59,25 / 57,30 |
| IndicTrans2 200M (modelo base) | 200M | ta a en | no disponible en la informacion | no disponible | 59,26 / 55,72 |
| NLLB-200 distilled 600M | 600M | multilingue | no disponible en la informacion (licencia CC-BY-NC en el modelo original de Meta) | no disponible | 55,83 / 52,47 |
| NLLB-200 1.3B | 1,3B | multilingue | CC-BY-NC (modelo original de Meta) | no disponible | 59,05 / 55,76 |
| MADLAD-400 3B | 3B | multilingue | no disponible en la informacion | no disponible | 56,14 / 54,17 |
| SeamlessM4T v2 | 2,3B | multilingue | no disponible en la informacion | no disponible | 57,88 / 54,48 |

Frente a estos modelos, la ventaja diferencial de ADA es el tamaño (200M), la ejecución en CPU sin GPU y el ajuste específico para texto speech-style, donde la brecha se amplía (por ejemplo, 57,30 frente a 55,76 de NLLB-200 1.3B, un modelo 6,5 veces mayor).

## Limitaciones y advertencias

- Solo cubre la dirección tamil a inglés; la dirección inversa está en otro repositorio (`ada-translate-en-ta-200m`).
- Evaluado únicamente en tamil e inglés; no hay datos de otras lenguas índicas.
- El ajuste fino está orientado a texto speech-style, por lo que en texto muy formal o con dominio técnico específico el comportamiento puede diferir; no se publican evaluaciones por dominio.
- La licencia del modelo base IndicTrans2 no se detalla en la información disponible; aunque el modelo publicado es MIT y el base se usa como punto de partida, conviene verificar las condiciones del modelo original antes de uso comercial, en particular por el origen de los datos BPCC.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluación de seguridad.
- Longitud máxima de contexto no documentada; la inferencia procesa frase a frase según los ejemplos de la model card.
- Corresponde a la versión cuantizada int8: la model card acota la pérdida a menos de 0,5 chrF++ frente a la evaluación en GPU, pero no ofrece la cifra exacta de cada prueba.
- Repositorio con 60 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poco validado por terceros fuera de los resultados del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abishek-aiml/ada-translate-ta-en-200m
- Modelo base: https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M
- Modelo complementario (inglés a tamil): https://huggingface.co/abishek-aiml/ada-translate-en-ta-200m
- Modelo de transcripción emparejado: https://huggingface.co/abishek-aiml/ada-stt-tamil-244m
- Dataset de evaluación: https://huggingface.co/datasets/abishek-aiml/ada-tamil-translate-bench
- Demo interactiva: https://huggingface.co/spaces/abishek-aiml/ada-playground
- Dataset de entrenamiento citado: https://huggingface.co/datasets/ai4bharat/BPCC
