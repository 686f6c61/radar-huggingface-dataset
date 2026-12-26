# karwin7664/VX-NemoChonk-Flash-422B-VTQ-mixed-160g

## Resumen

VX-NemoChonk-Flash-422B-VTQ-mixed-160g es una conversion cuantizada en GGUF v3 del modelo MoE mistralai/NemoChonk-Flash-422B-A24B-Preview, realizada por el usuario karwin7664 mediante la herramienta VTQ 1.0 en su variante "mixed-160g". El modelo combina una cuantizacion por capas con un esquema mixto de niveles de precision (VTQ_T2P5, VTQ_T3, VTQ_T3P5 y VTQ_T4) y una poda sin perdida de neuronas enrutadas con contribucion nula, lo que reduce el payload del tronco a 145,982 GB con una tasa efectiva de 3,2812 bpw sobre 355.925.965.355 parametros activos.

La relevancia de esta publicacion radica en que habilita la ejecucion de un MoE de gran escala en GPUs Volta (sm_70) y Turing (sm_75), arquitecturas sin soporte nativo para muchos formatos modernos de cuantizacion, gracias al ecosistema CUDAXceed y sus forks VoltaXceed y TuringXceed. El repositorio incluye ademas un drafter MTP nativo (sidecar) de 4,70 GiB para decodificacion especulativa, y toda la integridad de shards y sidecar esta verificada mediante SHA-256 y manifest.json.

El modelo esta orientado a generacion de texto conversacional multilingue (ingles, coreano, chino y japones), con licencia mistral-5-ecosystem-open-weight-license y un total de 151,1 GB de payload en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE ragged con poda de neuronas muertas, formato GGUF v3; modelo base transformador MoE de Mistral |
| Parametros totales | 355.925.965.355 (metadatos Hub); tras poda se eliminan 66.316B parametros |
| Parametros activos | 24B segun nomenclatura del modelo base (A24B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VTQ 1.0 mixto: VTQ_T2P5, VTQ_T3, VTQ_T3P5, VTQ_T4 por capa; bitrate efectivo 3,2812 bpw |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | GGUF v3 (8 shards core + 1 sidecar MTP drafter) |

## Arquitectura y entrenamiento

El modelo es una conversion, no un entrenamiento nuevo: parte de mistralai/NemoChonk-Flash-422B-A24B-Preview, un MoE de Mistral con 422B parametros totales y 24B activos. Sobre ese modelo base, el autor aplica dos tecnicas principales. La primera es una poda "ragged_dead_prune" por experto con alineamiento pad128, que elimina 22.148.692 de 135.790.592 neuronas enrutadas con contribucion nula (16,311%), equivalentes a 66.316B parametros, con invarianza matematica verificada (max_dead_contrib = 0.0, max_fp64_diff = 3.55e-15) y un ahorro de 27.978 GiB frente a la version sin podar.

La segunda es la cuantizacion VTQ 1.0 sin calibracion, con un plan mixto por capas que asigna distintos niveles (T2P5, T3, T3P5 y T4) segun la sensibilidad de cada capa, logrando 3,2812 bpw efectivos sobre el tronco. El repositorio incluye un drafter MTP (Multi-Token Prediction) nativo como sidecar GGUF de 4,70 GiB, que permite decodificacion especulativa. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Mistral, no detalladas en la model card.
- Capacidades multilingues: ingles, coreano, chino y japones declarados explicitamente.
- Decodificacion especulativa mediante drafter MTP nativo incluido en el repositorio.
- Ejecucion en GPUs Volta (sm_70) y Turing (sm_75) mediante VoltaXceed y TuringXceed, y en arquitecturas Ampere, Ada y Blackwell mediante los forks correspondientes.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se mencionan capacidades de vision, audio, tool calling ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en infraestructura Volta o Turing: el modelo esta disenado para ejecutarse en V100, Titan V, Quadro RTX 6000/8000, 2080 Ti o T4 mediante VoltaXceed y TuringXceed, permitiendo aprovechar hardware legacy con un MoE de 24B activos.
- Generacion de texto conversacional multilingue (en, ko, zh, ja): adecuado para asistentes y chatbots que atienden a usuarios en esos cuatro idiomas.
- Investigacion sobre cuantizacion extrema de MoE: el repositorio documenta metricas de poda (16,311% de neuronas eliminadas, invarianza fp64 a 3.55e-15) y bitrate efectivo de 3,2812 bpw, sirviendo como referencia reproducible con hashes SHA-256 completos.
- Evaluacion de decodificacion especulativa: el sidecar MTP de 4,70 GiB permite medir aceleracion de inferencia frente a decodificacion autoregresiva estandar.
- Integracion en pipelines de generacion de texto via endpoints compatibles: el tag endpoints_compatible facilita su exposicion como servicio HTTP.
- Servicio multi-GPU de alta capacidad: con 145,982 GB de tronco, puede desplegarse en nodos con multiples aceleradores para atender cargas batch de generacion de texto.
- Auditoria de integridad de artefactos cuantizados: cada shard y sidecar dispone de SHA-256 verificado contra manifest.json y LFS, util para pipelines de verificacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 145,982 GB (135,957 GiB) para el tronco core en formato VTQ mixed-160g; 4,70 GiB adicionales para el drafter MTP sidecar. Carga total aproximada de 151,1 GB.
- No cabe en ninguna GPU consumer individual: requiere agregacion de memoria en multiples GPUs o sistemas con memoria unificada de gran capacidad.
- GPUs objetivo declaradas: Volta (V100, Titan V, sm_70), Turing (Quadro RTX 6000/8000, 2080 Ti, T4, sm_75), Ampere (A100, CMP 170HX, RTX 30, sm_80/86), Ada (RTX 40, L40S, RTX 6000 Ada, sm_89) y Blackwell (B200, RTX PRO 6000, RTX 50, DGX Spark, sm_100a/120a/121a).
- Opciones de despliegue: CUDAXceed (hub unificado) y sus forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed y BlackwellXceed. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Flash-422B-VTQ-mixed-160g | 355,9B totales / 24B activos (tras poda) | no disponible | GGUF v3 (VTQ mixed) | mistral-5-ecosystem-open-weight-license | Hugging Face, 304 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en produccion.
- La cuantizacion a 3,2812 bpw y la poda del 16,311% de neuronas enrutadas pueden degradar la calidad respecto al modelo base en tareas sensibles, aunque la invarianza de la poda esta verificada matematicamente.
- Solo se declaran cuatro idiomas (en, ko, zh, ja); el rendimiento en castellano no esta documentado.
- No hay benchmarks publicados que permitan estimar la calidad real tras la cuantizacion mixta.
- El modelo requiere el ecosistema CUDAXceed o sus forks; no se documenta compatibilidad con motores de inferencia estandar como llama.cpp, vLLM u Ollama.
- El repositorio tiene 151,1 GB, lo que exige infraestructura multi-GPU o de memoria unificada de gran capacidad.
- Riesgo de alucinacion y sesgos del modelo base no evaluados en la informacion disponible.
- La longitud de contexto no esta especificada, lo que impide planificar cargas que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Flash-422B-VTQ-mixed-160g
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- TuringXceed: https://github.com/wjsghk7664/TuringXceed
- AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- AdaXceed: https://github.com/wjsghk7664/AdaXceed
- BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- VTQ (herramienta de cuantizacion): https://github.com/wjsghk7664/VTQ
- X (Twitter): https://x.com/CudaXceed
- Sponsors: https://github.com/sponsors/wjsghk7664
