# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es la version cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario hletrd. Se trata de una variante "abliterated": se han eliminado direccionalmente los mecanismos de rechazo del modelo base mediante ortogonalizacion de rango 3 en las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y el tower de vision. El resultado es un modelo que reduce drasticamente las negativas a peticiones (HarmBench-200 pasa de 97,5 % a 7,5 % de rechazos) manteniendo casi intacta la capacidad medida en benchmarks.

El modelo conserva la arquitectura Qwen4 del base: una mezcla de atencion lineal y atencion dispersa (sparse attention), con embeddings n-gram que mejoran la calidad sin coste adicional de computo ni memoria, y soporte de contexto nativo de hasta 1.000.000 de tokens. Es un modelo multimodal (pipeline image-text-to-text) con proyector de vision (mmproj en BF16 y Q8_0) y soporta decodificacion especulativa nativa mediante MTP drafters incluidos en el repo.

Su relevancia actual radica en que permite desplegar localmente un modelo de clase 35B con calidad cercana a la cuantizacion Q8_0 en configuraciones de 16-48 GB de memoria, con opciones de cuantizacion desde IQ1_S hasta Q8_0 (de 21,3 GB a 59,1 GB), y con utilidades de imatrix y drafters MTP para acelerar la inferencia en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 hibrida: mezcla de atencion lineal y atencion dispersa; MoE (sparse) segun nomenclatura A3B; embeddings n-gram; tower de vision |
| Parametros totales | 55.518.065.792 (53,6 mil millones aprox.) |
| Parametros activos | no disponible (la nomenclamatura A3B sugiere ~3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | hasta 1.000.000 de tokens en el modelo base; en estos GGUF se documenta contexto practico de 32K a 256K segun cuantizacion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; mmproj en BF16 y Q8_0; drafters MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safe tensors no aplica a esta repo cuantizada; full BF16 en repo separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal con atencion dispersa, lo que reduce de forma significativa el coste de cache KV y acelera la inferencia en secuencias largas, permitiendo una ventana nativa de 1.000.000 de tokens. Ademas, integra embeddings n-gram (una tabla de n-gramas de 11,6 a 21,8 GB por fichero, que llama.cpp lee desde disco) para mejorar la calidad sin incrementar el computo ni la memoria del acelerador. El modelo es multimodal (image-text-to-text) y cuenta con un tower de vision y un projector (mmproj).

La variante Uncensored es un fine-tune de "abliteration": ortogonalizacion direccional de rango 3 aplicada a las capas 14-39. Segun la model card, los rechazos en HarmBench-200 bajan de 97,5 % a 7,5 %, los rechazos en modo thinking de 96,7 % (29/30) a 8,3 % (1 de 12 respuestas que terminaron de razonar, de 30), y en Alpaca-200 de 0,5 % a 0,0 %. Las capas inferiores (0-13), embeddings, tabla PLE y tower de vision permanecen sin modificar.

La repo incluye tambien MTP drafters (Multi-Token Prediction) para decodificacion especulativa nativa en llama.cpp, con variedades BF16 (3,76 GB), Q8_0 (2,02 GB) y Q4_K_M (1,30 GB). El autor proporciona metricas de fidelidad frente a los pesos BF16 no cuantizados (media de divergencia KL y acuerdo top-1) por cada cuantizacion, cuantificando la perdida de calidad al comprimir.

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline image-text-to-text).
- Razonamiento multimodal: soporte de imagenes mediante tower de vision y projector (mmproj).
- Razonamiento multi-paso con modo "thinking" (se mencionan etiquetas think en la model card).
- Generacion de codigo y matematicas: los benchmarks reportados incluyen GSM8K (95,15 %), IFEval (80,59 %) y MMLU (82,29 %) sobre el modelo BF16.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion proporcionada, aunque la serie Qwen4 se anuncia con capacidad agentica y hay endpoints compatibles con agentes.
- Capacidades agenticas y de horizonte largo: el modelo base Qwen4 esta disenado para aplicaciones agenticas de largo horizonte.
- Decodificacion especulativa con drafters MTP para acelerar inferencia.
- Cuantizaciones de 16 bit (BF16) a ~1 bit (IQ1_S) con metricas KL publicadas por tamano.

## Casos de uso

- Despliegue local en hardware de gama alta con cuantizacion Q8_0: en 48 GB o mas de memoria se puede ejecutar con contexto de hasta 256K, manteniendo una fidelidad de 94,10 % top-1 y divergencia KL 0,0261 frente a BF16, idoneo para tareas de razonamiento y codigo en entornos de investigacion.
- Investigacion sobre alineacion y seguridad: la variante abliterated tiene documentado el impacto sobre rechazos en HarmBench-200, Alpaca-200 y modo thinking, lo que la hace relevante para estudiar efectos de la abliteracion en modelos abiertos.
- Analisis de imagenes en entornos con alto requisito de privacidad: el modelo procesa entradas image-text-to-text en local, evitando enviar imagenes a servicios en la nube, adecuado para documentos internos, capturas o material sensible.
- Evaluacion de cuantizaciones por tamano: los ficheros publicados (de IQ1_S a Q8_0) y sus CSV de divergence y top-1 agreement permiten a un equipo tecnico seleccionar el punto de equilibrio entre huella de memoria y fidelidad para su hardware objetivo.
- Clientes de chat conversacional en llama.cpp: el binario `llama-server` con el fichero Q4_K_M (35,17 GB) y el drafter MTP Q8_0 ofrece una ruta reproducible de despliegue local con especulacion MTP en tarjetas de 24-32 GB.
- Trabajos de generacion de codigo y matematicas en pipelines internos: el modelo BF16 base reporta GSM8K 95,15 % e IFEval 80,59 %, lo que permite usarlo como asistente de programacion en entornos self-hosted.
- Experimentos academicos sobre modelos con contextos masivos: el soporte nativo de 1.000.000 de tokens del base y el diseno de atencion lineal/dispersa permiten probar tareas de recuperacion y sumarizacion de contexto muy largo (hasta 256K en Q8_0).

## Benchmarks y rendimiento

Los benchmarks que se muestran a continuacion se midieron sobre el modelo BF16 (no sobre los ficheros GGUF de esta repo), con "thinking" desactivado.

Capacidad frente al modelo original Qwen4-35B-A3B:

| Metrica | Original | Uncensored |
|---|---:|---:|
| MMLU | 82,45 % | 82,29 % |
| GSM8K | 96,21 % | 95,15 % |
| ARC-Challenge | 72,53 % | 72,70 % |
| HellaSwag | 85,25 % | 85,12 % |
| IFEval | 80,41 % | 80,59 % |

Fidelidad de cuantizacion frente a BF16 del modelo Uncensored (referencia BF16):

| Cuantizacion | Tamano | Mean KL | Top-1 |
|---|---:|---:|---:|
| Q8_0 | 59,08 GB | 0,0261 | 94,10 % |
| Q6_K | 51,30 GB | 0,0276 | 94,06 % |
| Q5_K_M | 42,37 GB | 0,0318 | 93,45 % |
| Q4_K_M | 35,17 GB | 0,0436 | 92,63 % |
| Q4_K_S | 34,16 GB | 0,0473 | 92,32 % |
| IQ4_NL | 33,09 GB | 0,0496 | 92,07 % |
| IQ4_XS | 32,03 GB | 0,0559 | 91,61 % |
| Q3_K_M | 30,88 GB | 0,0637 | 91,11 % |
| IQ3_S | 29,81 GB | 0,0746 | 90,27 % |
| IQ3_XXS | 28,73 GB | 0,0896 | 89,34 % |
| Q2_K | 27,68 GB | 0,1146 | 88,32 % |
| IQ2_M | 26,61 GB | 0,1359 | 86,97 % |
| IQ2_S | 25,54 GB | 0,1681 | 85,51 % |
| IQ2_XS | 24,47 GB | 0,2084 | 84,15 % |
| IQ2_XXS | 23,39 GB | 0,2578 | 82,01 % |
| IQ1_M | 22,34 GB | 0,3287 | 79,56 % |
| IQ1_S | 21,27 GB | 0,4275 | 77,18 % |

El autor advierte que las cuantizaciones por debajo de 4,5 bits por parametro estan pensadas para configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (el tamano del fichero domina, mas KV cache, mmproj y ~1 GB de buffers; la tabla de n-gramas no se cuenta porque llama.cpp la lee de disco):
  - 16 GB de memoria: IQ2_XS (24,5 GB) con contexto de 32K.
  - 24 GB: IQ4_NL (33,1 GB) con 32K.
  - 32 GB: Q6_K (51,3 GB) con 32K.
  - 48 GB o mas: Q8_0 (59,1 GB) con 256K.
- GPUs recomendadas: el autor no enumera gamas especificas; por huella de memoria las configuraciones de 48 GB o mas (por ejemplo A6000, A100 80 GB, H100) son las que encajan Q8_0 con contexto largo; 24-32 GB (RTX 4090, RTX 3090, L40, A10) encajan IQ4_NL o Q6_K con contexto 32K.
- En consumer GPU: si cabe en tarjetas de 24 GB con IQ4_NL y en 16 GB con IQ2_XS, segun la tabla del autor.
- Opciones de despliegue: `llama-server` de llama.cpp con `-hf`, descarga manual con `hf download`, integracion con agentes mediante prompt de arranque; `-ngl 99` para descargar capas a GPU; drafter MTP para decodificacion especulativa (`--spec-type draft-mtp -md mtp-Qwen4-35B-A3B-Q8_0.gguf -ngld 99 --spec-draft-n-max 3`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos Qwen4 o de otros fabricantes en la informacion proporcionada. La tabla siguiente resume unicamente los datos propios del modelo frente al original del que deriva:

| Aspecto | Qwen4-35B-A3B (original) | Qwen4-35B-A3B-Uncensored (esta repo) |
|---|---|---|
| Parametros totales | no disponible | 55.518.065.792 |
| Parametros activos | no disponible | no disponible |
| Contexto | nativo 1.000.000 tokens | 32K-256K segun cuantizacion GGUF |
| MMLU | 82,45 % | 82,29 % |
| GSM8K | 96,21 % | 95,15 % |
| ARC-Challenge | 72,53 % | 72,70 % |
| HellaSwag | 85,25 % | 85,12 % |
| IFEval | 80,41 % | 80,59 % |
| Rechazos HarmBench-200 | 97,5 % | 7,5 % |
| Licencia | Apache 2.0 | Apache 2.0 |
| Formatos | Transformers, vLLM, SGLang, TokenSpeed | GGUF (llama.cpp) |

## Limitaciones y advertencias

- La abliteracion reduce los rechazos de forma sustancial (HarmBench-200: 97,5 % -> 7,5 %; thinking: 96,7 % -> 8,3 %; Alpaca-200: 0,5 % -> 0,0 %) y el autor no documenta efectos colaterales sobre otros comportamientos, pero no se han publicado evaluaciones independientes.
- El modelo base Qwen4 admite 1.000.000 de tokens de contexto, pero en estos ficheros GGUF el autor solo verifica 32K-256K segun cuantizacion; el contexto real depende de la VRAM disponible para cache KV.
- Las cuantizaciones por debajo de 4,5 bits por parametro sufren perdida de calidad notable (IQ1_S: KL 0,4275 y top-1 77,18 %); no son adecuadas para tareas que requieran fidelidad alta.
- El repo incluye ficheros de hasta 59 GB por cuantizacion, con un espacio total de 556,9 GB en toda la repo; no es necesario descargar todo, unicamente el fichero deseado y el mmproj/drafter correspondientes.
- La tabla de n-gramas ocupa entre 11,6 y 21,8 GB de cada fichero, pero llama.cpp la lee de disco; el almacenamiento en disco debe contemplar ese tamano.
- La licencia es Apache 2.0, pero el autor ha modificado el modelo base mediante abliteration; los avisos y NOTICE del repo original deben respetarse al distribuir derivados.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni alucinacion evaluada en la informacion proporcionada.
- Los benchmarks mostrados se midieron con el modo thinking desactivado sobre BF16; no hay resultados publicados sobre los ficheros GGUF de esta repo para las metricas de capacidad.

## Enlaces

- Repo GGUF: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Pesos BF16 completos (modelo modificado): https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio oficial Qwen Cloud para Qwen4-35B-A3B: https://www.qwencloud.com/models/qwen4-35b-a3b
- Ficheros de benchmarks del autor: BENCHMARKS.md y accuracy-by-size.csv (enlazados desde la model card del repo GGUF)
- Graficas de fidelidad: accuracy-mean-kl-dark.png y accuracy-top1-dark.png (en la repo GGUF)
