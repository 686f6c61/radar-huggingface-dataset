# ChengGuo71/SpecXMaster-Generate-v2

## Resumen

SpecXMaster-Generate-v2 es un modelo encoder-decoder de tipo Transformer con 100,8 millones de parametros, desarrollado por ChengGuo71 como reproduccion independiente y no oficial de la herramienta de generacion NMR-a-SMILES descrita en el articulo SpecXMaster (arXiv:2603.23101 v6). Su proposito es traducir listas de picos de resonancia magnetica nuclear (NMR) en cadenas SMILES candidatas, lo que constituye la etapa central de la elucidacion estructural automatica de moleculas organicas a partir de datos espectroscopicos.

El modelo se entreno desde cero sobre el corpus NMRexp v2 con cero solapamiento respecto a los conjuntos de evaluacion oficiales (1.496.394 espectros correspondientes a 1.247.646 moleculas unicas identificadas por InChIKey-14), y posteriormente se ajusto con modality dropout para generar SMILES tanto a partir de espectros conjuntos de 1H + 13C como de espectros aislados de 13C o de 1H. Esta especializacion lo convierte en una pieza relevante para flujos de trabajo de quimica computacional y descubrimiento de farmacos, donde el modelo actua como generador de candidatos para el sistema de razonamiento ChengGuo71/SpecXMaster-8B-RL.

Su interes practico radica en que puede ejecutarse en hardware modesto (pesos de 385 MB) y en que la arquitectura de vocabulario compacto (BPE de 1.531 simbolos en el codificador y vocabulario SMILES de 230 en el decodificador) reduce enormemente el coste computacional frente a modelos de lenguaje de proposito general. La licencia Apache 2.0 facilita su integracion en entornos de investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2SeqTransformer custom (encoder-decoder) |
| Parametros totales | 100.770.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch .pt; no se documentan formatos cuantizados) |
| Idiomas soportados | no disponibles (modelo especializado en notacion quimica, no en texto natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ckpt_modal_v2_final.pt`, 385 MB) |

## Arquitectura y entrenamiento

El modelo usa una arquitectura encoder-decoder Transformer personalizada (`generate/model.py`) con 100.770.048 parametros. El codificador opera sobre un vocabulario BPE de 1.531 simbolos que representa listas de picos NMR (desplazamientos quimicos y metadata de espectro), mientras que el decodificador genera cadenas SMILES sobre un vocabulario de 230 tokens. El entrenamiento se estructuro en dos etapas.

La primera etapa consistio en un preentrenamiento base de 15 epocas (43.830 pasos) sobre 1.496.394 espectros del corpus NMRexp v2 con cero solapamiento respecto a Official NMRexp Test, Official Valid y FairNMR500. La mejor perdida de validacion fue 0.1277 (epoca 11) y la exactitud de tokens en validacion completa alcanzo 0.9722 en la epoca 15. La segunda etapa aplico un ajuste fino de 10 epocas con modality dropout inicializado desde `ckpt_best.pt` (epoca 11), con una distribucion de muestreo de 0,40 para espectros conjuntos, 0,45 para 13C solo y 0,15 para 1H solo sobre registros nativos conjuntos, con proteccion `_assert_no_double_blind` en filas nativas de espectro unico. Esta etapa elevo el hit@1 en 13C enmascarado de 0,246 a 0,4603.

## Capacidades

- Generacion de cadenas SMILES candidatas a partir de listas de picos NMR, en modo conjunto (1H + 13C), solo 13C o solo 1H.
- Decodificacion probabilistica con haz configurable (`GENERATE_BEAM_MIN` y `GENERATE_BEAM_MAX`, valores sugeridos 30).
- Produccion de rankings de multiples candidatos por espectro, con metricas hit@k evaluadas con el rank-matcher oficial (Eq. 41 del articulo).
- Integracion como generador de candidatos dentro de un pipeline mayor junto a ChengGuo71/SpecXMaster-8B-RL.
- Operacion en modo servidor mediante `generate/start_server.sh` con las variables de entorno `GENERATE_CKPT`, `GENERATE_DATA_DIR` y `CUDA_VISIBLE_DEVICES`.
- No es un modelo de texto natural: no soporta tool calling, agentes, dialogos multi-turno ni capacidades multilingues.

## Casos de uso

- Elucidacion estructural asistida en laboratorios de quimica organica: el modelo recibe una lista de picos 1H y 13C y devuelve hasta 30 SMILES candidatos ordenados, que el quimico puede contrastar con espectros adicionales (IR, MS) para confirmar la estructura.
- Automatizacion de pipelines de caracterizacion de nuevos compuestos: en integracion con un sistema de gestion de muestras, el modelo procesa lotes de espectros y propone estructuras para revision humana, reduciendo el tiempo de interpretacion manual.
- Verificacion de asignaciones en repositorios de compuestos: los hit@10 del 0,9000 en FairNMR500 y del 0,9111 en eval_1k conjunto indican que el modelo es util como filtro preliminar sobre bases de datos de estructuras candidatas.
- Descubrimiento de farmacos y quimica combinatoria: como generador de candidatos en el ciclo de sintesis de quimica medicinal, donde los datos de NMR se obtienen con frecuencia y se requiere un cribado rapido de posibles estructuras antes de la sintesis.
- Analisis retrospectivo de datos historicos de espectroscopia: permite re-elucidar estructuras de compuestos ya registrados partiendo de sus espectros almacenados y validar la coherencia del archivo.
- Investigacion en IA para ciencia (AI4Science): como linea base reproducible y ligera para experimentos de NMR-a-SMILES, al ser un checkpoint abierto con licencia permisiva y datos de entrenamiento declarados sin fuga de informacion.

## Benchmarks y rendimiento

Resultados publicados en la model card con el rank-matcher oficial (Eq. 41):

| Benchmark | hit@1 | hit@3 | hit@5 | hit@10 |
|---|---:|---:|---:|---:|
| FairNMR500 (n=500, Joint) | 0,7440 | no disponible | no disponible | 0,9000 |
| eval_1k Joint (n=709) | 0,7560 | 0,8505 | 0,8731 | 0,9111 |
| eval_1k 13C masked (n=856) | 0,4603 | 0,6121 | 0,6694 | 0,7185 |
| eval_1k 1H masked (n=853) | 0,5463 | 0,6846 | 0,7175 | 0,7585 |

Referencia interna declarada: la etapa 1 base, antes del ajuste de modalidad, tenia un hit@1 de 0,246 en eval_1k 13C, frente a 0,4603 tras el ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 385 MB en pesos; con overhead de activaciones de un modelo de 100,8 millones de parametros, la inferencia en precision completa cabe en GPUs de 2-4 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM; el codigo usa `CUDA_VISIBLE_DEVICES` para seleccionar dispositivo. GPU de clase A100 o H100 son validas pero sobredimensionadas para el tamano del modelo.
- Cabe en GPU de consumo: si, en modelos como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores; previsiblemente tambien en GPUs de 4 GB con precision reducida, aunque esto no se documenta explicitamente.
- Opciones de despliegue: el autor incluye `generate/start_server.sh` para servidor local sobre CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato de pesos `.pt` no es compatible directamente con runners de modelos de lenguaje generales al ser una arquitectura seq2seq quimica especifica.
- Latencia y throughput: no disponibles en la informacion proporcionada; la configuracion sugerida de haz de 30 candidatos implicara una decodificacion por haz, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecXMaster-Generate-v2 (este) | 100,8 M | no disponible | FairNMR500 hit@1 0,7440; eval_1k Joint hit@1 0,7560 | Apache 2.0 | Checkpoint abierto en Hugging Face |
| SpecXMaster oficial (articulo arXiv:2603.23101) | no disponible en la informacion | no disponible | no disponible en detalle | no disponible | No es este checkpoint; la model card indica que este es una reproduccion no oficial |
| ChengGuo71/SpecXMaster-8B-RL | no disponible en la informacion (sufijo 8B) | no disponible | no disponible | no disponible | Mencionado como sistema consumidor de este generador |

No se dispone de datos de otros modelos comparables de NMR-a-SMILES en la informacion proporcionada.

## Limitaciones y advertencias

- Reproduccion no oficial: la model card declara explicitamente que no existe relacion con DP Technology ni con los autores originales de SpecXMaster. Los weights no deben presentarse como el modelo oficial del articulo.
- Dominio estrictamente quimico: el modelo no maneja texto natural; carece de capacidades multilingues, de conversacion, de tool calling o de agentes. Su evaluacion en contextos fuera de SMILES y NMR es invalida.
- Datos de modalidad unica: el rendimiento cae de forma notable en espectros aislados (hit@1 0,4603 en 13C y 0,5463 en 1H frente a 0,7560 en conjunto). En escenarios de una sola modalidad la certeza estructural es menor y se recomienda revisar multiples candidatos.
- Riesgo de candidatos quimicamente invalidos o no sintetizables: aunque el decodificador emite vocabulario SMILES valido sintacticamente, la model card no reporta validacion de quimica organica ni de plausibilidad de sintesis de los candidatos.
- Riesgo de alucinacion estructural: es un generador probabilista; en espectros ambiguos o con ruido los 30 candidatos del haz pueden no contener la estructura verdadera, como sugiere el hit@10 del 0,90 en FairNMR500.
- Longitud de contexto no documentada: no se explicita el limite maximo de picos procesables ni la longitud maxima de las cadenas SMILES generadas.
- Falta de informacion de sesgo y cobertura: no se documenta la composicion quimica del dataset (por ejemplo, clases estructurales o rangos de peso molecular infrarrepresentados) ni la distribucion de la perdida por familias de compuestos.
- Licencia Apache 2.0 sin restricciones adicionales conocidas, pero al ser una reproduccion no oficial el usuario asume el riesgo de compliance respecto al articulo original y a las condiciones de uso del corpus NMRexp v2.
- Ausencia total de actividad en el repositorio (0 descargas y 0 likes en el momento de crear esta ficha) implica que la comunidad no ha validado el checkpoint de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ChengGuo71/SpecXMaster-8B-RL (sistema consumidor mencionado)
- Repositorio del checkpoint: https://huggingface.co/ChengGuo71/SpecXMaster-Generate-v2
- Articulo: https://arxiv.org/abs/2603.23101
