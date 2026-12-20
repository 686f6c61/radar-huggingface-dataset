# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ3h-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix en su variante oMLX `oQ3h-ngram-mtp` es una cuantizacion experimental de un modelo MoE de Qwen de 35.000 millones de parametros totales con 3.000 millones activos, publicada por el usuario CreeJee. Se trata de un "graft" de una sola pasada sobre `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp` que integra en los pesos cuantizados tres modificaciones: el razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B`, las correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, y la reduccion direccional de rechazos ("abliteration") de `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic`.

La particularidad tecnica del repositorio es el formato `oqh-trellis` v2, exclusivo de oMLX (v0.8.6rc2+, recomendado v0.8.7+), que no funciona con `mlx-lm` estandar ni con Splash. El repo ocupa 59,3 GB en disco porque incluye una tabla PLE N-gram en BF16 de 41,0 GB que, con la opcion `SSD N-gram Offload` activada, no consume RAM residente; los pesos residentes reales son unos 18,2 GB, por lo que el modelo esta pensado para Mac con 32 GB o mas de memoria unificada.

Es relevante como ejemplo de cadena de cuantizacion y fusion de adaptaciones sobre un MoE multimodal (image-text-to-text) con vision, MTP (multi-token prediction) y un modo "uncensored" para investigacion de alineamiento y escritura creativa local en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), con atencion hibrida (se mencionan proyecciones GDN), vision encoder y cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `oqh-trellis` v2 `t6` (3-bit, `oQ3h`), `8-bit affine` para `lm_head` (gs=64) y proyecciones de atencion; tabla PLE N-gram en BF16 |
| Idiomas soportados | no disponible (incluye correcciones multilingues y coreanas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 shards, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 35B parametros totales y 3B activos, con encoder de vision (pipeline `image-text-to-text`), proyecciones de atencion/GDN y una cabeza MTP para decodificacion especulativa. Sobre esa base, `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp` aplico una imatrix de 1024 muestras con 99,96 % de cobertura de expertos y formato `omlx_oqh` version 2.

CreeJee realiza un graft en una sola pasada en FP32/FP64 de tres contribuciones: el LoRA de razonamiento conciso de `ukisai/Swift-Qwen4-35B-A3B` (r=16, scale=1.0 en atencion; r=37, scale=0.80 en `lm_head`), las correcciones anti-fuga CJK de `Baguvics` y `LPFchan v3.2`, y la reduccion de rechazos de `OS-Software` aplicada sobre 44 proyecciones writer en capas L18..39 (0 de 40 expertos enrutados modificados). Los expertos enrutados (`switch_mlp`), la cabeza MTP, el encoder de vision y los 8 shards BF16 de la tabla PLE se mantienen byte-identicos al modelo de Jundot. El autor reporta cosenos minimos de 0,999844 en los tensores `t6` parcheados y 0,99879 en `lm_head`.

## Capacidades

- Generacion de texto y razonamiento conciso (herencia de `Swift-Qwen4-35B-A3B`).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`, vision encoder intacto).
- Codigo y matematicas: el autor menciona preservacion de precision en codigo mediante la tabla PLE BF16.
- Multilingue con correcciones especificas anti-fuga CJK y soporte de coreano.
- Decodificacion especulativa mediante cabeza MTP (`mtp_enabled: true`, "Lightning MTP").
- Reduccion direccional de rechazos ("uncensored"/"abliterated") para escritura creativa y estudios de alineamiento.
- Tool calling y soporte de agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa sin filtros en local: el graft "Heretic" reduce los rechazos direccionales en 44 proyecciones writer, lo que permite generar ficcion o guiones con menos negativas, manteniendo el resto del modelo intacto.
- Investigacion de alineamiento: sirve como punto de comparacion controlado frente al modelo base de Jundot, ya que los expertos enrutados y el encoder de vision son byte-identicos y solo cambian las proyecciones writer.
- Asistente multimodal en Mac: el pipeline `image-text-to-text` permite describir imagenes o responder preguntas sobre capturas, con 18,2 GB de pesos residentes en un equipo de 32 GB o mas.
- Traduccion y generacion en coreano y otras lenguas asiaticas: las correcciones `Multilingual-Fix` y `langleak-fix` estan pensadas para reducir fugas de caracteres CJK en salidas no chinas.
- Razonamiento conciso en produccion local: el LoRA de `Swift` reduce la verbosidad del modo pensamiento, util para agentes que necesitan respuestas cortas con baja latencia.
- Prototipado de decodificacion especulativa: la cabeza MTP activada permite medir ganancias de throughput en oMLX frente a decodificacion autoregresiva pura.
- Evaluacion de formatos de cuantizacion: al existir cinco tiers (`oQ2h` a `oQ6h`) del mismo graft, permite comparar calidad frente a RAM residente en un mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM residente: ~18,2 GB de pesos residentes con `SSD N-gram Offload` activado; la tabla PLE BF16 de 41,0 GB permanece en disco.
- Espacio en disco: ~59,1 GB para el repo completo (16 shards safetensors).
- Mac recomendado: 32 GB o mas de memoria unificada (segun el autor). Otros tiers de la misma familia cubren 24 GB (`oQ2h`, `oQ2.5h`), 36 GB (`oQ4h`) y 48 GB (`oQ6h`).
- GPU: exclusivo de Apple Silicon con Metal; no compatible con CUDA ni con `mlx-lm` estandar.
- Runtime obligatorio: oMLX v0.8.6rc2+ (recomendado v0.8.7+) con motor MLX in-process (`external_engine: None`), `trust_remote_code: true`, `qwen4_ple_ssd_offload: true` y `mtp_enabled: true`.
- Incompatibilidades: no funciona con Splash ni con `mlx-lm` de serie; para Splash el autor publica repositorios hermanos `-MLX-Splash-oQ*e-mtp`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Este repo (`oQ3h-ngram-mtp`) | 35B totales / 3B activos | no disponible | `oqh-trellis` v2 t6 + BF16 PLE | apache-2.0 | oMLX 0.8.6rc2+ |
| `Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp` | 35B / 3B | no disponible | `oQ3h` sin graft | no disponible | oMLX |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B / 3B | no disponible | BF16/LoRA | no disponible | MLX |
| `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` | 35B / 3B | no disponible | no disponible | no disponible | MLX |
| Tiers `oQ2h` / `oQ2.5h` / `oQ4h` / `oQ6h` del mismo autor | 35B / 3B | no disponible | 2-bit a 6-bit trellis | apache-2.0 | oMLX |

## Limitaciones y advertencias

- El modelo ha recibido "abliteration" (reduccion direccional de rechazos en 44 proyecciones L18..39): puede producir contenido sensible o inapropiado y no es apto para despliegues comerciales sin filtros adicionales.
- Formato propietario `oqh-trellis` v2: solo funciona en oMLX con configuracion especifica; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo del repositorio; conviene auditar antes de usar en entornos sensibles.
- El autor no publica resultados de benchmarks ni evaluaciones de calidad; los cosenos reportados miden fidelidad del graft, no capacidad del modelo.
- Los parametros (35B/3B) provienen del nombre y no estan verificados; no deben usarse para inferir VRAM.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- La licencia apache-2.0 se declara en el repo, pero el modelo base y los LoRA de origen pueden tener condiciones adicionales no detalladas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-oMLX-oQ3h-ngram-mtp
- Modelo base de cuantizacion: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ3h-ngram-mtp
- LoRA de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA anti-fuga CJK: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante uncensored: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Tiers hermanos: `oQ2h`, `oQ2.5h`, `oQ4h` y `oQ6h` en el mismo perfil de autor (CreeJee)
