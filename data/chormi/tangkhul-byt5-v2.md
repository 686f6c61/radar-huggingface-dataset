# chormi/tangkhul-byt5-v2

## Resumen

`chormi/tangkhul-byt5-v2` es un modelo de traduccion automatica neuronal especializado en la direccion tangkhul (codigo ISO 639-3 `nmf`) a ingles, desarrollado por el usuario `chormi` y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) de `google/byt5-base`, un transformer encoder-decoder basado en tokens de bytes que elimina la dependencia de un tokenizador subword y resulta adecuado para lenguas de bajos recursos con ortografias poco estandarizadas.

El modelo corresponde a la "Stage-1 v2" del entrenamiento: 20 epocas sobre `google/byt5-base` con un sobremuestreo de 2x de datos no biblicos y normalizacion Unicode NFC mas normalizacion de puntuacion. Con 581.653.248 parametros y un tamano de repositorio de 2,3 GB en formato safetensors, el checkpoint seleccionado como mejor modelo se alcanzo en la epoca 15 (paso global 20985), con una perdida de validacion de 1,3531, chrF++ de 47,833 y SacreBLEU de 27,4574.

Su relevancia radica en que el tangkhul es una lengua sino-tibetana hablada principalmente en Manipur (India) con recursos digitales muy limitados. Un modelo especializado con metricas publicadas y entrenamiento reproducible cubre un hueco que los modelos multilingues generales no atienden bien, y ofrece una base para pipelines de traduccion, documentacion linguistica o preservacion cultural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, tokens de bytes) |
| Parametros totales | 581.653.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ByT5-base soporta hasta 1024 tokens de bytes en la configuracion original; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nmf (tangkhul), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `google/byt5-base`, un transformer encoder-decoder que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Esta eleccion es especialmente adecuada para el tangkhul, ya que evita problemas de cobertura del vocabulario y permite representar cualquier caracter o secuencia Unicode sin tokens desconocidos.

El entrenamiento consistio en 20 epocas de ajuste fino con un factor de sobremuestreo de 2x sobre datos no biblicos, aplicando normalizacion Unicode NFC y normalizacion de puntuacion. El mejor checkpoint se selecciono en la epoca 15 (paso global 20985) con `val_loss` de 1,3531, `val_chrf_pp` de 47,833 y `val_sacrebleu` de 27,4574. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Traduccion de tangkhul (`nmf`) a ingles (`en`) en un unico sentido.
- Generacion de texto condicionada a la secuencia de entrada en formato texto a texto.
- Manejo de texto Unicode arbitrario gracias a la tokenizacion por bytes de ByT5.
- Normalizacion de puntuacion y Unicode NFC aplicada durante el entrenamiento.
- No se ha documentado soporte de tool calling, function calling, agentes, modo thinking, vision ni audio.
- Capacidad multilingue limitada a los dos idiomas indicados (`nmf` y `en`).

## Casos de uso

- Traduccion de documentacion linguistica y materiales educativos del tangkhul al ingles: el modelo puede traducir frases y parrafos para facilitar el acceso de investigadores y administraciones a contenidos en tangkhul.
- Preservacion cultural y digitalizacion de corpus: integrado en pipelines de procesamiento de textos historicos o comunitarios en tangkhul, permite generar versiones en ingles para archivo y consulta.
- Atencion ciudadana y servicios publicos en zonas de Manipur: traduccion de formularios, avisos o consultas de tangkhul a ingles para su tramitacion por personal que no domina la lengua.
- Investigacion en traduccion de lenguas de bajos recursos: sirve como linea base reproducible (con metricas chrF++ y SacreBLEU publicadas) para comparar tecnicas de aumento de datos o normalizacion.
- Desarrollo de aplicaciones moviles o web de traduccion tangkhul-ingles: el tamano de 581 M de parametros permite desplegarlo en servidores modestos o incluso en GPUs de consumo con cuantizacion.
- Generacion de subtitulos o transcripciones traducidas: a partir de texto tangkhul transcrito, el modelo produce la version en ingles para publicacion en plataformas de video o archivos.
- Evaluacion de calidad de traduccion automatica: el checkpoint puede emplearse como sistema de referencia en estudios comparativos frente a modelos multilingues genericos.

## Benchmarks y rendimiento

| Metrica | Valor | Checkpoint |
|---|---|---|
| chrF++ (validacion) | 47,833 | Epoca 15, paso 20985 |
| SacreBLEU (validacion) | 27,4574 | Epoca 15, paso 20985 |
| Val loss | 1,3531 | Epoca 15, paso 20985 |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K) en la informacion disponible, ni comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 2,3 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; NVIDIA T4, RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo T5/ByT5 estandar en safetensors, es compatible con Hugging Face `transformers`, `vLLM` (con soporte encoder-decoder), `TGI` y `llama.cpp` mediante conversion a GGUF (no confirmado en la model card).
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 581 M de parametros, la inferencia en GPU moderna es del orden de decenas de milisegundos por frase corta, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chormi/tangkhul-byt5-v2` | 581 M | no disponible | nmf, en | Apache 2.0 | Hugging Face |
| `google/byt5-base` (base sin ajustar) | 581 M | hasta 1024 tokens de bytes | multilingue (bytes) | Apache 2.0 | Hugging Face |
| `facebook/nllb-200-distilled-600M` | 600 M | 1024 tokens | 200 idiomas (incluye varias lenguas sino-tibetanas, cobertura de nmf no confirmada) | CC-BY-NC 4.0 | Hugging Face |
| `google/mt5-base` | 580 M | 512 tokens | multilingue (no incluye nmf de forma fiable) | Apache 2.0 | Hugging Face |

La comparativa se basa en caracteristicas publicas de los modelos base; no se dispone de evaluaciones cruzadas en tangkhul en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo traduce en la direccion tangkhul a ingles; no se ha documentado soporte para la direccion inversa.
- El entrenamiento se realizo con datos limitados y un sobremuestreo de 2x de datos no biblicos, lo que puede introducir sesgos hacia el dominio biblico o hacia las fuentes utilizadas.
- Riesgo de alucinacion en frases fuera del dominio de entrenamiento o con ortografia no normalizada; se recomienda aplicar normalizacion Unicode NFC en la entrada.
- La cobertura linguistica se limita a `nmf` y `en`; no se garantiza un rendimiento adecuado en variantes dialectales del tangkhul.
- No hay informacion sobre el tamano del dataset de entrenamiento ni sobre la evaluacion en conjuntos de test independientes, por lo que las metricas de validacion pueden no reflejar el rendimiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la calidad ni sobre los derechos de los datos de entrenamiento subyacentes.
- No se han documentado mecanismos de seguridad, filtrado de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chormi/tangkhul-byt5-v2
- Modelo base: https://huggingface.co/google/byt5-base
