# ezboarderz/Qwen4-35B-A3B-NVFP4-Basalt

## Resumen

`ezboarderz/Qwen4-35B-A3B-NVFP4-Basalt` es un empaquetado en un unico fichero `.basalt` del checkpoint cuantizado en NVFP4 `nvidia/Qwen4-35B-A3B-NVFP4`, que a su vez deriva del modelo Qwen4-35B-A3B de Qwen en BF16. Lo publica el usuario ezboarderz y no es un checkpoint de Hugging Face ni un GGUF: es un contenedor version 2 de 45,71 GB (42,57 GiB) pensado exclusivamente para el motor de inferencia Basalt (v0.8.0), con el que se pueden ejecutar los 35 mil millones de parametros totales del modelo MoE en tarjetas de 12 GB mediante cache de expertos en VRAM y streaming desde SSD.

El pack conserva sin retocar la cuantizacion NVFP4 de NVIDIA para los expertos MoE enrutados (codigos E2M1 y escalas UE4M3 por bloque de 16, mas escala FP32 por matriz), reencoda la tabla n-gram (PLE) de FP8 E4M3 a filas Q8_0, y convierte a Q8_0 las proyecciones densas y la cabeza de salida. Ademas incorpora el drafter MTP actualizado el 2026-12-07 desde `Qwen/Qwen4-35B-A3B`, la torre de vision, el vocabulario de borrador, el tokenizador y la licencia en el mismo fichero.

Su relevancia practica es que demuestra una via para servir un MoE de 35B con cuantizacion de 4 bits y decodificacion especulativa MTP en hardware de consumo, a cambio de depender de un runtime concreto y no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (40 capas x 256 expertos), proyecciones GDN/QSA, hyper-connections y torre de vision (projector qwen3vl_merger) |
| Parametros totales | 35B (denominacion del modelo; desglose exacto no disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token |
| Longitud de contexto | no disponible (la model card de NVIDIA citada evalua con hasta 131.072 tokens nuevos) |
| Tipos de cuantizacion | NVFP4 (W4A4, E2M1 + UE4M3 por 16) en expertos; Q8_0 en tabla PLE, proyecciones densas y cabeza de salida; int8 en hyper-connections; BF16/F32/F16 en tensores densos pequenos, routers y normas; Q2_0/BF16 en el drafter MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack `.basalt` version 2 de un solo fichero (`NVIDIA-Qwen4-35B-A3B-NVFP4-mtp1207.basalt`, 45.713.118.217 bytes, SHA-256 `c8b9c4de12afd6a9c675afebb56f643f3e200c7c2a61637efe7c2ed3af8cd919`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, aproximadamente 3B parametros activos sobre 35B totales. Incluye componentes GDN (gated delta network), atencion QSA, expertos compartidos y hyper-connections, ademas de una tabla n-gram (PLE) de 20,5B parametros y una torre de vision con projector `qwen3vl_merger`. El pack anade un drafter MTP para decodificacion especulativa, con su propio vocabulario de borrador.

No se dispone de datos sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO). Lo que si documenta la model card es el proceso de construccion del pack: descarga verificada por SHA-256 de `nvidia/Qwen4-35B-A3B-NVFP4` (revision `8e5a3e908c39c939720386f56dccabdcc4da79d1`, 4 shards de ModelOpt) y de `Qwen/Qwen4-35B-A3B` (revision `c93e56b887`), fusion de los 31 tensores `mtp.*` actualizados del 2026-12-07 en el shard 4, y conversion con el conversor de Basalt (commit `6b3d4431e`, main `d7fd9d32b`) en 141,7 segundos, generando 17 secciones. Los codigos y escalas NVFP4 de los expertos se mueven a bloques de 64 valores sin recuantizar; la tabla PLE se reencoda una vez desde FP8 E4M3 (escala 0,005126953125) a Q8_0 en bloques de 32.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento configurable (`reasoning_effort=xhigh` en las evaluaciones citadas).
- Razonamiento matemático y cientifico, codigo y tareas de instruccion (se citan GPQA Diamond, SciCode, IFBench y AA-LCR).
- Capacidades de vision heredadas de la torre visual incluida en el pack (`vision/mmproj`, `vision/text_vocab`).
- Decodificacion especulativa mediante drafter MTP integrado (actualizacion 2026-12-07).
- Plantilla de chat opcional "Qwen Sharp terse" (opcion `terse` / `chat_template_kwargs.terse`), que es una opcion del servidor Basalt (PR #2796) y no forma parte del pack.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de 12 GB: el pack esta disenado para tiering/streaming de Basalt; con 12 GB de VRAM la cache de expertos retiene unos 4.500 expertos y el resto se transmite desde SSD, lo que permite ejecutar el modelo en un equipo de consumo.
- Servicio de razonamiento cientifico y matematico: los benchmarks citados (GPQA Diamond 86,70, SciCode 46,27) lo situan como candidato para asistentes de analisis tecnico, siempre que se acepte la dependencia del runtime Basalt.
- Generacion de codigo asistida: el modelo se evalua en SciCode; su tamano activo de ~3B reduce el coste por token frente a un denso de 35B, lo que favorece latencias bajas en entornos de autocompletado.
- Evaluacion de cuantizacion NVFP4 en produccion: el pack permite medir la paridad del esquema W4A4 de NVIDIA frente al BF16 original en un entorno controlado, con los expertos bit a bit identicos a la exportacion de NVIDIA.
- Despliegue con decodificacion especulativa: el drafter MTP actualizado (2026-12-07) esta incluido en el fichero, de modo que se puede activar la generacion especulativa sin descargar artefactos adicionales.
- Flujos multimodales ligeros: la torre de vision y el vocabulario de texto estan empaquetados, lo que permite procesar imagenes en el mismo contenedor que el modelo de lenguaje.
- Archivado y distribucion de un checkpoint cuantizado en un unico fichero: util en entornos con ancho de banda limitado o sin acceso a repositorios de shards, ya que todo (pesos, tokenizador, licencia, drafter) viaja en 45,71 GB.

## Benchmarks y rendimiento

La model card no publica benchmarks propios del pack; cita los de la model card de NVIDIA para el checkpoint NVFP4 frente a su base BF16 (temperatura 1,0, top-p 0,95, top-k 20, `reasoning_effort=xhigh`, hasta 131.072 tokens nuevos, 4x GB300 con paralelismo de expertos):

| Benchmark | NVFP4 (NVIDIA) | BF16 (Qwen) |
|---|---|---|
| GPQA Diamond | 86,70 | 86,53 |
| AA-LCR | 82,44 | 82,41 |
| IFBench | 52,58 | 51,90 |
| SciCode | 46,27 | 45,58 |

No se han publicado resultados de benchmarks propios del pack Basalt en la informacion disponible.

## Requisitos de hardware

- VRAM: el pack ocupa 45,71 GB en disco; con 12 GB de VRAM la cache de expertos de Basalt mantiene unos 4.500 expertos y transmite el resto desde SSD.
- Tabla PLE: 20,27 GiB leidos fila a fila desde SSD con `ple-io direct` (no consume RAM salvo que se pida `ple-io ram`).
- GPU recomendadas: no disponible de forma explicita; el autor indica que funciona en tarjetas de 12 GB y que fue construido y probado en Windows x64 con basalt v0.8.0 (Linux usa el mismo lector de packs).
- Cabe en GPU de consumo: si, segun el autor, en tarjetas de 12 GB mediante streaming.
- Opciones de despliegue: exclusivamente motor Basalt v0.8.0 (commit `6b3d4431e`, main `d7fd9d32b`). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Expertos MoE | Uso | Licencia |
|---|---|---|---|---|---|
| `ezboarderz/Qwen4-35B-A3B-NVFP4-Basalt` (este pack) | `.basalt` v2 | 45,71 GB (42,57 GiB) | NVFP4 de NVIDIA sin retocar | Solo Basalt v0.8.0 | Apache 2.0 |
| `nvidia/Qwen4-35B-A3B-NVFP4` | Checkpoint HF (ModelOpt) | 46,9 GB (43,7 GiB) | NVFP4 W4A4 | vLLM / SGLang / ModelOpt | Apache 2.0 |
| `Qwen/Qwen4-35B-A3B` | BF16 safetensors | 113,65 GB | BF16 | transformers, vLLM | Apache 2.0 |

Frente al checkpoint de NVIDIA, este pack reduce ligeramente el tamano (45,71 GB frente a 46,9 GB), anade el drafter MTP actualizado del 2026-12-07 y reencoda las proyecciones densas y la tabla PLE a Q8_0, pero pierde compatibilidad con los runtimes estandar. Frente al BF16 original, reduce el peso a menos de la mitad a costa de la cuantizacion y de la dependencia del motor.

## Limitaciones y advertencias

- Compatibilidad restringida: el fichero solo se ejecuta en el motor Basalt v0.8.0; no es un GGUF ni un checkpoint de Hugging Face, y no funciona en vLLM, SGLang, llama.cpp ni Ollama.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas del pack; los datos de calidad son los reportados por NVIDIA para su checkpoint NVFP4.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Cuantizacion: los expertos usan NVFP4 W4A4 y la tabla PLE y las proyecciones densas Q8_0, lo que introduce una perdida de precision respecto al BF16 que no se ha medido de forma independiente en este pack.
- Rendimiento dependiente de E/S: con 12 GB de VRAM el rendimiento queda limitado por el streaming de expertos y de la tabla PLE desde SSD; el uso de `ple-io direct` exige almacenamiento rapido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el pack hereda las condiciones del modelo base; conviene revisar la licencia de `Qwen/Qwen4-35B-A3B` y de `nvidia/Qwen4-35B-A3B-NVFP4`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-17; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La plantilla de chat "terse" no esta incluida en el pack: es una opcion del servidor Basalt.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ezboarderz/Qwen4-35B-A3B-NVFP4-Basalt
- Checkpoint base NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo original BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de la plantilla terse: https://github.com/jesdga95/basalt/pull/2796
