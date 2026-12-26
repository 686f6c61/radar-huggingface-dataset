# mAliAytekin/kucukdil-360m

## Resumen

kucukdil-360m es un modelo de lenguaje base de 361,8 millones de parámetros derivado de SmolLM2-360M (HuggingFaceTB) al que se le ha sustituido el tokenizador original por uno de origen turco. El tokenizador procede del modelo BİLGE de TÜBİTAK BİLGEM (byte-level BPE de unos 144k tokens, podado a 49.152 para mantener el recuento de parámetros), y los embeddings de los tokens nuevos se inicializaron mediante una mezcla ponderada por sparsemax (estilo FOCUS) a partir de los embeddings de Bilge-embedding-1B. Después se realizó un preentrenamiento continuado sobre 239,5 millones de tokens de FineWeb-2 en turco con un 10% de replay en inglés (FineWeb-Edu).

El problema que aborda es la ineficiencia de los tokenizadores occidentales sobre turco: el tokenizador de SmolLM2 requiere 3,80 tokens por palabra en turco, frente a 1,64 con el tokenizador BİLGE podado. El autor reporta mejoras en todas las métricas turcas evaluadas respecto al baseline entrenado con el mismo presupuesto de cómputo (BPB TR 1,015 frente a 1,082; TurBLiMP 0,889 frente a 0,872), a costa de un deterioro menor en inglés.

Es relevante ahora por dos motivos: demuestra que la transferencia de vocabulario y embeddings a un modelo pequeño es viable con menos de 80 minutos de entrenamiento en una única A100 80 GB, y documenta el método de forma reproducible (pesos, particiones de datos y resultados en GitHub). No es un modelo instruct-tuned ni pensado para chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (derivado de SmolLM2-360M) |
| Parametros totales | 361.821.120 |
| Longitud de contexto | 1.024 tokens (tamano de secuencia durante el preentrenamiento continuado) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | tr, en |
| Licencia | bilge-community-1.0 (otorgada como "other", derivada de BILGEM-AI/Bilge-embedding-1B) |
| Formato de pesos | safetensors (tamano del repo: 1,4 GB) |

## Arquitectura y entrenamiento

El modelo mantiene el cuerpo transformer de SmolLM2-360M sin cambios en su recuento de parámetros. El proceso de adaptación consta de tres fases. Primero, el tokenizador BİLGE (byte-level BPE, ~144k tokens) se poda a 49.152 tokens, conservando solo los merges cuyas partes y resultado sobreviven. Segundo, de los ~15.400 tokens presentes en ambos vocabularios se retienen los embeddings originales de SmolLM2; para cada token nuevo se calcula una mezcla ponderada por sparsemax de los embeddings de SmolLM2 de sus 50 tokens compartidos más próximos, midiendo la proximidad en el espacio de embeddings de entrada de Bilge-embedding-1B (inicialización al estilo FOCUS con vectores de un modelo turco en lugar de fastText). Tercero, preentrenamiento continuado con 239,5M tokens de turco (FineWeb-2) más un 10% de inglés (FineWeb-Edu), 7.309 pasos de 32 × 1.024 tokens. El cuerpo transformer se congeló durante el primer 10% de los pasos; el entrenamiento completo consumió 78 minutos en una A100 80 GB.

El tokenizador emplea `<|end_of_text|>` (id 1) como inicio de secuencia, que es el separador de documentos visto en el entrenamiento. No se debe añadir `<|begin_of_text|>` (id 0), que el modelo nunca ha visto. La model card no documenta el uso de RLHF, DPO ni ajuste por instrucciones: es un modelo estrictamente base. Existe además un checkpoint intermedio sin entrenar tras el cambio de tokenizador (`kucukdil-360m-init`) y un baseline entrenado con el tokenizador original de SmolLM2.

## Capacidades

- Generacion de texto autoregresiva en turco como lengua principal y en ingles como secundaria.
- Modelado de lenguaje base: completado de texto, puntuacion por log-probabilidad y tareas de opcion multiple evaluadas con acc_norm.
- Capacidad de razonamiento limitada a tareas de baja complejidad (TurBLiMP sintactico, HellaSwag-TR).
- No soporta tool calling ni function calling: no hay ajuste por instrucciones ni datos de tool use.
- No soporta agentes ni razonamiento multi-paso guiado.
- Multilingue muy acotado: tr y en, con el turco como foco del entrenamiento.
- No dispone de modo thinking, vision, audio ni capacidades multimodales.
- La model card no menciona plantillas de chat ni tokens especiales de turno conversacional.

## Casos de uso

- Investigacion sobre tokenizacion y transferencia de vocabulario: el modelo y sus checkpoints intermedios (`kucukdil-360m-init` y `kucukdil-360m-baseline`) sirven para reproducir el paper y medir el efecto aislado del tokenizador frente al del entrenamiento, sin reentrenar desde cero.
- Evaluacion de eficiencia de tokenizadores turcos: su coste de 1,64 tokens por palabra frente a 3,80 permite validar en la practica las ganancias de velocidad y longitud efectiva en tareas de completado de texto turco.
- Modelado de lenguaje en entornos con un solo acelerador: 78 minutos en una A100 80 GB para 239,5M tokens lo hace utilizable como punto de partida de experimentos academicos con presupuesto reducido.
- Puntuacion y validacion de textos turcos: al exponer log-probabilidades y funcionar bien en TurBLiMP (0,889), sirve para construir detectores simples de fluidez o de comparaciones gramaticales en corpus turcos.
- Prototipado de completado de texto en aplicaciones de bajo recurso: integrable mediante la libreria transformers o text-generation-inference para autocompletado de frases cortas en turco, siempre con revision humana por la baja fiabilidad factual.
- Base para ajuste fino posterior en turco: es el punto de partida natural para quien vaya a entrenar un instruct model turco de 360M, evitando el cuello de botella de un tokenizador ineficiente sobre esa lengua.
- Estudio de olvido de ingles en modelos pequenos: el 10% de replay de FineWeb-Edu y las metricas en ingles publicadas permiten analizar el compromiso bilingue en un modelo de 360M con parametros controlados.

## Benchmarks y rendimiento

Todas las puntuaciones provienen de log-probabilidades del modelo; las tareas de opcion multiple usan acc_norm (log-verosimilitud dividida por la longitud en bytes de la respuesta). BPB es bits por byte UTF-8 sobre texto web retenido (menor es mejor). TurBLiMP solo cubre pares de frases con la misma longitud en bytes.

| Modelo | BPB TR | TurBLiMP | HellaSwag-TR | ARC-TR | PIQA-TR | Belebele-TR |
|---|---|---|---|---|---|---|
| SmolLM2-360M (original) | 1,774 | 0,525 | 0,338 | 0,255 | 0,506 | 0,311 |
| Mismo entrenamiento, tokenizador original (baseline) | 1,082 | 0,872 | 0,407 | 0,230 | 0,554 | 0,296 |
| kucukdil-360m | 1,015 | 0,889 | 0,470 | 0,263 | 0,587 | 0,326 |

| Modelo | BPB EN | ARC-EN | PIQA-EN | Belebele-EN |
|---|---|---|---|---|
| SmolLM2-360M (original) | 0,778 | 0,369 | 0,725 | 0,400 |
| Baseline | 1,051 | 0,305 | 0,639 | 0,324 |
| kucukdil-360m | 0,924 | 0,329 | 0,669 | 0,349 |

Notas del autor: los valores de ARC-TR y Belebele-TR se mantienen cerca del azar (0,25). Las cifras corresponden a la semilla 0; el paper reporta medias de tres semillas con tests bootstrap emparejados. Con el mismo computo, el modelo supera al baseline en las seis medidas turcas y pierde aproximadamente la mitad de rendimiento en ingles que el baseline.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 1,45 GB de pesos (361,8M parametros); en bf16, aproximadamente 0,72 GB, mas la memoria del contexto de 1.024 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,4 GB; en 4 bits, en torno a 0,25 GB (estimacion a partir del numero de parametros, la model card no publica tablas de cuantizacion).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre en bf16; el entrenamiento se realizo en una A100 80 GB.
- Cabe holgadamente en GPUs de consumo: RTX 4090, RTX 3090, RTX 3060 12 GB e incluso iGPU modernas con 4 GB o mas.
- Opciones de despliegue: transformers, text-generation-inference (el tag del repo lo declara compatibile con endpoints), y, por arquitectura tipo Llama, exportacion a GGUF para llama.cpp, Ollama o LM Studio (no consta conversion publicada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia de entrenamiento, 7.309 pasos de 32 × 1.024 tokens en 78 minutos en una A100 80 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Turco (BPB TR) | Ingles (BPB EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| kucukdil-360m | 361,8M | 1.024 | 1,015 | 0,924 | bilge-community-1.0 | Hugging Face |
| SmolLM2-360M | 361,8M | 2.048 (modelo original) | 1,774 | 0,778 | Apache 2.0 (segun el modelo base; la ficha no lo detalla) | Hugging Face |
| kucukdil-360m-baseline | 361,8M | 1.024 | 1,082 | 1,051 | bilge-community-1.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos turcos de ~360M directos para comparar; los datos de contexto de SmolLM2 original proceden del modelo base, no de la model card de kucukdil-360m.

## Limitaciones y advertencias

- Modelo pequeno y entrenado durante muy poco tiempo: el texto generado es con frecuencia repetitivo o incorrecto. No debe usarse para hechos.
- El ingles empeora de forma apreciable respecto a SmolLM2 original (BPB EN 0,924 frente a 0,778; ARC-EN 0,329 frente a 0,369), incluso con el 10% de replay.
- Benchmarks traducidos: HellaSwag-TR, ARC-TR y PIQA-TR son traducciones; ARC-TR y Belebele-TR quedan cerca del nivel de azar (0,25), por lo que su senal discriminante es debil.
- Datos de entrenamiento web filtrada (FineWeb-2 y FineWeb-Edu), con los sesgos que arrastra esa fuente.
- La licencia bilge-community-1.0 incluye una politica de uso aceptable y obligaciones de atribucion sobre Bilge-embedding-1B (ficheros LICENSE, NOTICE y TRADEMARK.md). Verificar antes de cualquier uso comercial o derivado.
- El modelo no esta hecho, avalado, probado ni certificado por TUBITAK ni TUBITAK BILGEM; sus salidas no son declaraciones de esas entidades.
- No es un modelo instruct-tuned ni de chat: no dispone de plantilla conversacional ni de soporte de tool calling.
- Uso incorrecto del tokenizador: el modelo espera `<|end_of_text|>` (id 1) al inicio de la entrada y nunca ha visto `<|begin_of_text|>` (id 0); introducir este ultimo degrada los resultados.
- Ventana de contexto corta (1.024 tokens): inadecuado para tareas de contexto largo o multi-turno extendido.
- Valores por defecto del pipeline: el modelo es un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta; el paper figura como "forthcoming on arXiv" y no esta publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mAliAytekin/kucukdil-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Modelo de tokenizador y embeddings de origen: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Checkpoint inicial tras el cambio de tokenizador: https://huggingface.co/mAliAytekin/kucukdil-360m-init
- Baseline con tokenizador original: https://huggingface.co/mAliAytekin/kucukdil-360m-baseline
- Codigo, particiones de datos y resultados: https://github.com/mAliAytekin/kucukdil-360m
- Licencia Bilge: https://bilge.gov.tr/license
- Datasets: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2 y https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper: pendiente de publicacion en arXiv (no disponible)
