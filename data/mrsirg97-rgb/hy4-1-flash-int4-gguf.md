# mrsirg97-rgb/Hy4.1-flash-INT4-GGUF

## Resumen

Hy4.1-flash-INT4-GGUF es un reempaquetado en formato GGUF de dos shards del checkpoint `tencent/Hy4.1-flash-INT4`, publicado por el usuario `mrsirg97-rgb` para su motor de inferencia libosmos (version >= 0.38.0). No genera nuevos pesos: conserva sin perdidas todos los tensores del modelo original en sus precisiones nativas (BF16, FP8 y Q4) y solo convierte las proyecciones absorbidas `k_b`/`v_b` de MLA a Q8_0, requisito del kernel MLA de libosmos.

El modelo base emplea una arquitectura hibrida con atencion Multi-head Latent Attention (MLA), expertos enrutados por capa con cuantizacion simetrica INT4 de grupo 128, proyecciones de atencion en FP8 y una tabla `per_layer_token_embd` de BF16 de 96 x 660.006.416 elementos que representa la mayor parte del peso. El paquete suma 82,47 GiB en el primer shard y 118,02 GiB en el segundo (200,49 GiB totales), orientado a despliegue de modelo muy grande sobre NVMe con lectura directa.

Su relevancia practica es acotada pero clara: es la via documentada para ejecutar `Hy4.1-flash-INT4` en libosmos con decodificacion especulativa bit-exacta (0-ULP) emparejada con el drafter BF16 DFly2.1 de Tencent, y sin recomprimir pesos. La difusion es practicamente nula (0 descargas, 0 likes, creado el 2026-12-25).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MLA (Multi-head Latent Attention), expertos enrutados por capa y modulos Engram |
| Parametros totales | No disponible (el peso se expresa en 200,49 GiB en dos shards; el shard 2 contiene una tabla de 96 x 660.006.416 elementos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_128 (tipo 61, INT4 simetrico con grupo 128 y escala F32), FP8_128 (tipo 60), Q8_0 (proyecciones `k_b`/`v_b` absorbidas), BF16 y F32 para embeddings, normas, routers, gates y capa densa L0 |
| Idiomas soportados | No disponible |
| Licencia | tencent-hunyuan-community (licencia upstream de Tencent; el repack queda sujeto a ella) |
| Formato de pesos | GGUF en 2 shards: `Hy4.1-flash-INT4-00001-of-00002.gguf` y `Hy4.1-flash-INT4-00002-of-00002.gguf` |

## Arquitectura y entrenamiento

El shard 1 contiene 1.379 tensores e incluye los embeddings, la cabeza de salida, la capa densa L0, las normas, los modulos compartidos, las gates Latent y los modulos Engram en BF16; las proyecciones de atencion de las capas L1 a L41 (`q_b`, `gate`, `o_proj`) en FP8_128; los expertos enrutados de L1 a L41 en Q4_128 con grupo de 128; las proyecciones `k_b`/`v_b` absorbidas en Q8_0; y los routers e iHC en F32. Incluye tambien el tokenizador y la plantilla de chat oficiales con sufijo `:opensource`.

El shard 2 (118,02 GiB) aloja un unico tensor `per_layer_token_embd.weight` en BF16 con forma [96, 660006416], disenado para ser leido en streaming desde NVMe mediante `O_DIRECT` en lugar de cargarse en memoria. La conversion se realizo con `tools/convert/hy4_int4_gguf.py` de libosmos y se verifico con `--spot-check` (48/48 comprobaciones independientes de decodificacion de tensores contra el checkpoint original). No se dispone en la informacion proporcionada de datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

La innovacion principal es la preservacion sin perdidas: no se recuantiza ningun tensor denso, de atencion, de expertos enrutados ni de Engram, de forma que la decodificacion especulativa con el drafter BF16 DFly2.1 de `tencent/Hy4.1-flash` puede alcanzar coincidencia bit-exacta (0 ULP) con el checkpoint upstream.

## Capacidades

- Generacion de texto y papel de modelo base/chat mediante tokenizador y plantilla oficiales `:opensource`.
- Razonamiento y atencion sobre secuencias largas presumiblemente habilitados por MLA, aunque la longitud de contexto no esta documentada.
- Ejecucion con decodificacion especulativa bit-exacta (0-ULP) emparejando el drafter BF16 DFly2.1 del modelo base BF16.
- Streaming de la tabla de embeddings por capa desde disco (`O_DIRECT`), pensado para despliegues con VRAM limitada y almacenamiento NVMe.
- Consulta efectiva sobre biblioteca de conocimiento (modulos Engram detectados en la arquitectura).
- Soporte de tool calling, agentes, vision, audio, multilingue y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Ejecucion del modelo INT4 en libosmos: instalar con `python3 tools/install/osmos_install.py hy4.1-flash --serve` para servir el modelo CBT (chat/completion) sin recuantizar pesos y con el rendimiento del backend nativo.
- Decodificacion especulativa verificada: acoplar el drafter DFly2.1 BF16 para acelerar la generacion manteniendo bit-exactitud, util en evaluaciones de reproducibilidad frente al checkpoint `tencent/Hy4.1-flash-INT4`.
- Despliegues con presupuesto de VRAM reducido: el shard 2 se transmite desde NVMe por `O_DIRECT`, permitiendo cargar el modelo en RAM/VRAM sin materializar la tabla completa.
- Auditoria y estudios de cuantizacion: el paquete expone los tipos Q4_128, FP8_128, Q8_0, BF16 y F32 por bloque, lo que permite analizar el impacto de cada precision en calidad frente al original.
- Integracion como plano inferior de un servicio de chat: mediante la plantilla oficial `:opensource` se puede exponer un endpoint compatible con protocolos de chat sobre el servidor de libosmos.
- Replicacion de la conversion: el comando documentado con la revision `511b3709...` permite regenerar el paquete con `--engram-dtype bf16` y verificar hashes SHA-256 en entornos de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de verificacion es interno: 48/48 comprobaciones de decodificacion de tensores (`--spot-check`) contra el checkpoint upstream.

## Requisitos de hardware

- Almacenamiento: 200,49 GiB para los dos shards (82,47 GiB + 118,02 GiB), con espacio libre para reensamblado.
- GPU: no disponible. El diseno de streaming del shard 2 sugiere un despliegue hibrido con CPU y NVMe rapido, pero no se documenta VRAM minima ni GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Motor de despliegue: libosmos >= 0.38.0; utilidades `tools/install/osmos_install.py` y `tools/convert/hy4_int4_gguf.py`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput: no disponibles. El unico acelerador documentado es la decodificacion especulativa 0-ULP con el drafter DFly2.1.

## Comparativa con modelos similares

| Modelo | Tamano/particionado | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mrsirg97-rgb/Hy4.1-flash-INT4-GGUF` (este) | 2 shards GGUF, 200,49 GiB | No disponible | tencent-hunyuan-community | HF, 0 descargas |
| `tencent/Hy4.1-flash-INT4` (upstream) | safetensors INT4/FP8/BF16 | No disponible | tencent-hunyuan-community | HF (revision `511b3709...`) |
| `tencent/Hy4.1-flash` (BF16) | safetensors BF16 | No disponible | tencent-hunyuan-community | HF; incluye drafter DFly2.1 |

Los tres modelos comparten arquitectura y licencia; la diferencia del repack es el formato GGUF para libosmos y la preservacion sin perdidas, a cambio de una tuberia de conversion especifica.

## Limitaciones y advertencias

- Compatibilidad restringida: pensado para libosmos >= 0.38.0; no se garantiza que cargue en otros runtimes GGUF.
- Requiere almacenamiento de al menos 200 GiB y lectura secuencial NVMe para el shard 2.
- Licencia `tencent-hunyuan-community` con clausulas adicionales (`license: other`): revisar condiciones de uso comercial, atribucion y redistribucion antes de produccion.
- Sin datos publicados sobre contexto maximo, idiomas, sesgos, tasas de alucinacion ni benchmarks de calidad.
- Difusion practicamente nula (0 descargas, 0 likes, creado y actualizado el mismo dia): no hay validacion de la comunidad ni soporte del autor.
- El shard 2 esta disenado para streaming, no para carga a VRAM; intentar cargarlo completo puede fallar.
- La exactitud bit-exacta solo esta garantizada con el drafter DFly2.1 especifico y revision del checkpoint documentada (`511b3709...`).

## Enlaces

- Hugging Face del repack: https://huggingface.co/mrsirg97-rgb/Hy4.1-flash-INT4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Modelo BF16 y drafter DFly2.1: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio libosmos: https://github.com/mrsirg97-rgb/libosmos
