# jgamboa/Qwen4-35B-A3B-NInfer-4090

## Resumen

Qwen4-35B-A3B-NInfer-4090 es un artefacto de cuantizacion y empaquetado del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario jgamboa. No se trata de un modelo entrenado desde cero, sino de una conversion del modelo original de Qwen al formato propietario NInfer v3 (`.ninfer`), disenado especificamente para ejecutar un modelo MoE de aproximadamente 35.000 millones de parametros totales en una unica GPU consumer RTX 4090 con 24 GB de VRAM.

El problema que resuelve es el de la huella de memoria: el autor consigue que los pesos cuantizados ocupen unos 20,6 GiB en la GPU (incluyendo la capa MTP), manteniendo una tabla de embeddings n-gram por capa de 20,5 GiB en memoria de host mediante un mapeo de fichero de solo lectura. El repositorio incluye cinco variantes (default, A8 prefill, dense Q5/Q6, long context y low RAM) que intercambian velocidad de prefill, velocidad de decodificacion, longitud de contexto maxima y consumo de RAM.

Es relevante porque demuestra la viabilidad de servir un MoE multimodal de esta escala en hardware de consumo, con decodificacion especulativa mediante MTP (multi-token prediction) y una cadena n-gram, a velocidades de decodificacion declaradas de entre 273 y 639 tok/s segun la variante y la tarea. La limitacion principal es que el fichero solo carga con el runtime NInfer del autor, no con llama.cpp, vLLM ni Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), con torre de vision y capa MTP |
| Parametros totales | 35B (segun el nombre del modelo base; no se detalla el desglose) |
| Parametros activos | A3B (aproximadamente 3B activos, segun el nombre del modelo base) |
| Longitud de contexto | Hasta 106.496 tokens con la variante default y flags MTP 3 + cadena n-gram; hasta 184.320 tokens con la variante longctx (203.776 con MTP 2 y sin cadena) |
| Tipos de cuantizacion | Q8 en atencion y proyecciones GDN; Q5/Q6 en proyecciones densas (variante rco); Q4 en bancos down de expertos enrutados (variante longctx); IQ4_NL para la tabla n-gram (variante lowram); KV en fp8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario NInfer v3), dividido en fichero principal y `part-0001` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos, con capacidad multimodal image-text-to-text. El artefacto NInfer conserva el texto, la torre de vision y la capa MTP oficial del modelo original, y anade una cabeza de propuesta indexada para decodificacion especulativa. La conversion aplica cuantizacion selectiva: Q8 en las proyecciones de atencion y GDN, Q5/Q6 en proyecciones densas de las capas de texto (variante rco), Q4 en los bancos down de los expertos enrutados de determinadas capas (variante longctx) y FP8 o IQ4_NL en la tabla de embeddings n-gram por capa.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) en la informacion proporcionada. La innovacion tecnica destacable del artefacto es el esquema de ejecucion: los pesos cuantizados residen en la GPU, mientras que la tabla n-gram se mantiene en memoria de host como mapeo de fichero de solo lectura, y la decodificacion usa MTP (multi-token prediction) combinado con una cadena n-gram para acelerar la generacion. La variante A8 habilita una ruta de activaciones int8 en atencion Q8, proyecciones GDN y expertos enrutados, lo que acelera el prefill entre un 9 y un 17 % en prompts de 10K a 70K tokens sin cambiar la decodificacion.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas, no verificadas de forma independiente en esta ficha).
- Procesamiento de imagen y texto (pipeline image-text-to-text); la torre de vision solo se carga con el flag `--vision`.
- Decodificacion especulativa mediante capa MTP oficial mas cabeza de propuesta indexada y cadena n-gram.
- Soporte de contexto largo: prompts de hasta 106.496 tokens en la variante default y hasta 184.320 en la variante longctx; se documento una respuesta correcta a un prompt needle de 159.825 tokens con la variante longctx y de 64K con la variante lowram.
- Ejecucion en una unica RTX 4090 (sm_89, 24 GB) con los pesos en GPU y la tabla n-gram en RAM de host.
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal en una RTX 4090: el artefacto permite servir generacion de texto e imagen-texto en una sola GPU consumer, con unos 20,6 GiB de pesos en VRAM y la tabla n-gram en RAM, adecuado para entornos de desarrollo sin acceso a GPUs de datacenter.
- Edicion de codigo asistida con prompts largos: la variante lowram reporta 639 tok/s en una edicion de codigo con prompt de 8K tokens (MTP 3 + cadena), lo que la hace util para iteraciones rapidas sobre ficheros de codigo extensos.
- Chat interactivo de baja latencia: la variante rco alcanza 273 tok/s en chat y 300 tok/s con la configuracion indicada, apropiada para asistentes conversacionales locales donde la latencia percibida importa.
- Procesamiento de documentos extensos: la variante longctx admite hasta 184.320 tokens de contexto, lo que permite analizar contratos, informes o bases de codigo completas en una sola pasada; se verifico con un needle de 159.825 tokens.
- Analisis de imagenes con descripcion textual: al cargar la torre de vision con `--vision`, el modelo puede abordar tareas image-text-to-text como captioning o respuesta a preguntas sobre imagenes, aunque la VRAM disponible se reduce al cargar la torre.
- Prefill intensivo por lotes: la variante A8 acelera el prefill entre un 9 y un 17 % en prompts de 10K a 70K tokens, adecuada para pipelines que procesan prompts largos de forma masiva antes de generar respuestas cortas.
- Experimentacion con decodificacion especulativa: la combinacion de MTP y cadena n-gram sirve como banco de pruebas para investigar tecnicas de aceleracion de inferencia en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no se ejecuto ningun benchmark de tareas. Los unicos datos de rendimiento son mediciones de velocidad y perplejidad sobre un corpus rapido:

| Metrica | Default | A8 | Dense Q5/Q6 (rco) | Longctx | Low RAM |
|---|---|---|---|---|---|
| Perplejidad (corpus rapido) | 5,3381 | 5,3423 (+0,08 %) | 5,3834 (+0,79 %) | 5,3587 (+0,38 %) | 5,3403 (+0,03 %) |
| Decodificacion en chat (tok/s) | no disponible | no disponible | 300 (273 antes de 10K) | sin cambios | 292 |
| Edicion de codigo 8K (tok/s) | no disponible | no disponible | no disponible | no disponible | 639 |
| Prefill (10K-70K tokens) | referencia | 9-17 % mas rapido | sin cambios | sin cambios | no disponible |
| Contexto maximo con MTP 3 + cadena | 106.496 | no disponible | no disponible | 184.320 | no disponible |
| Pesos en GPU (GiB) | 20,6 (con MTP) | igual | 19,0 | -1,16 GiB respecto a default | sin cambios |

## Requisitos de hardware

- VRAM: aproximadamente 20,6 GiB de pesos en GPU con MTP en la variante default; 19,0 GiB en la variante dense Q5/Q6; la variante longctx libera 1,16 GiB adicionales.
- RAM de host: aproximadamente 21 GiB libres para la tabla n-gram en la variante default; unos 11,5 GiB en la variante lowram; se recomienda almacenamiento rapido si no hay RAM suficiente.
- GPU objetivo: una RTX 4090 (sm_89, 24 GB). No se documenta compatibilidad con otras GPU.
- GPU de datacenter (A100, H100): no disponible; el runtime NInfer del autor esta orientado a la RTX 4090 y el fichero no carga en otros runtimes.
- Opciones de despliegue: exclusivamente el runtime JGamboa/ninfer-4090-windows (rama `main`), con flags como `--vision`, `--kv-host` y `--max-context`. No es compatible con llama.cpp, vLLM, TGI, Ollama ni Transformers.
- Latencia y throughput: decodificacion de 273-300 tok/s en chat (variante rco, KV fp8, greedy) y 639 tok/s en edicion de codigo de 8K (variante lowram, MTP 3 + cadena); prefill entre un 9 y un 17 % mas rapido con la variante A8 en prompts de 10K a 70K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer-4090 (este) | 35B totales, ~3B activos | 106.496-184.320 tokens | `.ninfer`, solo runtime NInfer | Apache 2.0 | Hugging Face, 276 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | safetensors y ecosistema estandar | Apache 2.0 (segun este derivado) | Hugging Face |
| Otros MoE de escala similar en formato GGUF | no disponible | no disponible | GGUF, llama.cpp | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El fichero solo carga con el runtime JGamboa/ninfer-4090-windows (rama `main`); no funciona en llama.cpp, vLLM, Transformers ni otras builds de NInfer. Esto limita la portabilidad y ata el despliegue a un repositorio de un unico autor.
- La variante A8 requiere un checkout del repositorio con la ruta de prefill A8; la variante rco requiere el commit `7e91d675` o posterior. Builds sin esas rutas no fueron probadas.
- Las variantes longctx y rco pueden diferir del texto greedy por defecto en empates cercanos, y la variante A8 puede diferir tras unos pocos tokens.
- La variante lowram exige entre 16 y 24 GB de RAM libre; la default requiere unos 21 GiB libres, lo que puede ser un cuello de botella en equipos con poca memoria.
- No se ejecuto ningun benchmark de tareas: no hay datos de MMLU, HumanEval, GSM8K ni similares para validar la calidad del modelo. La perplejidad reportada procede de un corpus rapido no especificado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo base.
- Licencia Apache 2.0, que permite uso comercial, pero el artefacto depende de un runtime concreto cuyo mantenimiento y soporte no estan garantizados.
- El pipeline declarado es image-text-to-text, pero la torre de vision solo se carga con `--vision` y consume VRAM adicional, lo que reduce el contexto maximo alcanzable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jgamboa/Qwen4-35B-A3B-NInfer-4090
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime NInfer para RTX 4090: https://github.com/JGamboa/ninfer-4090-windows
- Guia Qwen4 del runtime: https://github.com/JGamboa/ninfer-4090-windows/blob/main/docs/qwen4.md
