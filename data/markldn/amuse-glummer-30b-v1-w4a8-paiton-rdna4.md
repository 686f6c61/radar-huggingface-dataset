# markldn/Amuse-Glummer-30B-v1-W4A8-Paiton-RDNA4

## Resumen

Amuse-Glummer-30B-v1 W4A8 Paiton RDNA4 es una cuantización de 4 bits en formato `paiton-glimmer-w4g128-v1` del finetune creativo TheDrummer/Amuse-Glummer-30B-v1, a su vez derivado del modelo base meta-models/Muse-Glimmer-1.5-30B. La publica markldn con el objetivo de permitir la ejecución local del modelo completo en una única GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB) mediante el contenedor vLLM de Paiton con ROCm.

El repositorio ocupa unos 19,5 GB en total y combina pesos cuantizados en INT4 W4A8 para las capas lineales con `embed_tokens` y `lm_head` en INT8, mientras mantiene en BF16 las normas y el torre de visión. El contexto declarado llega hasta 262.144 tokens con caché KV en FP8.

Su interés radica en que demuestra un flujo de cuantización sin calibración (RTN con clipping MSE-óptimo por grupo y rotación Walsh-Hadamard) que preserva los pesos del finetune y permite servir un modelo de 30B con decodificación especulativa (drafter DFlash2) a velocidades medidas de 78,9 tok/s en una GPU de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family Muse-Glimmer); cuantizacion W4A8 con rotacion Walsh-Hadamard en sitios lineales seleccionados |
| Parametros totales | 30B (segun el nombre del modelo base; no verificado respecto al recuento de parametros) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (cache KV en FP8) |
| Tipos de cuantizacion | INT4 simetrico W4A8, grupo 128, escalas BF16 (sitios lineales); INT8 rowwise (embed_tokens y lm_head); BF16 sin cambios (normas y vision tower). Formato: `paiton-glimmer-w4g128-v1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a `USAGE_POLICY.md` y `LICENSE` del modelo base) |
| Formato de pesos | safetensors (trunk W4A8, vision BF16, norms BF16); libreria `paiton`, ejecutable en vLLM + ROCm |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del finetune TheDrummer/Amuse-Glummer-30B-v1, que a su vez parte de meta-models/Muse-Glimmer-1.5-30B. La cuantización aplica, en las capas lineales rotadas (`mlp.gate_proj`, `mlp.up_proj`, `self_attn.q_proj`, `k_proj`, `v_proj` y `gate_proj`), una rotación block-diagonal Sylvester Walsh-Hadamard-128 seguida de INT4 simétrico con grupo 128 y escala BF16. Las capas lineales planas (`mlp.down_proj` y `self_attn.o_proj`) se cuantizan en INT4 simétrico sin rotación, y tanto `embed_tokens` como `lm_head` en INT8 rowwise con `weight_rowscale = rowamax / 127`.

A diferencia de la versión GPTQ calibrada de EliovpAI, esta conversión usa RTN con clipping por grupo MSE-óptimo y smart-sign, sin dataset de calibración, con el fin de preservar los pesos del finetune. Los errores medios relativos de reconstrucción medidos sobre las 52 capas son 0,09682–0,09744 en los sitios rotados, 0,10317 en `mlp.down_proj`, 0,10376 en `self_attn.o_proj`, 0,010829 en `lm_head` y 0,014359 en `embed_tokens`. El torre de visión se conserva en BF16 (~3,6 GB) y coincide con el esquema de Paiton, aunque el contenedor `20261224-r1` lo ejecuta en modo solo texto.

El runtime de Paiton verifica los SHA256 contra `/opt/paiton/release/checkpoint.lock.json`; el repositorio incluye un `checkpoint.lock.override.json` con los hashes de estos pesos y deja intactos los del drafter base. Se admite un drafter opcional EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 para decodificación especulativa, que se puede desactivar con `--without drafter`.

## Capacidades

- Generación de texto y conversación multirronda con contexto declarado de hasta 262.144 tokens.
- Escritura creativa y narrativa, motivación principal del finetune Amuse-Glummer.
- Modo razonamiento explícito (etiquetas think), activado en la prueba de humo con salida coherente.
- Generación de texto en varios pasos con decodificación especulativa mediante el drafter DFlash2 compatible.
- Vision: el torre de visión BF16 está incluido en los pesos, pero no se habilita en el contenedor `20261224-r1` (`--vision` no activado).
- Tool calling, function calling y uso de agentes: no documentado en la información disponible.
- Capacidades multilingües: no disponibles / no documentadas.

## Casos de uso

- Escritura creativa asistida: el modelo está afinado para generación narrativa y, con 262.144 tokens de contexto, puede mantener continuidad en manuscritos largos sin recortar capítulos previos.
- Generación de guiones y diálogos largos: el contexto largo y el modo think permiten mantener personajes y tramas coherentes a lo largo de múltiples escenas.
- Servicio de chat conversacional de alta longitud en producción: el despliegue vLLM con `--max-num-seqs 16` y 262.144 tokens sirve conversaciones largas con batching, adecuado para clientes con cuotas de contexto elevadas.
- Inferencia local en estación de trabajo AMD: con 19,5 GB de pesos cabe en una Radeon AI PRO R9700 (32 GB) y permite a desarrolladores sin GPU NVIDIA ejecutar un modelo de 30B sin salir de ROCm.
- Prototipado de decodificación especulativa: sirve para validar pipelines con drafter DFlash2 y medir TTFT/throughput (106 ms TTFT y 78,9 tok/s en la prueba publicada) antes de pasar a producción.
- Evaluación de métodos de cuantización: el repositorio documenta RMSE por grupo y capa, útil para comparar RTN-MSE con GPTQ sobre el mismo modelo base.
- Reescritura y expansión de textos con estilo controlado: caso razonable del finetune creativo cuando se requiere mantener tono y continuidad en documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento son de la prueba de humo en R9700 con el contenedor `20261224-r1`: 64 SHA256 superados, carga limpia con 31,8/31,9 GiB de VRAM libres, `--gpu-memory-utilization 0.9`, FP8 KV, 262.144 tokens de longitud y 16 secuencias máximo; primera petición (`max_tokens=256`, thinking activado, drafter DFlash2 base) con 106 ms de TTFT y 78,9 tok/s de decodificación.

## Requisitos de hardware

- GPU AMD Radeon AI PRO R9700 (gfx1201, 32 GB) como destino principal; en la prueba publicada carga con 31,8–31,9 GiB libres y `--gpu-memory-utilization 0.9`.
- La cuantización W4A8 (formato `paiton-glimmer-w4g128-v1`) está implementada específicamente para ROCm y RDNA4; no hay soporte documentado para CUDA ni otros backends.
- VRAM estimada: el repositorio pesa ~19,5 GB en disco (trunk ~15 GB, vision BF16 ~3,6 GB, norms ~2,7 MB); con caché KV FP8 a 262.144 tokens y lotes de 16 secuencias, el modelo cabe en 32 GB según la prueba de humo (31,9 GiB disponibles).
- Despliegue: contenedor `ghcr.io/eliovp/paiton-vllm-plugin:muse-glimmer-1.5-30b-rocm10-vllm033-20261224-r1` con vLLM y plugin Paiton; llama.cpp, Ollama y TGI no están soportados.
- Latencia y throughput: 106 ms TTFT, 78,9 tok/s de decodificación en la primera petición con thinking y drafter activo.
- El contenedor exige `--device /dev/kfd`, `--device /dev/dri/renderD128`, accesos al grupo correspondiente y `--ipc host`; el torre de visión cuenta contra la VRAM aunque no se use.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Contexto | Rendimiento medido | Licencia | Despliegue |
|---|---|---|---|---|---|
| Amuse-Glummer-30B-v1 W4A8 Paiton RDNA4 | W4A8 RTN con rotación Walsh-Hadamard | 262.144 tokens (KV FP8) | 78,9 tok/s decode en R9700 | Apache 2.0 | vLLM/ROCm con Paiton |
| TheDrummer/Amuse-Glummer-30B-v1 | BF16 (finetune original) | no disponible | no disponible | Apache 2.0 | vLLM/HF (requiere GPU de mayor VRAM) |
| EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4 | W4A8 (drafter DFlash2) | no disponible | se usa como drafter en esta versión | no disponible en la búsqueda | vLLM/ROCm con Paiton |
| Modelo base GPTQ de EliovpAI | GPTQ calibrado | no disponible | no disponible | no disponible | vLLM + ROCm |

## Limitaciones y advertencias

- El contenedor `20261224-r1` solo ejecuta texto; el torre de visión está presente en los pesos pero `--vision` no está activado.
- La cuantización W4A8 está ligada estrictamente a RDNA4 (`gfx1201`) y ROCm; no hay soporte CUDA ni de otras arquitecturas AMD documentado.
- El método RTN-MSE sin calibración puede degradar más la calidad que una cuantización GPTQ calibrada en tareas sensibles, aunque el RMSE reportado es bajo.
- No se han publicado benchmarks de calidad, evaluaciones multilingües ni listado de idiomas soportados.
- La licencia es Apache 2.0, pero el modelo base exige cumplir su `USAGE_POLICY.md` y `LICENSE`; conviene revisarlas antes de uso comercial.
- `inference: false` y 0 descargas/likes; el desarrollo y las dependencias del contenedor son recientes (20261224) y pueden cambiar.
- Riesgo de alucinación inherente a modelos generativos de 30B, no cuantificado en la información disponible; en escritura creativa conviene validar hechos y citas.
- El tamaño de la cuantización reduce la fidelidad de los pesos; si la calidad es prioritaria, se recomienda HF16/BF16 sobre GPU con VRAM suficiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/markldn/Amuse-Glummer-30B-v1-W4A8-Paiton-RDNA4
- Finetune base: https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter opcional: https://huggingface.co/EliovpAI/Muse-Glimmer-1.5-30B-DFlash2-W4A8-Paiton-RDNA4
- Runtime Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Contenedor: ghcr.io/eliovp/paiton-vllm-plugin:muse-glimmer-1.5-30b-rocm10-vllm033-20261224-r1
