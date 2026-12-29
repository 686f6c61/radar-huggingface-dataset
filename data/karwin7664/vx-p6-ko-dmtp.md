# karwin7664/vx-p6-ko-dmtp

## Resumen
`vx-p6-ko-dmtp` es un borrador especulativo (drafter) bilingüe coreano-inglés desarrollado por el usuario `karwin7664`, basado en una destilación propia sobre Qwen/Qwen3.8-Flash-Next (y su variante orcarouter/Qwen3.8-Flash-Next-Uncensored). Su función no es generar texto de forma autónoma, sino acelerar la decodificación de un modelo objetivo mediante decodificación especulativa de tipo DMTP (Diffusion-MTP): predice en paralelo los tokens T2..T7 a partir de una condición T1 generada por la cabeza MTP nativa del motor de inferencia.

Con 616.177.920 parámetros (1,2 GB en safetensors, 84 tensores BF16), `block_size = 8` y una arquitectura de 5 capas con atención bidireccional, el modelo está pensado para ejecutarse dentro del ecosistema CUDAXceed y su fork para GPUs Volta (VoltaXceed v0.1.7+). Es relevante ahora porque permite obtener aceleraciones cercanas a 3x en decodificación de Qwen3.8-Flash-Next sobre hardware antiguo (Tesla V100), un nicho con poca cobertura de herramientas de speculative decoding nativas.

La ficha se limita a los datos publicados por el autor; muchos campos técnicos (dataset de entrenamiento, cuantizaciones, benchmarks independientes) no están disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DMTP de 5 capas con atención bidireccional, condicionado a T1 y a `h_MTP` mediante `mtp_prefix_conditioner` (norm1, norm2, linear_fc) y selector de candidatos en 2 etapas (248K a top-16) |
| Parámetros totales | 616.177.920 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (depende del modelo objetivo y del motor de inferencia) |
| Tipos de cuantización | no disponible explícitamente; el autor menciona GEMV Q8 fusionado con residual en Volta (`M=1`) dentro del condicionador |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | `other`, con nombre `qwen-community-1.0` |
| Formato de pesos | safetensors (BF16, 84 tensores, 1,2 GB) |

Datos adicionales: `block_size = 8`, `target_layer_ids = [5, 15, 25, 35, 45]`, pipeline `text-generation`, 804 descargas y 0 likes en el momento de la consulta, creado el 2026-12-05 y actualizado el 2026-12-28.

## Arquitectura y entrenamiento
El modelo es un drafter de continuación paralela de tipo DMTP (*Diffusion-MTP*). En lugar de proponer tokens directamente desde un ancla `A`, VoltaXceed ejecuta la cabeza MTP nativa de una capa (`mtp.vxd`) para predecir `T1` y envía de forma asíncrona su estado oculto post-normalización (`h_MTP`) a la GPU auxiliar mediante `VX_DMTP_P2P`. `vx-p6-ko-dmtp` fusiona `[T1_embedding, h_MTP]` con `mtp_prefix_conditioner` y predice `T2..T7` simultáneamente en una única pasada bidireccional de 5 capas, usando un `CandidateSelector` de dos etapas (248K a top-16). La verificación final la realiza el modelo objetivo, de modo que el autor reporta cero discrepancias.

El entrenamiento es una destilación propia del autor (`custom-distilled`) sobre Qwen3.8-Flash-Next y Qwen3.8-Flash-Next-Uncensored, con especialización en coreano, inglés, código y salidas estructuradas. No se publican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO; esa información no está disponible. Como innovación operativa, el drafter aprovecha la captura de taps de capas `L5/15/25/35/45` dentro del prefill por chunks S4 (`VX_DFLASH2_S4_PREFILL=1`) y soporta batching multi-slot (`N = 1..8`) con retorno automático a MTP nativo a partir de `N >= 4` (`VX_DMTP_BATCH_MIN_CAP=4`).

## Capacidades
- Generación especulativa de tokens como borrador para el modelo objetivo Qwen3.8-Flash-Next: propone `T2..T7` tras `T1`.
- Especialización declarada en coreano, inglés, código y salidas estructuradas.
- Condicionamiento nativo a la salida de la cabeza MTP (`T1` + `h_MTP`) del motor VoltaXceed.
- Compatible con prefill por chunks S4 con captura de taps de capas intermedias.
- Soporte de concurrencia multi-slot con batching GPU (`N = 1..8`) y retorno sin sobrecoste a MTP nativo en alta concurrencia.
- Verificación exacta por parte del modelo objetivo, con 0 discrepancias reportadas por el autor.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento propias del drafter (no disponibles).

## Casos de uso
- Aceleración de inferencia de Qwen3.8-Flash-Next en GPUs Volta (V100/Titan V): el drafter se ejecuta en una GPU auxiliar vía `VX_DMTP_P2P` y eleva el throughput agregado de 98,03 tok/s (sin MTP) a 299,32 tok/s en el benchmark del autor (3,05x).
- Servicio de atención al cliente en coreano e inglés: al reducir la latencia por token en decodificación, mejora el tiempo hasta la primera respuesta percibida en conversaciones multi-turno, siempre que el modelo objetivo sea Qwen3.8-Flash-Next.
- Generación de código con verificación exacta: al validar el modelo objetivo cada propuesta, el drafter es seguro para pipelines de código en producción donde no se toleran tokens no verificados.
- Salidas estructuradas (JSON, plantillas): el autor declara especialización en *structurado output*, útil en extracción de datos y llamadas a APIs internas.
- Despliegue en clústeres heredados: permite aprovechar V100 existentes con el fork VoltaXceed en lugar de migrar a Hopper para obtener aceleración especulativa.
- Investigación en decodificación especulativa: sirve como base reproducible para estudiar drafteres condicionados a MTP frente a DFlash2 Gen3 (301,09 tok/s en la comparativa del autor con `4+1`, frente a 299,32 tok/s de `vx-p6-ko-dmtp`).

## Benchmarks y rendimiento
Datos publicados por el autor en `6× Tesla V100-SXM2-16GB`, `4× NVLink 2.0 TP+EP + 1× PIX Aux`, `1.053 MHz HBM`, configuración `NL3-CNY256`, benchmark `#120` de 12 prompts con `Relax 0.30`, `chain7c0.5`, S1 sin MTP = 98,03 tok/s:

| Configuración | Global (tok/s) | vs sin MTP | τ media (tok/ventana) | EN medio | KO medio | KO prosa |
|---|---:|---:|---:|---:|---:|---:|
| MTP nativo solo (4× NV2) | 285,56 | 2,91x | 3,832 | 311,27 | 268,07 | 209,7 |
| `4+1` DFlash2 Gen3 (B=16) | 301,09 | 3,07x | 4,116 | 334,17 | 276,65 | 211,7 |
| `4+1` `vx-p6-ko-dmtp` (B=8) | 299,32 | 3,05x | 4,294 | 343,56 | 268,62 | 209,5 |

Además, el prefilling S4 con captura de taps reduce el TTFT de 12K tokens de 26,25 s a 5,89 s (4,46x).

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares), lo cual es coherente con la naturaleza de drafter del modelo.

## Requisitos de hardware
- VRAM: el checkpoint pesa 1,2 GB en BF16 (84 tensores). La VRAM efectiva incluye el estado del modelo objetivo y las activaciones del motor; no se publica una cifra aislada.
- GPU objetivo del autor: Volta (Tesla V100 / Titan V, `sm_70`) mediante VoltaXceed v0.1.7+, con `4+1` GPUs (4 para el modelo objetivo en NVLink TP+EP y 1 auxiliar PIX para el drafter).
- Compatibilidad declarada: el ecosistema CUDAXceed cubre `sm_61` a `sm_121a` (T4, A100, RTX 30/40/50, L40S, H100, H200, B200, etc.) mediante forcos por arquitectura (TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed).
- GPU de consumo: no se confirma compatibilidad en GPUs consumer por falta de datos; el modelo está pensado para el runtime CUDAXceed/VoltaXceed, no para llama.cpp/Ollama estándar.
- Opciones de despliegue: CUDAXceed (hub principal) y forks por arquitectura; el autor no documenta despliegue con vLLM, TGI, llama.cpp ni Ollama.
- Latencia/throughput: ~299 tok/s en el setup de 6× V100 del autor; TTFT de 5,89 s para 12K tok con S4 prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (tok/s, benchmark autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `vx-p6-ko-dmtp` | 616,2 M | no disponible | 299,32 (B=8) | `other` (qwen-community-1.0) | HF, 804 descargas |
| MTP nativo VoltaXceed (`mtp.vxd`) | no disponible | no disponible | 285,56 | no disponible | incluido en VoltaXceed |
| DFlash2 Gen3 (`4+1`, B=16) | no disponible | no disponible | 301,09 | no disponible | referenciado por el autor |

No hay modelos comparables públicos de drafter DMTP condicionado a T1 en la información proporcionada más allá de los componentes del mismo ecosistema; para el resto de categorías la comparación no está disponible.

## Limitaciones y advertencias
- El modelo es un drafter: no produce respuestas finales por sí mismo y depende de Qwen3.8-Flash-Next como modelo objetivo para la verificación.
- Requiere un runtime específico (CUDAXceed / VoltaXceed v0.1.7+). No hay constancia de soporte en vLLM, TGI, llama.cpp u Ollama, lo que limita su portabilidad.
- Cobertura lingüística declarada solo coreano e inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Licencia `other` con nombre `qwen-community-1.0`: es necesario revisar el archivo LICENSE antes de uso comercial; no se aclara si las restricciones heredan de Qwen.
- Un `likes = 0` y autor único individual implican escasa validación comunitaria; los benchmarks son del propio autor y no se han replicado de forma independiente.
- Posible riesgo de sesgo y alucinación heredado del modelo objetivo y, en parte, de la base `Uncensored` de orcarouter, que no se detalla.
- La aceleración reportada se mide exclusivamente en 6× V100 con una configuración muy concreta (`NL3-CNY256`, 12 prompts); no hay datos de rendimiento en otras GPUs ni en cargas reales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed (fork Volta, V100/Titan V): https://github.com/wjsghk7664/VoltaXceed
- Configurador interactivo de GPU y simulador: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Cuenta X del autor del runtime: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Base alternativa (Uncensored): https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
