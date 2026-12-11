# abhinandanbuilds/nemotron-3.5-lightning-budget-rlvr

## Resumen

Nemotron-3.5-Lightning-Budget-RLVR es un ajuste fino del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario abhinandanbuilds y publicado en Hugging Face. Se trata de un modelo de arquitectura híbrida Mamba-2 y transformer con mezcla de expertos (MoE), entrenado mediante una combinación de SFT y offline-GRPO con un enfoque explícito en eficiencia de razonamiento ("reasoning-efficiency" y "budget"). El objetivo declarado por las etiquetas del repositorio es optimizar el coste computacional del razonamiento, reduciendo la longitud de las cadenas de pensamiento sin sacrificar precisión.

El modelo parte de la familia Nemotron 3.5 Lightning de NVIDIA, diseñada para despliegues de altas prestaciones con activación dispersa. Con 31.577.940.288 parámetros totales y 30B parámetros activos por token (según la nomenclatura A3B del modelo base), se posiciona en la gama de modelos de razonamiento de tamaño medio-grande. El repositorio ocupa 63,2 GB en formato safetensors BF16.

Es relevante ahora porque explora una línea de trabajo muy activa: el ajuste por refuerzo con presupuesto de cómputo (budget-aware RL) aplicado a modelos MoE híbridos, buscando que el modelo "piense menos" cuando no es necesario. No obstante, la información pública disponible es muy limitada: cero descargas, cero likes, sin model card detallada, sin benchmarks y con acceso restringido (gated).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + transformer con MoE (etiqueta `nemotron_h`, `mamba-2`, `moe`, `halo`) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~30B (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license:other`) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, que combina capas Mamba-2 (modelos de espacio de estados) con capas de atención transformer y una mezcla de expertos. Las etiquetas `halo` y `nemotron_h` sugieren el uso de mecanismos de atención híbrida propios de la familia Nemotron H de NVIDIA. Esta combinación busca reducir el coste de atención en contextos largos manteniendo la calidad de un transformer denso equivalente.

El ajuste fino se realizó en dos fases según las etiquetas del repositorio: primero SFT y después offline-GRPO (Group Relative Policy Optimization en modo offline), una variante de RL que optimiza directamente recompensas sin necesidad de un modelo de recompensa separado en línea. El énfasis en "budget" y "reasoning-efficiency" indica que la función de recompensa penaliza cadenas de razonamiento excesivamente largas, premiando respuestas correctas con menor uso de tokens de pensamiento. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni los detalles del pipeline de RL.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento acotado por presupuesto (etiquetas think, presumiblemente).
- Razonamiento eficiente: la optimización RLVR busca reducir la longitud de la cadena de pensamiento manteniendo la precisión.
- Capacidades de código y matemáticas heredadas del modelo base (no verificadas en esta ficha).
- Soporte de tool calling: no confirmado en la información disponible.
- Soporte de agentes: no confirmado.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Razonamiento con coste controlado en producción: el ajuste RLVR con presupuesto permite desplegar el modelo en escenarios donde cada token de pensamiento tiene coste (APIs, agentes autónomos), limitando la longitud de la cadena de razonamiento.
- Evaluación de eficiencia de razonamiento: útil como referencia para investigadores que estudian el trade-off entre precisión y longitud de pensamiento en modelos MoE.
- Generación de código asistida: si hereda las capacidades del base, puede integrarse en pipelines de revisión de código, aunque requiere validación previa por falta de benchmarks.
- Investigación en RL offline: el checkpoint sirve como punto de partida para experimentos con GRPO offline y funciones de recompensa basadas en presupuesto.
- Despliegue en clústeres con GPUs de alta gama: con 31,6B parámetros y MoE, encaja en servidores multi-GPU para inferencia por lotes.
- Fine-tuning posterior: al estar en BF16 y safetensors, es adecuado como base para ajustes específicos de dominio con infraestructura suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~63 GB solo para pesos, más overhead de activaciones y KV cache; requiere al menos 2×A100 80GB o 4×A100 40GB para inferencia cómoda.
- En cuantización 8 bits: ~32 GB, viable en una A100 80GB o H100.
- En cuantización 4 bits: ~16-18 GB, podría caber en una RTX 4090 24GB, aunque el rendimiento de MoE híbrido en consumer GPU no está validado.
- GPUs recomendadas: H100, A100 80GB, H200 para producción; RTX 4090 solo con cuantización agresiva y expectativas moderadas.
- Opciones de despliegue: vLLM y TGI si soportan la arquitectura Nemotron H; llama.cpp/Ollama solo si existen conversiones GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Lightning-Budget-RLVR | ~31,6B (MoE, ~30B activos) | no disponible | openmdw-1.1 | Gated en HF, 0 descargas |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | ~31,6B (MoE) | no disponible | openmdw-1.1 | Gated en HF |
| Modelos MoE de 30B con razonamiento (p. ej. Qwen3-30B-A3B) | ~30B (MoE, ~3B activos) | 32K-128K típicamente | Apache 2.0 / otras | Públicos |

La comparación directa con alternativas no es posible con rigor: no hay benchmarks publicados ni datos de contexto del modelo. El base de NVIDIA es el único comparable verificable.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso inmediato.
- Ausencia total de model card detallada, benchmarks y datos de entrenamiento: riesgo alto de comportamiento no documentado.
- Cero descargas y cero likes: sin validación comunitaria.
- Licencia openmdw-1.1: es necesario revisar sus términos para uso comercial; no es una licencia OSI estándar como Apache 2.0 o MIT.
- Riesgo de alucinación y sesgos: no evaluados; al ser un ajuste RL sobre un base, puede heredar y amplificar sesgos del base y del dataset de RL.
- Idiomas soportados no declarados: no se puede garantizar calidad en castellano.
- El énfasis en "budget" puede degradar la precisión en tareas que requieren cadenas de razonamiento largas.
- No hay garantía de soporte de tool calling ni de integración con frameworks de agentes.
- Para producción, se recomienda validación exhaustiva propia antes de cualquier despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/abhinandanbuilds/nemotron-3.5-lightning-budget-rlvr
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper o blog del ajuste: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
