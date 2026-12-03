# karwin7664/VX-P6-Uncensored-NL3-CNY256

## Resumen

VX-P6-Uncensored-NL3-CNY256 es una cuantización no lineal de 3 bits (`NL3_32` / `NL3_8`) del modelo orcarouter/Qwen3.8-Flash-Next-Uncensored, publicado por el usuario karwin7664 bajo licencia Apache 2.0. Se trata de una variante "abliterated" (sin censura) del modelo base Qwen/Qwen3.8-Flash-Next, con arquitectura MoE identificada internamente como `qwen4exp`, 48 capas y una configuración de expertos `512E-K10`. El resultado es un artefacto de aproximadamente 86,2 GB en formato GGUF que empaqueta 176.943.899.520 parámetros totales.

La relevancia técnica del modelo no reside en el modelo en sí, sino en el formato de cuantización propietario que introduce: tipos de tensor `NL3_32` y `NL3_8` (3 bits empaquetados en L4) con decodificación nativa mediante kernels CUDA/Tensor Core del motor VoltaXceed. Este motor, desarrollado por el mismo autor, permite ejecutar el modelo en 4× Tesla V100 de 16 GB (64 GB de VRAM total), algo imposible con `llama.cpp` estándar, que no soporta los tipos `NL3_*`. Adicionalmente, el repositorio incluye un drafter de decodificación especulativa (`mtp.vxd`, 1,89 GB) que multiplica el throughput por 2,58×.

El modelo está orientado a inferencia en inglés, coreano y chino, con cuantización calibrada específicamente sobre el modelo sin censura en `Q8_0`, sin reutilizar bytes del modelo base. Su ecosistema es cerrado: requiere VoltaXceed >= v0.1.1 y no es compatible con el stack convencional de llama.cpp, Ollama o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`general.architecture == "qwen4exp"`), 48 capas, 512 expertos con top-10 (`512E-K10`) |
| Parametros totales | 176.943.899.520 |
| Parametros activos | No disponible (configuracion `512E-K10` implica 10 expertos activos por token, pero no se indica el recuento exacto de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `NL3_32` y `NL3_8` (3 bits no lineal, empaquetado L4, block-LDLQ con Hessiano column-Nystrom rank-256) para capas MoE enrutadas; `IQ4_NL` para la tabla PLE; fuente en `Q8_0` |
| Idiomas soportados | Ingles (en), coreano (ko), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4 shards) + `mtp.vxd` (drafter propietario) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de 48 capas y 512 expertos con top-10 activos por token, según la arquitectura `qwen4exp` declarada en los metadatos. La variante publicada aquí es una cuantización, no un reentrenamiento: no se aportan datos sobre el corpus de entrenamiento, el numero de tokens, ni si el modelo original uso RLHF o DPO. El autor indica que la cuantización se realizo al 100% desde el checkpoint `Qwen3.8-Flash-Next-Uncensored-Q8_0` (`copied_from_base_models_bytes = 0`), con una imatrix calibrada sobre 300K tokens y un Hessiano column-Nystrom de rango 256 combinado con block-LDLQ.

La innovacion técnica principal es el esquema de cuantizacion no lineal de 3 bits `NL3_32`/`NL3_8`, que empaqueta los pesos en formato L4 y se decodifica mediante kernels CUDA/Tensor Core especificos de VoltaXceed. El repositorio separa los tensores densos y de atencion (shards 1-3, 55,5 GB, residentes en VRAM) de la tabla PLE cuantizada a `IQ4_NL` (shard 4, 28,8 GB, mapeada desde la page cache de RAM del host). Ademas, incluye un drafter MTP de una capa (`mtp.vxd`, huella `5a393b88a1ee86be`) que genera entre 1 y 7 tokens candidatos en ~1,7 ms y los verifica en una sola pasada paralela contra el modelo objetivo, con 0 discrepancias garantizadas por verificacion exacta.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Razonamiento y generacion de codigo, con rendimiento medido en tareas de codigo (KO Code y EN Code) dentro de los benchmarks del autor.
- Generacion de prosa y salida estructurada (KO Struct, EN Struct) con throughput medido.
- Decodificacion especulativa integrada mediante `mtp.vxd` (MTP de 1 capa) y, opcionalmente, un drafter DFlash2 externo (`vx-p6-ko-dflash2-gen3`) para configuraciones 4+1 GPU.
- Servidor HTTP compatible con la API de OpenAI a traves de `vx serve`.
- Modo sin censura ("abliterated"): el modelo ha sido despojado de las capas de rechazo del modelo base.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Despliegue en hardware Volta legacy: el modelo permite ejecutar un MoE de ~177B parametros en 4× Tesla V100-16GB (64 GB) gracias a la cuantizacion NL3 y al mapeo del shard PLE desde RAM. Es el escenario principal y el unico verificado por el autor.
- Servicio conversacional multilingue (en/ko/zh) con API compatible OpenAI: mediante `vx serve` se puede exponer un endpoint HTTP para integrar en aplicaciones de chat, con throughput medido de 297,48 tok/s en configuracion MTP.
- Generacion de codigo en coreano e ingles: los benchmarks del autor miden 293,9 tok/s en KO Code y 330,2 tok/s en EN Code con el drafter MTP incluido, lo que lo hace viable para asistentes de codigo de baja latencia.
- Investigacion sobre cuantizacion extrema: el repositorio incluye el manifiesto completo de cuantizacion (`manifest.json`), checksums SHA-256 y los ficheros de popularidad de enrutamiento de expertos (144M filas), utiles para estudiar tecnicas de cuantizacion no lineal en MoE.
- Evaluacion de decodificacion especulativa: el par `mtp.vxd` + DFlash2 permite comparar estrategias de drafting (MTP puro, MTP + incoai-dflash2, MTP + vx-p6-ko-dflash2-gen3) con metricas de aceptacion (τ) y throughput por categoria.
- Escenarios que requieren contenido sin filtros: al ser una variante abliterated, se orienta a investigacion sobre alineamiento y a aplicaciones donde las capas de rechazo del modelo base resultan un obstaculo, siempre bajo la responsabilidad del desplegador.
- Generacion de texto estructurado de alto throughput: 345,1 tok/s en KO Struct y 388,1 tok/s en EN Struct con MTP, adecuado para pipelines de extraccion o formateo masivo.

## Benchmarks y rendimiento

Los unicos datos publicados son los del autor, medidos en 4× Tesla V100-SXM2-16GB NVLink 2.0 a 1.053 MHz, con 12 prompts de 512 tokens, KV en f16, relax 0,30 y 0 discrepancias.

| Configuracion de drafter | Global (tok/s) | Aceleracion | Aceptados / Win (τ) | Coreano medio | Ingles medio | KO Prosa | EN Prosa | KO Codigo | EN Codigo | KO Struct | EN Struct |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Sin MTP (`chain0`) | 115,22 | 1,00× | 1,000 | 114,9 | 115,6 | 114,9 | 115,5 | 114,7 | 115,8 | 115,0 | 115,4 |
| + `mtp.vxd` legacy (referencia) | 292,47 | 2,54× | 4,197 | 275,5 | 311,7 | 223,3 | 263,4 | 285,9 | 313,0 | 343,1 | 379,9 |
| + `mtp.vxd` universal incluido (4 GPU) | 297,48 | 2,58× | 4,270 | 276,5 | 321,9 | 219,8 | 269,3 | 293,9 | 330,2 | 345,1 | 388,1 |
| + `mtp.vxd` + `incoai-dflash2` (B=16, 4+1) | 304,77 | 2,65× | 4,529 | 271,4 | 347,5 | 220,3 | 276,5 | 268,3 | 393,5 | 359,0 | 403,9 |
| + `mtp.vxd` + `vx-p6-ko-dflash2-gen3` (4+1) | 315,47 | 2,74× | 4,621 | 288,0 | 348,7 | 234,9 | 277,2 | 291,4 | 378,8 | 366,8 | 424,3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden exclusivamente throughput de decodificacion, no calidad de respuesta.

## Requisitos de hardware

- VRAM: 64 GB en total para los shards 1-3 (55,5 GB residentes en VRAM) mas el shard 4 (28,8 GB de tabla PLE) mapeado desde la page cache de RAM del host. Configuracion verificada: 4× Tesla V100-SXM2-16GB con NVLink 2.0.
- GPU recomendadas: Tesla V100 de 16 GB (unica configuracion verificada por el autor). No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo individual; el modelo requiere un entorno multi-GPU de 64 GB mas RAM de host suficiente para el shard PLE de 28,8 GB.
- Despliegue: exclusivamente mediante VoltaXceed >= v0.1.1 (comandos `vx chat`, `vx serve`, `vx-spec bench`). No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que los tipos `NL3_32`/`NL3_8` no estan soportados por el stack estandar.
- Configuracion opcional 4+1: anadir una quinta GPU para el drafter DFlash2 (`VX_DFLASH2_DEVICE=4`) eleva el throughput a 315,47 tok/s.
- Latencia y throughput: 115,22 tok/s sin decodificacion especulativa; 297,48 tok/s con `mtp.vxd`; 315,47 tok/s con `mtp.vxd` + `vx-p6-ko-dflash2-gen3`. El drafter MTP ocupa ~0,48 GB por GPU en TP-4 y tarda ~1,7 ms en generar 1-7 candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor | Notas |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-NL3-CNY256 | 176,9B (MoE 512E-K10) | No disponible | GGUF NL3/IQ4_NL | Apache 2.0 | VoltaXceed | Cuantizacion 3 bits propietaria, abliterated, drafter MTP incluido |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | No disponible | No disponible | No disponible (fuente Q8_0) | No disponible | No disponible | Modelo base sin censura del que deriva esta cuantizacion |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | No disponible | Modelo original de Qwen; arquitectura `qwen4exp` |
| mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF | No disponible | No disponible | GGUF estandar | No disponible | llama.cpp | Cuantizacion GGUF convencional del mismo modelo sin censura; compatible con el stack estandar |

No se dispone de datos de benchmarks de calidad para establecer una comparacion de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Ecosistema cerrado: requiere VoltaXceed >= v0.1.1 y kernels CUDA especificos. No funciona en llama.cpp, Ollama, vLLM ni TGI. Esto limita drasticamente la portabilidad y el soporte.
- Hardware muy especifico: la unica configuracion verificada es 4× Tesla V100-16GB con NVLink. No hay validacion en A100, H100 ni GPU de consumo.
- Modelo abliterated: las capas de rechazo han sido eliminadas, por lo que puede generar contenido danino, ofensivo o ilegal. El desplegador asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de alucinacion ni la degradacion introducida por la cuantizacion de 3 bits.
- Idiomas limitados a ingles, coreano y chino; no se documenta soporte de castellano ni de otras lenguas.
- Longitud de contexto no documentada; no se puede planificar su uso en tareas de contexto largo sin verificacion empirica.
- Cuantizacion de 3 bits: aunque el autor reporta calibracion con imatrix de 300K tokens y Hessiano rank-256, la perdida de calidad frente al `Q8_0` de origen no esta cuantificada en la informacion disponible.
- El shard PLE (28,8 GB) se mapea desde RAM del host, por lo que el rendimiento depende de la page cache y de la memoria del sistema; no es un modelo puramente VRAM-resident.
- El drafter `mtp.vxd` y el DFlash2 opcional son artefactos propietarios del mismo autor; su disponibilidad futura y mantenimiento no estan garantizados.
- Repositorio con 329 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, lo que implica escaso soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Modelo base sin censura: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion GGUF alternativa: https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
