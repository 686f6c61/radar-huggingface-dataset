# Jibby1729/Koshur-Sarvam-4B

## Resumen

Koshur-Sarvam-4B es un modelo de traduccion ingles-cachemir desarrollado por el usuario Jibby1729, obtenido mediante ajuste fino completo del modelo de texto de Sarvam-Translate 4B (a su vez un fine-tune de Gemma 3 4B). El modelo traduce de ingles a cachemir escrito en alfabeto arabe y produce deliberadamente el texto sin diacriticos; un segundo modelo independiente (Koshur-JibDiacritizer-152M) restaura despues los diacriticos en estilo IndicVoices. El sistema completo obtuvo una media de 17,66 KATHE en IN22-Conv, IN22-Gen y FLORES-200.

El ajuste se realizo sobre 108.322 pares humanos ingles-cachemir procedentes de BPCC, NLLB-Seed e IndicVoices, tras normalizacion, deduplicacion, eliminacion de solapamientos con los benchmarks y descarte de 21.504 pares derivados de SMUQamar que no superaron una auditoria de alineacion. Con 3.880.263.168 parametros (unos 3,88 mil millones) y pesos en BF16, el modelo ocupa un repositorio de 7,8 GB y esta pensado para traduccion de frases con decodificacion por haces.

Su relevancia radica en que el cachemir es un idioma de bajos recursos con escasa cobertura en sistemas de traduccion automatica, y este proyecto publica tanto los datos de entrenamiento como el pipeline completo (traductor + restaurador de diacriticos) con resultados medidos en benchmarks publicos, lo que permite reproducir y comparar el enfoque frente a alternativas como DevKoshurSarvam y Kouter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, campo `gemma3_text`) |
| Parametros totales | 3.880.263.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) y cachemir (ks) |
| Licencia | GPL-3.0 y terminos de uso de Gemma (gpl-3.0-and-gemma-terms) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El traductor se construye sobre el modelo de texto de Sarvam-Translate 4B (revision `e0a7a6bc`), un fine-tune de Gemma 3 4B, y emplea la plantilla de chat del modelo con un mensaje de sistema ("Translate the text below to Kashmiri."). Se ajusto completamente sobre pares humanos a los que se habia eliminado los diacriticos del lado cachemir: 97.933 pares del seed humano actualizado de BPCC (`bpcc-seed-latest/kas_Arab.tsv`), 6.117 de NLLB-Seed via BPCC (`nllb_seed/kas_Arab.tsv`) y 4.272 de BPCC-H-Daily (`daily/kas_Arab.tsv`). El objetivo es entropia cruzada sobre los tokens de respuesta con label smoothing de 0,1, optimizador AdamW (0,9, 0,95) sin weight decay, tasa de aprendizaje maxima de 1e-5 con 100 actualizaciones de calentamiento y decaimiento coseno hasta el 10 % del pico, y lotes de 16.384 tokens durante 1.030 actualizaciones (aproximadamente 2 epocas). La seleccion del punto de control se hizo por mejor BLEU sin diacriticos en un conjunto de desarrollo de 1.997 filas. No se menciona RLHF ni DPO.

El restaurador (publicado por separado, Koshur-JibDiacritizer-152M) es un Transformer bidireccional a nivel de caracter de 12 capas, anchura 1.024 y 16 cabezas, con 152,5 millones de parametros. Predice para cada letra cachemir una de 42 clases (sin marca o una de las 41 combinaciones de marcas vistas al menos 20 veces), y solo lee texto cachemir. Se entreno sobre 106.697 lineas cachemir del corpus del traductor y 137.606 transcripciones de IndicVoices, con tecnologia de ruido (en la mitad de los ejemplos se borra el 5 % de las palabras y se reemplaza el 15 %) para imitar errores de traduccion, y con una etiqueta de estilo por fuente cuyo valor por defecto en inferencia es `voices`. El pipeline final de decodificacion usa cuatro haces, penalizacion de longitud 0,7 y hasta 512 tokens nuevos, y comprueba que al eliminar las marcas del restaurador se recupera exactamente el borrador original, de modo que el BLEU sin diacriticos depende solo del traductor.

## Capacidades

- Traduccion de texto de ingles a cachemir (alfabeto arabe) con decodificacion por haces de 4 y penalizacion de longitud de 0,7.
- Generacion de texto en formato borrador sin diacriticos, pensada para ser procesada por la etapa de restauracion.
- Integracion con la plantilla de chat heredada de Gemma 3 (`apply_chat_template`, roles system/user).
- Restauracion de diacriticos opcional mediante el modelo complementario Koshur-JibDiacritizer-152M, con comprobacion de consistencia (el borrador sin marcas debe coincidir).
- Procesamiento por lotes: la model card indica rellenar por la izquierda las entradas del traductor.
- No se mencionan capacidades de tool calling, agentes, razonamiento matemático, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentos administrativos y legales: el traductor convierte frases en ingles a cachemir y el restaurador aplica la ortografia con diacriticos en estilo IndicVoices, util para entidades publicas que necesitan versiones en cachemir de normas y formularios.
- Localizacion de interfaces y product descriptions: con decodificacion determinista (sin muestreo) y 4 haces, el modelo permite traducir cadenas de UI en lotes rellenados por la izquierda con resultados repetibles.
- Subtitulado y transcripcion de contenido audiovisual: al estar entrenado parcialmente con datos de IndicVoices y NLLB-Seed, el sistema se ajusta a registros coloquiales y transcripciones de habla, lo que encaja con subtitulos de videos en ingles.
- Traduccion de corpus de investigacion: la salida sin diacriticos del traductor puede emplearse para evaluacion de BLEU sin marcas, mientras que el restaurador genera texto normalizado para analisis linguistico.
- Generacion de contenido educativo: articulos, guiones y preguntas de examen en ingles pueden traducirse a cachemir para materiales de ensenanza, con la ventaja de que el restaurador mantiene la coherencia ortografica.
- Integracion en una pipeline de traduccion extensible: el traductor se carga como `AutoModelForCausalLM` en transformers y se puede servir con vLLM o TGI; el restaurador corre incluso en CPU, lo que facilita despliegues hibridos.

## Benchmarks y rendimiento

Segun la model card, el sistema BF16 completo obtiene una media de **17,66 KATHE** en la evaluacion original sobre IN22-Conv, IN22-Gen y FLORES-200. La model card menciona una "tabla actualizada" en el README que compara con DevKoshurSarvam y Kouter, pero los valores concretos de esa tabla no aparecen en la informacion proporcionada.

| Metrica | Valor |
|---|---|
| Media KATHE (IN22-Conv, IN22-Gen, FLORES-200) | 17,66 |
| Desglose por conjunto (IN22-Conv / IN22-Gen / FLORES-200) | no disponible |
| BLEU, chrF y otras metricas | no disponible |
| Comparacion numerica con DevKoshurSarvam y Kouter | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 16 GB en bfloat16 segun la model card; en cuantizacion de 8 bits rondaria los 4 GB y en 4 bits los 2 a 3 GB (estimacion orientativa, no publicada).
- GPU recomendadas: cualquier GPU con 16 GB o mas en BF16 (A100 40/80 GB, H100, L40S, RTX 4090, RTX 6000 Ada). El restaurador de 152,5 M de parametros puede ejecutarse en CPU.
- Tarjeta de consumo: cabe en RTX 4090 (24 GB) en BF16 y en RTX 3080/3090 (10-24 GB) si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `num_beams=4`, `length_penalty=0.7`, `early_stopping=True`, `do_sample=False`, `max_new_tokens=512` y `eos_token_id` compuesto por `<end_of_turn>` y el EOS del tokenizador. Para servicio, vLLM, TGI o llama.cpp si se convierten los pesos a GGUF (no se menciona conversion oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koshur-Sarvam-4B | Sarvam-Translate 4B (Gemma 3 4B) | 3,88 mil millones | Traduccion EN-KS sin diacriticos + restaurador externo | GPL-3.0 y terminos de Gemma | Hugging Face (Jibby1729) |
| DevKoshurSarvam | no disponible | no disponible | Traduccion EN-KS | no disponible | Hugging Face (Jibby1729) |
| Kouter | no disponible | no disponible | Traduccion EN-KS | no disponible | Hugging Face (Kashlab) |
| Sarvam-Translate 4B | Gemma 3 4B | ~4 mil millones | Traduccion multilingue indico | no disponible | Hugging Face (sarvamai) |

## Limitaciones y advertencias

- El traductor solo produce cachemir sin diacriticos; para texto con diacriticos es obligatorio usar el restaurador complementario, que puede introducir marcas incorrectas aunque no puede alterar letras ni palabras.
- La evaluacion se limita a tres conjuntos (IN22-Conv, IN22-Gen, FLORES-200) y a la metrica KATHE; no hay BLEU ni chrF publicados en la informacion disponible.
- El modelo esta entrenado solo para ingles a cachemir; no se contempla la direccion inversa ni otros idiomas.
- La longitud de contexto no esta publicada; las salidas se limitan a 512 tokens nuevos y la model card no describe manejo de documentos largos.
- Riesgo de alucinacion en nombres propios, terminologia tecnica y entidades culturales no presentes en los 108.322 pares de entrenamiento; conviene revisar manualmente la salida en dominios especializados.
- La licencia combina GPL-3.0 con los terminos de uso de Gemma: cualquier uso comercial debe cumplir ambas condiciones, y la GPL puede imponer obligaciones de copyleft al distribuir el modelo o derivados.
- El restaurador se entreno con datos de IndicVoices; su estilo por defecto (`voices`) puede no coincidir con la ortografia esperada en otros dominios.
- El repositorio tiene solo 46 descargas y 0 likes en el momento de la ficha, por lo que el ecosistema de soporte y validacion externa es muy reducido.
- Se descartaron los pares derivados de SMUQamar por fallos en la auditoria de alineacion, lo que reduce la cobertura de ciertos registros del cachemir.

## Enlaces

- Repositorio del traductor: https://huggingface.co/Jibby1729/Koshur-Sarvam-4B
- Restaurador de diacriticos: https://huggingface.co/Jibby1729/Koshur-JibDiacritizer-152M
- Modelo base: https://huggingface.co/sarvamai/sarvam-translate
- Comparativa DevKoshurSarvam: https://huggingface.co/Jibby1729/DevKoshurSarvam
- Comparativa Kouter: https://huggingface.co/Kashlab/kouter_ks_en_trans
- Dataset BPCC: https://huggingface.co/datasets/ai4bharat/BPCC
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- NLLB-Seed: https://github.com/facebookresearch/flores/tree/main/nllb_seed
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
