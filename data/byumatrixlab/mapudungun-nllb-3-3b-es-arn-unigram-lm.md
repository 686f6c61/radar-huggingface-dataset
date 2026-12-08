# byumatrixlab/mapudungun-nllb-3.3B-es-arn-unigram-lm

## Resumen

El modelo `mapudungun-nllb-3.3B-es-arn-unigram-lm` es un ajuste fino de `facebook/nllb-200-3.3B` especializado en traduccion automatica del castellano al mapudungun (codigo ISO `arn`), una lengua indigena de Chile y Argentina con recursos digitales muy limitados. Lo desarrolla el grupo byumatrixlab y se enmarca en el trabajo presentado en AmericasNLP 2026 sobre tokenizacion sensible a la morfologia para el ajuste de NLLB-200 en lenguas de bajos recursos.

La contribucion tecnica central es la incorporacion de un modelo de lenguaje unigram (SentencePiece UnigramLM) entrenado exclusivamente sobre corpus mapudungun como condicion de preprocesado, lo que permite segmentar las palabras aglutinantes del mapudungun en subtokens coherentes con su morfologia antes de la traduccion. Segun la model card, esta condicion alcanza un chrF++ medio a nivel de frase de 42,30 en la direccion castellano-mapudungun, un resultado medido sobre 9.382 predicciones de test archivadas.

El checkpoint tiene 3.344.861.184 parametros (3,3B) y un repositorio de 13,4 GB en safetensors. Su relevancia actual radica en que demuestra que un ajuste fino quirurgico sobre un modelo multilingue masivo, combinado con preprocesado linguisticamente informado, puede producir traducciones utilizables en una lengua con practicamente nula presencia en los corpus de entrenamiento originales. La licencia es restrictiva (no comercial, derivada de NLLB-200 y del corpus Duan et al.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (m2m_100 / NLLB-200) |
| Parametros totales | 3.344.861.184 (3,3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF oficial) |
| Idiomas soportados | castellano (`es`) y mapudungun (`arn`) |
| Licencia | `other` (nllb-and-corpus-derived-terms): CC-BY-NC 4.0 del modelo base y CC BY-NC-SA 3.0 del corpus de ajuste |
| Formato de pesos | safetensors |
| Modelo base | facebook/nllb-200-3.3B |
| Direccion de traduccion | castellano a mapudungun (`es` a `arn`) |
| Metrica reportada | chrF++ medio a nivel de frase: 42,30 |
| Tamano del repositorio | 13,4 GB |
| Descargas / likes | 51 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de NLLB-200 en su variante de 3,3B parametros: un transformer encoder-decoder con atencion multi-cabeza estandar y embeddings multilingues compartidos, disenado originalmente para traduccion entre 200 lenguas. El ajuste fino conserva esa topologia y solo modifica los pesos mediante entrenamiento supervisado sobre pares castellano-mapudungun derivados del corpus de Duan et al.

La innovacion del trabajo no reside en la arquitectura sino en el pipeline de datos: se entrena un SentencePiece UnigramLM unicamente con texto mapudungun y se usa como condicion de preprocesado, de modo que la segmentacion de entrada respeta la estructura morfologica aglutinante de la lengua. La model card indica que el checkpoint es una "reconstructed release run" y que la verificacion de la release reprodujo exactamente las 9.382 predicciones de test archivadas del checkpoint original sobre una NVIDIA H200. Se advierte de un efecto de hardware: en una A100, la decodificacion greedy en fp16 difiere de esas predicciones en aproximadamente un 2 % de las lineas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica unidireccional de castellano a mapudungun.
- Preprocesado especifico de mapudungun integrado en el script de inferencia (`inference.py`), que aplica la condicion UnigramLM y elimina los marcadores de continuacion `@@` de la salida.
- Manejo de morfologia aglutinante mediante tokenizacion informada linguisticamente.
- Traduccion a nivel de frase con calidad medida mediante chrF++.
- Compatibilidad con la libreria Transformers 4.x.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de documentacion administrativa al mapudungun: el modelo puede traducir textos institucionales castellano-mapudungun para servicios publicos en Chile, aprovechando el preprocesado morfologico que mejora la coherencia de las palabras aglutinantes.
- Localizacion de contenido educativo bilingue: util para generar materiales escolares en comunidades mapuche, traduciendo frases del castellano y revisando la salida con hablantes nativos.
- Preservacion y difusion linguistica: permite producir versiones en mapudungun de articulos divulgativos o noticias, ampliando la presencia digital de la lengua.
- Subtitulado y traduccion de material audiovisual de baja complejidad: traduccion frase a frase de guiones o subtitulos para archivos comunitarios.
- Herramientas de asistencia a traductores: el modelo actua como primer borrador que un revisor humano pule, reduciendo el esfuerzo inicial en pares de frases cortas.
- Investigacion en traduccion de bajos recursos: sirve como linea base reproducible para experimentos de tokenizacion morfologica en otras lenguas indigenas, dado que la release verifica predicciones exactas sobre H200.
- Traduccion de mensajes y comunicaciones comunitarias: por ejemplo, avisos de salud o convocatorias, siempre con supervision humana por las limitaciones de calidad.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| chrF++ medio a nivel de frase | 42,30 | es a arn, condicion UnigramLM, tamano 3.3B |
| Predicciones de test archivadas | 9.382 | verificadas exactamente en NVIDIA H200 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7 GB solo para pesos (3,3B parametros), mas memoria para activaciones y cache; en la practica se recomienda al menos 10-12 GB.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: NVIDIA H200 (hardware de referencia de la release), A100, y en general GPU con al menos 12-16 GB de VRAM.
- Cabe en GPU de consumo como RTX 3090 o RTX 4090 en fp16, y en GPUs de 8-12 GB si se aplica cuantizacion manual.
- Opciones de despliegue: Transformers 4.x con el script `inference.py` del repositorio; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mapudungun-nllb-3.3B-es-arn-unigram-lm | 3,3B | no disponible | Ajuste fino NLLB + UnigramLM morfologico | No comercial (CC-BY-NC 4.0 + CC BY-NC-SA 3.0) | Hugging Face, 51 descargas |
| facebook/nllb-200-3.3B | 3,3B | no disponible | Traduccion multilingue 200 lenguas | CC-BY-NC 4.0 | Hugging Face, ampliamente usado |
| NLLB-200 distilled 1.3B | 1,3B | no disponible | Version destilada multilingue | CC-BY-NC 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada; la unica cifra publicada para el modelo descrito es chrF++ 42,30 en es a arn.

## Limitaciones y advertencias

- Direccion unica: solo traduce de castellano a mapudungun; no se documenta la direccion inversa.
- Licencia no comercial: el modelo base NLLB-200 es CC-BY-NC 4.0 y el corpus de ajuste es CC BY-NC-SA 3.0, por lo que el uso comercial esta restringido y sujeto a ambas obligaciones.
- Riesgo de alucinacion y errores de traduccion en terminos especializados o neologismos, dado el tamano limitado del corpus de ajuste.
- Dependencia de hardware: la decodificacion fp16 puede diferir en aproximadamente un 2 % de las lineas entre una H200 y una A100, lo que afecta a la reproducibilidad exacta.
- Requiere el pipeline de preprocesado especifico del repositorio (`inference.py`); usar el modelo sin el puede degradar la calidad.
- Cobertura limitada a dos idiomas y sin capacidades de vision, audio, tool calling ni agentes.
- Sesgos potenciales derivados del corpus Duan et al. y del sesgo multilingue original de NLLB-200; no se documentan evaluaciones de sesgo en la model card.
- Contexto maximo no especificado, lo que complica planificar el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byumatrixlab/mapudungun-nllb-3.3B-es-arn-unigram-lm
- Modelo base: https://huggingface.co/facebook/nllb-200-3.3B
- Paper de referencia: Thompson, Rogers y Ringger, "Bringing Mapudungun into the Modern MT Ecosystem: Morphology-Aware Tokenization for NLLB-200 Fine-Tuning", AmericasNLP 2026 (sin URL directa en la informacion disponible).
- No se han encontrado en la informacion proporcionada enlaces adicionales a repositorios, demos o blogs.
