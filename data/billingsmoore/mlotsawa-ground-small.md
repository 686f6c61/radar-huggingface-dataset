# billingsmoore/mlotsawa-ground-small

## Resumen

Mlotsawa Ground Small es un modelo de traduccion automatica tibetano-ingles derivado de google-t5/t5-small, afinado por billingsmoore en colaboracion con la Tibetan and Himalayan Library de la Universidad de Virginia. Con 60,4 millones de parametros y salida en formato texto, traduce textos budistas tibetanos escritos en escritura Uchen al ingles, empleando el tokenizador propio getok-v0 disenado para tibetano.

El modelo se publica como parte del estudio de Moore y Lauren (2025) sobre optimizacion de T5 para traduccion tibetano-ingles de bajo coste computacional, y su proposito declarado es permitir la reproduccion y verificacion de esos resultados. Es un modelo de tipo "ground", pensado como base para afinar posteriormente en corpus mayores o tradiciones especificas como el Dzogchen. Su licencia MIT y su reducido tamano lo hacen facil de ejecutar en CPU y de integrar en flujos de investigacion.

Aunque disponible en Hugging Face con descargas limitadas (83 en el momento de la consulta), su relevancia radica en el problema que aborda: la traduccion de una lengua de bajos recursos como el tibetano, practicamente ausente de los modelos multilingues generalistas, con un enfoque centrado en tokenizacion y preentrenamiento continuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5-small) |
| Parametros totales | 60.441.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de afinamiento usa max_length=256) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (bo), ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Es un T5-small fine-tuneado, con arquitectura transformer encoder-decoder y 60 millones de parametros. El modelo parte del checkpoint google-t5/t5-small y utiliza el tokenizador getok-v0, desarrollado especificamente para tibetano, lo que constituye una de las innovaciones del estudio: en lugar del vocabulario SentencePiece original de T5, que fragmentaria severamente la escritura tibetana, se emplea una tokenizacion adaptada. El modelo espera entrada en escritura Uchen y genera traduccion al ingles; en el ejemplo de uso de la model card se antepone el prefijo "Translate Tibetan to English: " a cada frase de entrada cuando se prepara el dato para afinamiento.

El entrenamiento forma parte de un estudio comparativo sobre tokenizacion, preentrenamiento continuado y tamano de modelo en traduccion tibetano-ingles, con metricas de evaluacion BLEU, TER y chrF. Los detalles concretos del corpus de entrenamiento (numero de tokens, composicion del dataset) y del regimen de optimizacion no se recogen en la informacion disponible; se remite al articulo de Moore y Lauren (2025) en Research Square para la metodologia completa. La model card no menciona tecnicas de RLHF o DPO, lo que resulta coherente con un pipeline supervisado de traduccion seq2seq.

## Capacidades

- Traduccion de texto tibetano (escritura Uchen) a ingles, con prefijo de instruccion "Translate Tibetan to English: ".
- Ejecucion en CPU y GPU mediante `transformers` pipeline de tarea `translation`.
- Compatible con Text Generation Inference y endpoints estándar de Hugging Face.
- Base para afinamiento posterior con `AutoModelForSeq2SeqLM` y `DataCollatorForSeq2Seq`.
- Capacidad multilingue limitada exclusivamente al par bo-en.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; tampoco se documenta soporte específico de generacion de codigo o matematicas.

## Casos de uso

- Reproduccion del estudio: ejecutar el pipeline de traduccion sobre las mismas entradas del articulo (por ejemplo, las frases de alabanza y plegaria del ejemplo) para verificar los resultados publicados con BLEU, TER y chrF.
- Borrador inicial de traduccion para filologos: obtener una primera version en ingles de pasajes budistas tibetanos que luego revise un traductor humano experimentado, aprovechando el reducido coste de inferencia en CPU.
- Afinamiento en tradicion especifica: partir de este checkpoint "ground" y afinar con un corpus de Dzogchen o similar para mejorar la calidad en un subdominio concreto.
- Comparativa de sistemas: usar el modelo como linea base en evaluaciones de traduccion de bajos recursos frente a modelos mayores o tokenizadores alternativos.
- Integracion en interfaces de traduccion local: servir el modelo como backend CPU en aplicaciones de escritorio como SimpleTranslationUI para traducciones puntuales sin conexion.
- Preprocesado de corpus academicos: generar versiones inglesas aproximadas de colecciones tibetanas para busqueda y catalogacion inicial en bibliotecas digitales.
- Experimentos de investigacion sobre tokenizacion: evaluar el efecto del tokenizador getok-v0 frente a SentencePiece en el mismo T5-small mediante afinamiento controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks concretos en la informacion disponible. La model card menciona las metricas empleadas en el estudio (BLEU, TER, chrF) y remite al articulo Moore y Lauren (2025), pero no incluye cifras en la ficha.

## Requisitos de hardware

- VRAM estimada: muy baja; con 60 millones de parametros en fp32 el modelo ocupa unos 0,24 GB, y en fp16 unos 0,12 GB, mas el estado de KV y buffers.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas modestas) y funciona directamente en CPU, como demuestra el ejemplo de la model card con `device='cpu'`.
- GPU recomendadas: no requiere acelerador; una GPU con 2 GB o mas de VRAM aislaria el modelo sin problemas.
- Opciones de despliegue: `transformers` pipeline, Text Generation Inference (compatible con endpoints) y backend CPU de SimpleTranslationUI; no hay artefactos GGUF ni quantizados publicados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mlotsawa-ground-small | 60,4 M | No disponible | MIT | Hugging Face, transformers |
| mlotsawa-ground-base | No disponible | No disponible | No disponible | Hugging Face, transformers |
| google-t5/t5-small | 60,5 M | 512 tokens (en el checkpoint original) | Apache 2.0 | Hugging Face, transformers |

El modelo comparte arquitectura y tamano con google-t5/t5-small, su punto de partida, pero anade el tokenizador getok-v0 y afinamiento especifico para bo-en. La variante mlotsawa-ground-base, usada como backend CPU en SimpleTranslationUI, es el hermano mayor de la familia; no se dispone de sus cifras en la informacion proporcionada. El benchmark y leaderboard del Khyentse Vision Project se citan como referencia externa de evaluacion, aunque no se incluyen resultados en esta ficha.

## Limitaciones y advertencias

- Es un modelo de investigacion, no un traductor de produccion: la model card advierte explicitamente que sus traducciones contienen errores y no deben usarse sin un traductor humano experimentado.
- Riesgo de alucinacion y de omission en segmentos de texto religioso o terminologia tecnica tibetana.
- Limitado al par tibetano-ingles y a la escritura Uchen; no cubre otras escrituras ni variantes dialectales.
- Longitud de entrada limitada en la practica (el ejemplo de afinamiento usa 256 tokens) y no se especifica una ventana de contexto mayor.
- Sesgos derivados del corpus de textos budistas empleado, probablemente sesgado hacia generos liturgicos y filosoficos.
- Licencia MIT permite uso comercial con atribucion, pero la propia naturaleza experimental del modelo desaconseja su uso en produccion sin validacion humana.
- Descargas y adopcion muy reducidas (83 descargas, 1 like), lo que implica escasa comunidad y soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/mlotsawa-ground-small
- Repositorio MLotsawa: https://github.com/billingsmoore/MLotsawa
- Codigo del articulo: https://github.com/billingsmoore/optimizing-t5-tibetan-english-mt
- Articulo (Moore & Lauren, 2025): https://doi.org/10.21203/rs.3.rs-7409829/v1
- Tokenizador getok-v0: https://huggingface.co/billingsmoore/getok-v0
- Coleccion Tibetan MT: https://huggingface.co/collections/billingsmoore/tibetan-mt-6b2aa8df9041ed318e460e86
- Hermano mlotsawa-ground-base: https://huggingface.co/billingsmoore/mlotsawa-ground-base
- SimpleTranslationUI: https://github.com/billingsmoore/SimpleTranslationUI
- Benchmark Khyentse Vision: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard Khyentse Vision: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
