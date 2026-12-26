# frank8465/Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance

## Resumen

Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance es una cuantizacion mixta en formato `.rad` del modelo `mistralai/NemoChonk-Flash-422B-A24B-Preview`, una arquitectura MoE de Mistral con 422.000 millones de parametros totales y 24.000 millones activos. La publica el usuario frank8465 y esta empaquetada para el motor de inferencia radiance 2.12.0 sobre GPU AMD RDNA4 (`gfx1201`), no para GGUF ni safetensors.

El contenedor reduce el peso nativo de 240,52 GiB a 167,43 GiB (0,696x) manteniendo atencion y torre de vision en BF16, cuantizando los lineales no atencionales a int8 rotado (IQ8R) y los expertos enrutados a trellis de 2 y 3 bits, con seis bloques elevados a 4 bits como "keystones". Incluye drafting MTP acoplado en el mismo archivo y soporta entrada imagen-texto.

Su relevancia radica en demostrar que un MoE de 422B puede servirse en dos AMD Radeon AI PRO R9700 de 32 GiB con TP=2 exacto y streaming de KV desde host, con una perdida de fidelidad medida de KL medio 0,015111 y top-1 del 98,958 % en un smoke KLD de 768 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con torre de vision, atencion y MTP; base Mistral Large 5 |
| Parametros totales | 422.000 millones (segun nomenclatura del modelo base) |
| Parametros activos | 24.000 millones (segun nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1.572.864 tokens en configuracion TP=2 (3 streams de 524.288); contexto de entrenamiento nativo no disponible |
| Tipos de cuantizacion | Mixed-precision: BF16 (atencion, vision, normas), IQ8R int8 rotado, trellis u2/u3/u4, head int8, draft head u2 |
| Idiomas soportados | en |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | `.rad` (contenedor radiance); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 422B parametros totales y 24B activos por token, equipado con torre de vision y cabezal MTP (multi-token prediction) para decodificacion especulativa acoplada. Esta ficha cubre la version cuantizada `.rad`, no el entrenamiento original: no se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

La cuantizacion mantiene intactos los pesos de atencion (incluyendo GDP `gdp_in`/`gdp_out`/`gdp_ab`, conv, estado, normas y logits), el indexer y la torre de vision en BF16. Los lineales compartidos, latentes y densos pasan a IQ8R (int8 rotado con transformada FWHT-128 y grupo 256, o grupo 128 para `ffn_latent_out` y `output.weight`). Los expertos enrutados usan round-to-nearest con trellis: `gate_up` en u2 (15.872 pesos, 41,60 GiB) y `down` en u3 (16.384 pesos, 64,11 GiB), con seis bloques en u4 (5.632 pesos, 29,31 GiB) correspondientes a `blk.5.ffn_down_exps.*` y ambas proyecciones de los bloques 77, 79, 81, 84 y 86. No hay expertos protegidos en BF16. El censo total es de 39.176 pesos, de los cuales 38.046 estan cuantizados por receta y 1.130 se conservan en su precision original.

## Capacidades

- Generacion de texto y razonamiento en ingles, con modo de razonamiento configurable (`reasoning-effort: high` en la configuracion de referencia).
- Procesamiento de imagen y texto (`image-text-to-text`): la torre de vision permanece en BF16 y se apoya en el host RAM.
- Generacion de codigo, matematica y uso de herramientas, evidenciado por los slices de evaluacion `code+prose` y `code+prose+tools` con top-1 del 100 %.
- Decodificacion especulativa mediante MTP acoplado con cabezal draft de vocabulario completo en 2 bits y `num-speculative-tokens: 3`.
- Ventanas de contexto muy extensas: hasta 1.572.864 tokens en el peor caso con tres streams de 524.288 y streaming de KV desde host.
- Cache de prefijo y checkpoints de contexto (`prefix-cache-mib: 4096`, `checkpoint-slots: 16`, intervalo 8192).
- Soporte multilingue limitado al ingles segun el campo `language: en`.

## Casos de uso

- Atencion al cliente con contexto largo: el modelo puede mantener conversaciones multi-turno sobre documentos extensos gracias a las ventanas de hasta 524.288 tokens por stream y al streaming de KV desde host, con `prefix-cache` para reanudar sesiones.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16 y soportar `mm-max-patches: 16384`, es adecuado para extraer y razonar sobre contenido visual en informes, capturas o diagramas.
- Generacion de codigo asistida con herramientas: los slices `code+prose` y `code+prose+tools` mantienen top-1 del 100 % frente al modelo nativo, lo que respalda su uso en pipelines con tool calling.
- Razonamiento de multiples pasos en agentes: el modo de razonamiento alto (`reasoning-effort: high`) y el MTP acoplado reducen latencia en tareas de planificacion encadenada.
- Servicio de inferencia en infraestructura AMD: sirve un MoE de 422B en dos Radeon AI PRO R9700 de 32 GiB con TP=2 exacto, ofreciendo una alternativa viable a despliegues en NVIDIA.
- Evaluacion comparativa de cuantizaciones: el informe `artifacts/kld-smoke.json` permite medir deriva frente al checkpoint nativo en prompts de codigo, prosa y herramientas.
- Investigacion en decodificacion especulativa: el cabezal MTP incluido en el contenedor permite estudiar configuraciones de `draft-depth` adaptativo y verificacion por traversal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Unicamente se ofrece evidencia de fidelidad KLD frente al checkpoint nativo:

| Slice | Posiciones | KL medio | Top-1 |
|---|---:|---:|---:|
| all | 768 | 0,015111 | 98,958 % |
| code+prose | 256 | 0,000628 | 100,00 % |
| code+prose+tools | 256 | 0,001444 | 100,00 % |
| prose+tools | 256 | 0,043259 | 96,875 % |

Metricas adicionales del smoke KLD: mediana 0,000024, p99 0,2352, p99.9 1,9104, maximo 3,7124, ratio de PPL 1,0067. La prueba se ejecuto en TP2, contexto 16K, chunks de 4.096 tokens, KV en BF16 y sin especulacion, con una duracion total de unos 5 minutos incluyendo ambas cargas.

## Requisitos de hardware

- VRAM: el archivo pesa 167,43 GiB. En la configuracion documentada de TP=2 se reparte entre dos AMD Radeon AI PRO R9700 de 32 GiB (`gfx1201`), con torre de vision y embeddings residiendo en RAM del host.
- RAM del host: `host-pool-mib: 131072`, `TTM_MIN_MIB: 167000`, `TTM_TARGET_MIB: 204800`, `RAD_MIN_MIB: 171450`.
- GPU objetivo: AMD RDNA4 (`gfx1201`), en concreto la Radeon AI PRO R9700. No es compatible con GGUF ni safetensors, por lo que no puede cargarse en llama.cpp, Ollama, vLLM o TGI.
- GPU de consumo: no entra en una GPU consumer individual; el modelo solo cabe repartido en dos tarjetas de 32 GiB con TP=2 exacto.
- Despliegue: exclusivamente mediante el motor radiance 2.12.0 (probado con `2.12.0-pr1564`), con kernels `libr4d`, `libavx` y `spechub`.
- Latencia y throughput: no disponibles de forma directa; la especulacion con `num-speculative-tokens: 3` y el MTP acoplado reducen la latencia de decodificacion, y el smoke KLD de 20 segundos para 768 posiciones es el unico punto de referencia publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| frank8465/Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance | 422B totales / 24B activos | Hasta 1,57M en TP=2 | `.rad` | mistral-5-ecosystem-open-weight-license | 2x Radeon AI PRO R9700 32 GiB |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | No disponible | Safetensors (nativo) | No disponible | No disponible (peso de 240,52 GiB) |
| Otras cuantizaciones del mismo NemoChonk-Flash | 422B / 24B | Depende de la configuracion | GGUF / safetensors | Depende | No disponible |

La unica comparativa documentada es frente al checkpoint nativo, del que esta version representa el 69,6 % del tamano con KL medio 0,015111. Para modelos de 400B+ de otros autores los datos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con radiance 2.12.0; no hay conversion probada a GGUF, safetensors ni otros motores.
- Idioma de entrenamiento declarado exclusivamente ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta validado.
- La cuantizacion en 2 y 3 bits de los expertos enrutados implica que algunos slices puedan degradarse: en `prose+tools` el top-1 cae al 96,875 % con KL medio 0,043259.
- La licencia `mistral-5-ecosystem-open-weight-license` (otra, no estandar) puede imponer restricciones al uso comercial; es necesario revisar `LICENSE.md` antes de producción.
- Riesgo de alucinacion propio de modelos MoE con cuantizacion agresiva; los datos de KLD no cubren tareas de generacion larga ni razonamiento complejo.
- La configuracion de servicio depende de `kv-streaming: on` y del respaldo en RAM del host, lo que exige al menos 128 GiB de RAM y configuracion TTM/RAD especifica.
- No se han publicado benchmarks estandar de calidad ni evaluaciones de sesgo o seguridad.
- El snapshot corresponde a una revision concreta (`5941d164`) del modelo base; futuras revisiones pueden no ser compatibles.
- Verificar la integridad del archivo mediante el SHA256 `cc265ff3cbc2782a5d901fed6682a8b5ad5666ae0d1cafc46afe416b3530ef06`.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Nemochonk-Flash-422B-A24B-u2u3exps-tp2-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
