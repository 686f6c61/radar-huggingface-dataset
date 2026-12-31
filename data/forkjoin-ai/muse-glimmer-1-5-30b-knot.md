# forkjoin-ai/muse-glimmer-1.5-30b-knot

## Resumen

Muse-Glimmer 1.5 30B (KNOT, INT4-Q4_K) es una conversion de formato del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por forkjoin-ai. No se trata de un fine-tune ni de un modelo nuevo: forkjoin-ai ha repaquetado el GGUF upstream (Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf) en el contenedor KNOT mediante la herramienta gguf-to-knot.py, para su uso con el runtime de inferencia distribuida Aether en Edgework.ai.

El modelo subyacente es un transformer denso de 30.000 millones de parametros con 52 capas y atencion combinada de ventana deslizante y atencion completa, con un contexto declarado de 1.048.576 tokens. Esta release contiene unicamente el decodificador de texto: el proyector de vision/video, el drafter DFlash-2 y la cache KV hibrida no estan incluidos.

Su relevancia es acotada: interesa a quien ya opere el stack Aether/Gnosis y necesite pesos en formato KNOT para despliegue en el borde o inferencia distribuida con pesos particionados por capas. Para el resto de usuarios, el GGUF original o el modelo base son las referencias directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso "muse-glimmer", atencion de ventana deslizante + atencion completa |
| Parametros totales | 30B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens declarados (el limite real de servicio depende de la configuracion) |
| Tipos de cuantizacion | INT4-Q4_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | KNOT (contenedor propio del runtime Aether/Gnosis; no es GGUF) |
| Capas | 52 |
| Tamano del artefacto | ~15,67 GB (15.673.222.913 bytes) |
| Tensores | 731 |
| Libreria | distributed-inference |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso denominado "muse-glimmer", con 52 capas y un esquema de atencion mixto que combina ventana deslizante con atencion completa, lo que permite sostener un contexto declarado de 1.048.576 tokens. El modelo base procede de Meta; esta publicacion es exclusivamente una conversion de formato: forkjoin-ai repaqueto el GGUF upstream en el contenedor KNOT con gguf-to-knot.py, convirtiendo los 731 tensores sin omitir ninguno y verificando que tres tensores muestreados hacian round-trip de forma identica.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento: esos datos no aparecen en la model card de esta conversion. La verificacion publicada se limita al forward pass del decodificador de texto en CPU: con el prompt "The capital of France is", el token " Paris" (id 13796, logit +17,748796) queda primero y el control negativo "London" (id 12857) es rechazado; todos los logits de salida son finitos.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Codigo: la model card etiqueta el modelo con "coding", aunque no se documentan benchmarks ni tareas concretas verificadas en esta release.
- Razonamiento y tool calling: la model card advierte explicitamente que el razonamiento de chat y el tool calling no formaron parte de la verificacion de admision de esta conversion.
- Capacidades multilingues: limitadas al ingles segun el campo language.
- Capacidades especiales: el proyector de vision/video, el drafter DFlash-2 (decodificacion especulativa) y la cache KV hibrida del modelo base no estan incluidos en este artefacto.
- Inferencia distribuida: soporta serving local y distribuido con pesos KNOT particionados por capas mediante el runtime Aether.

## Casos de uso

- Inferencia en el borde con Aether: el modelo esta pensado para desplegarse con el runtime Aether/Gnosis en Edgework.ai, con pesos KNOT de ~15,7 GB que caben en estaciones de trabajo con GPU de 24 GB o en despliegues particionados por capas.
- Serving distribuido en cluster: la particion por capas de los pesos KNOT permite repartir el modelo entre varias maquinas mediante NativeLlamaPipeline, util cuando no hay una GPU unica con VRAM suficiente para el modelo completo.
- Generacion de texto en ingles a gran contexto: el contexto declarado de 1M tokens permite tareas de resumen o analisis de documentos largos, siempre que la configuracion de servicio y la cache KV lo soporten en la practica.
- Asistencia de codigo en pipelines internos: la etiqueta "coding" del modelo base sugiere uso en autocompletado o generacion de codigo, aunque esta release no verifica tool calling ni razonamiento de chat, por lo que conviene validar el comportamiento antes de integrarlo.
- Verificacion de integridad en despliegues: el archivo incluye un receipt de conversion con digests de origen y salida y un qspec de admision de dos lados; util para auditar que los pesos desplegados coinciden con la conversion publicada.
- Pruebas de infraestructura de inferencia: el par qspec + monster-guard permite validar el pipeline de serving (tokenizer desde el GGUF upstream, carga del knot) antes de poner cargas de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion documentada es la prueba de admision en CPU descrita en la seccion de arquitectura ("The capital of France is" -> " Paris", con control negativo "London" rechazado).

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,7 GB de pesos en INT4-Q4_K; con overhead de cache KV y buffers de ejecucion, el modelo completo requiere del orden de 18-20 GB en GPU para contexto corto, y mas a medida que crece el contexto.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de consumo de 24 GB (RTX 4090, RTX 3090) para contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) con contexto limitado; no cabe en GPUs de 16 GB o menos sin offload a CPU o particionado.
- Opciones de despliegue: runtime Aether/Gnosis (NativeLlamaPipeline) con particionado por capas; el archivo .knot no es un GGUF y no se carga con llama.cpp, Ollama, vLLM ni TGI. El tokenizer se toma del GGUF upstream mediante TOKENIZER_GGUF_PATH, que no esta incluido en este repo.
- Latencia y throughput: no disponibles. La verificacion publicada se hizo en CPU y no se documentan medidas de GPU ni de serving.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| forkjoin-ai/muse-glimmer-1.5-30b-knot | 30B denso | 1.048.576 declarados | KNOT (INT4-Q4_K) | Apache 2.0 | Conversion de formato; solo decodificador de texto; runtime Aether |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | 1.048.576 declarados | safetensors (upstream) | Apache 2.0 | Modelo base oficial de Meta; incluye componentes completos |
| meta-models/Muse-Glimmer-1.5-30B-GGUF (INT4-Q4_K) | 30B denso | 1.048.576 declarados | GGUF | Apache 2.0 | Mismo cuantizado en formato estandar; compatible con llama.cpp/Ollama |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Esta release es una conversion de formato, no un fine-tune: no anade capacidades respecto al modelo base y no corrige sesgos ni alucinaciones del original.
- Solo incluye el decodificador de texto: sin proyector de vision/video, sin drafter DFlash-2 y sin cache KV hibrida.
- El razonamiento de chat y el tool calling no estan verificados en esta conversion; la admision cubre unicamente el forward pass del decodificador en CPU.
- El tokenizer no esta incluido: el serving de chat necesita el GGUF upstream via TOKENIZER_GGUF_PATH.
- El formato KNOT solo lo consume el runtime Aether/Gnosis; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- El contexto de 1.048.576 tokens es el declarado; el limite real de servicio depende de la configuracion y de la memoria disponible.
- Idioma: solo ingles.
- Licencia: Apache 2.0, pero el modelo base de Meta va acompanado de la Muse Glimmer Usage Policy; Meta declara que el modelo no esta destinado a menores de 18 anos. Esta conversion no es una release oficial de Meta.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta y creado el 2026-12-31: conviene verificar mantenimiento y soporte antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/muse-glimmer-1.5-30b-knot
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF upstream: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- GGUF INT4-Q4_K concreto: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- Runtime Aether: https://github.com/forkjoin-ai/aether
- Edgework.ai: https://edgework.ai
- Perfil del autor en Hugging Face: https://huggingface.co/forkjoin-ai
- GitHub del autor: https://github.com/forkjoin-ai
- Perfil del responsable: https://huggingface.co/buley
