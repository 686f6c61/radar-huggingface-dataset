# mrsirg97-rgb/Qwen4-35B-A3B-FP8-GGUF

## Resumen

Qwen4-35B-A3B-FP8-GGUF es una conversión a formato GGUF v3 del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario mrsirg97-rgb como parte del ecosistema del motor de inferencia libosmos. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Qwen con 35.896 millones de parámetros totales y 3.000 millones de parámetros activos por token, distribuido originalmente en FP8 y con licencia Apache 2.0.

La aportación de este repositorio no es un modelo nuevo, sino una conversión sin pérdida (lossless): todas las proyecciones densas, embeddings, cabeza de salida, router, expertos compartidos y la convolución `ple_conv1d` se almacenan en BF16 verbatim, mientras que los expertos enrutados (41 capas × 256 expertos × 3 tensores) se guardan como FP8_128 con escalas replicadas de los bloques 128×128 del checkpoint original. El resultado es una paridad de pesos de 0 ULP con el modelo PyTorch de referencia, verificada bit a bit contra los safetensors fuente.

Es relevante porque permite ejecutar un modelo MoE de 35B en hardware de consumo y en placas con memoria unificada (el autor reporta pruebas en AMD Strix Halo de 128 GB) con contexto nativo de hasta 1M de tokens, mediante streaming de pesos desde NVMe y decodificación especulativa con la capa MTP inline. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su utilidad está ligada al motor libosmos v0.25.1 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con capa MTP inline y modulo DeltaNet/SSM (segun nombres de tensores de la model card) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3.000 millones (denominacion A3B) |
| Longitud de contexto | 1M tokens nativo (segun pruebas del autor) |
| Tipos de cuantizacion | FP8_128 para expertos enrutados; BF16 para densas, embeddings, cabeza, router, expertos compartidos y `ple_conv1d` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (tipo `60` FP8_128 y tipo `30` BF16 en ggml) |
| Tamano del archivo | 39.821.326.752 bytes (37,09 GiB) |
| SHA-256 | d03b3fe12c2ef04228b21498eb068606328ebfd29bcd97b467911e1414be087a |
| Modelo base | Qwen/Qwen4-35B-A3B-FP8 (commit 4d35041fcd017a5608bd83bb65388757919d029c) |
| Motor compatible | libosmos v0.25.1+ |
| Modalidad | Solo texto (`model.visual.*` omitido) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.896 millones de parametros totales y 3.000 millones activos por token, distribuido en 40 capas backbone mas 1 capa MTP inline. Cada capa contiene 256 expertos enrutados con tres tensores por experto, ademas de expertos compartidos, router y una convolucion `ple_conv1d`. La model card menciona tambien tensores propios de un mecanismo DeltaNet/SSM (permutacion de cabezas V y normalizacion `ssm_norm.weight`), lo que sugiere una arquitectura hibrida con atencion y componentes de estado recurrente, aunque no se detalla la composicion exacta.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La innovacion tecnica documentada en este repositorio es la conversion lossless a GGUF: los expertos enrutados se almacenan como FP8_128 con bloques de 1×128, replicando las escalas F32 de los bloques 128×128 del checkpoint y preservando los codigos `float8_e4m3fn`, lo que garantiza paridad exacta con la operacion `float8_e4m3fn * float32 scale_inv` de PyTorch. Ademas, se verifica la permutacion de cabezas V de DeltaNet, el split QK del indexador de atencion y la concatenacion `eh_proj` del MTP inline de forma bit-exacta contra los safetensors fuente.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno con contexto nativo de hasta 1M tokens.
- Razonamiento de multiples pasos y uso como agente, con soporte de tool calling verificado en la prueba de replay de agente de codificacion (8/8 respuestas de herramienta y texto parseadas).
- Decodificacion especulativa mediante la capa MTP inline, con tasas de aceptacion del 69-93 % segun el autor.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: no incluida en este empaquetado (solo texto, `model.visual.*` omitido).
- Audio: no disponible.
- Modo thinking explicito: no disponible en la informacion proporcionada.
- Inferencia con streaming de pesos desde NVMe mediante `O_DIRECT` y tabla Engram BF16 emparejada para el motor libosmos.

## Casos de uso

- Agente de codificacion en local: el modelo puede ejecutar sesiones de agente con tool calling sobre un contexto de 1M tokens, como demuestra el replay `session_bench.py` con 43,3 tok/s en mediana y 8/8 respuestas parseadas, adecuado para entornos de desarrollo sin GPU de datacenter.
- Asistente conversacional de contexto largo: con 1M tokens nativos puede mantener conversaciones multi-turno con documentos extensos o historiales completos sin truncamiento, usando el streaming de pesos para ajustarse a la memoria disponible.
- Procesamiento de repositorios completos: la ventana de 1M tokens permite cargar arboles de codigo y ficheros de configuracion en una sola pasada para tareas de revision, refactorizacion o generacion de tests.
- Despliegue en hardware de memoria unificada: el autor valida el modelo en AMD Strix Halo de 128 GB con 57,80 GiB residentes y 29,03 GiB minimos en streaming, lo que lo hace viable en estaciones de trabajo compactas.
- Servicio multi-stream de baja concurrencia: con decodificacion multi-stream reportada de 27,4 a 126,7 tok/s segun el numero de streams (S=1 a S=8), es adecuado para servir varias sesiones simultaneas en una sola maquina.
- Reproduccion de investigacion: al ser una conversion lossless verificada bit a bit, sirve como referencia para validar implementaciones de inferencia FP8 o para comparar motores sin introducir ruido de cuantizacion.
- Prototipado de agentes con decodificacion especulativa: la capa MTP inline permite medir el impacto de la decodificacion especulativa en latencia real (41,1 tok/s con drafting frente a 27,4 tok/s en plano a S=1).

## Benchmarks y rendimiento

Calidad medida por el autor sobre WikiText-2 con 10.240 tokens, configuracion `q4x_kld` y `STREAM=1`:

| Configuracion | PPL Wiki10K (10.239 evaluados) | KLD medio vs FP8 + Engram BF16 | Acuerdo Top-1 |
|---|---:|---:|---:|
| Qwen4-35B-A3B-FP8 + Engram BF16 (publicado) | 6,3784 | 0,000000 (ref) | 100,00 % |
| Qwen4-35B-A3B-FP8 + Engram FP8 oficial | 6,3834 | 0,012259 | 95,93 % |
| Qwen4-35B-A3B UD-Q4_K_M + Engram BF16 | 6,3847 | 0,033761 | 92,86 % |

Rendimiento en AMD Strix Halo 128 GB con libosmos v0.25.1:

| Metrica | Valor |
|---|---|
| Contexto 1M residente | 57,80 GiB (51,32 GiB libres) |
| Contexto 1M minimo en streaming | 29,03 GiB (`gpu_gib: 30`) |
| Decodificacion plana S=1/2/4/8 (32K ctx) | 27,4 / 48,1 / 80,9 / 126,7 tok/s |
| Decodificacion con drafting S=1/2/4/8 | 41,1 / 66,5 / 110,2 / 163,0 tok/s |
| Aceptacion del draft | 69-93 % |
| Replay de agente de codificacion (1M ctx) | 43,3 tok/s mediana con drafting; 28,0 tok/s plano; 21,1 s de pared |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 37,09 GiB; con contexto de 1M el autor reporta 57,80 GiB residentes y un minimo de 29,03 GiB usando streaming de pesos.
- GPU recomendadas: el autor valida en AMD Strix Halo de 128 GB de memoria unificada. Para GPU discretas se requiere un total de memoria igual o superior al tamano del archivo mas el coste de KV cache; no se proporcionan mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en tarjetas con 48 GB o mas de VRAM en modo residente; en tarjetas de 24 GB (RTX 4090) solo es viable con streaming desde NVMe y memoria del sistema, sin datos de rendimiento publicados para ese escenario.
- Opciones de despliegue: el formato esta disenado para libosmos v0.25.1+ (`osmos_install.py qwen4-35b-a3b-fp8 --serve`). No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI, y el tipo GGUF `60` (FP8_128) es especifico de libosmos.
- Latencia y throughput: 27,4 tok/s en plano y 41,1 tok/s con drafting a un solo stream en Strix Halo; 163,0 tok/s con drafting a ocho streams. El replay de agente de 1M de contexto completo tarda 21,1 s de pared.
- Almacenamiento: se recomienda NVMe para el modo streaming (`--stream-ngram` con `O_DIRECT`); la tabla Engram BF16 se obtiene por separado de unsloth/Qwen4-35B-A3B-GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-GGUF (este) | 35,9B | 3B | 1M | GGUF FP8_128/BF16 | Apache 2.0 | Conversion lossless para libosmos |
| Qwen4-35B-A3B-FP8 (base) | 35,9B | 3B | 1M | safetensors FP8 | Apache 2.0 | Checkpoint oficial de Qwen |
| Qwen4-35B-A3B UD-Q4_K_M | 35,9B | 3B | 1M | GGUF Q4_K_M | Apache 2.0 | Cuantizacion con perdida; PPL 6,3847 y KLD 0,033761 frente a la referencia |

No se dispone de datos de benchmarks estandar ni de comparativas con modelos de otros fabricantes en la informacion proporcionada, por lo que la comparacion se limita a las variantes del mismo modelo base documentadas por el autor.

## Limitaciones y advertencias

- Solo texto: el empaquetado omite `model.visual.*`, por lo que no admite entradas de imagen aunque el modelo base pudiera tenerlas.
- Compatibilidad restringida: el tipo GGUF `60` (FP8_128) es especifico de libosmos; no se garantiza su carga en llama.cpp, Ollama u otros motores GGUF.
- Dependencia de la tabla Engram: el rendimiento y la calidad reportados asumen el emparejamiento con la tabla Engram BF16 de unsloth, que se descarga por separado; usar la variante FP8 oficial degrada el acuerdo Top-1 al 95,93 %.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de sesgos en la informacion disponible.
- Idiomas: no se especifica la cobertura linguistica del modelo base.
- Requisitos de memoria: el modo residente con contexto de 1M exige 57,80 GiB; en configuraciones menores se depende del streaming desde NVMe, con impacto en latencia no cuantificado fuera del hardware del autor.
- Madurez del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-06), sin validacion independiente por parte de terceros.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion ni sobre el cumplimiento de las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mrsirg97-rgb/Qwen4-35B-A3B-FP8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Motor libosmos: https://github.com/mrsirg97-rgb/libosmos
- Tabla Engram BF16: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Script de conversion: `tools/convert/qwen4_fp8_gguf.py` en el repositorio libosmos
