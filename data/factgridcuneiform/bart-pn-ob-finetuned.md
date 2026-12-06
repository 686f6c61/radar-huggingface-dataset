# FactGridCuneiform/BART-PN-OB-Finetuned

## Resumen

BART-PN-OB-Finetuned es un modelo publicado en Hugging Face por la organizacion FactGridCuneiform, un proyecto vinculado a la investigacion de fuentes cuneiformes y bases de datos historicas (FactGrid). El nombre sugiere un ajuste fino (fine-tuning) de la arquitectura BART sobre un corpus de textos cuneiformes, probablemente orientado a tareas de procesamiento de lenguaje natural aplicadas a la lengua acadia o sumeria y a la transliteracion/transliteracion de tablillas PN-OB (probablemente "Puzris-Dagan" y "Old Babylonian", dos corpora administrativos y literarios bien conocidos en asiriologia).

Por la informacion disponible en Hugging Face, el modelo tiene 0 descargas y 1 like, fue creado y actualizado el 6 de diciembre de 2026, y no declara pipeline, licencia ni idiomas. La model card publica no aporta detalles sobre arquitectura, tamano, contexto o datos de entrenamiento, por lo que la mayor parte de las especificaciones tecnicas deben considerarse no disponibles.

La relevancia de este modelo es fundamentalmente academica: se enmarca en el esfuerzo por aplicar modelos de lenguaje a la epigrafia cuneiforme, un dominio con escasez de corpus digitalizados y con una fuerte dependencia de transcripciones filologicas especializadas. Su utilidad practica queda condicionada a la documentacion que el autor publique en el futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (encoder-decoder transformer), segun el nombre del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por el dominio, probablemente acadio y/o sumerio transliterado; no confirmado) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El identificador del repositorio indica un fine-tuning de BART, un transformer encoder-decoder con atencion bidireccional en el encoder y autoregresiva en el decoder, originalmente disenado para denoising y generacion condicionada. BART es habitual en tareas de resumen, traduccion y reescritura, lo que encaja con posibles usos en normalizacion o transliteracion de textos cuneiformes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni innovaciones tecnicas especificas. El sufijo "PN-OB" apunta a un corpus compuesto por textos de Puzris-Dagan (periodo neosumerio) y del periodo paleobabilonico, pero se trata de una inferencia a partir del nombre y no de un dato confirmado en la model card.

## Capacidades

- Generacion de texto condicionada (seq2seq), propia de la arquitectura BART.
- Posible normalizacion, transliteracion o transformacion de textos cuneiformes, segun el nombre del modelo; no confirmado en la documentacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Normalizacion de transliteraciones cuneiformes: el modelo podria emplearse para estandarizar variantes de transliteracion de tablillas PN-OB dentro de un pipeline filologico, siempre que se valide contra las convenciones del proyecto FactGrid.
- Asistencia a la catalogacion en bases de datos historicas: integrado en FactGrid para sugerir transcripciones normalizadas de campos administrativos de tablillas, reduciendo el trabajo manual de los catalogadores.
- Investigacion en humanidades digitales: como componente de experimentos de NLP historico para medir la viabilidad de BART en lenguas de bajos recursos como el acadio o el sumerio.
- Generacion de borradores de transcripcion para revision humana: util en flujos donde un filologo revisa y corrige la salida del modelo antes de publicarla.
- Educacion y divulgacion: apoyo a estudiantes de asiriologia en la practica de lectura de textos cuneiformes mediante sugerencias automaticas.
- Reproducibilidad academica: servir como punto de partida para otros grupos que quieran replicar o ampliar el fine-tuning sobre corpus cuneiformes, dado que el repositorio es publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamano de BART, que no se especifica; un BART-base ronda los 0,4 GB en fp16 y un BART-large alrededor de 1,6 GB, pero no se confirma cual se ha ajustado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; si se trata de BART-base o BART-large, cabria en cualquier GPU consumer moderna con al menos 4-8 GB de VRAM.
- Opciones de despliegue: no documentadas; al ser un modelo de Hugging Face, seria desplegable con transformers, y potencialmente con TGI o vLLM si los pesos estan en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| FactGridCuneiform/BART-PN-OB-Finetuned | no disponible | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/bart-base | 139 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| facebook/bart-large | 406 M | 1024 tokens | MIT | Hugging Face, ampliamente usado |
| Modelos especializados en lenguas historicas (p. ej. variantes de ByT5 o mBART ajustadas a acadio) | variable | variable | variable | Repositorios academicos dispersos |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo de FactGridCuneiform que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, evaluacion ni sesgos, lo que impide auditar el modelo.
- Riesgo elevado de alucinacion en un dominio tan especializado como el cuneiforme, donde pequenos errores de transliteracion alteran el significado historico.
- Licencia no especificada: no puede asumirse uso comercial ni redistribucion sin consultar al autor.
- Idiomas y cobertura no declarados: se desconoce si el modelo maneja acadio, sumerio, transliteraciones o traducciones, y en que grado.
- 0 descargas y 1 like: no hay evidencia de uso comunitario ni de validacion externa.
- Fecha de creacion futura (diciembre de 2026) y metadatos minimos: conviene verificar la integridad del repositorio antes de integrarlo en produccion.
- No apto para uso en produccion sin una evaluacion previa sobre un conjunto de validacion filologico.

## Enlaces

- Hugging Face: https://huggingface.co/FactGridCuneiform/BART-PN-OB-Finetuned
- FactGrid (proyecto de base de datos historica): https://database.factgrid.de/
- Paper original de BART (Lewis et al., 2019): https://arxiv.org/abs/1910.13461
