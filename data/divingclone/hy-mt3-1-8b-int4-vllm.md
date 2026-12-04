# divingclone/Hy-MT3-1.8B-INT4-vLLM

## Resumen

Hy-MT3-1.8B-INT4-vLLM es una cuantizacion de 4 bits del modelo de traduccion Tencent Hy-MT3-1.8B, publicada por el usuario independiente divingclone como parte del proyecto Translocal. No se trata de un modelo nuevo, sino de un checkpoint calibrado en formato compressed-tensors (GPTQ INT4 W4A16, grupo simetrico de tamano 128) pensado para ejecutarse en vLLM, con compatibilidad prioritaria para GPUs RTX 30/40 mediante el kernel Marlin y uso secundario en RTX 50. El objetivo es reducir el peso del modelo a aproximadamente 1,3 GB de checkpoint para facilitar su despliegue en hardware de consumo.

El modelo base es un transformer denso de la familia Hunyuan (arquitectura `hunyuan_v1_dense`) con 1.791.080.448 parametros reales segun los safetensors, especializado en traduccion automatica. La cuantizacion conserva los pesos de embedding y output head (tied) en BF16, y el proyecto usa por defecto una cache KV INT8 por token/cabeza, que es un ajuste de runtime independiente del checkpoint.

Su relevancia practica es doble: por un lado demuestra un flujo de cuantizacion reproducible con hashes de calibracion y verificacion SHA-256 de cada fichero; por otro, permite ejecutar un traductor de 1,8B parametros en GPUs de consumo con vLLM en Windows, un escenario historicamente mal cubierto. La ficha se basa unicamente en la informacion publicada en el repositorio; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `hunyuan_v1_dense` |
| Parametros totales | 1.791.080.448 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 W4A16 (grupo simetrico 128, Marlin); variante NVFP4 W4A4 en repositorio separado; embeddings/output head en BF16; KV cache INT8 por defecto en runtime |
| Idiomas soportados | no disponible (calibracion con pares en/zh de OPUS-100) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors); no es GGUF |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `tencent/Hy-MT3-1.8B`, revision `79e9c301609d6a4009fbb110922dca379dfe1e9a`, un transformer denso de la familia Hunyuan orientado a traduccion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset original ni si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Tencent y no estan incluidos en la informacion proporcionada.

La innovacion tecnica de esta publicacion esta en el proceso de cuantizacion: se aplico GPTQ INT4 con grupo simetrico de 128 sobre pesos W4A16, manteniendo embeddings y output head (tied) en BF16. La calibracion uso 256 ejemplos de traduccion en/zh de OPUS-100, disjuntos del conjunto de evaluacion de otros 256 ejemplos. El repositorio incluye `checksums.json` con hashes SHA-256 de cada fichero y `quantization.json` con versiones de cuantizacion, hashes de calibracion y hashes de pesos de entrada y salida, lo que permite auditar la reproducibilidad. Existe una variante paralela NVFP4 W4A4 con CUTLASS orientada a RTX 50.

## Capacidades

- Traduccion automatica entre idiomas, con calibracion verificada en el par ingles-chino.
- Generacion de texto condicionada por plantilla de chat (el repositorio incluye tokenizer y chat template).
- Inferencia en vLLM mediante el plugin nativo Hunyuan del proyecto Translocal.
- Compatibilidad con cache KV INT8 por token/cabeza como ajuste de runtime.
- Ejecucion en GPUs de consumo de las familias RTX 30, RTX 40 y RTX 50 (esta ultima validada explicitamente en RTX 5090).
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el checkpoint de 1,3 GB puede cargarse en vLLM y procesar lotes de ficheros Markdown o cadenas de recursos en ingles y chino, integrándose como paso de un flujo de localizacion automatizado.
- Servicio de traduccion en estaciones de trabajo con GPU de consumo: al caber en GPUs RTX 30/40 con Marlin, permite montar un endpoint de traduccion local sin depender de la nube, util para equipos con requisitos de privacidad.
- Localizacion de interfaces de usuario en aplicaciones de escritorio: el modelo puede traducir cadenas cortas de recursos (JSON, YAML) por lotes, con la ventaja de que el checkpoint y el runtime vLLM se ejecutan en Windows nativo.
- Pre-traduccion asistida para revisores humanos: generar borradores de traduccion en/zh que un linguista post-edita, reduciendo el coste frente a traducir desde cero.
- Traduccion de contenido de soporte y atencion al cliente: procesar tickets o conversaciones en ingles y chino para generar respuestas o resumenes traducidos, siempre con revision humana dada la ausencia de datos de calidad por idioma.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint junto con la variante NVFP4 y el modelo BF16 original para medir el impacto de la cuantizacion en la similitud de salida (chrF++ 85,89 frente al profesor BF16 en el conjunto de evaluacion).
- Investigacion en eficiencia de inferencia: servir de base para experimentos de latencia y throughput en vLLM con cache KV INT8, comparando kernels Marlin y CUTLASS en distintas generaciones de GPU.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| chrF++ (similitud con salida BF16 greedy) | 85,89 | INT4 W4A16 + KV INT8, 256 ejemplos OPUS-100 en/zh |
| chrF++ (similitud con salida BF16 greedy) | 80,88 | NVFP4 W4A4 + KV INT8, mismos 256 ejemplos |

Estos valores miden similitud con la salida del profesor BF16, no porcentaje de calidad de traduccion retenida; el propio autor advierte que multiples traducciones pueden ser validas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1.300.648.141 bytes (aproximadamente 1,3 GB); con overhead de runtime, cache KV INT8 y buffers de activacion, el consumo total sera superior, aunque no se proporciona una cifra exacta.
- GPU validadas: RTX 5090 (probada explicitamente). La compatibilidad con RTX 30/40 se basa en el soporte de arquitectura del runtime y del kernel Marlin, no en una validacion publicada.
- Cabe en GPU de consumo: si, en principio en tarjetas RTX 30/40/50 con suficiente VRAM; el umbral exacto no esta documentado.
- Despliegue: vLLM con el plugin nativo Hunyuan de Translocal; runtime validado SystemPanic/vllm-windows 0.32.0 con PyTorch 2.11.0+cu130. No es compatible con llama.cpp ni Ollama al no distribuirse en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-INT4-vLLM (este) | 1,79B | no disponible | GPTQ INT4 W4A16 + KV INT8 | Apache-2.0 | Hugging Face, vLLM |
| Hy-MT3-1.8B-NVFP4-vLLM | no disponible | no disponible | NVFP4 W4A4 | Apache-2.0 | Hugging Face, vLLM (RTX 50) |
| tencent/Hy-MT3-1.8B (base) | 1,79B | no disponible | BF16 | Apache-2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de traduccion comparables en la documentacion proporcionada, por lo que no se incluyen alternativas de terceros.

## Limitaciones y advertencias

- Es una cuantizacion no oficial: el autor indica explicitamente que no es un lanzamiento de Tencent.
- La evaluacion se limita a 256 ejemplos en/zh de OPUS-100; no hay datos de calidad para otros pares de idiomas ni para dominios especializados.
- chrF++ 85,89 mide similitud con la salida BF16, no calidad absoluta de traduccion; pueden existir traducciones validas distintas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en contextos largos.
- La longitud de contexto del modelo base no esta documentada en el repositorio.
- El soporte en RTX 30/40 es teorico segun la arquitectura del kernel; solo RTX 5090 ha sido probada.
- El runtime requiere un plugin y una version concreta de vLLM en Windows (SystemPanic/vllm-windows 0.32.0), lo que limita la portabilidad y puede generar problemas de mantenimiento.
- No hay ficheros GGUF, por lo que no se puede usar con llama.cpp, Ollama ni LM Studio.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a `MODEL_CHANGES.md` para conocer las modificaciones aplicadas al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divingclone/Hy-MT3-1.8B-INT4-vLLM
- Variante NVFP4 W4A4: https://huggingface.co/divingclone/Hy-MT3-1.8B-NVFP4-vLLM
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Proyecto Translocal: https://github.com/divingclone/Translocal
- Runtime vLLM para Windows: https://github.com/SystemPanic/vllm-windows
