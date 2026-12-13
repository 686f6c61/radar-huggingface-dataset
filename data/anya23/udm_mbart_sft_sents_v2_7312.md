# Anya23/udm_mbart_sft_sents_v2_7312

## Resumen

Anya23/udm_mbart_sft_sents_v2_7312 es un adaptador LoRA publicado en Hugging Face por el usuario Anya23, entrenado mediante ajuste fino supervisado (SFT) sobre el modelo base facebook/mbart-large-50-many-to-many-mmt. El nombre del repositorio sugiere un ajuste orientado a traduccion a nivel de frase (sents) para el idioma udm (udmurto), aunque la model card no lo confirma de forma explicita. No se trata de un modelo independiente, sino de un conjunto de pesos PEFT que debe cargarse junto con el modelo base de Meta AI para funcionar.

El modelo base, mBART-50 many-to-many, es un transformer encoder-decoder multilingue con aproximadamente 610 millones de parametros, preentrenado con denoising sobre 50 idiomas y afinado para traduccion many-to-many. El adaptador ocupa unos 0,1 GB, lo que es coherente con un rango LoRA de baja dimension sobre ese backbone.

La relevancia de esta ficha es limitada: el repositorio no incluye pipeline declarado, licencia, idiomas, hiperparametros ni resultados de evaluacion. Cualquier uso en produccion requiere validacion independiente. Se documenta aqui como referencia tecnica de un adaptador de bajo perfil y escasa documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) con adaptador LoRA/PEFT |
| Parametros totales | no disponible (modelo base: aproximadamente 610 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo base: 1024 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite fp32, fp16, bf16 e int8/int4 via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base cubre 50 idiomas, incluido el udmurto segun el nombre del repo) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre mBART-50, un transformer encoder-decoder con atencion multi-cabeza estandar, positional embeddings sinusoidales y normalizacion post-LN. mBART-50 fue preentrenado con un objetivo de denoising multilingue sobre corpus de 50 idiomas y posteriormente afinado para traduccion many-to-many. El adaptador LoRA congela los pesos del base e inserta matrices de bajo rango en las proyecciones de atencion y feed-forward, lo que reduce drasticamente el numero de parametros entrenables.

No hay informacion publicada sobre el dataset de entrenamiento, el numero de tokens, la composicion del corpus, el rango LoRA, la tasa de aprendizaje ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "sft" del nombre indica ajuste fino supervisado, y "sents" apunta a entrenamiento a nivel de frase, pero son inferencias a partir del nombre del repositorio, no datos confirmados. La model card es una plantilla sin rellenar.

## Capacidades

- Traduccion automatica multilingue heredada del modelo base mBART-50 (50 idiomas), presumiblemente especializada en udmurto segun el identificador del repositorio.
- Generacion de texto condicionada al encoder, propia de un modelo seq2seq.
- Procesamiento a nivel de frase (si el sufijo "sents" refleja el dominio de entrenamiento).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no verificadas en este adaptador; dependen del modelo base.

## Casos de uso

- Traduccion de frases sueltas udmurto-espanol o udmurto-ingles: el adaptador, si el entrenamiento fue el sugerido por el nombre, se usaria como capa de traduccion en un pipeline seq2seq con el token de idioma adecuado.
- Normalizacion de corpus paralelos: aplicar el modelo para generar traducciones de referencia en la construccion de datasets bilingues de lenguas minoritarias.
- Preprocesamiento en sistemas de recuperacion de informacion multilingue: traducir consultas en udmurto a un idioma mayoritario antes de indexar.
- Investigacion en lenguas de bajos recursos: servir como punto de partida para experimentos de adaptacion LoRA en familias uralicas.
- Evaluacion comparativa de adaptadores PEFT: usar el checkpoint como baseline en estudios sobre eficiencia de ajuste fino.
- Prototipado de subtitulado o localizacion de contenidos para comunidades udmurtas, siempre con revision humana dada la falta de metricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo ocupa unos 0,1 GB, pero requiere cargar mBART-50 (aproximadamente 610 M de parametros). En fp32, unos 2,5 GB; en fp16/bf16, unos 1,3 GB; en int8, en torno a 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamano y solo se justifican por throughput por lotes.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI no soportan de forma nativa la combinacion encoder-decoder + PEFT en todas sus versiones, por lo que conviene verificar compatibilidad; llama.cpp y Ollama no soportan mBART de forma estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anya23/udm_mbart_sft_sents_v2_7312 | no disponible (base aproximadamente 610 M) | no disponible | no disponible | Hugging Face, 0 descargas |
| facebook/mbart-large-50-many-to-many-mmt | aproximadamente 610 M | 1024 tokens | MIT (modelo base) | Hugging Face, ampliamente usado |
| Helsinki-NLP/opus-mt-mul-en | aproximadamente 77 M por par | 512 tokens | CC-BY 4.0 | Hugging Face, muy extendido |
| facebook/nllb-200-distilled-600M | aproximadamente 600 M | 1024 tokens | CC-BY-NC 4.0 | Hugging Face, 200 idiomas |

La comparacion con el modelo base es la mas directa: el adaptador anade especializacion pero carece de la documentacion y la licencia clara del original. Frente a Opus-MT y NLLB, la diferencia principal es la cobertura idiomatica y el regimen de licencia, no verificables en este repositorio.

## Limitaciones y advertencias

- La model card es una plantilla sin contenido: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo elevado de alucinacion y de traducciones incorrectas sin metricas de validacion (BLEU, chrF, COMET) publicadas.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o verificar la licencia del modelo base.
- El adaptador depende del tokenizador y de los tokens de idioma de mBART-50; un uso incorrecto del prefijo de idioma degrada la salida.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por la comunidad.
- El contexto maximo heredado del base es de 1024 tokens, insuficiente para documentos largos.
- El rendimiento en udmurto no esta confirmado; el nombre del repositorio es la unica pista.
- Fecha de creacion futura (2026-12-12) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Anya23/udm_mbart_sft_sents_v2_7312
- Modelo base: https://huggingface.co/facebook/mbart-large-50-many-to-many-mmt
- Paper de mBART-50 (Liu et al., 2020): https://arxiv.org/abs/2008.00401
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Paper de referencia sobre impacto ambiental citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
