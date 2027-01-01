# jasperketon3/stem-fission-mlx

## Resumen

Stem Fission MLX es una conversión de formato y precisión de los modelos de separación de fuentes musicales Stem Fission desarrollados por Meta FAIR. Concretamente, traduce los checkpoints oficiales de PyTorch (`.pt`) a pesos `fp16` en formato `.safetensors` para Apple MLX, con disposición channels-last (`NLC` / `NHWC`), de modo que la inferencia puede ejecutarse de forma nativa en Apple Silicon sin depender de PyTorch.

El repositorio, publicado por el usuario `jasperketon3`, cubre los tres modelos lanzados por Meta FAIR: `fission-small` (443,5 millones de parámetros, separación conjunta en cuatro stems: voz, batería, bajo y otros), `fission-large` (1.034,1 millones de parámetros, una red por stem más un residual `other`) y `fission-dereverb` (908,6 millones de parámetros, que separa voz y reverberación). El tamaño total del repositorio es de 4,8 GB.

Su relevancia radica en que acerca la separación de fuentes de calidad de producción a equipos con chips de Apple, reduciendo fricción de despliegue (sin PyTorch, sin CUDA) y manteniendo paridad exacta con la matemática de inferencia del modelo de referencia. La conversión no introduce cambios de arquitectura y conserva la licencia MIT original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder PupuM2D (derivado de PupuM2D) con separadores Stem Fission; arquitectura original de Meta FAIR, sin cambios en la conversión |
| Parametros totales | 443.548.752 (`fission-small`), 1.034.064.688 (`fission-large`), 908.617.092 (`fission-dereverb`) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (modelo de audio; procesa audio en chunks con cross-fade overlap-add) |
| Tipos de cuantizacion | `fp16` (conversión a MLX); no se documentan otras precisiones en la información disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT (se incluye además `LICENSE_PupuM2D`, también MIT) |
| Formato de pesos | Safetensors (`.safetensors`) en layout `NLC`/`NHWC`, con `.config.json` por preset y `manifest.json` + `checksums.sha256` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stem Fission, propuesta por Meta FAIR (Reuben Dunn, Labinot Polisi, Zhentian Qian, Jiahui Cheng y Gene-Ping Yang) en el paper *Stem Fission: Source Separation Using Pre-learned Embeddings* (arXiv:2612.27694). El encoder de audio procede de PupuM2D y el modelo emplea embeddings preaprendidos para la separación de fuentes musicales. No se dispone en la información proporcionada de detalles sobre el número de tokens, la composición del dataset de entrenamiento ni el uso de RLHF o DPO; dichos datos corresponden al modelo original y no aparecen en la model card de esta conversión.

Esta conversión concreta no modifica la arquitectura: convierte los `.pt` a `fp16` en MLX, transpone los pesos de convolución a channels-last para Apple Silicon y reimplementa en MLX/NumPy puro el remuestreo de audio, el front-end log-mel, STFT/iSTFT, el solapamiento con cross-fade por chunks, el cálculo de residuales y las pasadas de refinado multipaso. Se declara paridad exacta con la matemática de inferencia de referencia. Los tres presets comparten encoder y difieren en los separadores: `fission-small` usa separación conjunta en cuatro stems; `fission-large` despliega una red por stem más un residual `other`; `fission-dereverb` usa dos stems (voz y reverberación).

## Capacidades

- Separación de fuentes musicales (music source separation) en cuatro stems: voz, batería, bajo y otros (`fission-small` y `fission-large`).
- Separación específica de voz y reverberación (`fission-dereverb`), útil para aislamiento vocal previo a mezcla o restauración.
- Estimación de la respuesta al impulso de sala o placa (opción `--save-ir`), que escribe `ir.wav` para su uso en reverbs de convolución.
- Inferencia nativa en Apple Silicon mediante MLX, sin PyTorch ni CUDA, con encoder y separadores ejecutándose en MLX.
- Ejecución selectiva de stems en `fission-large` (`--stems vocals`), con solo las redes necesarias.
- Procesado de audio por chunks con cross-fade overlap-add, que permite trabajar con pistas de duración arbitraria.
- Pasadas de refinado multipaso (multi-pass refinement) configurables por nivel de calidad (`medium`, `high`, `highest`).
- Integración CLI y aplicación macOS (StemLab) con descarga automática de pesos y eventos de progreso JSON para clientes GUI.
- No se documentan capacidades de tool calling, agentes, visión ni generación de texto en la información disponible.

## Casos de uso

- Producción musical y creación de karaokes: extraer la pista vocal de una mezcla estéreo con `fission-large` para generar versiones instrumentales o bases para cantar, aprovechando la separación por red dedicada por stem y el refinado multipaso para maximizar la limpieza.
- Remezcla y masterización: obtener stems individuales (voz, batería, bajo, otros) en un flujo de trabajo en un Mac con Apple Silicon, sin necesidad de GPU dedicada ni entorno PyTorch, usando `fission-small` para iteraciones rápidas y `fission-large` para la versión final.
- Restauración de audio: aplicar `fission-dereverb` a grabaciones vocales o entrevistas con reverberación excesiva, separando la señal seca de la reverberación y, opcionalmente, estimando la respuesta al impulso de la sala para reaplicar una reverb controlada en mezcla.
- Separación de bajo o batería para transcripción musical: ejecutar `fission-large --stems bass` o `--stems drums` para aislar una fuente antes de alimentar un sistema de transcripción automática o un detector de tempo, reduciendo el coste computacional al ejecutar solo las redes necesarias.
- Aplicaciones de karaoke y DJ en tiempo real o cuasi-real: integrar el CLI o la app StemLab en una tubería local en macOS para preparar pistas a partir de archivos WAV, aprovechando la inferencia nativa MLX y el procesado por chunks con cross-fade.
- Investigación y evaluación de modelos de separación: usar la conversión MLX como referencia de paridad frente a los checkpoints PyTorch originales de `facebook/stem-fission`, comparando resultados en Apple Silicon con los publicados por Meta FAIR.
- Automatización de flujos por lotes en macOS: lanzar `deformer-stems --download-only` para precargar presets y eventos JSON de progreso, y encadenar la separación de catálogos completos de audio con los checksums SHA-256 incluidos para verificar integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de separación (SDR, SIR, SAR, etc.) ni comparaciones numéricas; únicamente declara paridad exacta con la matemática de inferencia del modelo de referencia.

## Requisitos de hardware

- Plataforma objetivo: Apple Silicon (MLX). No se documenta soporte para CUDA, ROCm o CPU de terceros.
- Memoria unificada estimada para inferencia (según tamaño de pesos en `fp16`): alrededor de 0,9 GB en `fission-small`, 2,1 GB en `fission-large` y 1,8 GB en `fission-dereverb`, más el overhead del runtime MLX y los buffers de audio.
- GPU recomendadas: chips de la serie Apple M (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No se indican GPUs NVIDIA ni AMD.
- Cabe en equipos de consumo con Apple Silicon; la model card no especifica el mínimo exacto de memoria unificada.
- Opciones de despliegue: CLI `deformer-stems` y alias `stemlab`, aplicación macOS StemLab (repositorio `jake-101/deformer-stems`), y carga directa de los `.safetensors` + `.config.json` con la librería MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Caché de pesos: `~/.cache/deformer-stems/mlx/` con descargas atómicas `.part`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jasperketon3/stem-fission-mlx` (`fission-small`) | 443,5 M | No aplica (audio por chunks) | Sin benchmarks publicados en la ficha | MIT | Hugging Face, formato MLX `fp16` |
| `jasperketon3/stem-fission-mlx` (`fission-large`) | 1.034,1 M | No aplica (audio por chunks) | Sin benchmarks publicados en la ficha | MIT | Hugging Face, formato MLX `fp16` |
| `jasperketon3/stem-fission-mlx` (`fission-dereverb`) | 908,6 M | No aplica (audio por chunks) | Sin benchmarks publicados en la ficha | MIT | Hugging Face, formato MLX `fp16` |
| `facebook/stem-fission` (original) | Mismos parámetros que los tres presets anteriores | No aplica (audio por chunks) | Referencia oficial; sin datos en la información disponible | MIT | Hugging Face, formato PyTorch `.pt` |

No se dispone en la información proporcionada de otros modelos comparables de separación de fuentes musicales (por ejemplo, de la familia Demucs u otros) con datos verificables para esta ficha; no se incluyen cifras no contrastadas.

## Limitaciones y advertencias

- Es una conversión de formato y precisión: la calidad final depende íntegramente de los checkpoints originales de `facebook/stem-fission`; no hay mejoras de arquitectura ni reentrenamiento.
- En `fp16`, la conversión declara paridad matemática con la referencia, pero no se publican métricas que cuantifiquen posibles diferencias numéricas frente a PyTorch.
- No se documentan sesgos conocidos ni evaluación sobre material no musical (por ejemplo, voz hablada con reverberación o audio ambiental).
- No hay información sobre idiomas soportados ni sobre robustez ante acentos o lenguas distintas; el modelo opera sobre audio, no sobre texto.
- Riesgo de artefactos o separación imperfecta en mezclas muy densas, con reverberación fuerte o con fuentes poco representativas; no se dispone de benchmarks que lo cuantifiquen.
- Licencia MIT permite uso comercial, siempre que se respete el aviso de copyright de los dos archivos de licencia (`LICENSE` y `LICENSE_PupuM2D`).
- Dependencia estricta de Apple Silicon y MLX: no se documenta ruta de ejecución en otros aceleradores ni en CPU.
- El repositorio exige descargar presets completos (hasta ~2 GB por preset en `fission-large`) y gestiona caché local en `~/.cache/deformer-stems/mlx/`; conviene verificar los checksums SHA-256 incluidos en entornos de producción.
- El número de descargas registrado es 0 en el momento de la consulta y el autor es de terceros, no Meta FAIR: para uso crítico conviene contrastar frente al repositorio oficial `facebook/stem-fission`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jasperketon3/stem-fission-mlx
- Modelo original: https://huggingface.co/facebook/stem-fission
- Código de referencia: https://github.com/facebookresearch/stem-fission
- Paper: https://arxiv.org/abs/2612.27694 (*Stem Fission: Source Separation Using Pre-learned Embeddings*)
- Aplicación y CLI StemLab / `deformer-stems`: https://github.com/jake-101/deformer-stems
- PupuM2D (arquitectura del encoder): https://github.com/sizigi/PupuM2D
