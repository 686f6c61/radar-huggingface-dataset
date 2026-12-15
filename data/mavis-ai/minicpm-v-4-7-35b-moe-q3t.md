# mavis-ai/MiniCPM-V-4.7-35B-MoE-Q3T

## Resumen

MiniCPM-V-4.7-35B-MoE-Q3T es una cuantización data-free del modelo multimodal MiniCPM-V-4.7-35B-A3B de OpenBMB, publicada por mavis-ai. Se trata de una variante de tipo MoE (Mixture of Experts) con 256 expertos enrutados (8 activos más un experto compartido) y una torre de visión de tipo SigLIP, orientada a tareas de image-text-to-text. La cuantización Q3T combina expertos enrutados a 3 bits (trellis-coded) con el resto de capas lineales a 6 bits afines, lo que reduce el peso total a 15,36 GB decimales (14,3 GiB).

El modelo está diseñado específicamente para ejecutarse en Apple Silicon dentro de R.E.V.I.S. (un "Cognitive OS" local para IA multiagente en Mac) a partir de la versión v1.3.4, cuyo motor de inferencia Q.E.L.V.A.R.I. incluye los kernels necesarios para decodificar los tensores trellis. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM. Incluye drafters de decodificación especulativa empaquetados (un MTP de Qwen3.6-35B-A3B con un proposal head específico y un DSpark block drafter oficial).

Su relevancia radica en hacer viable un modelo multimodal MoE de 35B parámetros totales en hardware de consumo Apple con un contexto de 262.144 tokens, aunque a costa de un ecosistema de ejecución muy restringido y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto: `qwen3_5_moe_text`, 40 capas, proporción 3 Gated DeltaNet : 1 atención, hidden size 2048; visión: torre SigLIP + merger) |
| Parametros totales | 35B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 8 expertos enrutados activos de 256 + 1 experto compartido (A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q3T: expertos enrutados K3 (3 bits trellis-coded, codebook MCG, rotación Hadamard de 128 puntos); resto de lineales N6 (6 bits afín, group size 64); routers, gates y capas de selección en BF16; torre de visión y merger en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores trellis `.trellis`, `.suh`, `.svh` para expertos enrutados) + manifiestos JSON (`qelvari-pack.json`, `q4t_manifest.json`) y drafters en `drafts/` |

## Arquitectura y entrenamiento

El modelo base es MiniCPM-V-4.7-35B-A3B de OpenBMB, un transformer multimodal de tipo MoE. El componente de texto (`qwen3_5_moe_text`) tiene 40 capas con una proporción de 3 capas Gated DeltaNet (atención lineal) por cada capa de atención completa, hidden size de 2048, vocabulario de 248.144 tokens y 256 expertos enrutados con 8 activos más un experto compartido. La parte visual emplea una torre de visión de tipo SigLIP con un merger posterior. El contexto máximo es de 262.144 tokens.

Esta variante Q3T es una cuantización sin datos (data-free) del checkpoint BF16 oficial, sin ningún tipo de entrenamiento adicional (no es un fine-tune). La receta Q3T aplica codificación trellis de 3 bits por peso a los expertos enrutados (tiles 16x16, codebook MCG, rotación Hadamard de 128 puntos, minimizando el MSE de los pesos rotados, sin conjunto de calibración, Hessian rounding ni quantization-aware training) y cuantización afín de 6 bits con group size 64 al resto de lineales del modelo de texto. Los routers, gates y capas de selección de la atención lineal se mantienen en BF16, igual que la torre de visión y el merger. Los pesos se almacenan en safetensors divididos en un fichero core (3,13 GB) y ocho ficheros de expertos (1,53 GB cada uno, 5 capas por fichero).

Incluye decodificación especulativa mediante dos drafters empaquetados: un MTP drafter de Qwen3.6-35B-A3B (Q8, 0,91 GB) con un proposal head específico para este modelo (0,22 GB, el predeterminado) y un DSpark block drafter oficial (Q8, 0,43 GB). El checkpoint no tiene pesos MTP propios. La caché KV en tiempo de ejecución es de 8 bits.

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text (entrada de texto e imágenes).
- Razonamiento multimodal y comprensión de imágenes mediante la torre de visión SigLIP con merger.
- Contexto muy largo (262.144 tokens), adecuado para documentos extensos o conversaciones multi-turno prolongadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: orientado a IA multiagente dentro de R.E.V.I.S., aunque no se detallan capacidades concretas de agentes.
- Decodificación especulativa integrada mediante drafters MTP y DSpark para acelerar la generación.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y texto en un flujo conversacional completamente local dentro de R.E.V.I.S., aprovechando la cuantización Q3T (14,3 GiB) para caber en Apple Silicon con memoria unificada.
- Análisis de documentos extensos con imágenes: gracias a los 262.144 tokens de contexto, puede ingerir informes, PDFs escaneados o expedientes con figuras y responder preguntas sobre ellos en una sola pasada.
- Automatización de flujos multiagente en escritorio: integrado en R.E.V.I.S. como "Cognitive OS", puede actuar como modelo base para agentes locales que coordinan tareas de visión y texto sin salida a la nube.
- Procesamiento de capturas y pantallas en entornos de desarrollo: al ejecutarse localmente en Mac, permite analizar screenshots, diagramas de arquitectura o interfaces de usuario en pipelines de asistencia al desarrollador.
- Generación acelerada con decodificación especulativa: los drafters MTP y DSpark empaquetados permiten reducir la latencia en tareas de generación de texto largo, útil en resúmenes o transcripciones extensas.
- Prototipado de aplicaciones de visión por computador en local: investigadores pueden evaluar un MoE multimodal de 35B en hardware de consumo Apple sin depender de GPUs dedicadas, aunque con las restricciones de compatibilidad descritas.

## Benchmarks y rendimiento

La model card solo indica "Preliminary" en la sección de benchmarks, sin publicar resultados numéricos.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el peso cuantizado ocupa 15,36 GB decimales (14,3 GiB); los drafters empaquetados suman 1,56 GB adicionales. La caché KV en tiempo de ejecución es de 8 bits y su tamaño depende del contexto utilizado (hasta 262.144 tokens).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar los pesos más la caché KV (no se especifican modelos concretos en la información disponible).
- Cabe en GPU de consumo: diseñado para Apple Silicon (Mac); no hay datos sobre GPUs NVIDIA/AMD de consumo.
- Opciones de despliegue: exclusivamente R.E.V.I.S. v1.3.4 o posterior mediante su motor Q.E.L.V.A.R.I. No es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada; se espera mejora por la decodificación especulativa con los drafters MTP/DSpark, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM-V-4.7-35B-MoE-Q3T (este) | 35B totales / ~3B activos (MoE) | 262.144 | Apache-2.0 | Solo R.E.V.I.S. / Q.E.L.V.A.R.I. |
| MiniCPM-V-4.7-35B-A3B (base, BF16) | 35B totales / ~3B activos (MoE) | 262.144 | Apache-2.0 | Ecosistema estándar (transformers, vLLM, etc.) |
| Qwen3.6-35B-A3B (MTP drafter usado aquí) | 35B totales / ~3B activos (MoE) | no disponible | no disponible en la información | Ecosistema estándar |

La comparativa principal es con el modelo base BF16 del que deriva: misma arquitectura y contexto, pero el Q3T reduce el peso a 15,36 GB a cambio de perder compatibilidad con los motores de inferencia estándar. El MTP drafter de Qwen3.6-35B-A3B se incluye únicamente como módulo de decodificación especulativa, no como modelo alternativo.

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona en R.E.V.I.S. v1.3.4+ con el motor Q.E.L.V.A.R.I.; no es compatible con mlx-lm, mlx-vlm, transformers ni vLLM.
- Cuantización agresiva: los expertos enrutados están a 3 bits, lo que puede degradar la calidad respecto al checkpoint BF16 original; no se han publicado benchmarks que cuantifiquen la pérdida.
- Sin datos de calibración: la cuantización es data-free, por lo que no hay garantía de preservación de calidad en dominios específicos.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia: Apache-2.0 según el modelo base, aunque el repositorio upstream no incluye un fichero LICENSE separado; mavis-ai no reclama propiedad sobre el modelo.
- Recuento de parámetros no verificado: el tamaño de 35B proviene del nombre del modelo base y no ha sido verificado.
- Uso comercial: permitido por Apache-2.0, pero sujeto a la dependencia de R.E.V.I.S. como único runtime compatible.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mavis-ai/MiniCPM-V-4.7-35B-MoE-Q3T
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- X (Twitter) de mavis-ai: https://x.com/mavis_ai_jp
- Paper referenciado (arXiv:2607.05147): https://arxiv.org/abs/2607.05147
