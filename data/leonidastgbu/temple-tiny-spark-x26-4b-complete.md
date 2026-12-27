# LeonidasTGBU/Temple-Tiny-Spark-X26-4B-Complete

## Resumen

Temple-Tiny-Spark-X26-4B-Complete es un paquete de publicacion autocontenido subido a Hugging Face por el usuario LeonidasTGBU el 27 de diciembre de 2026. El modelo base esta etiquetado con la arquitectura `spark2_5` (clase `Spark2_5ForCausalLM`) y esta orientado a generacion de texto conversacional dentro del ecosistema que el autor denomina temple-models / runa-os.

Se trata de un modelo denso (no MoE) de 4.112.079.360 parametros en precision completa, con 36 capas de atencion, hidden size de 2560, 16 cabezas de atencion y 4 cabezas KV con head_dim de 256. El punto mas llamativo de la documentacion es la ventana de contexto declarada de 1.048.576 tokens (1M) mediante RoPE con theta 1.000.000 y un esquema de atencion latente (MLA, multi-head latent attention) que, segun la propia ficha del autor, comprime el KV cache en un factor de 31.03.

El modelo es relevante ahora para desarrolladores que necesitan evaluar modelos pequenos de 4B con contexto extremadamente largo en una sola GPU, aunque con caveats importantes: el repo no declara licencia ni idiomas, tiene 0 descargas y 0 likes, requiere `trust_remote_code=True` y presenta artefactos de cuantizacion propietarios ("H-Tern 5-Trit") cuyo soporte depende de scripts incluidos en el propio bundle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (`Spark2_5ForCausalLM`), con atencion latente multi-cabeza (MLA) |
| Parametros totales | 4.112.079.360 (~4.11B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | bfloat16 (pesos publicados) y artefactos propietarios "H-Tern 5-Trit" incluidos en `htern/` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (1 shard, 7.66 GiB); tamano total del repo 9.1 GB |
| Capas | 36 (todas de atencion) |
| Hidden size | 2560 |
| Cabezas de atencion / KV | 16 / 4, `head_dim` 256 |
| Vocabulario | 131.072 tokens |
| RoPE theta | 1.000.000 |
| Dimension latente MLA | `d_c` 256, `d_r` 64 |

## Arquitectura y entrenamiento

La arquitectura declarada en el manifiesto de serving es un transformer denso de 36 capas con atencion latente multi-cabeza (MLA). Los parametros concretos de esa atencion son una dimension latente `d_c` de 256 y una dimension rotacional `d_r` de 64, con 16 cabezas de consulta y 4 cabezas KV. El vocabulario es amplio (131.072 tokens) para un modelo de este tamano. El autor reporta un perfil de cuantizacion del KV cache denominado `k4v2_g128` con una ratio de compresion de 31.03x (27.466 GiB en bf16 frente a 0.8851 GiB con MLA sub4 para el contexto completo), lo que hace viable el contexto de 1M tokens en memoria.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o Instruction Tuning. La model card unicamente documenta un "receipt" de serving en el que se incluyen comprobaciones de correccion numerica: una diferencia maxima absoluta de 6e-08 en la absorcion MLA, un error maximo de RoPE en fp64 de 1.192e-07 y un test NIAH ("needle in a haystack") de 4 aciertos sobre 4 sondas a profundidades 0.1, 0.4, 0.7 y 0.95 con posiciones hasta 190.000 tokens, con `yarn_factor` 1.0. Esas cifras son autoinformadas por el autor y no vienen acompanadas de guiones de evaluacion reproducibles fuera del propio bundle.

El bundle incluye parches de motor (`temple_vllm_plugin`, `serving_kernels`, `engram_cartridge_v2.py`, `dual_engram_coadapt.py`, `packed_5trit_kernel.py`), un manifiesto SHA-256 y artefactos cuantizados H-Tern 5-Trit, lo que sugiere un ecosistema de inferencia propio mas alla de `transformers` estandar.

## Capacidades

- Generacion de texto conversacional (pipeline declarado en el Hub: `text-generation`).
- Razonamiento de multiples pasos dentro de una ventana de 1M tokens, segun la documentacion del autor.
- Recuperacion de informacion en contextos muy largos (test NIAH a 200.000 tokens con 100% de aciertos, autoinformado).
- Atencion latente con KV cache comprimido, que reduce el coste de memoria del contexto largo.
- Soporte de `transformers` con `trust_remote_code=True` y de vLLM mediante plugin incluido en el repo.
- Soporte de cuantizacion propietaria 5-trit via `packed_5trit_kernel.py`.
- Soporte de "engrams" (probablemente memoria persistente o retrieval) mediante `run_with_engrams.py`.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Analisis de repositorios extensos: con 1M tokens de contexto, el modelo puede cargar un monorepo o una coleccion de documentos tecnicos completos en una sola pasada y responder preguntas sobre ellos sin troceado.
- Resumen de libros o expedientes legales: documentos de cientos de miles de palabras entran en una unica ventana, evitando pipelines de chunking y recuperacion.
- Aplicaciones conversacionales de larga duracion: la ventana de 1M permite mantener historiales de miles de turnos en memoria, util en asistentes de soporte con contexto persistente.
- Evaluacion academica de modelos de 4B con contexto extremo: util como referencia para comparar esquemas MLA frente a atencion estandar en consumo de KV cache.
- Prototipos de perfilado de memoria de KV cache: el perfil `k4v2_g128` y el plugin de vLLM permiten medir en una sola GPU el impacto de la compresion MLA en produccion.
- Inferencia en tarjeta consumer con cuantizacion propietaria: los artefactos H-Tern 5-Trit permiten reducir huella de memoria para despliegue local a baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia cuantitativa es el "serving receipt" del propio autor:

| Prueba | Resultado | Notas |
|---|---|---|
| NIAH a 200.000 tokens | 4/4 (recall 1.0) | Profundidades 0.1, 0.4, 0.7, 0.95; posiciones hasta 190.000 |
| Diferencia max. absorcion MLA | 6e-08 | autoinformado |
| Error max. RoPE en fp64 | 1.192e-07 | autoinformado |
| Compresion KV cache MLA sub4 | 31.03x | 27.466 GiB bf16 vs 0.8851 GiB MLA sub4 |

No hay MMLU, HumanEval, GSM8K ni otros benchmarks publicos.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~8.2 GB para pesos + activaciones; con 1M tokens de contexto el KV cache nativo en bf16 ocupa 27.466 GiB, pero con MLA sub4 baja a 0.8851 GiB.
- VRAM practica: al menos 12 GB en bf16 sin cuantizacion adicional si se trabaja a 16K-32K de contexto; con MLA sub4 la suma de pesos y KV a 1M cabe en ~10 GB.
- GPU recomendadas: NVIDIA A100 (40/80 GB) o H100 (80 GB) para contextos de 1M en bf16 nativo; RTX 4090 (24 GB) es viable con MLA sub4 y cuantizacion H-Tern.
- Consumer GPU: si cabe con KV comprimido; en cuantizacion 5-trit la huella puede bajar de 4 GB, aunque no se publican cifras oficiales.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), vLLM con el plugin `temple_vllm_plugin` incluido en el bundle. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Temple-Tiny-Spark-X26-4B | 4.11B | 1.048.576 | no disponible | 0 descargas, 0 likes |
| Qwen2.5-3B-Instruct | ~3B | 32.768 | Apache 2.0 | Publico, ampliamente descargado |
| Llama-3.2-3B-Instruct | ~3.2B | 131.072 | Llama 3.2 Community | Publico, ampliamente descargado |
| Phi-3.5-mini | 3.8B | 131.072 | MIT | Publico, ampliamente descargado |

Los modelos de comparacion son referencias habituales en el rango 3-4B, pero la informacion disponible del modelo de este articulo no permite comparar rendimiento real porque no hay benchmarks publicos ni evaluaciones independientes.

## Limitaciones y advertencias

- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion; conviene verificar el manifiesto `SHA256SUMS.txt` y contactar con el autor antes de integrarlo en produccion.
- Idiomas no especificados: no se puede asumir buen rendimiento en castellano u otros idiomas distintos del ingles.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor; auditar `auto_map` y los scripts del bundle antes de desplegar.
- Modelo sin traccion publica (0 descargas, 0 likes) y sin benchmarks independientes: las cifras de NIAH y compresion son autoinformadas y no verificadas.
- Toda la evidencia de calidad proviene del propio author; la comprobacion NIAH no sustituye a evaluaciones de razonamiento, codigo o fidelidad factual.
- Riesgo de alucinacion estandar en modelos de 4B sin evaluacion externa; no hay datos sobre calibracion ni refusal rates.
- Cuantizacion "H-Tern 5-Trit" propietaria: sin soporte en runtimes mainstream, lo que ata el despliegue a los scripts del bundle.
- El "serving receipt" menciona rutas locales del autor (`/home/templehorse/...`); detalles internos de la infraestructura del creador estan expuestos en la ficha.
- Contexto de 1M no equivale a calidad de recuperacion en ese rango con independencia de la carga: el NIAH solo prueba 4 sondeos en un rango acotado.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Spark-X26-4B-Complete
- Ficha del modelo (README): https://huggingface.co/LeonidasTGBU/Temple-Tiny-Spark-X26-4B-Complete#readme
- Repo del bundle (mismos contenidos que la ficha): https://huggingface.co/LeonidasTGBU/Temple-Tiny-Spark-X26-4B-Complete/tree/main
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
