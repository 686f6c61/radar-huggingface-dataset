# LiZesheng/ShiKuang

## Resumen

ShiKuang es un generador jerárquico de música simbólica (MIDI) desarrollado por LiZesheng que combina generación autorregresiva a lo largo de los onsets musicales con difusión discreta enmascarada en paralelo sobre las notas polifónicas simultáneas. Resuelve el cuello de botella de los modelos autoregresivos secuenciales en música polifónica, donde la generación nota a nota degrada tanto la calidad como la velocidad. Se publican cinco checkpoints: cuatro de generación incondicional de 127M de parámetros (uno por corpus: SOD orquestal, LakhClean multi-pista, POP909 y Pop1k7) y un modelo texto-a-MIDI de 164M de parámetros («Text-ShiKuang») entrenado sobre MidiCaps junto con un encoder de texto congelado Flan-T5-Base.

La relevancia actual radica en que el modelo reporta resultados que superan a REMI, Compound Word, MMT, NMT y Amadeus en métricas objetivas de música (OA y FMD) con velocidades de generación de una sola pasada entre 1,6 y 4,3 veces superiores, y un ranking número 1 en una evaluación ciega con jueces LLM de audio sobre alineación texto-música y calidad musical. Ya existe código oficial público, pesos en FP32 puros y licencia MIT, lo que permite reproducción e integración industrial sin fricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador jerárquico: autorregresivo en onsets temporales + difusión discreta enmascarada paralela sobre polifonía; en Text-ShiKuang, encoder de texto congelado Flan-T5-Base |
| Parametros totales | 127M (checkpoints incondicionales); 164M + Flan-T5-Base congelado (Text-ShiKuang) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (longitud de ventana en onsets y notas no especificada en la información disponible) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en FP32; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible (texto de prompts en inglés presumiblemente vía Flan-T5-Base, no confirmado) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`best.pt`) con claves `model`, `step`, `val_score`, `args`; verificable contra `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

ShiKuang propone una factorización jerárquica de la música polifónica: el eje temporal (onsets) se recorre de forma autorregresiva, mientras que las notas que suenan de forma simultánea en cada onset se generan mediante difusión discreta enmascarada en paralelo. Esta combinación evita la explosión combinatoria de tokens que sufren las representaciones aplanadas tipo REMI o NMT, reduciendo el número de pasos secuenciales. Empíricamente se reporta un throughput de 111,9 notas/segundo en SOD a T=1 y 132,8 notas/segundo en MidiCaps a T=1.

Los checkpoints se entrenan sobre corpus académicos específicos: SOD Orchestral (escenarios incondicionales y zero-shot C1–C4), LakhClean (multi-pista), POP909 y Pop1k7 (piano pop), y MidiCaps (texto-a-MIDI, 151.000 ejemplos de entrenamiento). Los presupuestos de entrenamiento vienen reflejados en el paso de `best.pt`: 12k actualizaciones en SOD, 16k en LakhClean, 6k en POP909 y Pop1k7, y 40k en MidiCaps. El checkpoint de MidiCaps acopla un Flan-T5-Base congelado (descargado automáticamente por `transformers`) como encoder de texto. No se documentan detalles sobre composición exacta del dataset agregado, uso de RLHF/DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de música simbólica polifónica en MIDI con representación de notas simultáneas y onsets.
- Generación incondicional de fragmentos musicales en dominios orquestales, multi-pista y piano pop.
- Generación condicionada por texto en lenguaje natural (Text-ShiKuang, con prompts descritos por escrito).
- Generación zero-shot para escenarios C1–C4 del corpus SOD (condiciones no vistas en entrenamiento según la model card).
- Muestreo con temperatura configurable (reportado a T=1, T=2 y T=4), lo que permite controlar diversidad frente a fidelidad.
- Decodificación paralela por difusión discreta enmascarada dentro de cada onset, reduciendo pasos secuenciales frente a autoregresivos puros.
- No consta soporte de tool calling, function calling, agentes ni capacidades multimodales (visión, audio o habla); la salida es MIDI simbólico, no audio.

## Casos de uso

- Composición asistida y generación rápida de borradores MIDI: los 127M de parámetros y los ~112 notas/segundo a T=1 permiten generar propuestas musicales completas en segundos, integrables en un DAW vía MIDI exportado para revisión humana.
- Generación de música a partir de descripciones textuales: Text-ShiKuang convierte prompts en inglés en pistas MIDI con alineación instrumental reportada del 82,3% (F1) a T=1, útil para prototipado de bandas sonoras y jingles.
- Investigación sobre modelos de música simbólica: los cinco checkpoints y el código público bajo MIT permiten reproducir las métricas de la tabla y servir de referencia comparable frente a REMI, NMT o Amadeus.
- Generación condicional zero-shot para dominios poco representados: el checkpoint SOD cubre escenarios C1–C4 sin reentrenamiento, adecuado para demos de la capacidad de generalización estructural.
- Música multi-pista para bandas y conjuntos pequeños: el checkpoint de LakhClean (FMD 3,30 a T=1 y consistencia 0,8804 a T=4) es adecuado para generar arreglos de múltiples instrumentos coherentes.
- Generación de material didáctico para escuelas de música: modelos de piano pop popular (POP909, Pop1k7) con OA alto para ejercicios de armonía y variaciones de acompañamiento a partir de semillas concretas.
- Experimentación con difusión discreta aplicada a secuencias estructuradas: la arquitectura sirve como referencia docente o de investigación para integrar difusión enmascarada en otros dominios simbólicos (proteínas, grafos, código indentado).

## Benchmarks y rendimiento

Resultados reportados en la model card (todos medidos por el autor; siglas OA = Overall Accuracy, FMD = Fréchet Music Distance, Cons = consistencia):

| Checkpoint | Tarea | OA | FMD | Consistencia | Notas/s (T=1) |
|---|---|---|---|---|---|
| `shikuang-sod-127m` | Incondicional + zero-shot C1–C4 (SOD) | 0,9000 (T=1) | 4,46 (T=2) | 0,9240 (T=4) | 111,9 |
| `shikuang-lakhclean-127m` | Incondicional multi-pista | 0,8800 (T=4) | 3,30 (T=1) | 0,8804 (T=4) | no disponible |
| `shikuang-pop909-127m` | Incondicional piano pop | 0,9174 (T=2) | 7,29 (T=2) | no disponible | no disponible |
| `shikuang-pop1k7-127m` | Incondicional piano pop | 0,9143 (T=1) | 2,58 (T=4) | no disponible | no disponible |
| `text-shikuang-midicaps-164m` | Texto-a-MIDI (MidiCaps) | — | — | Inst F1 82,30% / Exact Cov 68,0% (T=1); F1 81,55% / SC 0,9716 / Key 73,5% (T=4) | 132,8 |

Comparativa de modelos incondicionales sobre media de 4 corpus (Tabla 1 de la model card):

| Modelo | OA | FMD |
|---|---|---|
| ShiKuang | 0,8968 | 4,56 |
| REMI | 0,8664 | 6,40 |
| Compound Word | 0,8539 | 9,96 |
| MMT | 0,7852 | 67,14 |
| NMT | 0,8718 | 7,08 |
| Amadeus | 0,8743 | 14,02 |

Evaluación ciega con jueces LLM de audio (MidiCaps, 5 vías, 12 prompts × 5 rotaciones × 3 familias de juez = 180 ejecuciones): Text-ShiKuang a T=4 obtiene el rango número 1 en alineación texto y calidad musical en los tres jueces (Gemini Neon, GPT-6.3 Astra y Qwen2.5-Omni-7B), con puntuación 3,61/3,47 frente a 3,13/3,12 de AMADEUS-S a T=8, una tasa de victoria en solitario del 41,1% y una cuota combinada T=1+T=4 del 63,3% frente al 31,1% de AMADEUS-S T=8 y el 2,2% de Text2midi.

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que el modelo no es de propósito general lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos para los checkpoints de 127M y 0,64 GB para el de 164M, más el encoder de texto Flan-T5-Base congelado (del orden de cientos de MB adicionales en FP32) para Text-ShiKuang. El estado de activación es pequeño al trabajar con secuencias MIDI de notas discretas.
- GPU recomendada: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas de gama consumidora como RTX 3060, RTX 4060 o superiores permiten ejecución con holgura. A100/H100 no son necesarios y solo aportarían si se paraleliza el muestreo con grandes lotes.
- Cabe en GPU consumidora y también en CPU razonable para inferencia puntual, dado el pequeño tamaño de los checkpoints.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`best.pt`) y la model card indica clonar el repositorio oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 111,9 notas/segundo en SOD (T=1) y 132,8 notas/segundo en Text-ShiKuang (T=1), según los datos del autor; no se reportan latencias por prompt ni tiempos de pared end-to-end.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Metrica OA (4 corpus) | FMD (4 corpus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ShiKuang | 127M / 164M (texto) | no disponible | 0,8968 | 4,56 | MIT | Hugging Face + GitHub |
| REMI | no disponible | no disponible | 0,8664 | 6,40 | no disponible | no disponible |
| NMT | no disponible | no disponible | 0,8718 | 7,08 | no disponible | no disponible |
| Amadeus | no disponible | no disponible | 0,8743 | 14,02 | no disponible | no disponible |
| MMT | no disponible | no disponible | 0,7852 | 67,14 | no disponible | no disponible |

Los números de los modelos comparados provienen de la Tabla 1 reportada por el autor de ShiKuang; el resto de sus campos no está disponible en la información consultada. En la evaluación ciega con jueces LLM, los competidores directos son AMADEUS-S y Text2midi, con tasas de victoria inferiores (31,1% y 2,2% respectivamente).

## Limitaciones y advertencias

- Sesgos musicales: cada checkpoint está afinado a un corpus concreto (SOD orquestal, LakhClean multi-pista, POP909 y Pop1k7 de piano pop). La distribución estilística heredada puede sobre-representar esos géneros y no se documenta cobertura fuera de ellos.
- Riesgo de alucinación musical: los modelos generativos pueden producir harmonías o estructuras poco idiomáticas; la métrica de consistencia reportada (hasta 0,9240 en SOD) refleja variabilidad no nula entre muestras.
- El texto a MIDI solo se ha entrenado sobre MidiCaps (151.000 ejemplos); la generalización a prompts fuera de dominio o en idiomas distintos del inglés no está documentada en la información disponible.
- Longitud de contexto no especificada; no se garantizan coherencia a largo plazo en piezas extensas más allá de las ventanas utilizadas en evaluación.
- Licencia MIT para los pesos y el código, pero los corpus subyacentes (SOD, LakhClean, POP909, Pop1k7 y MidiCaps) mantienen sus propias licencias académicas, que pueden restringir usos concretos del modelo derivado; conviene revisarlas antes de uso comercial.
- Los pesos se publican solo en FP32 sin variantes cuantizadas ni formatos GGUF; quien necesite despliegue ligero debe cuantizar por su cuenta sin soporte oficial documentado.
- No se han publicado resultados de benchmarks estándar de NLP ni de referencia independiente; las métricas reportadas proceden del autor, con lo que el sesgo de publicación no es descartable.
- El repositorio asociado tiene 0 descargas y 13 likes en el momento de redactar la ficha, por lo que la comunidad aún no ha validado el modelo de forma amplia.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/LiZesheng/ShiKuang
- Repositorio de código: https://github.com/LIZESHENG13/ShiKuang
- Demostración interactiva con audio: https://lizesheng13.github.io/ShiKuang/
- Dataset de texto empleado en Text-ShiKuang: https://huggingface.co/datasets/amaai-lab/MidiCaps
- Encoder de texto congelado (Flan-T5-Base): https://huggingface.co/google/flan-t5-base
