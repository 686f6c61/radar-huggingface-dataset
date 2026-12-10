# dylowisp/ledgerpe-gemma4-halo-e500-parent

## Resumen

Ledgerpe Halo E500 parent es un adaptador LoRA (PEFT) entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer Mixture-of-Experts de 26.000 millones de parametros totales y aproximadamente 4.000 millones de parametros activos por token. Lo desarrolla el usuario dylowisp (@Dljdd) en el contexto de la White Circle Halo Competition, en la categoria ft-gemma, y su proposito declarado no es ofrecer un resultado de calidad nuevo, sino servir como dependencia de inicializacion (parent) para un experimento posterior denominado K.

El adaptador se entrena mediante SFT con LoRA sobre un corpus sintetico de investigaciones de pagos (payment investigations): 1.248 mundos sinteticos, 1.440 variantes de historial y 3.840 decisiones seleccionadas, generados con profesores programaticos y entradas visibles asistidas por calculadora. El entrenamiento se realizo durante 500 pasos en BF16 con rango 16, alpha 32 y longitud maxima de 8.192 tokens.

Es relevante por su caracter de artefacto reproducible: la model card documenta hashes SHA-256 exactos del adaptador (23.013.024 bytes) y de su adapter_config (7.742 bytes), la revision concreta del modelo base y la receta completa de 44 ajustes. Se publica bajo licencia Apache-2.0 y no incluye garantias de capacidad general ni de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mixture-of-Experts (Gemma 4) |
| Parametros totales | 26B en el modelo base; adaptador de 23.013.024 bytes |
| Parametros activos | ~4B en el modelo base (A4B, MoE) |
| Longitud de contexto | 8.192 tokens (longitud maxima de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (entrenado en BF16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26B-A4B-it, un modelo Mixture-of-Experts con 26B parametros totales y ~4B activos, fijado en la revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52. El entrenamiento es un LoRA SFT sobre las proyecciones de atencion q/k/v/o, con rango 16, alpha 32, learning rate 1e-4, schedule coseno, dos pasos de warmup, batch 1 con acumulacion 8, BF16, atencion SDPA, gradient checkpointing y sin packing. La supervision cubre el marcador final nativo del actor, el JSON completo del asistente seleccionado y el terminador; los turnos previos quedan enmascarados. La plantilla de entrenamiento difiere de la plantilla de serving sin pensamiento (nonthinking).

Los datos son sinteticos: 1.248 mundos, 1.440 variantes de historial y 3.840 decisiones seleccionadas, procedentes de 16 lotes de cobertura y 3 de preservacion, con semilla raiz 620001. Los grupos conectados de mundo/caso/composicion/intervencion se dividieron con semilla 42 antes de la expansion de filas, resultando en TRAIN de 1.115 mundos / 1.307 variantes / 3.447 filas y un split interno de evaluacion teacher-forced (CE) de 133 mundos / 133 variantes / 393 filas. El split Arrow llamado test es ese CE interno, no el TEST de la competicion. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto orientada a investigaciones de pagos sinteticas y decisiones estructuradas en JSON.
- Produccion de JSON de asistente completo con marcador de terminador supervisado.
- Razonamiento de multiples pasos dentro de un escenario de investigacion (turnos previos enmascarados, decision final supervisada).
- Uso de entradas visibles asistidas por calculadora en el dominio de entrenamiento.
- Capacidades heredadas del modelo base Gemma 4 26B-A4B-it (no documentadas en esta model card).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: la model card menciona plantillas con y sin pensamiento (etiquetas think), pero no se documenta una capacidad de thinking especifica del adaptador.

## Casos de uso

- Reproduccion de linaje experimental: cargar el adaptador contra la revision exacta del base para verificar el hash SHA-256 del adaptador y del adapter_config, garantizando que un experimento posterior (K) parte de los pesos correctos.
- Inicializacion de experimentos derivados: usar estos pesos como punto de partida con estado de optimizador nuevo (como en el run K), sin confundirlo con una reanudacion de E499.
- Evaluacion controlada de SFT sintetico: medir el efecto de 500 pasos de LoRA sobre un corpus de investigaciones de pagos con split teacher-forced interno.
- Auditoria de recetas de entrenamiento: consultar effective-recipe.json para replicar los 44 ajustes declarados en otro runtime.
- Generacion de decisiones estructuradas en dominios de pago: producir JSON de decision a partir de un historial de investigacion, dentro de los limites del dominio sintetico entrenado.
- Docencia e investigacion sobre PEFT: ejemplo documentado de LoRA de rango 16 sobre un MoE de 26B con hashes verificables y linaje explicito.
- Comparacion de artefactos: contrastar este adaptador con los adaptadores publicos mixed500 y contrastive500, que tienen hashes de pesos distintos y constituyen experimentos diferentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explicitamente que este artefacto no constituye un resultado de calidad nuevo y que no aporta garantias amplias de capacidad ni de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base de 26B en BF16 requiere aproximadamente 52 GB solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponibles en la informacion; por tamano del base, se orienta a A100 80 GB, H100 o multiples GPU.
- Cabe en GPU de consumo: no disponible; un base de 26B en BF16 no cabe en una sola GPU de consumo, y no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: no documentadas para este adaptador; el ecosistema PEFT permite cargarlo sobre el base con transformers, y el base admite opciones como vLLM o TGI, aunque no se confirman en la model card.
- Latencia y throughput: no disponibles.
- Plataformas usadas en el proyecto: Halo para entrenamiento, Modal para computo historico y almacenamiento de artefactos, Hugging Face para distribucion prevista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ledgerpe Halo E500 parent | 26B base (MoE, ~4B activos) + LoRA | 8.192 (entrenamiento) | Sin benchmarks publicados | Apache-2.0 | Hugging Face (adaptador) |
| google/gemma-4-26B-A4B-it | 26B (MoE, ~4B activos) | no disponible | no disponible | Apache-2.0 | Hugging Face (base) |
| Adaptadores mixed500 y contrastive500 de dylowisp | LoRA sobre el mismo base | no disponible | Sin benchmarks publicados | no disponible | Hugging Face (experimentos distintos) |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un resultado de calidad: la model card lo describe como dependencia de inicializacion para un experimento posterior, no como mejora demostrada.
- Datos completamente sinteticos con profesores programaticos y entradas asistidas por calculadora; esto limita las afirmaciones de independencia y generalizacion.
- El split llamado test es un CE interno teacher-forced, no el TEST de la competicion; no debe interpretarse como evaluacion held-out de competicion.
- La plantilla de entrenamiento difiere de la plantilla de serving sin pensamiento, lo que puede degradar el comportamiento en produccion si se sirve con la plantilla pristina.
- Los adaptadores mixed500, contrastive500 y el posterior K tienen hashes de pesos distintos; un config compartido no identifica los pesos y no deben mezclarse sus mediciones.
- Riesgo de alucinacion y sesgos: no documentados especificamente, pero inherentes a un SFT sobre datos sinteticos de dominio estrecho.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Licencia Apache-2.0 en el adaptador, con la licencia de Gemma 4 de Google aplicable al modelo base; conviene revisar BASE_MODEL_LICENSE.md y las notas upstream, incluida la licencia suplementaria de Halo.
- No se documentan cuantizaciones, latencias ni throughput, lo que dificulta planificar un despliegue en produccion.
- Existen regresiones y experimentos negativos historicos documentados en RELATED_EXPERIMENT_LIMITS.md, separados de E500.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dylowisp/ledgerpe-gemma4-halo-e500-parent
- Dataset de entrenamiento: https://huggingface.co/datasets/dylowisp/ledgerpe-halo-e500-curriculum
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio Halo: https://github.com/whitecircle/halo
