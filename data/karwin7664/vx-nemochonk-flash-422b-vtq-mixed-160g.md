# karwin7664/VX-NemoChonk-Flash-422B-VTQ-mixed-160g

## Resumen

VX-NemoChonk-Flash-422B-VTQ-mixed-160g es una conversión cuantizada en formato GGUF v3 del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario karwin7664. Se trata de un modelo Mixture-of-Experts (MoE) de gran escala (355.925.965.355 parámetros según los metadatos del Hub, con una arquitectura base de 422B parámetros totales y 24B activos según la nomenclatura del modelo base) que ha sido sometido a una poda sin pérdida de neuronas muertas ("ragged dead-neuron pruning") y a una cuantización vectorial mixta VTQ 1.0.

La relevancia de esta versión radica en que reduce el peso del modelo a 151,1 GB (140,69 GiB) con una tasa efectiva de 3,2812 bits por peso, lo que permite ejecutar un modelo MoE de más de 350.000 millones de parámetros en GPUs NVIDIA de generaciones anteriores (Volta sm_70 y Turing sm_75) gracias al motor de inferencia CUDAXceed y sus forks específicos por arquitectura. Adicionalmente, la poda elimina 22.148.692 neuronas enrutadas sin contribución (16,311% del total enrutado), ahorrando 27,978 GiB respecto a la versión sin podar y manteniendo invariancia matemática verificada.

El modelo está orientado a generación de texto y conversación, con soporte para inglés, coreano, chino y japonés, y se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con poda ragged por experto y padding 128; conversión GGUF v3 |
| Parámetros totales | 355.925.965.355 (metadatos del Hub tras poda); modelo base de 422B |
| Parámetros activos | 24B (según la nomenclatura A24B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | VTQ 1.0 vectorial/retícula, plan mixto por capas (VTQ_T2P5 / VTQ_T3 / VTQ_T3P5 / VTQ_T4), tasa efectiva 3,2812 bpw |
| Idiomas soportados | en, ko, zh, ja |
| Licencia | mistral-5-ecosystem-open-weight-license (categoría "other") |
| Formato de pesos | GGUF v3 (9 archivos: 8 shards principales + 1 drafter MTP nativo) |

Datos adicionales: tamaño del repositorio 151,1 GB (151,07 GB / 140,69 GiB). Carga útil del tronco principal 145,982 GB (135,957 GiB). Sidecar drafter MTP nativo: VX-NemoChonk-Flash-422B-MTP-VTQ-mixed-160g.gguf (4,70 GiB), incluido en el repositorio. Biblioteca declarada: cudaxceed.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts (MoE) con parámetros activos de 24B sobre un total de 422B en el modelo base. Sobre esa base, esta versión aplica dos transformaciones principales: (1) poda sin pérdida de neuronas enrutadas muertas con esquema "ragged" y padding 128 por experto, y (2) cuantización vectorial VTQ 1.0 con plan mixto por capas que combina los niveles VTQ_T2P5, VTQ_T3, VTQ_T3P5 y VTQ_T4 para alcanzar 3,2812 bpw efectivos.

La poda elimina 22.148.692 neuronas enrutadas de las 135.790.592 totales (16,311%), lo que supone 66.316B parámetros eliminados y un ahorro de 27,978 GiB frente a la versión sin podar. El autor declara invariancia matemática verificada con contribución máxima de neuronas muertas de 0,0 y diferencia máxima en fp64 de 3,55e-15. El repositorio incluye un sidecar drafter MTP (Multi-Token Prediction) nativo cuantizado, lo que sugiere decodificación especulativa para acelerar la inferencia.

No se dispone de información sobre el conjunto de datos de entrenamiento del modelo base (número de tokens, composición del dataset) ni sobre si hubo RLHF o DPO, ya que la información proporcionada solo documenta el proceso de cuantización y poda.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline: text-generation, etiqueta conversational).
- Razonamiento de tipo MoE con 24B parámetros activos por token, lo que reduce el coste computacional respecto a un modelo denso del mismo tamaño total.
- Decodificación especulativa mediante un drafter MTP nativo cuantizado incluido como sidecar GGUF.
- Capacidades multilingües en inglés, coreano, chino y japonés.
- Ejecución optimizada en GPUs NVIDIA Volta (sm_70) y Turing (sm_75) mediante los motores VoltaXceed y TuringXceed, así como compatibilidad con Ampere, Ada, Hopper y Blackwell.
- Compatibilidad con endpoints (etiqueta endpoints_compatible del Hub).
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia en GPUs de generaciones anteriores: al reducirse la tasa a 3,2812 bpw y aplicar poda de neuronas muertas, el modelo puede ejecutarse en tarjetas Volta (V100, Titan V) y Turing (Quadro RTX 6000/8000, 2080 Ti, T4) mediante VoltaXceed y TuringXceed, permitiendo desplegar un MoE de 355.000 millones de parámetros en hardware que de otro modo quedaba excluido.
- Investigación en cuantización vectorial: el repositorio documenta un plan mixto por capas VTQ 1.0 con tasa efectiva verificada, lo que sirve como caso de estudio reproducible para investigadores que estudian la relación entre bpw, calidad y viabilidad en MoE de gran escala.
- Despliegue de asistentes conversacionales multilingües: con soporte declarado de inglés, coreano, chino y japonés, el modelo es adecuado para aplicaciones de atención al cliente o asistentes internos que requieran cubrir esos cuatro idiomas.
- Servicios de generación de texto con requisitos de memoria restrictivos: el formato GGUF v3 por shards y la disponibilidad de motores específicos por arquitectura permiten planificar despliegues con presupuesto de VRAM definido (por ejemplo, repartiendo los 9 archivos entre varias GPUs).
- Aceleración mediante decodificación especulativa: la inclusión del drafter MTP cuantizado (4,70 GiB) permite reducir la latencia de generación en entornos con presupuesto de memoria ajustado, valorándose su integración en pipelines con SLA de latencia.
- Evaluación comparativa de motores de inferencia: el ecosistema CUDAXceed ofrece builds para sm_61..sm_121a, lo que permite al investigador extender benchmarks sobre cómo rinde un MoE podado y cuantizado en distintas generaciones de GPU.
- Integración en herramientas de terceros compatibles con GGUF v3: aunque el repositorio declara la librería cudaxceed, el formato GGUF es consumible por herramientas que lo soporten, siempre que la cuantización VTQ 1.0 esté implementada en el runtime correspondiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor incluye verificaciones de integridad (max_dead_contrib = 0.0, max_fp64_diff = 3.55e-15; coincidencia de SHA-256 de todos los shards con manifest.json y los LFS checksums del Hub), pero no se aportan métricas de calidad (MMLU, HumanEval, GSM8K, etc.) ni de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 151,07 GB (140,69 GiB) para cargar todos los shards en memoria; el tronco principal ronda 145,982 GB (135,957 GiB) y el drafter MTP unos 4,70 GiB.
- La VRAM para KV-cache y overhead de ejecución no está documentada en la información disponible; debe añadirse sobre los 140,69 GiB base.
- GPU recomendadas: V100 o Titan V (Volta, sm_70) mediante VoltaXceed; Quadro RTX 6000/8000, 2080 Ti o T4 (Turing, sm_75) mediante TuringXceed; también compatibles A100/CMP 170HX/RTX 30 (Ampere), RTX 40/L40S/RTX 6000 Ada (Ada), H100/H200/GH200 (Hopper) y B200/RTX PRO 6000/RTX 50/DGX Spark (Blackwell).
- Consumer GPU: no cabe en una RTX 4090 (24 GB) ni en una RTX 5090; requiere un cómputo agregado de al menos ~141-151 GB de VRAM, por lo que es imprescindible un sistema multi-GPU o un nodo con memoria unificada.
- Opciones de despliegue: CUDAXceed (hub unificado) y los forks VoltaXceed, TuringXceed, AmpereXceed, AdaXceed, HopperXceed y BlackwellXceed; también ofertas de cloud GPU de un clic en Vast.ai y RunPod según el README del autor.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota sobre hardware: aunque la cuantización a 3,2812 bpw reduce el peso, el número de parámetros (>355.000 millones) sigue haciendo que el despliegue requiera varias GPUs o nodos con interconexión de alta velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros activos / totales | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-NemoChonk-Flash-422B-VTQ-mixed-160g | 24B / 355.925.965.355 (tras poda) | no disponible | GGUF v3, VTQ 1.0 (3,2812 bpw) | mistral-5-ecosystem-open-weight-license | Hub, motores CUDAXceed/VoltaXceed/TuringXceed |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 24B / 422B | no disponible | pesos originales (formato no disponible) | mistral-5-ecosystem-open-weight-license | Hub |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva esta conversión, ya que la información proporcionada no incluye otros modelos comparables.

## Limitaciones y advertencias

- Riesgo de alucinación: el modelo base es un MoE de escala grande para generación de texto; no se aportan evaluaciones de fidelidad factual en la información disponible.
- La cuantización VTQ 1.0 requiere los motores del ecosistema CUDAXceed; los runtimes GGUF convencionales pueden no reconocer este esquema de cuantización, lo que limita su portabilidad.
- La poda ragged con padding 128 introduce una estructura de experto no homogénea que debe soportar el runtime; los kernels estándar para MoE pueden no ser compatibles o rendir de forma subóptima.
- Licencia: mistral-5-ecosystem-open-weight-license (categoría "other"). Es una licencia de pesos abiertos del ecosistema Mistral-5; el uso comercial está sujeto a sus términos, que deben consultarse en LICENSE.md antes de desplegar en producción.
- Idiomas: solo inglés, coreano, chino y japonés; no se declara soporte de castellano, por lo que la calidad en español no está garantizada.
- Ventana de contexto: no disponible en la información proporcionada, por lo que no puede planificarse el uso en tareas de contexto largo sin verificarla.
- No se publican benchmarks de calidad ni de rendimiento; cualquier decisión de despliegue debería validarse con evaluaciones propias.
- El repositorio está publicado por un usuario individual (karwin7664), no por el equipo de Mistral; conviene verificar los checksums y el proceso de poda antes de usarlo en entornos críticos.
- Los enlaces a servicios de cloud GPU son enlaces de referido del autor.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-NemoChonk-Flash-422B-VTQ-mixed-160g
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Motor unificado CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Plantilla cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Despliegue Vast.ai: https://cloud.vast.ai/create/?template_id=f6573c917af02626ce43018beaf2dbfd&ref_id=901170&hf_model_id=karwin7664%2FVX-NemoChonk-Flash-422B-VTQ-mixed-160g
- Despliegue RunPod: https://runpod.io?ref=f5b5tjov
