# aadityabuilds/nanochat-d16-nove-atlantic-cc-s42

## Resumen

`nanochat-d16-nove-atlantic-cc-s42` es un modelo de lenguaje de tipo transformer denso de 16 capas y `d_model` 1024, desarrollado por el usuario `aadityabuilds` dentro del proyecto nanochat. Se trata de un modelo base (sin ajuste por instrucciones ni RLHF) entrenado desde cero sobre el corpus Atlantic-CC, y forma parte de un estudio de ablacion sobre *value embeddings* en el que se comparan tres corpus de preentrenamiento (ClimbMix, DCLM y Atlantic-CC) con la misma arquitectura y receta.

Su relevancia es metodologica mas que de producto: sirve como control sin *value embeddings* (variante "no-VE") para comprobar si los resultados de interpretabilidad obtenidos con *value embeddings* se mantienen al cambiar el corpus de preentrenamiento. El entrenamiento consumio 2,47 mil millones de tokens en 4704 pasos sobre una unica GPU H100 de 80 GB, con una longitud de secuencia de 2048 tokens y un tokenizador BPE de 32.768 tokens.

No es un modelo destinado a uso en produccion: es un artefacto de investigacion de escala pequena, con licencia restringida a investigacion y sin datos publicados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (nanochat), 16 capas, `d_model` 1024, 8 cabezas, patron de ventana SSSL |
| Parametros totales | no disponible (no se declara el recuento exacto; el repo ocupa 20,3 GB incluyendo checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `dataset-terms` (pesos liberados para investigacion; terminos de Common Crawl para los datos) |
| Formato de pesos | no disponible (checkpoints de nanochat; el repo incluye `tokenizer/` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 16 capas con ancho 1024 y 8 cabezas de atencion, con un patron de ventana de atencion denominado SSSL y longitud de secuencia de 2048 tokens. La variante "nove" indica explicitamente la ausencia de *value embeddings*, lo que la convierte en el control del estudio de ablacion. El tokenizador es un BPE de 32.768 tokens (procedente de `photonmz/nanochat-ve`), incluido en el repositorio.

El preentrenamiento se realizo desde cero durante 4704 pasos con un tamano de lote de 524.288 tokens por paso, lo que suma 2,47 mil millones de tokens (ratio parametros:datos de 10,5 segun la model card). Se uso una sola H100 de 80 GB HBM3, con `torch.compile` desactivado y empaquetado *best-fit* alineado a BOS. Los datos provienen de `commoncrawl/atlantic-cc-400m-1x-v1.0` (commit `d3dbe522ca2989a9373a005e93734196e3f3a5cc`), con documentos mezclados en shards parquet fijos y el ultimo shard reservado para validacion. Los pasos 1-4000 corresponden a la ejecucion original; el entrenamiento se reanudo en el paso 4000 sobre shards nuevos tras corregir un problema de capacidad de datos, sin repetir documentos. Se guardan 19 checkpoints (cada 250 pasos mas el final), con estado del optimizador solo para el paso final. No se aplico RLHF ni DPO: es un modelo base.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt (modelo base, sin ajuste instructivo).
- Razonamiento y conocimiento general limitados por la escala (16 capas, 2,47B tokens de entrenamiento).
- Capacidad multilingue: no disponible; el corpus es Common Crawl y no se declara cobertura de idiomas.
- Tool calling / function calling: no disponible (no es una capacidad esperada en un modelo base de este tipo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: ninguna declarada; el interes reside en la interpretabilidad de *value embeddings*, no en capacidades de producto.
- Modo de pensamiento, vision o audio: no disponible.

## Casos de uso

- Estudio de interpretabilidad: comparar representaciones internas y resultados de tecnicas de interpretabilidad entre este control sin *value embeddings* y las variantes con *value embeddings* entrenadas sobre el mismo corpus, para aislar el efecto de la arquitectura.
- Ablacion de corpus de preentrenamiento: contrastar la curva de *bits per byte* de validacion sobre Atlantic-CC frente a ClimbMix y DCLM con la misma receta, para evaluar la calidad relativa de los corpus a escala pequena.
- Investigacion de recetas de entrenamiento: reproducir el pipeline nanochat (empaquetado BOS-aligned, tokenizador de 32.768 tokens, 4704 pasos en una H100) como linea base de bajo coste para experimentos de preentrenamiento.
- Analisis de dinamica de entrenamiento: usar los 19 checkpoints intermedios para estudiar la evolucion de la perdida (bpb de 1,3480 en el paso 250 a 0,9295 en el 4704) y de las representaciones a lo largo del entrenamiento.
- Docencia y formacion: servir como ejemplo reproducible y de coste contenido de un entrenamiento completo desde cero con trazabilidad de datos (hashes en `SHA256SUMS`, job de Sherlock 56055098).
- Validacion de metodologias de evaluacion: emplear el modelo como sujeto de prueba para metricas de interpretabilidad antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es la *bits per byte* de validacion a lo largo del entrenamiento:

| Paso | Val bpb |
|---|---|
| 250 | 1.3480 |
| 500 | 1.1709 |
| 750 | 1.1190 |
| 1000 | 1.0915 |
| 1250 | 1.0744 |
| 1500 | 1.0615 |
| 1750 | 1.0490 |
| 2000 | 1.0344 |
| 2250 | 1.0218 |
| 2500 | 1.0100 |
| 2750 | 0.9989 |
| 3000 | 0.9879 |
| 3250 | 0.9776 |
| 3500 | 0.9676 |
| 3750 | 0.9583 |
| 4000 | 0.9493 |
| 4250 | 0.9411 |
| 4500 | 0.9341 |
| 4704 | 0.9295 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 16 capas y `d_model` 1024 y contexto de 2048, el modelo es pequeno y cabe con holgura en GPU de consumo; el repo de 20,3 GB incluye los 19 checkpoints, no un unico peso.
- GPU recomendadas: para entrenamiento, una H100 de 80 GB HBM3 (configuracion usada). Para inferencia, cualquier GPU con suficiente VRAM para el checkpoint; no se especifica el minimo.
- GPU de consumo: previsiblemente cabe en RTX 3090/4090, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: la model card indica cargar con el build de nanochat del estudio VE (`checkpoint_manager.load_model`, tag `abl_atlantic_d16_nove_s42`) y descargar con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia estructural, el propio estudio define variantes hermanas con la misma arquitectura y receta entrenadas sobre ClimbMix y DCLM, ademas de las variantes con *value embeddings*; sin embargo, no se proporcionan sus resultados numericos en esta ficha.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene formatos de conversacion de forma fiable.
- Escala muy reducida (16 capas, 2,47B tokens): conocimiento factual y capacidades de razonamiento limitados; alta probabilidad de alucinacion en preguntas abiertas.
- Contexto corto (2048 tokens) y sin datos de soporte multilingue declarados.
- Licencia `other` / `dataset-terms`: pesos liberados para investigacion; los datos de entrenamiento estan sujetos a los terminos de Common Crawl, que deben revisarse antes de cualquier redistribucion. Uso comercial no garantizado.
- Trazabilidad: el entrenamiento se reanudo en el paso 4000 tras un arreglo de capacidad de datos; los pasos 1-4000 provienen de la ejecucion original (job 55997888_3) y el resto del job 56055098.
- Sesgos: no se documentan sesgos especificos, pero al provenir de Common Crawl son esperables los sesgos tipicos de datos web.
- No hay informacion sobre cuantizacion ni formatos GGUF/safetensors, lo que dificulta su uso fuera del ecosistema nanochat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d16-nove-atlantic-cc-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/commoncrawl/atlantic-cc-400m-1x-v1.0
- Tokenizador de referencia: https://huggingface.co/photonmz/nanochat-ve
