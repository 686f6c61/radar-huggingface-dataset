# chimingw/Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE

## Resumen

Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE es una cuantizacion mixta no oficial del checkpoint BF16 OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario chimingw. El modelo subyacente es un MoE de Qwen (Qwen/Qwen4-35B-A3B) con 40 capas, 256 expertos enrutados (8 activos mas 1 compartido), atencion hibrida lineal/completa y una ventana de contexto nativa de 1.048.576 tokens; la variante Uncensored elimina los rechazos mediante ablacion direccional sobre 78 tensores (escritores residuales de las capas 8 a 33). Esta publicacion no entrena ni afina nada: solo cuantiza los pesos de los expertos enrutados y los combina con la tabla de embeddings n-gram PLE oficial de Qwen en FP8 E4M3.

El objetivo declarado es ejecutar el modelo en dos GPUs Ampere de 24 GB (RTX 3090, sm_86) con vLLM en tensor parallelism TP=2, manteniendo vision y decodificacion especulativa DFlash2. La receta GPTQ-MIX48 deja 11 capas de expertos enrutados en INT8 por canal (con recorte MSE) y 29 capas mas la capa MTP en GPTQ INT4 calibrado (group_size=32, simetrico), lo que da unos 5,47 bits efectivos por experto incluyendo escalas. El resto de pesos (embeddings, lm_head, atencion, expertos compartidos, routers, hyper-connections y torre de vision) se conserva en BF16.

El resultado es un artefacto de 49,65 GB en 52 ficheros safetensors en formato compressed-tensors pack-quantized, con 13,51 GiB de pesos por GPU una vez cargado en TP=2. Es relevante para quienes quieran desplegar un MoE de ~35B con vision y contexto de casi un millon de tokens en hardware de consumo de gama alta, a costa de asumir la perdida de fidelidad propia de una cuantizacion INT4/INT8 mixta y las implicaciones eticas de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (MoE, 40 capas, atencion hibrida lineal/completa, 1 capa MTP) |
| Parametros totales | 45.146.319.507 (~35B del modelo + ~20,5B de tabla n-gram PLE) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens nativos; 873.216 verificados en 2x3090 con vision y DFlash2 (MAXSEQS=8) o 950.272 (MAXSEQS=2) |
| Tipos de cuantizacion | GPTQ INT4 (group_size=32, simetrico) + INT8 por canal con recorte MSE + BF16 + FP8 E4M3; ~5,47 bits efectivos por experto |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |
| Expertos | 256 enrutados, 8 activos + 1 compartido por token |
| Modalidades | Texto e imagen (torre de vision en BF16; video no probado/deshabilitado en el perfil 3090) |
| Runtime | vLLM con TP=2 (repositorio lulakien/qwen4-35b-a3b-2x3090) |
| Inferencia alojada | Deshabilitada (inference: false) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 40 capas que combina atencion lineal y atencion completa (hibrida), 256 expertos enrutados con 8 activos por token mas un experto compartido, y una capa de multi-token prediction (MTP). Incluye ademas una tabla de embeddings n-gram PLE de ~20,5B parametros, lo que explica la diferencia entre los ~35B nominales del modelo y los 45,1B totales contabilizados en safetensors. La variante Uncensored de OpenUncensored aplica ablacion direccional sobre los escritores residuales de las capas 8 a 33 (78 tensores modificados); el resto del arbol de pesos es identico byte a byte al release de Qwen.

Esta publicacion concreta no entrena ni afina: parte de la revision 0b86787 de OpenUncensored en BF16 y aplica una receta de cuantizacion calibrada. Las 11 capas de expertos enrutados mas sensibles (15, 16, 23, 24, 27, 28, 31, 32, 35, 36 y 39) se mantienen en INT8 por canal con recorte MSE; las 29 restantes mas la capa MTP pasan a GPTQ INT4 calibrado. La tabla PLE se toma del release FP8 oficial de Qwen, byte a byte. El autor declara haber verificado la integridad de los 95.849 tensores mediante SHA-256 del payload crudo contra los builds de origen, con 0 discrepancias, y haber comprobado la fidelidad de logits, pruebas de humo y velocidad, y una sonda de rechazo de 8 prompts (0/8 rechazos). No se ha reejecutado la evaluacion completa de 100 prompts dañinos, MMLU ni SQuAD 2.0 de OpenUncensored.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens nativos.
- Procesamiento de imagen y texto (pipeline image-text-to-text); la torre de vision se conserva en BF16.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen4-35B-A3B (no se documentan evaluaciones especificas en esta ficha).
- Decodificacion especulativa DFlash2 y capa MTP para acelerar la generacion.
- Comportamiento sin rechazos (abliterated): la sonda del autor reporta 0/8 rechazos.
- Idiomas: ingles y chino.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni modo thinking.

## Casos de uso

- Despliegue local en dos RTX 3090: el perfil verificado permite cargar el modelo en TP=2 con 13,51 GiB de pesos por GPU y contexto de hasta 873.216 tokens con vision y DFlash2, adecuado para laboratorios con hardware Ampere de 24 GB.
- Analisis de documentos extensos: con casi un millon de tokens de contexto se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada sin trocear.
- Procesamiento de imagenes con texto asociado: la torre de vision en BF16 permite tareas de descripcion, extraccion de informacion de capturas o documentos escaneados acompanados de instrucciones largas.
- Investigacion sobre alineacion y seguridad: al ser un modelo abliterated, sirve para estudiar el efecto de la ablacion direccional en la tasa de rechazos y en la calidad general, comparandolo con la variante normal del mismo autor.
- Generacion de codigo en pipelines internos: el modelo base Qwen4-35B-A3B esta orientado a tareas de codigo; esta cuantizacion mantiene los pesos de atencion y lm_head en BF16, lo que preserva la calidad de la cabeza de salida.
- Experimentacion con decodificacion especulativa: la capa MTP y el soporte DFlash2 permiten medir ganancias de throughput en vLLM con TP=2 sobre hardware consumer.
- Prototipado de asistentes multilingues ingles-chino con contexto largo, siempre que el caso de uso tolere las limitaciones de una cuantizacion INT4/INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona pruebas de fidelidad de logits sobre 46.900 posiciones de token con un protocolo diagnostico MTP=0, pruebas de humo y velocidad, y una sonda de rechazo de 8 prompts, pero no incluye cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM: 13,51 GiB de pesos por GPU en TP=2 sobre 2x RTX 3090 (24 GB cada una); el pool KV verificado permite 873.216 tokens con MAXSEQS=8 o 950.272 con MAXSEQS=2.
- GPU recomendadas: 2x RTX 3090 FE (probado, sm_86); el autor indica GPUs NVIDIA Ampere o superior de 24 GB en Linux. Una H200 se usa como referencia BF16 TP=1 en las pruebas de fidelidad.
- Consumer GPU: si, en 2x RTX 3090 de 24 GB; no cabe en una sola GPU de 24 GB con esta receta.
- RAM de host: 32 GB en la configuracion probada; la tabla PLE FP8 (19,07 GiB) puede descargarse a RAM o disco.
- Despliegue: vLLM con tensor parallelism TP=2 mediante el repositorio lulakien/qwen4-35b-a3b-2x3090. No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no se publican cifras concretas; solo se mencionan pruebas de velocidad sin numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE (este) | 45,1B totales / ~3B activos | 1.048.576 | GPTQ INT4 + INT8 + FP8 PLE | Apache 2.0 | Hugging Face, inference deshabilitada |
| chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE | ~35B + PLE | 1.048.576 (asumido del base) | GPTQ INT4 + INT8 + FP8 PLE | Apache 2.0 | Hugging Face |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | ~35B + PLE | 1.048.576 (asumido del base) | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B + PLE | 1.048.576 | BF16 / FP8 oficial | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la unica diferencia documentada es la receta de cuantizacion y la ablacion de rechazos.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de rechazos implica que puede generar contenido danino o no filtrado; no es adecuado para aplicaciones orientadas al publico sin capas de moderacion adicionales.
- La ablacion direccional puede degradar capacidades generales; el autor no ha reejecutado MMLU, SQuAD 2.0 ni la evaluacion completa de 100 prompts dañinos, por lo que el impacto real en calidad no esta cuantificado.
- Cuantizacion INT4/INT8 mixta: introduce perdida de fidelidad frente al BF16; el autor solo verifica logits sobre un corpus fijo y no publica metricas de tareas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Video deshabilitado o no probado en el perfil para 2x3090.
- Requiere Linux y 2 GPUs de 24 GB; no hay soporte documentado para llama.cpp, Ollama ni TGI.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin rechazos puede violar normativas sectoriales; la responsabilidad recae en el desplegador.
- Riesgo de alucinacion propio de los modelos generativos, no mitigado por esta cuantizacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/chimingw/Qwen4-35B-A3B-Uncensored-GPTQ-MIX48-FP8PLE
- Modelo base Uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo upstream Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante normal de la misma receta: https://huggingface.co/chimingw/Qwen4-35B-A3B-GPTQ-MIX48-FP8PLE
- Variante Cyber-Frost: https://huggingface.co/chimingw/Cyber-Frost-35B-GPTQ-MIX48-FP8PLE
- Modelo Cyber-Frost base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Runtime vLLM para 2x3090: https://github.com/lulakien/qwen4-35b-a3b-2x3090
