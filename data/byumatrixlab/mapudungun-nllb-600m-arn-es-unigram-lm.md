# byumatrixlab/mapudungun-nllb-600M-arn-es-unigram-lm

## Resumen

El modelo `byumatrixlab/mapudungun-nllb-600M-arn-es-unigram-lm` es un ajuste fino de `facebook/nllb-200-distilled-600M` especializado en la traducción de mapudungun (arn) a español (es). Lo desarrolla el grupo byumatrixlab en el marco de un trabajo academico presentado en AmericasNLP 2026, centrado en el uso de tokenizacion morfologica para adaptar NLLB-200 a una lengua indigena de bajos recursos. El checkpoint forma parte de un estudio comparativo de condiciones de tokenizacion, y esta variante concreta corresponde a la condicion "UnigramLM solo mapudungun".

El problema que aborda es la brecha de rendimiento de los sistemas de traduccion automatica neuronal en lenguas de bajos recursos como el mapudungun, donde los tokenizadores entrenados sobre corpus de altos recursos fragmentan las palabras de forma poco eficiente. La propuesta consiste en sustituir o complementar el tokenizador de NLLB por un SentencePiece UnigramLM entrenado especificamente sobre mapudungun, lo que mejora la segmentacion de una lengua aglutinante y con alta productividad morfologica.

El modelo tiene 615.072.768 parametros (dato real de los pesos safetensors) y un tamano de repositorio de 2,5 GB. Es un modelo pequeno y ligero, pensado para inferencia rapida en GPU de consumo y para servir como pieza de un pipeline de traduccion academico reproducible. La metrica principal reportada es chrF++ a nivel de frase, con un valor medio de 42,18 para esta condicion, tamano y direccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (m2m_100 / NLLB-200 distilled) |
| Parametros totales | 615.072.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de NLLB-200 distilled; tipicamente 512 tokens, pero no confirmado en la card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors fp32/fp16; cuantizaciones GGUF/INT8 no documentadas) |
| Idiomas soportados | arn (mapudungun), es (espanol) |
| Licencia | other (nombre: nllb-and-corpus-derived-terms); obligaciones combinadas de CC-BY-NC 4.0 (NLLB-200) y CC BY-NC-SA 3.0 (corpus Duan et al.) |
| Formato de pesos | safetensors |
| Modelo base | facebook/nllb-200-distilled-600M |
| Pipeline | translation |
| Metricas | chrF++ (sentence-level) |
| Hardware de verificacion | NVIDIA H200 (reproduccion exacta de 9.382 predicciones de test) |

## Arquitectura y entrenamiento

La arquitectura es la del NLLB-200 distilled de 600M: un transformer encoder-decoder con tokenizador SentencePiece original de NLLB. El ajuste fino incorpora una condicion de tokenizacion especifica para mapudungun basada en un SentencePiece UnigramLM entrenado solo con texto mapudungun. El helper de inferencia aplica un preprocesado especifico para mapudungun y elimina los marcadores de continuacion `@@` de la salida, lo que sugiere que el pipeline de tokenizacion puede producir segmentos subword que se recomponen en el postprocesado.

El entrenamiento se realizo sobre un corpus derivado del corpus de mapudungun de Duan et al., distribuido bajo CC BY-NC-SA 3.0. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO (poco probable en un modelo de traduccion de este tipo). La innovacion tecnica destacable es el uso de tokenizacion morfologica adaptada a una lengua aglutinante, evaluada de forma controlada contra otras condiciones de tokenizacion en el paper asociado. El checkpoint se describe como una "reconstructed release run" y la verificacion de release reprodujo exactamente las 9.382 predicciones de test archivadas del checkpoint original sobre una H200; en una A100, la decodificacion greedy en fp16 difiere en aproximadamente el 2% de las lineas, lo que el autor atribuye a un efecto de hardware y no a una diferencia de modelo.

## Capacidades

- Traduccion automatica de mapudungun a espanol, direccion unica segun la card (arn a es).
- Manejo de morfologia aglutinante mediante tokenizacion UnigramLM especifica de mapudungun.
- Preprocesado y postprocesado especificos para mapudungun incluidos en el helper `inference.py`.
- Traduccion de frases y oraciones; la metrica reportada es a nivel de frase (sentence-level chrF++).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla de arn y es.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion comunitaria: traduccion de materiales escritos en mapudungun al espanol para difusion en contextos educativos y administrativos, aprovechando el ajuste especifico sobre morfologia mapuche.
- Investigacion en traduccion de bajos recursos: uso como linea base reproducible en experimentos de tokenizacion morfologica, ya que el checkpoint reproduce exactamente las predicciones archivadas del paper sobre H200.
- Preservacion linguistica digital: procesamiento por lotes de corpus textuales en mapudungun para generar versiones en espanol que faciliten su catalogacion y busqueda.
- Herramientas de apoyo a traductores: generacion de borradores de traduccion que un revisor humano con conocimiento de mapudungun pueda corregir, dado el caracter no comercial de la licencia.
- Analisis de morfologia comparada: uso del tokenizador UnigramLM y del modelo para estudiar como la segmentacion subword afecta a la calidad de traduccion en lenguas aglutinantes.
- Docencia y divulgacion: demostraciones en cursos de PLN sobre adaptacion de NLLB-200 a lenguas indigenas con recursos limitados, aprovechando el tamano reducido (615M) y los 2,5 GB del repositorio.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| chrF++ (sentence-level, media) | 42,18 | Condicion UnigramLM solo mapudungun, 600M, direccion arn a es |
| Predicciones de test reproducidas | 9.382 | Reproduccion exacta sobre NVIDIA H200 |
| Divergencia en A100 (fp16 greedy) | ~2% de lineas | Efecto de hardware segun el autor |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, lo cual es coherente con un modelo especializado en traduccion. La unica metrica reportada es chrF++ a nivel de frase para la direccion arn a es.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp16 (615M parametros x 2 bytes) mas overhead de activaciones y tokenizador; en la practica, menos de 4 GB en fp16 y menos de 2 GB en INT8.
- GPU recomendadas: el autor verifico sobre NVIDIA H200 y menciona A100; cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas; tambien en GPUs integradas con suficiente memoria compartida para lotes pequenos.
- Opciones de despliegue: el repositorio incluye `inference.py` con Transformers 4.x; al ser un modelo m2m_100, es compatible con vLLM, TGI y llama.cpp (previa conversion a GGUF, no documentada en la card). Ollama requeriria conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano (615M), se espera latencia de decenas de milisegundos por frase en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Direccion | Metrica reportada | Licencia |
|---|---|---|---|---|---|
| byumatrixlab/mapudungun-nllb-600M-arn-es-unigram-lm | 615M | no disponible | arn a es | chrF++ 42,18 | other (CC-BY-NC 4.0 + CC BY-NC-SA 3.0) |
| facebook/nllb-200-distilled-600M | 615M | 512 tokens (tipico) | 200 idiomas | no aplica para arn | CC-BY-NC 4.0 |
| Otras condiciones del mismo paper (no identificadas en la informacion) | 600M | no disponible | arn a es | no disponible | no disponible |

La comparacion directa mas relevante es contra el modelo base NLLB-200 distilled, del que este checkpoint hereda arquitectura y parametros, y contra las demas condiciones de tokenizacion evaluadas en el paper de Thompson et al. (2026), cuyos resultados no se detallan en la informacion proporcionada. No se dispone de datos de otros modelos publicos especializados en mapudungun-espanol para una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia es no comercial: el modelo base NLLB-200 es CC-BY-NC 4.0 y el corpus de ajuste es CC BY-NC-SA 3.0; el uso comercial requiere evaluacion legal y probablemente no esta permitido sin licencias adicionales.
- La licencia `other` con nombre `nllb-and-corpus-derived-terms` obliga a cumplir ambas condiciones upstream simultaneamente, incluida la clausula share-alike del corpus.
- Direccion de traduccion unica: la card describe el modelo como arn a es; no se documenta el rendimiento en la direccion inversa.
- Riesgo de alucinacion y de traducciones fluentes pero incorrectas, especialmente en terminologia especializada o en variedades dialectales del mapudungun no representadas en el corpus de entrenamiento.
- Sesgos derivados del corpus Duan et al.: la composicion del corpus condiciona el vocabulario, el registro y la variedad dialectal cubiertos.
- Dependencia del preprocesado: el helper `inference.py` aplica un preprocesado especifico de mapudungun y elimina marcadores `@@`; usar el modelo sin ese pipeline puede degradar la calidad.
- Sensibilidad al hardware en decodificacion greedy fp16: se observo una divergencia del ~2% de lineas entre H200 y A100, lo que afecta a la reproducibilidad exacta de resultados.
- Requiere Transformers 4.x; no se documentan versiones minimas ni compatibilidad con otras librerias.
- No hay datos publicados sobre robustez ante entradas largas, ruido ortografico o mezcla de codigos.
- El checkpoint se describe como "reconstructed release run", lo que implica que no es el artefacto original del paper sino una reconstruccion verificada.

## Enlaces

- Hugging Face: https://huggingface.co/byumatrixlab/mapudungun-nllb-600M-arn-es-unigram-lm
- Modelo base: https://huggingface.co/facebook/nllb-200-distilled-600M
- Paper asociado: Thompson, I. M., Rogers, B. M. A., Ringger, E. K. (2026). "Bringing Mapudungun into the Modern MT Ecosystem: Morphology-Aware Tokenization for NLLB-200 Fine-Tuning". Proceedings of the Sixth Workshop on NLP for Indigenous Languages of the Americas (AmericasNLP 2026). No se proporciona URL directa en la informacion disponible.
- Corpus Duan et al. (mapudungun): referenciado en la card, sin URL directa en la informacion proporcionada.
