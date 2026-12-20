# caffentrager/NemoChonk-Nano-95B-A7B-Preview-MTP-MXFP4-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MTP-MXFP4-GGUF es un sidecar GGUF independiente de 1,74 GiB (1.872.650.144 bytes) que contiene exclusivamente los 27 tensores de la capa de Multi-Token Prediction (MTP) del modelo NemoChonk-Nano-95B-A7B-Preview, extraidos byte a byte sin recuantizacion del GGUF MXFP4 original. Lo publica el usuario caffentrager en Hugging Face y esta pensado para el runtime AmpereXceed / CUDAXceed (v0.6.0 o superior), que lo detecta automaticamente al colocarlo junto a una cuantizacion `.fitq` del modelo base.

El proposito del artefacto es habilitar decodificacion especulativa MTP sin necesidad de descargar el GGUF completo de aproximadamente 60 GB. El modelo base pertenece a la familia Mistral 5, con arquitectura `mistral5_mtp` y profundidad MTP de 3, y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License. El sidecar no es un modelo autonomo: es un componente auxiliar (drafter) que acelera la inferencia del modelo objetivo.

La relevancia practica es inmediata para quienes ya ejecutan el modelo base en GPUs de gama consumer: segun las mediciones del autor en una RTX 3070 de 8 GB, la activacion de MTP produce incrementos de throughput de entre el 24 % y el 37 % segun configuracion de contexto y cuantizacion de KV cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `mistral5_mtp` (Multi-Token Prediction, sidecar drafter) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no inferir tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el sidecar; el modelo objetivo soporta hasta 256K segun los ejemplos de la model card |
| Tipos de cuantizacion | MXFP4 (tipo 39), BF16 (tipo 30) y F32 (tipo 0) en los tensores internos; sin recuantizacion |
| Idiomas soportados | no disponibles (la model card menciona prompts en ingles y coreano en las pruebas) |
| Licencia | mistral-5-ecosystem-open-weight-license (attribution: 2026 - Mistral) |
| Formato de pesos | GGUF (`mtp.gguf`), alineacion 32 |

## Arquitectura y entrenamiento

El sidecar expone la cabeza de Multi-Token Prediction del modelo base, con `mistral5.mtp.depth = 3`. Los 27 tensores `blk.40.*` del GGUF original se remapean al contrato `mistral5_mtp` de AmpereXceed: `blk.40.nextn.{enorm,hnorm,eh_proj,shared_head_norm}` pasan a `mtp.{norm_e,norm_h,proj,norm}`, `blk.40.ffn_pre_exp_norm` a `mtp.blk.0.ffn_shortcut_norm`, `blk.40.ffn_latent_{down,up}` a `mtp.blk.0.ffn_routed_{down,up}`, y los 19 tensores restantes a `mtp.blk.0.*`. La extraccion es byte a byte, sin recuantizacion, y el script `extract_mistral5_mtp.py` se incluye en el repositorio para reproducibilidad.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base. La innovacion tecnica destacable es el uso de MTP como mecanismo de decodificacion especulativa: el drafter propone varios tokens por paso y el modelo objetivo los verifica, con un modo `--no-relax` que garantiza paridad exacta de verificacion respecto a ejecutar sin drafter.

## Capacidades

- Decodificacion especulativa MTP con profundidad 3 para acelerar la generacion del modelo objetivo.
- Verificacion con paridad exacta (`--no-relax`): cero degradacion adicional de calidad frente a ejecutar sin drafter.
- Descubrimiento automatico por `vx serve` de AmpereXceed al colocar `mtp.gguf` junto a `model.fitq`.
- Compatibilidad con cuantizaciones FITQ de 2,0 a 4,0 bpw y con builds GGUF estandar del modelo base.
- Soporte de contextos largos en el modelo objetivo (hasta 256K con KV cache en Q4).
- No es un modelo generativo autonomo: no genera texto por si mismo, solo asiste al modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local en GPU consumer: colocar `mtp.gguf` junto a una cuantizacion FITQ 3,5 bpw del modelo base en una RTX 3070 de 8 GB para pasar de unos 30,6 tok/s a unos 41,4 tok/s en contexto de 8K con KV en FP16, segun las mediciones del autor.
- Despliegue con contexto extendido: usar la configuracion de 32K con KV FP16 (aproximadamente 41 tok/s) o 256K con KV Q4 (aproximadamente 35,7 tok/s) sin superar los 7,8 GiB de VRAM pico.
- Verificacion de calidad en pipelines de evaluacion: ejecutar con `--no-relax` para confirmar que la decodificacion especulativa no altera las salidas respecto a `--no-drafter` a temperatura 0.
- Servidores de un solo slot con baja latencia: el modo `--slots 1` con MTP reduce el tiempo por token en tareas de codigo y prosa estructurada, donde el autor reporta aceptacion media de borrador (`E[τ]`) entre 3,66 y 5,02.
- Ahorro de ancho de banda y almacenamiento: evitar la descarga del GGUF completo de aproximadamente 60 GB cuando solo se necesita habilitar MTP sobre una cuantizacion FITQ ya disponible.
- Integracion en flujos de trabajo con AmpereXceed/CUDAXceed: el sidecar se integra sin cambios de configuracion en versiones v0.6.0 o superiores del runtime.

## Benchmarks y rendimiento

Mediciones del autor en RTX 3070 8 GB (sm_86), Ryzen 5 5600, 60 GiB DDR4, Ubuntu 26.04, CUDA 13.1, temperatura 0, `enable_thinking=False`, `--slots 1`, suite de 5 prompts en ingles y coreano (Run #2), sobre NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw:

| Config | Med5 (tok/s) | Mean5 (tok/s) | EN Struct (E[τ]) | KO Code (E[τ]) | EN Code (E[τ]) | Prefill (tok/s) | VRAM pico |
|---|---|---|---|---|---|---|---|
| `24dee70` 8K f16 (MTP OFF) | 30,57 | 31,21 | 32,83 | 30,57 | 29,84 | 5K: 1.681,1 | 7.602 MiB |
| `v0.6.0` 8K f16 (`--no-relax`) | 41,44 (+35,6 %) | 42,68 (+36,8 %) | 57,62 (4,49) | 44,35 (3,82) | 41,44 (3,88) | 5K: 1.777,0 | 7.701 MiB |
| `v0.6.0` 8K f16 (default) | 41,27 (+35,0 %) | 41,71 (+33,6 %) | 58,33 (4,74) | 44,47 (3,82) | 41,27 (3,66) | 5K: 1.777,5 | 7.754 MiB |
| `v0.6.0` 32K f16 (default) | 40,97 (+36,2 %) | 40,78 (+33,5 %) | 55,98 (5,02) | 44,98 (4,13) | 40,97 (3,94) | 5K: 1.788 · 15,8K: 1.808 · 26,4K: 1.713 | 7.670 MiB |
| `v0.6.0` 256K q4 (default) | 35,67 (+28,2 %) | 34,68 (+23,7 %) | 45,88 (4,65) | 38,10 (3,76) | 35,67 (3,88) | 5K: 1.103 · 25,5K: 1.158 | 7.714 MiB |

Paridad de verificacion exacta: 3 de 3 completaciones identicas (100 %) entre `--no-drafter` y `--no-relax` con `mtp=depth=3` a temperatura 0 sobre prompts estructurados, de codigo y de prosa en coreano.

## Requisitos de hardware

- VRAM del sidecar: 1,74 GiB de pesos; la VRAM total depende del modelo objetivo y de la KV cache, no solo del sidecar.
- Configuracion medida por el autor: RTX 3070 de 8 GB con modelo objetivo FITQ 3,5 bpw, pico de 7,6-7,8 GiB de VRAM segun contexto y cuantizacion de KV.
- Cabe en GPU consumer de 8 GB con cuantizaciones FITQ de 2,0 a 4,0 bpw y KV en FP16 (hasta 32K) o Q4 (hasta 256K).
- GPU recomendadas: RTX 3070 8 GB (medida por el autor); no hay datos publicados para A100, H100 u otras.
- Despliegue: runtime AmpereXceed / CUDAXceed v0.6.0 o superior mediante `vx serve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 35,7-41,4 tok/s de generacion y 1.103-1.808 tok/s de prefill en la RTX 3070 segun configuracion.
- Requiere `--opt-in kv_q4` para KV en Q4 en el modo de 256K.

## Comparativa con modelos similares

No se han publicado comparativas con otros sidecars MTP en la informacion disponible. Como referencia interna, la comparativa relevante es frente al mismo modelo objetivo sin drafter (MTP OFF), donde el sidecar aporta entre +23,7 % y +36,8 % de throughput segun configuracion, con paridad exacta de verificacion en modo `--no-relax`.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Modelo base sin MTP (`--no-drafter`) | no disponible | hasta 256K | 30,57 tok/s Med5 en 8K f16 | mistral-5-ecosystem-open-weight-license | FITQ / GGUF |
| Este sidecar MTP | no disponible | depende del objetivo | 41,44 tok/s Med5 en 8K f16 | mistral-5-ecosystem-open-weight-license | GGUF (1,74 GiB) |
| Otros sidecars MTP | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo NemoChonk-Nano-95B-A7B-Preview no puede generar texto.
- La paridad exacta se refiere solo a la verificacion de decodificacion especulativa; tanto el objetivo `.fitq` como los tensores MTP MXFP4 estan cuantizados y no son BF16.
- Derivados con fine-tuning agresivo, abliteracion o poda de expertos (REAP) pueden reducir la aceptacion del borrador (`E[τ]`) y, por tanto, la aceleracion.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Mistral 5 Ecosystem Open-Weight License: revisar `LICENSE.md` antes de uso comercial; requiere atribucion (2026 - Mistral).
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni comportamiento fuera de las pruebas en ingles y coreano.
- Dependencia de un runtime concreto (AmpereXceed / CUDAXceed v0.6.0+); no hay soporte documentado en otros motores de inferencia.
- El repositorio no tiene descargas ni likes registrados en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/caffentrager/NemoChonk-Nano-95B-A7B-Preview-MTP-MXFP4-GGUF
- Script de extraccion: `extract_mistral5_mtp.py` (incluido en el repositorio)
- Sumas de verificacion: `SHA256SUMS.txt` (incluido en el repositorio; SHA256 de `mtp.gguf`: `863e6cee0b04b791d0fc893a473c752aa01933ddce2852873eb4c73bb6b1b0c4`)
- Licencia: `LICENSE.md` (incluido en el repositorio)
- Paper, blog, demo o repositorio adicional: no disponibles en la informacion proporcionada.
