# karwin7664/VX-NemoChonk-Flash-422B-VTQ-mixed-160g

## Resumen
VX-NemoChonk-Flash-422B-VTQ-mixed-160g es una conversion cuantizada en formato GGUF v3 del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario karwin7664 dentro del ecosistema CUDAXceed/VTQ. Se trata de un modelo MoE de 355.925.965.355 parametros en el trunk activo (denominacion comercial 422B-A24B, es decir, ~422B totales con ~24B activos por token) al que se ha aplicado una poda sin perdida de neuronas muertas enrutadas (16,311% de las neuronas, 66.316B parametros eliminados) y una cuantizacion mixta VTQ 1.0 de 3,2812 bpw efectivos.

El objetivo principal es hacer viable la ejecucion de un MoE de gran tamano en GPUs Volta (sm_70) y Turing (sm_75), historicamente excluidas del soporte nativo de motores MoE modernos, mediante kernels CUDA propios (CUDAXceed, VoltaXceed, TuringXceed) y un cuantizador vectorial/reticular sin calibracion (VTQ 1.0). El repositorio pesa 151,1 GB repartidos en 8 shards GGUF del trunk mas un sidecar MTP drafter de 4,70 GiB para decodificacion especulativa.

Es relevante ahora porque demuestra un pipeline completo (poda exacta verificada con `max_fp64_diff = 3.55e-15`, cuantizacion mixta por capas y decodificacion especulativa nativa) aplicado a un modelo frontera de la familia Mistral 5, con soporte multilingue en en/ko/zh/ja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento ragged (`ragged-moe`), poda `pad128` por experto, MTP (multi-token prediction) drafter nativo |
| Parametros totales | 355.925.965.355 (metadatos Hub, tras poda); denominacion nominal 422B |
| Parametros activos | ~24B (nomenclatura A24B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VTQ 1.0 mixto (`mixed-160g`): plan por capas `VTQ_T2P5` / `VTQ_T3` / `VTQ_T3P5` / `VTQ_T4`, 3,2812 bpw efectivos |
| Idiomas soportados | Ingles (en), coreano (ko), chino simplificado (zh), japones (ja) |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en config) |
| Formato de pesos | GGUF v3 (9 ficheros: 8 shards core + 1 sidecar MTP drafter) |

## Arquitectura y entrenamiento
El modelo base es `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un MoE de la familia Mistral 5 con aproximadamente 422B parametros totales y ~24B activos. Esta version aplica tres transformaciones sobre el checkpoint original: (1) poda sin perdida de neuronas muertas enrutadas por experto, con estructura ragged y alineacion a bloques de 128 (`pad128`), eliminando 22.148.692 de 135.790.592 neuronas enrutadas con contribucion cero (16,311%), lo que suprime 66,316B parametros y ahorra 27,978 GiB de almacenamiento; (2) cuantizacion VTQ 1.0 sin calibracion (cuantizacion vectorial/reticular) con plan mixto por capa entre T2P5, T3, T3P5 y T4, alcanzando 3,2812 bpw efectivos sobre 145,982 GB de trunk; (3) inclusion de un sidecar MTP drafter cuantizado (4,70 GiB) para decodificacion especulativa nativa.

La verificacion de la poda se documenta con tres invariantes: `max_dead_contrib = 0.0`, `max_fp64_diff = 3.55e-15` y coincidencia de hash SHA-256 de cada shard con `manifest.json`, `.shard_sha256.json` y LFS de Hugging Face. No se especifican en la informacion disponible los datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto y conversacion multi-turno en modo `text-generation` / `conversational`.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Mistral 5 422B-A24B; no se detallan evaluaciones).
- Multilinguismo limitado a cuatro idiomas: ingles, coreano, chino simplificado y japones.
- Arquitectura MoE con enrutamiento por token: solo ~24B parametros activos por paso, lo que reduce coste de inferencia frente a un denso de 422B.
- Decodificacion especulativa mediante MTP drafter nativo incluido en el repositorio.
- Soporte de ejecucion nativa en GPUs Volta (sm_70) y Turing (sm_75) mediante CUDAXceed/VoltaXceed/TuringXceed, y portable/nativo en Ampere, Ada, Hopper y Blackwell.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso
- Inferencia de un MoE de ~422B en GPUs Volta (V100, Titan V): es el unico escenario documentado donde este checkpoint tiene ventaja diferencial, ya que los kernels CUDAXceed/VoltaXceed habilitan MoE nativo en sm_70 sin depender de vLLM o TGI.
- Despliegue en Turing (T4, RTX 2080 Ti, Quadro RTX 6000/8000): util para fleets de inferencia legacy en cloud con T4, aprovechando el cuantizado VTQ de 3,28 bpw para reducir huella de memoria.
- Generacion de texto multilingue en japones, coreano o chino simplificado: el modelo cubre los tres idiomas junto con ingles, adecuado para asistentes regionales.
- Prototipado de decodificacion especulativa: el sidecar MTP drafter incluido permite medir el impact de MTP frente a generacion autoregresiva clasica en hardware modesto.
- Servir como referencia para pipelines de cuantizacion VTQ 1.0: el repositorio publica hashes exactos por shard y `manifest.json` con bpw y plan de capas, util para validar reproduccion bit-a-bit.
- Investigacion sobre poda sin perdida en MoE: las metricas `max_dead_contrib=0.0` y `max_fp64_diff=3.55e-15` sirven como caso de estudio de poda que no degrada la funcion del modelo.
- Evaluacion comparativa de motores CUDAXceed frente a otras arquitecturas (AmpereXceed, AdaXceed, HopperXceed): el mismo checkpoint puede ejecutarse en varios backends y comparar throughput.
- Chat conversacional de contexto limitado: pipeline `conversational`, aunque la ventana de contexto no esta publicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta metricas propias de cuantizacion y poda:

| Metrica | Valor |
|---|---|
| Bitrate efectivo | 3,2812 bpw |
| Payload trunk core | 145,982 GB (135,957 GiB) |
| Payload sidecar MTP | 4,70 GiB |
| Payload total repo | 151,07 GB (140,69 GiB) |
| Neuronas enrutadas podadas | 22.148.692 / 135.790.592 (16,311%) |
| Parametros eliminados por poda | 66,316B |
| Ahorro por poda | 27,978 GiB |
| `max_dead_contrib` | 0.0 |
| `max_fp64_diff` | 3.55e-15 |
| Descargas (28-12-2026) | 1.388 |
| Likes | 0 |

## Requisitos de hardware
- VRAM estimada minima: ~140 GiB para cargar el trunk cuantizado completo en VRAM; en carga parcial por capas puede reducirse, aunque la cifra exacta de residente no se documenta.
- GPU objetivo principal: Volta (V100 16/32 GB, Titan V) via `VoltaXceed` (primary build en sm_70); Turing (T4, 2080 Ti, Quadro RTX 6000/8000) via `TuringXceed`.
- GPUs compatibles adicionales: Ampere (A100, CMP 170HX, RTX 30), Ada (RTX 40, L40S, RTX 6000 Ada), Hopper (H100 SXM5/PCIe/NVL, H200, GH200) y Blackwell (B200, B300 Ultra, RTX PRO 6000, RTX 50, DGX Spark).
- No cabe en una unica GPU consumer por el tamano del trunk (~140 GiB cuantizado); se requeriria un pool multi-GPU o un nodo con varias RTX 4090/3090 con distintos shards. Especificamente en RTX 4090 (24 GB) serian necesarias al menos 6 tarjetas para repartir 140 GiB.
- Motores de despliegue documentados: CUDAXceed (unificado) y sus forks por arquitectura (VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed, BlackwellXceed). El repositorio no menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El uso de ~24B parametros activos y el MTP drafter deberian mejorar la eficiencia respecto a un denso de 422B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VX-NemoChonk-Flash-422B-VTQ-mixed-160g | 355,93B (tras poda; nominal 422B) | ~24B | no disponible | VTQ 1.0 GGUF 3,28 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face, 1.388 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | ~422B | ~24B | no disponible | BF16/FP16 en base (no confirmado) | mismas condiciones upstream | Hugging Face oficial |
| Otros MoE de ~400B activos ~20-30B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados para una comparativa cuantitativa frente a alternativas; la unica referencia directa es el checkpoint base sin cuantizar, del que este modelo se obtiene por cuantizacion VTQ + poda.

## Limitaciones y advertencias
- Ventana de contexto no publicada, lo que impide planificar cargas multi-turno largas sin verificacion empirica.
- Cobertura linguistica limitada a en/ko/zh/ja: no clasifica espanol ni otras lenguas europeas.
- Licencia `mistral-5-ecosystem-open-weight-license` con terminos `other`: es obligatorio revisar `LICENSE.md` antes de uso comercial; las condiciones no se detallan en la ficha.
- No hay benchmarks publicados (MMLU, HumanEval, GSM8K, etc.), por lo que no es posible confirmar que la cuantizacion a 3,28 bpw y la poda del 16,311% no degraden calidad en tareas de razonamiento.
- El cuantizador VTQ 1.0 y los kernels CUDAXceed son propios del autor del repo; el soporte fuera de ese stack (vLLM, llama.cpp, Ollama, TGI) no esta documentado.
- La arquitectura MoE ragged con `pad128` puede complicar la exportacion a motores generalistas que no contemplen esa estructura.
- Cero likes y 1.388 descargas indican un repo recien creado (25-12-2026) y poco auditado por la comunidad; descarga solo bajo verificacion de los SHA-256 publicados en `manifest.json`.
- La verificacion de integridad cubre los hashes; no cubre alineaciones ni sesgos del modelo base, que no se documentan en esta model card.
- No se indica si el MTP drafter es opcional o imprescindible para el rendimiento esperado, ni si los motores compatibles lo aprovechan.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Flash-422B-VTQ-mixed-160g
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- HopperXceed: https://github.com/wjsghk7664/HopperXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (cuantizador): https://github.com/wjsghk7664/VTQ
- Simulador de configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
