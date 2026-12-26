# MedMLX/merlin-text

## Resumen

Merlin text encoder es la mitad textual de Merlin, un modelo contrastivo entrenado por Louis Blankemeier, Ashwin Kumar y colegas de Stanford para alinear volumenes de tomografia computarizada (CT) con sus informes radiologicos. Este repositorio de MedMLX contiene unicamente el codificador de texto en FP32 junto con las proyecciones de imagen y texto del checkpoint original, convertidos a MLX para ejecutarse en Apple Silicon.

El modelo proyecta informes radiologicos y caracteristicas de imagen Merlin a un mismo espacio vectorial de 512 dimensiones, de modo que la similitud coseno entre un texto y un estudio CT refleja la coherencia en el espacio aprendido por Merlin. La arquitectura del codificador es un Longformer base con ventana de atencion y un limite explicito de 1.024 tokens, adecuado para informes clinicos largos.

Es relevante porque ofrece, con licencia MIT y en un formato ligero (0,5 GB de pesos), la parte textual de un modelo medico contrastivo publicado en Nature (2026), lo que permite recuperar informes por imagen, buscar estudios por descripcion textual o construir pipelines de analisis radiologico en equipos Apple sin GPU dedicada. El pipeline declarado es `feature-extraction` y no genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Longformer (transformer con atencion de ventana deslizante) para texto + proyecciones contrastivas a espacio de 512 dimensiones |
| Parametros totales | no disponible (repo de 0,5 GB en FP32; el fichero `text.safetensors` ocupa 507 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite declarado en `config.json`) |
| Tipos de cuantizacion | no disponible (pesos liberados en FP32) |
| Idiomas soportados | no disponible en la model card; tokenizer BPE byte-level de Longformer base |
| Licencia | MIT (pesos y codigo original de Stanford MIMI); tokenizer bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX): `text.safetensors` y `projection.safetensors`, FP32 |

## Arquitectura y entrenamiento

El codificador de texto es un Longformer base con ventana de atencion deslizante, extraido del checkpoint `i3_resnet_clinical_longformer_best_clip_04-02-2024_23-21-36_epoch_99.pt` de Stanford MIMI. La conversion a MLX selecciona las subredes `encode_text` y las dos proyecciones contrastivas (imagen y texto), reordena los tensores para MLX y conserva los pesos en FP32. El tokenizer proviene sin cambios de `allenai/longformer-base-4096` (Apache 2.0), con vocabulario y merges equivalentes al tokenizer de Clinical-Longformer que carga Merlin.

Merlin se entreno con objetivo contrastivo tipo CLIP para emparejar cada CT con su informe radiologico, de forma que imagen y texto quedan en un espacio compartido de 512 valores. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF/DPO; el objetivo reportado es puramente contrastivo. La innovacion del repositorio es practica: permite ejecutar el lado textual de Merlin en Apple Silicon mediante MLX y puntuar textos contra caracteristicas de imagen ya extraidas.

## Capacidades

- Extraccion de embeddings de texto clinico (informes radiologicos, etiquetas diagnosticas, frases cortas) en un espacio de 512 dimensiones.
- Calculo de similitud coseno entre textos y caracteristicas de imagen Merlin extraidas de CT, si se proporciona `features_path`.
- Recuperacion de informes o hallazgos por similitud semantica: ordenar textos candidatos frente a un estudio CT concreto.
- Procesamiento de textos largos hasta 1.024 tokens, suficiente para informes radiologicos estructurados.
- Inferencia local en Apple Silicon mediante MLX y el paquete `merlin-mlx` (>= 0.2.2) o `medmlx` (>= 0.15.0, con soporte MCP).
- Funciona como extractor de caracteristicas independiente: sin `features_path`, devuelve solo los embeddings de texto.
- No es un modelo generativo: no produce texto, no razona en varios pasos, no hace tool calling ni soporta agentes.

## Casos de uso

- Recuperacion de informes por imagen: dado un CT ya procesado con Merlin, calcular la similitud coseno de un conjunto de informes o hallazgos candidatos y devolver el mas coherente, util para indexar grandes archivos radiologicos sin anotacion manual.
- Busqueda semantica de estudios: indexar los embeddings de todos los informes de un PACS y consultar con frases como "cirrosis" o "ascites" para localizar estudios con hallazgos compatibles.
- Control de calidad de informes: comparar el informe asociado a un estudio con descripciones alternativas y detectar discrepancias grandes en el espacio de Merlin antes de la revision clinica.
- Etiquetado debil para investigacion: generar etiquetas candidatas (por ejemplo "normal liver", "ascites") a partir de la similitud con cada CT y usarlas como preetiquetado en cohortes como HCC-TACE-Seg (TCIA).
- Filtrado de cohortes: ordenar una coleccion de estudios por afinidad a una descripcion textual para seleccionar subconjuntos de pacientes en estudios retrospectivos.
- Pipelines reproducibles en portatil: ejecutar extraccion de caracteristicas Merlin y puntuacion textual en un Mac con Apple Silicon mediante MLX, sin depender de GPU CUDA.
- Integracion en herramientas de investigacion via MCP: el paquete `medmlx[mcp]` permite exponer la puntuacion texto-imagen a asistentes y flujos automatizados de analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo cualitativo de similitud coseno frente al CT HCC_063 de HCC-TACE-Seg (TCIA):

| Texto | Similitud coseno con el estudio |
|---|---|
| cirrhosis | 0,49 |
| normal liver | 0,33 |
| ascites | 0,32 |

La propia model card advierte de que las similitudes solo son comparables entre textos puntuados contra el mismo estudio y que un valor aislado no es una probabilidad.

## Requisitos de hardware

- VRAM/unificada estimada: alrededor de 0,5 GB para los pesos FP32 (507 MB de `text.safetensors` mas las proyecciones), con overhead adicional del runtime MLX; no hay cifras oficiales de pico de memoria.
- GPU recomendadas: no aplica CUDA; el modelo esta convertido para Apple Silicon (MLX). No se documenta soporte en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon; el modelo es lo bastante pequeno para ejecutarse en memoria unificada de equipos de gama base.
- Opciones de despliegue: MLX mediante `merlin-mlx` (>= 0.2.2) o `medmlx` (>= 0.15.0, con extra `[mcp]`); no se documentan vLLM, llama.cpp, Ollama ni TGI (el modelo es un encoder, no un generador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables directamente (encoders clinicos contrastivos texto-CT en MLX). Como referencia estructural, el codificador comparte arquitectura base con Longformer y Clinical-Longformer, pero la model card no aporta metricas que permitan compararlos en rendimiento.

| Modelo | Arquitectura | Contexto | Espacio de embedding | Licencia | Formato |
|---|---|---|---|---|---|
| MedMLX/merlin-text | Longformer base + proyeccion contrastiva | 1.024 tokens | 512 dimensiones (compartido con imagen) | MIT (tokenizer Apache 2.0) | safetensors (MLX, FP32) |
| Stanford MIMI Merlin (checkpoint original) | i3_resnet_clinical_longformer + CLIP | no disponible | 512 dimensiones | MIT | PyTorch (`.pt`) |
| allenai/longformer-base-4096 | Longformer base | 4.096 tokens | no aplica (sin proyeccion contrastiva) | Apache 2.0 | safetensors/PyTorch |

## Limitaciones y advertencias

- Es un encoder de caracteristicas, no un modelo generativo: no puede redactar informes ni responder preguntas en lenguaje natural.
- Las similitudes coseno solo son comparables dentro de un mismo estudio; un valor absoluto no debe interpretarse como probabilidad ni como diagnostico.
- Limite estricto de 1.024 tokens: los informes mas largos deben truncarse o dividirse, con perdida potencial de informacion.
- La model card no documenta idiomas soportados; el tokenizer es el de Longformer base y el entrenamiento original se orienta a radiologia en ingles, por lo que el rendimiento en castellano no esta verificado.
- Riesgo de sesgo y de uso indebido en contexto clinico: es un modelo de investigacion, no validado como dispositivo medico; no debe usarse para decisiones diagnosticas o terapeuticas.
- Requiere CT en unidades Hounsfield y metadatos correctos (`Modality`, `IntensityUnits`, `SpatialUnits`) para la parte de imagen; el pipeline `medmlx run` falla o da resultados invalidos si estos datos no son fiables.
- Exclusivo de Apple Silicon via MLX: no hay rutas de despliegue CUDA documentadas.
- Licencia MIT permisiva para uso comercial, pero el tokenizer queda bajo Apache 2.0 y se pide citar Blankemeier et al., Nature (2026) al usar Merlin.
- El repositorio mide 0,5 GB y los pesos se descargan en el primer uso; conviene prever espacio en disco y conectividad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MedMLX/merlin-text
- Ficheros del repositorio: https://huggingface.co/MedMLX/merlin-text/tree/main
- Modelo de imagen Merlin: https://huggingface.co/MedMLX/merlin
- Guia del modelo: https://medmlx.org/models/merlin-mlx/
- Primeros pasos con MedMLX: https://medmlx.org/get-started/
- Repositorio GitHub de merlin-mlx: https://github.com/MedMLX/merlin-mlx
- Articulo de MedMLX en medRxiv: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper de Merlin (Nature, 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford MIMI: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- Codigo original de Merlin: https://github.com/StanfordMIMI/Merlin
- Tokenizer de Longformer base: https://huggingface.co/allenai/longformer-base-4096/tree/301e6a42cb0d9976a6d6a26a079fef81c18aa895
- Dataset HCC-TACE-Seg (TCIA): https://doi.org/10.7937/TCIA.5FNA-0924
