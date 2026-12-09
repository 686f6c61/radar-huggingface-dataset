# ghanaopenai/nkrane-mt-nllb-1.3b-en2tw

## Resumen

Nkrane-MT NLLB-200 1.3B (`nkrane-mt-nllb-1.3b-en2tw`) es un modelo de traduccion automatica ingles → twi asante (akan) desarrollado por GhanaOpenAI. Se construye mediante fine-tuning del modelo multilingue `facebook/nllb-200-1.3B` de Meta (1.370.638.336 parametros) sobre el corpus paralelo Nkrane-MT, que contiene 769.594 pares de frases. El modelo forma parte de la pipeline Nkrane-MT, orientada a traduccion con preservacion de entidades mediante marcado entre corchetes en ambos lados del par de traduccion.

El modelo resuelve un problema concreto: la baja cobertura y calidad de los sistemas de traduccion genericos para lenguas africanas de bajos recursos como el twi asante, hablado por millones de personas en Ghana. Frente al modelo base NLLB-200, el fine-tuning sobre un corpus especifico de dominio y la estrategia de preservacion de entidades mejoran la fidelidad terminologica en nombres propios, toponimos e instituciones, un punto critico en traduccion de noticias y textos administrativos.

Es relevante ahora porque se publica bajo licencia CC BY-NC 4.0 junto con el corpus y la libreria de inferencia `nkrane_mt`, lo que facilita su reproduccion y evaluacion por parte de la comunidad de PLN africano. La arquitectura es un transformer seq2seq encoder-decoder clasico (familia M2M-100/NLLB), con contexto de hasta 1024 tokens en el modelo base, y se distribuye en formato safetensors para `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq encoder-decoder (NLLB-200, familia M2M-100) |
| Parametros totales | 1.370.638.336 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base NLLB-200 admite hasta 1024 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el modelo base admite cuantizacion a 8 y 4 bits mediante herramientas estandar) |
| Idiomas soportados | Ingles (`eng_Latn`) y twi asante (`twi_Latn`) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | safetensors |
| Libreria | transformers (`AutoModelForSeq2SeqLM`) |
| Tamano del repositorio | 2,8 GB |
| Precision de entrenamiento | bfloat16 + TF32 |
| Modelo base | facebook/nllb-200-1.3B |

## Arquitectura y entrenamiento

El modelo es un transformer seq2seq denso de tipo encoder-decoder, heredado de NLLB-200 1.3B, con 1.370.638.336 parametros. La tarea es traduccion condicionada por idioma mediante tokens de idioma (`eng_Latn` como origen y `twi_Latn` como destino forzado con `forced_bos_token_id`). La innovacion principal no reside en la arquitectura sino en el procedimiento de entrenamiento: fine-tuning con preservacion de entidades mediante corchetes en ambos lados del par (dual-sided bracket entity preservation), de modo que el modelo aprende a mantener entidades marcadas en la salida para su posterior sustitucion por diccionario.

El entrenamiento se realizo sobre 763.594 pares de entrenamiento del corpus `ghanaopenai/nkrane-mt-parallel-corpus-eng-twi` (769.594 pares totales), con precision bfloat16 y TF32 sobre GPU NVIDIA H200, batch de 16 por dispositivo con 2 pasos de acumulacion de gradiente (batch efectivo 32), learning rate 8e-5 con AdamW y warmup lineal, y 61.000 pasos hasta convergencia mediante early stopping. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Traduccion directa ingles → twi asante de frases y parrafos.
- Preservacion de entidades nombradas (nombres propios, toponimos, instituciones) mediante marcado entre corchetes y sustitucion posterior por diccionario.
- Traduccion por lotes de alta throughput mediante la libreria `nkrane_mt` (`translate_batch` con `batch_size="auto"`).
- Uso con tokenizador y modelo estandar de `transformers` para integracion en pipelines existentes.
- Condicionamiento explicito por par de idiomas (`src_lang` / `tgt_lang`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de noticias y comunicados institucionales: el modelo traduce frases como la del ejemplo de la model card ("The president of Ghana visited the military hospital in Accra yesterday") manteniendo toponimos y cargos, lo que lo hace adecuado para medios ghaneses que publican en ingles y twi.
- Localizacion de contenido administrativo y sanitario: la preservacion de entidades permite mantener nombres de hospitales, organismos y localidades sin traduccion erronea, critico en textos de salud publica.
- Traduccion por lotes de corpus documentales: la funcion `translate_batch` con tamano de lote automatico permite procesar volumenes grandes de parrafos en GPU, util para digitalizar archivos y memorias anuales.
- Subtitulado y doblaje de material educativo: la traduccion de frases cortas con contexto limitado encaja con la segmentacion tipica de subtitulos, y la licencia no comercial es compatible con proyectos educativos.
- Investigacion en PLN de bajos recursos: el modelo y el corpus asociado sirven como linea base reproducible para experimentos de traduccion en lenguas akan y para comparaciones con otros sistemas.
- Preservacion linguistica y herramientas comunitarias: integracion en aplicaciones de aprendizaje del twi o en asistentes de traduccion para hablantes de la diaspora, donde la fidelidad de nombres propios es especialmente valorada.
- Evaluacion comparativa de tamano de modelo: junto con la variante de 600M del proyecto, permite estudiar el compromiso entre calidad (+2,28 SacreBLEU en el 1.3B) y coste computacional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card, sobre particiones de test reservadas del corpus Nkrane-MT. Las metricas marcadas como "Substituted" corresponden a la salida final tras la sustitucion por diccionario; "Raw" a la generacion con corchetes sin postprocesar.

| Metrica | Substituted (salida final) | Raw (generacion con corchetes) |
|---|---|---|
| SacreBLEU | 33,85 | 26,48 |
| chrF2 | 55,51 | 51,78 |
| Perdida de evaluacion | 0,5815 | no disponible |

Segun la model card, el modelo de 1.3B obtiene la mejor evaluacion de todos los modelos del proyecto Nkrane-MT, con +2,28 SacreBLEU y +2,17 chrF2 sobre el modelo de 600M. Estos resultados no estan verificados de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2,8 GB solo para pesos, mas memoria de activaciones y cache; en la practica, unos 4-6 GB para lotes pequenos.
- En cuantizacion de 8 bits: alrededor de 1,5 GB de pesos; en 4 bits, alrededor de 0,8 GB.
- GPU recomendadas: NVIDIA H200 (usada en entrenamiento), A100 o H100 para throughput alto; RTX 4090, RTX 3090 y GPUs consumer con 8 GB o mas son suficientes para inferencia.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 para lotes moderados, y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: `transformers` (referencia), libreria `nkrane_mt` para inferencia por lotes, y herramientas estandar compatibles con seq2seq (por ejemplo, servidores de inferencia basados en transformers). No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (SacreBLEU en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nkrane-mt-nllb-1.3b-en2tw | 1.370.638.336 | no disponible (base: 1024 tokens) | 33,85 (substituted) en corpus Nkrane-MT | CC BY-NC 4.0 | Hugging Face |
| nkrane-mt NLLB-200 600M (variante del mismo proyecto) | no disponible | no disponible | 2,28 SacreBLEU menos que el 1.3B | no disponible | referenciado en la model card |
| facebook/nllb-200-1.3B (modelo base) | 1.300.000.000 aprox. | 1024 tokens | no disponible para en→twi en la informacion proporcionada | CC BY-NC 4.0 | Hugging Face |
| NLLB-200 3.3B (alternativa de mayor tamano de Meta) | 3.300.000.000 aprox. | 1024 tokens | no disponible para en→twi en la informacion proporcionada | CC BY-NC 4.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados comparativos del modelo base ni de otras alternativas en el mismo test set, por lo que la comparacion de rendimiento se limita a la variante de 600M del propio proyecto.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion expresa; esto excluye su integracion directa en productos de pago o servicios comerciales.
- Resultados de benchmarks no verificados de forma independiente (`verified: false`); deben tratarse como declaraciones del autor.
- El modelo solo cubre la direccion ingles → twi asante; no se documenta traduccion inversa ni otros pares de idiomas.
- El twi asante presenta variacion dialectal y ortografica; el modelo se entrena sobre un corpus concreto y puede no cubrir variantes regionales o registros informales.
- Riesgo de alucinacion y de omision de contenido en frases largas o con estructuras sintacticas no vistas en entrenamiento; la preservacion de entidades depende de que el marcado entre corchetes se aplique correctamente en la entrada.
- El corpus de entrenamiento (763.594 pares) condiciona el dominio: textos legales, tecnicos o muy especializados pueden degradar la calidad.
- No se documentan sesgos especificos, pero al derivar de NLLB-200 hereda posibles sesgos del modelo base en la representacion de entidades y genero.
- No se documenta el comportamiento con contexto muy largo; el modelo base admite hasta 1024 tokens, pero el fine-tuning se realizo sobre pares de frases, por lo que la traduccion de documentos largos requiere segmentacion.
- No se documenta soporte para tool calling ni integracion en agentes; el uso previsto es traduccion pura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghanaopenai/nkrane-mt-nllb-1.3b-en2tw
- Dataset Nkrane-MT Parallel Corpus (eng-twi): https://huggingface.co/datasets/ghanaopenai/nkrane-mt-parallel-corpus-eng-twi
- Repositorio de la pipeline Nkrane-MT: https://github.com/GhanaOpenAI/nkrane-mt
- Organizacion GhanaOpenAI en GitHub: https://github.com/GhanaOpenAI
- Modelo base NLLB-200 1.3B: https://huggingface.co/facebook/nllb-200-1.3B
