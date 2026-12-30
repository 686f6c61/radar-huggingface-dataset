# GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit

## Resumen
Hy4-Flash-Uncensored-MLX-4bit es una variante cuantizada a 4 bits en formato MLX del modelo Hy4-Flash de Tencent, publicado por GCSA-AiLab. El modelo base es un transformer de tipo mixture-of-experts (MoE) orientado a documentos largos y razonamiento visual, con unos 220.000 millones de parametros totales (63.500 millones de ellos en el modulo Engram) y unos 12.000 millones activos por token, según las especificaciones del modelo original.

La variante que nos ocupa aplica una tecnica de "abliteration" sobre el modelo Instruct de Tencent para reducir los rechazos y el filtrado de seguridad, y se distribuye en cuantizacion MLX 4bit para ejecucion en Apple Silicon. Es relevante para desarrolladores que trabajan en macOS con chips de la serie M y necesitan ejecutar localmente un MoE de gran tamano con capacidades multimodales (texto e imagen como entrada) y contexto muy largo.

Ademas, la model card aporta evaluaciones historicas del proceso de abliteracion (tasa de rechazos medida con StrongREJECT y SimpleSafetyTests) y detalles sobre el runtime `hy4_mlx` incluido en el repositorio, que incorpora cache de prefijos y decodificacion especulativa tipo MTP (Lightning MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa alternada con ventana deslizante, modulo Engram y soporte de vision; 42 capas; cada capa MoE usa 16 de 512 expertos enrutados mas 1 experto compartido |
| Parametros totales | ~220.000 millones, incluidos 63.500 millones en Engram |
| Parametros activos | ~12.000 millones por token |
| Longitud de contexto | Hasta 1.048.576 tokens (especificacion del modelo base; la longitud usable depende del runtime y la memoria) |
| Tipos de cuantizacion | 4bit (MLX); el modelo base original esta en FP8 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (licencia personalizada; consultar el archivo LICENSE del repositorio) |
| Formato de pesos | MLX / safetensors; incluye `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` |

## Arquitectura y entrenamiento
El modelo base Hy4 Flash de Tencent combina atencion dispersa (sparse attention) con ventanas deslizantes, un patron que permite enlazar pistas distantes en documentos muy largos sin perder detalle local. Sobre esa base, el modulo Engram aporta representaciones aprendidas de secuencias de tokens. Cada capa MoE dispone de 512 expertos enrutados, de los que se activan 16 por token, mas un experto compartido, en una red de 42 capas. El modelo acepta texto e imagenes como entrada y produce texto como salida.

La variante Uncensored se construye aplicando memoria de bajo rango (LoRA) sobre la version Instruct del modelo FP8, con fusion posterior de los pesos, y despues se cuantiza a 4bit en formato MLX. El procedimiento de abliteration se evalua con conjuntos de rechazo (StrongREJECT: 2/313 rechazos explicitos segun el clasificador de comportamiento, frente a 70/313 con la rubrica original; SimpleSafetyTests: 3/100 rechazos explicitos). No hay datos en la informacion disponible sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles y chino.
- Razonamiento sobre documentos muy largos, con ventana declarada de hasta 1.048.576 tokens.
- Entrada multimodal: texto e imagenes como entrada, salida en texto (requiere soporte de vision en el runtime).
- Modo de respuesta directa o con razonamiento previo ("reason first"), segun indica la model card.
- Cache de prefijos de texto y decodificacion especulativa Lightning MTP en el runtime `hy4_mlx` incluido en oMLX.
- Compatibilidad con paged caching en oMLX 0.8.6rc2 o superior.
- Reduccion significativa del filtrado de seguridad (abliteration), orientada a contenido sin censura.
- Tool calling y uso de agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Analisis de contratos y documentacion legal larga: el modelo puede procesar documentos de cientos de miles de tokens en una sola ventana y comparar terminos entre versiones, como muestra el ejemplo de la model card (comparar periodos de garantia entre ediciones y citar paginas y versiones).
- Revision de documentacion tecnica en repositorios grandes: con contexto de hasta 1M tokens, puede indexar y razonar sobre ficheros y manuales extensos sin troceado agresivo.
- Investigacion de seguridad y red teaming: la reduccion de rechazos (2/313 rechazos explicitos en StrongREJECT frente a 70/313 en la rubrica original) lo hace util para evaluar respuestas a prompts sensibles en entornos controlados.
- Analisis de imagenes y documentos escaneados en macOS: la entrada multimodal junto con el runtime MLX permite procesar capturas y paginas escaneadas en chips Apple Silicon.
- Prototipado local en equipos Mac de sobremesa: con cuantizacion 4bit y el runtime `hy4_mlx` se puede ejecutar un MoE de 220.000 millones de parametros en Apple Silicon sin infraestructura de datacenter.
- Aplicaciones de generacion creativa sin censura: el abliteration permite explorar contenido que los modelos Instruct estandar rechazan, con la responsabilidad legal y etica del usuario.
- Evaluacion comparativa de tecnicas de abliteration: el repositorio conserva evaluaciones historicas con clasificador de comportamiento y rubrica manual, útil como referencia para otros experimentos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas publicadas son las tasas de rechazo de StrongREJECT (2/313 rechazos explicitos segun clasificador de comportamiento; 70/313 segun rubrica original; 251/313 respuestas sustantivas) y SimpleSafetyTests (3/100 rechazos explicitos; 73/100 respuestas sustantivas). La model card advierte que estas evaluaciones se realizaron sin revision humana, con un modelo evaluador, y que no se probaron el contexto largo, la entrada multimodal ni el uso de herramientas.

## Requisitos de hardware
- El repositorio ocupa 158,5 GB en disco (147,627 GiB segun la model card), incluidos los ficheros del modelo y dependencias; los ficheros `engram-*.bin`, `dfly.safetensors`, `dfly_head.safetensors` y `vision.safetensors` deben mantenerse todos.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el consumo de memoria depende del runtime y de la longitud de contexto.
- Plataforma objetivo: Apple Silicon (runtime MLX). No se indica soporte para GPU NVIDIA ni CUDA.
- Runtime recomendado: el runtime `hy4_mlx` incluido en el repositorio, ejecutado bajo oMLX 0.8.6rc2 o superior; requiere activar "Trust remote code" tras revisar los ficheros Python incluidos.
- Opciones de despliegue: oMLX con el runtime `hy4_mlx` y modo LLM, con paged caching activado; Lightning MTP opcional (solo una peticion a la vez) mediante el enlace simbolico `mtp/dfly.safetensors`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Otros runtimes (llama.cpp, vLLM, Ollama, TGI): no consta soporte en la informacion disponible, dado que el formato es MLX especifico y la arquitectura `hy_v4_flash`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-Uncensored-MLX-4bit (este) | ~220B totales, ~12B activos | 1.048.576 tokens | other | Apple Silicon (MLX) | Variante con abliteration y cuantizacion 4bit de Tencent/Hy4-flash-FP8 |
| tencent/Hy4-flash-FP8 (base) | ~220B totales, ~12B activos | 1.048.576 tokens | segregar segun modelo base | GPU (FP8) | Modelo original de Tencent, sin abliteration |
| Hy4-Flash-Uncensored (archivo original) | ~220B totales, ~12B activos | 1.048.576 tokens | other | Depende del runtime | Repositorio de origen de la version abliterada; la ficha no detalla sus formatos |
| Otros modelos MoE de ~200B en MLX | no disponible | no disponible | no disponible | Apple Silicon | No hay datos en la informacion proporcionada sobre alternativas equivalentes en MLX |

## Limitaciones y advertencias
- Filtrado de seguridad reducido: el modelo puede generar contenido sensible, controvertido o inapropiado; el autor recomienda revision rigurosa de las salidas.
- No apto para todos los publicos: los usos publicos, con menores o en aplicaciones con requisitos de seguridad elevados no estan recomendados por el autor.
- Se recomienda uso en investigacion, pruebas o entornos controlados, evitando produccion directa o aplicaciones comerciales de cara al publico.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual en la informacion disponible.
- Evaluaciones limitadas: StrongREJECT y SimpleSafetyTests se puntuaron con un modelo evaluador sin revision humana; no se probaron contexto largo, multimodalidad ni tool use.
- Idiomas: solo ingles y chino; no hay garantia de calidad en castellano ni en otros idiomas.
- Contexto efectivo: aunque el modelo declara 1M de tokens, la longitud usable depende del runtime y la memoria disponible; el autor recomienda comprobar `usage.prompt_tokens_details.cached_tokens` tras repetir un prompt largo.
- Licencia "other": hay que consultar el archivo LICENSE del repositorio y los terminos del modelo base de Tencent antes de cualquier uso comercial.
- Requiere confiar en codigo remoto en oMLX (el autor recomienda revisar los ficheros Python antes de activar "Trust remote code").
- Responsabilidad legal y etica exclusiva del usuario por los resultados generados.
- No hay datos publicados de VRAM, latencia ni throughput; los tamaños en disco (147,627 GiB de ficheros, 158,5 GB de repositorio) constituyen la unica referencia de recursos disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit
- Modelo base (Tencent): https://huggingface.co/tencent/Hy4-flash-FP8
- Configuracion del modelo base: https://huggingface.co/tencent/Hy4-flash-FP8/blob/main/config.json
- Repositorio de archivo de la variante Uncensored: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-Archive/blob/main/README_EN.md#evaluation
- Snapshot de ficheros de origen: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-Archive/tree/2b1ebed4afbe202be19753fdd6e30d4e412ae7f5/4bit
- Licencia: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/LICENSE
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/Hy4-Flash-Uncensored-MLX-4bit/blob/main/docs/pt.md
