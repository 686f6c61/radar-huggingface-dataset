# loom-fun/Inkling-2-Mini-inco-dflash2-GGUF

## Resumen

Inkling-2-Mini Inco AI DFlash2 drafter (GGUF Q8_0) es una conversion independiente a formato GGUF del modelo borrador (drafter) DFlash2 desarrollado por Inco AI para el modelo objetivo Inkling-2-Mini. No se trata de un modelo generativo autonomo, sino de un componente especializado en decodificacion especulativa: predice bloques de tokens que el modelo principal verifica despues, acelerando la inferencia sin alterar la salida final. El autor de la conversion es loom-fun, que publica el artefacto bajo licencia Apache-2.0.

El modelo cuenta con 494.491.136 parametros (aproximadamente 494 millones) y se distribuye como un unico fichero GGUF Q8_0 de 537.695.136 bytes (unos 0,5 GB). Su arquitectura se basa en la propuesta DFlash (block diffusion for flash speculative decoding), descrita en el paper arXiv:2602.06036 de Jian Chen, Yesheng Liang y Zhijian Liu (z-lab). La relevancia actual radica en que permite desplegar decodificacion especulativa exacta sobre Inkling-2-Mini en entornos que trabajan con GGUF, como llama.cpp u Ollama, sin necesidad de reentrenar ni modificar el modelo objetivo.

La conversion se ha verificado tensor a tensor: los 82 tensores del fichero son identicos bit a bit a los de la version de la comunidad `maternion/Inkling-2-Mini-DFlash2-GGUF`, y los hashes de fichero solo difieren en el orden de los metadatos de cabecera KV. El drafter esta pensado para usarse junto a `loom-fun/unsloth-Inkling-2-Mini-loom`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (block diffusion drafter) para decodificacion especulativa; transformer borrador con dynamic-conv y selector codebook |
| Parametros totales | 494.491.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`dflash2-inco-Q8_0.gguf`) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash, una tecnica de difusion por bloques (block diffusion) orientada a la generacion rapida de borradores. En lugar de predecir token a token, el drafter propone bloques de tokens que el modelo objetivo valida en paralelo; el resultado es exacto, ya que la salida con borrador coincide semilla a semilla con la salida sin borrador, tal como afirma la model card. Los pesos incluyen tensores especificos de la arquitectura, como kernels de convolucion dinamica y un codebook de selector, ademas de las normas y embeddings copiados del checkpoint objetivo.

Los pesos originales provienen de `incoai/Inkling-2-Mini-DFlash2` (revision `4f9088ea66c21f2b99ed657d1941c306b03e84d2`), con `model.safetensors` de sha256 `217980ab00d116693fa5946df7bbfd967caf5fac1f529afd541fbd470ddb54ee`. La conversion a GGUF se realizo con el script `inco_dflash2_to_gguf.py`, que copia los metadatos `tokenizer.ggml.*` y el tensor `token_embd_norm.weight` desde `unsloth/Inkling-2-Mini-GGUF` (revision `8078d149`). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre Inkling-2-Mini.
- Prediccion por bloques (block diffusion), no autoregresiva token a token.
- Verificacion exacta: la salida final es identica a la del modelo sin drafter.
- Integracion con el ecosistema GGUF (llama.cpp y derivados).
- No es un modelo conversacional autonomo: no genera respuestas por si mismo.
- Soporte de tool calling, agentes o vision: no disponible (depende del modelo objetivo, no del drafter).
- Capacidades multilingues: no disponible.

## Casos de uso

- Aceleracion de inferencia local de Inkling-2-Mini: emparejar este drafter con el modelo objetivo en llama.cpp para reducir la latencia por token mediante decodificacion especulativa, manteniendo la salida exacta.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar solo unos 0,5 GB en Q8_0, el drafter deja la mayor parte de la VRAM para el modelo objetivo.
- Servicios de chat de baja latencia: usar el drafter para disminuir el tiempo hasta el primer token y el tiempo por token en aplicaciones conversacionales servidas con backend GGUF.
- Pipelines de generacion de codigo interactivos: reducir la latencia percibida en asistentes de codigo que corren sobre Inkling-2-Mini en local.
- Experimentacion e investigacion en decodificacion especulativa: servir como referencia reproducible (82 tensores verificados bit a bit) para comparar tecnicas de drafting.
- Validacion de conversiones GGUF: usar los hashes y la verificacion tensor a tensor como base para auditar otras conversiones de drafters.
- Entornos sin acceso a safetensors: permitir el uso del drafter DFlash2 en herramientas que solo aceptan GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo confirma la equivalencia exacta de la salida (drafted output equals undrafted output seed for seed) y la identidad bit a bit de los 82 tensores frente a la version de la comunidad; no se aportan cifras de speedup, throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB para el drafter en Q8_0 (537.695.136 bytes de pesos).
- VRAM total: la del drafter mas la del modelo objetivo Inkling-2-Mini en la cuantizacion elegida.
- GPU recomendadas: cualquier GPU con al menos ~1 GB libre adicional respecto al modelo objetivo; tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090 son suficientes para el drafter.
- Cabe en GPU de consumo: si, el drafter por si solo cabe en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: llama.cpp y frontends compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints alojados.
- Latencia y throughput: no disponible (no se publican cifras de aceleracion).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-fun/Inkling-2-Mini-inco-dflash2-GGUF | 494 M | GGUF Q8_0 | Drafter DFlash2 para Inkling-2-Mini | Apache-2.0 | Hugging Face |
| maternion/Inkling-2-Mini-DFlash2-GGUF | 494 M | GGUF Q8_0 | Drafter DFlash2 (mismos tensores) | no disponible | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | 494 M | safetensors | Drafter DFlash2 original | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo objetivo | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Inkling-2-Mini no produce respuestas utiles.
- Solo se publica cuantizacion Q8_0; no hay variantes Q4, Q5 ni FP16 en este repositorio.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones idiomaticas propias; estos dependen del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo y de los pesos originales de Inco AI antes de desplegar en produccion.
- Los hashes de fichero difieren de la version de la comunidad por el orden de metadatos de cabecera KV; la equivalencia de pesos es bit a bit, pero no de fichero completo.
- El rendimiento real (speedup) depende de la implementacion de decodificacion especulativa, del hardware y de la carga; no hay cifras publicadas.
- La fecha de creacion del repositorio (2026-12-02) y las referencias al paper arXiv:2602.06036 deben tratarse como datos tal cual figuran en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/loom-fun/Inkling-2-Mini-inco-dflash2-GGUF
- Modelo base: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF del objetivo: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio que lo usa: https://huggingface.co/loom-fun/unsloth-Inkling-2-Mini-loom
- Version de la comunidad: https://huggingface.co/maternion/Inkling-2-Mini-DFlash2-GGUF
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Repositorio DFlash: https://github.com/z-lab/dflash
- Pull request del layout GGUF: https://github.com/gufo-org/gufo/pull/1527
