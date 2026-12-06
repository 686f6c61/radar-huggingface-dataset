# chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal con arquitectura MoE desarrollado por el equipo Qwen (Alibaba). Esta ficha describe una cuantizacion comunitaria publicada por el usuario chwar102145, que aplica AutoRound INT4 W4A16 con grupo de 128 sobre el backbone del modelo y una compresion adicional asimetrica INT4 de la tabla de embeddings N-gram por capas (PLE), reduciendo el checkpoint de 105,84 GiB en BF16 a 35,21 GiB.

El checkpoint mantiene en BF16 bit-identico (verificado por SHA-256) componentes criticos como el modulo MTP (multi-token prediction), la torre de vision, las capas Gated DeltaNet, el mecanismo QSA con indexer, los routers del MoE, los shared experts y las conexiones hiper-residuales de cuatro ramas. Solo se cuantizan los expertos del MoE y la tabla PLE, lo que preserva la fidelidad funcional del modelo base.

La relevancia de esta publicacion es practica: permite desplegar un modelo de aproximadamente 56,82B parametros logicos (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B vision) en hardware mas modesto, aunque requiere un loader personalizado para SGLang porque ni vLLM ni transformers estandar reconocen el formato `int4_asym_g32` de la tabla PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet, QSA + Indexer, MTP y conexiones hiper-residuales de 4 ramas |
| Parametros totales | 28.920.654.483 (conteo safetensors); 56,82B logicos segun el autor (35B MoE + 20,48B PLE + 0,86B MTP + 0,45B vision) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 simetrica grupo 128 (AutoRound/GPTQ) en expertos MoE; INT4 asimetrica grupo 32 en tabla PLE; BF16 en MTP, vision, routers, shared experts y capas densas |
| Idiomas soportados | multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards PLE + shards del backbone), packing GPTQ int32 para W4A16, layout uint8 personalizado para PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura MoE con 3B parametros activos sobre un total de 35B, e incorpora componentes poco habituales: capas Gated DeltaNet (270 tensores), un mecanismo QSA con indexer (90 tensores), routers MoE (40 tensores), shared experts (160 tensores) y conexiones hiper-residuales de cuatro ramas (323 tensores). Ademas incluye un modulo de multi-token prediction (MTP, 797 tensores) y una torre de vision (333 tensores) para entrada image-text-to-text. La tabla PLE de 20,48B parametros actua como embedding N-gram por capas.

Esta version cuantizada se genero con Intel AutoRound en formato `auto_round:auto_gptq`, con calibracion Selectiva sobre los 30.720 expertos del MoE (sin fallbacks RTN). La tabla PLE se repackeo a un layout asimetrico de 80 bytes por fila de 128 elementos (64 bytes de nibbles empaquetados split-half, 8 bytes de escalas FP16 y 8 bytes de minimos FP16), con un SQNR medido de 22,136 dB frente al PLE en BF16. El autor no detalla en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento multilingue.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas (heredado del modelo base).
- Prediccion multi-token mediante el modulo MTP conservado en BF16.
- Soporte de tool calling y function calling (segun capacidades del modelo base, no verificado en esta cuantizacion).
- Razonamiento multi-paso y uso como agente (segun modelo base).
- Capacidad de contexto largo sujeta a la ventana del modelo base (no disponible).
- Modo thinking con etiquetas think (si el modelo base lo soporta).

## Casos de uso

- Despliegue en servidores con multiples GPU Intel Arc Pro B70: el autor documenta topologias 1x, 2x y 4x con telemetria, lo que permite planificar capacidad real de inferencia en hardware Intel.
- Atencion al cliente automatizada: el modelo acepta entradas multimodales (imagen y texto) y mantiene conversaciones multi-turno, adecuado para soporte con capturas de pantalla o documentos escaneados.
- Asistentes de codigo en produccion: con tool calling y MTP para decodificacion especulativa, puede integrarse en pipelines de generacion y revision de codigo.
- Analisis de documentos con vision: extraccion de informacion de facturas, formularios o graficos gracias a la torre de vision conservada en BF16.
- Investigacion sobre cuantizacion: el checkpoint y el loader incluido sirven como referencia reproducible para estudiar el impacto de INT4 en tablas de embeddings de gran tamano.
- Inferencia con PLE en RAM de host: la opcion `--ple-offload-embedding` permite liberar VRAM (11,92 GiB en DDR5) a cambio de latencia, util en entornos con GPU de memoria limitada.
- Evaluacion comparativa de variantes de cuantizacion: el autor publica una evaluacion de 4 variantes con 24.480 respuestas sobre 6.020 tareas, util para seleccionar el checkpoint segun restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a xencorenexus.com/benchmarks para telemetria de hardware y evaluacion de las cuatro variantes, pero los valores numericos no se incluyen en la model card.

## Requisitos de hardware

- Tamano en disco: 35,21 GiB (37,81 GB) en safetensors.
- VRAM estimada: aproximadamente 23,28 GiB para el backbone no-PLE; la tabla PLE ocupa 2,98 GiB por GPU con TP=4 si se mantiene en VRAM (`--no-ple-offload-embedding`) o 11,92 GiB en RAM de host con `--ple-offload-embedding`.
- GPU recomendadas: el autor valida en Intel Arc Pro B70 (topologias 1x, 2x, 4x); no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado; el tamano del backbone (23,28 GiB) excede la VRAM de una RTX 4090 de 24 GB con margen escaso y requiere offload o cuantizacion adicional.
- Opciones de despliegue: SGLang con el loader `qwen4_exp_int4_ple.py` incluido (obligatorio para esta variante); para vLLM o transformers estandar el autor recomienda las variantes hermanas con PLE en BF16 (61,44 GiB) o FP8 (42,37 GiB).
- Latencia y throughput: kernel Triton de dequantize-and-gather con `num_warps=1` y 23,6 us en prefill con L2 caliente; sin datos agregados de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PLE | Licencia | Notas |
|---|---|---|---|---|---|
| Esta variante (INT4 PLE G32) | 56,82B logicos | no disponible | INT4 asimetrica 11,92 GiB | apache-2.0 | Requiere loader SGLang personalizado |
| Qwen4-35B-A3B W4A16 AutoRound (BF16 PLE) | 56,82B logicos | no disponible | BF16 38,15 GiB | apache-2.0 | Compatible con vLLM y transformers estandar; 61,44 GiB |
| Qwen4-35B-A3B W4A16 AutoRound FP8 PLE | 56,82B logicos | no disponible | FP8 42,37 GiB | apache-2.0 | Punto intermedio de compatibilidad y tamano |
| Qwen4-35B-A3B BF16 base | 56,82B logicos | no disponible | BF16 38,15 GiB | apache-2.0 | Referencia sin cuantizar; 105,84 GiB |

## Limitaciones y advertencias

- Incompatibilidad con runtimes estandar: SGLang, vLLM y transformers sin el loader incluido fallan al cargar los shards PLE en formato `int4_asym_g32`.
- Dependencia de un unico mantenedor comunitario (chwar102145), sin descargas ni likes en el momento de la publicacion, lo que implica bajo soporte y validacion externa limitada.
- La cuantizacion INT4 de la tabla PLE introduce perdida medible (SQNR de 22,136 dB frente a BF16); puede afectar a tareas sensibles a representaciones de embedding.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- Sesgos del modelo base no documentados en esta ficha.
- El conteo de parametros del badge de Hugging Face difiere del conteo logico por el empaquetado GPTQ e INT4; tenerlo en cuenta al planificar memoria.
- Requiere hardware Intel XPU o GPU compatibles con los parches incluidos; el soporte en CUDA no esta confirmado.
- Licencia apache-2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-INT4PLE-G32
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante hermana con PLE en BF16: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound
- Variante hermana con PLE en FP8: https://huggingface.co/chwar102145/Qwen4-35B-A3B-W4A16-G128-AutoRound-FP8PLE
- Benchmarks y telemetria del autor: https://xencorenexus.com/benchmarks
