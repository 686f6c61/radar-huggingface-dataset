# billingsmoore/prototype-tibetan-to-english-translation-v1

## Resumen

Prototype Tibetan-to-English Translation v1 es un modelo de traduccion automatica neuronal (NMT) desarrollado por billingsmoore, afinado a partir de google-t5/t5-large (737.787.904 parametros) para traducir tibetano literario o clasico a ingles. Acepta como entrada texto en escritura tibetana o transliterado segun la transliteracion fonetica simplificada THL, y devuelve una traduccion en ingles. El modelo esta pensado como prototipo de investigacion dentro del proyecto MLotsawa, una herramienta de traduccion de textos budistas.

El autor lo etiqueta explicitamente como prototipo no recomendado para uso ordinario, y remite a los modelos MLotsawa (por ejemplo, billingsmoore/mlotsawa-ground-small) para cualquier aplicacion que no sea benchmarking comparativo. Su relevancia actual es limitada pero especifica: cubre un nicho poco atendido (traduccion de tibetano clasico, con foco en textos de dharma) y sirve como referencia historica dentro de una linea de trabajo que ya ha evolucionado hacia modelos posteriores y hacia benchmarks publicos como el de Khyentse Vision Project.

La licencia es Creative Commons Attribution-NonCommercial 4.0 International, lo que restringe el uso comercial. El repositorio ocupa 3,0 GB y acumula 27 descargas y 1 like en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5, text2text-generation) |
| Parametros totales | 737.787.904 (aproximadamente 738 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de reentrenamiento se usa max_length=128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Tibetano (bo) y ingles (en) |
| Licencia | CC Attribution-NonCommercial 4.0 International (cc-by-nc-4.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un T5-large afinado (finetune) para traduccion secuencia-a-secuencia. La arquitectura es un transformer encoder-decoder estandar de T5, con 738 M de parametros. El tokenizador de T5 fue actualizado siguiendo el mismo procedimiento empleado en billingsmoore/tibetan-phonetic-transliteration, de modo que el vocabulario cubre texto tibetano en escritura nativa y transliteracion fonetica THL.

El entrenamiento se realizo sobre billingsmoore/tibetan-to-english-translation-dataset, un corpus de 100.000 pares de frases u oraciones en tibetano clasico con su traduccion al ingles. Los pares proceden de textos de Lotsawa House (lotsawahouse.org) y se ofrecen bajo la misma licencia que los textos originales; el dataset fue scrapeado, limpiado y formateado de forma programatica. El modelo parte de billingsmoore/prototype-tibetan-to-english-translation-v0 y de google-t5/t5-large. No se documentan en la informacion disponible detalles sobre numero total de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO. La metrica declarada en la model card es BLEU, y el codigo de reentrenamiento emplea sacrebleu como metrica de evaluacion.

## Capacidades

- Traduccion de tibetano clasico o literario a ingles, tanto desde escritura tibetana como desde transliteracion fonetica THL.
- Generacion de texto secuencia-a-secuencia (text2text-generation) mediante la libreria transformers.
- Uso directo con el pipeline de traduccion de transformers.
- Posibilidad de reentrenamiento (finetuning) sobre datasets propios en formato de pares de traduccion.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada a los dos idiomas declarados (bo y en).

## Casos de uso

- Traduccion de textos budistas de dharma: el modelo se entrena con pares extraidos de Lotsawa House, por lo que es adecuado para borradores de traduccion de pasajes de literatura budista tibetana, siempre con revision humana posterior.
- Integracion en el software MLotsawa: la model card indica que el uso previsto es como modelo de traduccion dentro de la aplicacion MLotsawa, que gestiona el flujo completo de traduccion asistida.
- Benchmarking comparativo: el autor recomienda usarlo precisamente para comparar frente a los modelos MLotsawa mas recientes, dado que es un prototipo con baseline conocido.
- Prototipado en cuadernos Jupyter o scripts de Python: al cargarse con el pipeline de transformers, permite experimentar rapidamente con traduccion tibetano-ingles en entornos de investigacion.
- Experimentos academicos de NMT de bajos recursos: sirve como punto de partida para estudiar tecnicas de adaptacion de T5 a lenguas con pocos datos y escritura no latina.
- Reentrenamiento sobre corpus propios: el codigo de la model card muestra como afinar el modelo con Seq2SeqTrainer, Adafactor y evaluacion con sacrebleu, util para equipos que quieran adaptarlo a un dominio concreto (por ejemplo, un canon textual especifico).
- Transliteracion fonetica como puente: al aceptar entrada transliterada THL, puede usarse en flujos donde el texto tibetano se procesa primero con billingsmoore/tibetan-phonetic-transliteration.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card declara la metrica BLEU y el codigo de evaluacion usa sacrebleu, pero no se incluyen valores concretos. Como referencia externa, la model card enlaza el benchmark Tibetan→English de Khyentse Vision Project y su leaderboard, sin cifras asociadas a este modelo en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 738 M de parametros en precision completa (fp32) se situaria en torno a 3 GB de pesos, y en fp16/bf16 en torno a 1,5 GB, mas overhead de activaciones (estimacion orientativa, no confirmada en la documentacion).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPU consumer de gama media y alta, pero no hay recomendaciones del autor.
- Cabe en GPU consumer: si, por tamano de parametros, aunque no se documentan configuraciones probadas.
- Opciones de despliegue: transformers (pipeline de traduccion), text-generation-inference y endpoints compatibles segun los tags del Hub; tambien Seq2SeqTrainer para reentrenamiento. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| billingsmoore/prototype-tibetan-to-english-translation-v1 | 737.787.904 | no disponible | BLEU declarado sin cifra | CC BY-NC 4.0 | Hugging Face |
| billingsmoore/mlotsawa-ground-small | no disponible | no disponible | no disponible | no disponible | Hugging Face (version nueva recomendada por el autor) |
| billingsmoore/prototype-tibetan-to-english-translation-v0 | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base de esta version) |
| billingsmoore/phonetic-tibetan-to-english-translation | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

La comparativa se limita a la propia familia del autor, ya que no se dispone de datos de modelos alternativos de traduccion tibetano-ingles en la informacion proporcionada. El propio autor indica que, para usos distintos del benchmarking, deben emplearse los modelos MLotsawa en lugar de este prototipo.

## Limitaciones y advertencias

- Modelo prototipo: el autor advierte explicitamente de que no se recomienda para uso ordinario y que debe emplearse unicamente en benchmarking comparativo.
- Licencia no comercial: CC BY-NC 4.0 prohibe el uso comercial sin autorizacion; cualquier producto o servicio que lo integre requiere revisar la licencia.
- Riesgo de alucinacion y errores de traduccion: al ser un modelo de traduccion generativa afinado con 100.000 pares, puede producir traducciones fluidas pero incorrectas en terminos tecnicos o doctrinales; requiere revision humana.
- Dominio restringido: los datos proceden de Lotsawa House (textos budistas), por lo que el rendimiento fuera de ese dominio (tibetano moderno, otros generos) no esta documentado y es probablemente inferior.
- Limitaciones de contexto: no se documenta la longitud de contexto; el ejemplo de reentrenamiento trunca a 128 tokens, lo que sugiere entradas cortas.
- Idiomas: solo tibetano e ingles; no soporta otros idiomas.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero el corpus fuente (textos religiosos) puede introducir sesgos de dominio.
- Sin datos de benchmarks: no hay cifras publicadas que permitan evaluar su calidad frente a alternativas.
- Version obsoleta: la model card remite a billingsmoore/mlotsawa-ground-small como trabajo mas reciente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/prototype-tibetan-to-english-translation-v1
- Repositorio MLotsawa en GitHub: https://github.com/billingsmoore/MLotsawa
- Dataset de entrenamiento en Kaggle: https://www.kaggle.com/datasets/billingsmoore/classical-tibetan-to-english-translation-dataset
- Dataset en Hugging Face: https://huggingface.co/datasets/billingsmoore/tibetan-to-english-translation-dataset
- Modelo de transliteracion fonetica tibetana: https://huggingface.co/billingsmoore/tibetan-phonetic-transliteration
- Benchmark Tibetan→English de Khyentse Vision Project: https://huggingface.co/datasets/khyentsevision/kvp-tibetan-translation-benchmark-v0.4
- Leaderboard de Khyentse Vision Project: https://huggingface.co/spaces/khyentsevision/tibetan-ai-leaderboard
- Alineador tibetano-ingles: https://huggingface.co/spaces/khyentsevision/tibetan-english-aligner
- Lotsawa House: https://lotsawahouse.org
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
