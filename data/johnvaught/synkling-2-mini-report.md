# JohnVaught/Synkling-2-Mini-Report

## Resumen

Synkling 2 Mini Report es la model card técnica (reporte interactivo) del modelo Synkling 2 Mini, un fine-tune de `thinkingmachines/Inkling-2-Mini` publicado por el usuario JohnVaught bajo licencia Apache 2.0. El repositorio no contiene pesos: es un Space/documento que enlaza al modelo base ajustado, a una versión cuantizada, a un dataset público de RLVR con un atlas de 3.072 expertos, y a los runtimes de serving y al motor de "healing" QAH.

El modelo subyacente, Synkling 2 Mini, se presenta como un ajuste con RL (reinforcement learning) y MTP ("Multi-Token Prediction") "healed", con una variante cuantizada de 9,45 GB. La información disponible en esta ficha proviene exclusivamente de la model card y los enlaces de release; no se han publicado en ella parámetros totales, longitud de contexto, idiomas ni resultados numéricos de benchmarks.

Su relevancia radica en que documenta un pipeline completo de post-entrenamiento (RLVR, MTP, cuantización y serving con `sglang-trellis`) y publica el dataset de RLVR y el atlas de expertos, lo que permite reproducir o auditar el proceso. No obstante, al tratarse de un repositorio de reporte sin pesos y con cero descargas, debe considerarse material de documentación más que un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `thinkingmachines/Inkling-2-Mini`; se menciona MTP, Multi-Token Prediction) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe una variante "Quant" de 9,45 GB, tipo de cuantizacion no especificado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (este repositorio es un reporte, no contiene pesos) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini`. Los únicos elementos técnicos explícitos son: (1) un ajuste mediante RL (el release se etiqueta como "9.45 GB RL + Healed MTP"), (2) el uso de MTP (Multi-Token Prediction), una técnica de decodificación especulativa que predice varios tokens por paso para acelerar la inferencia, y (3) un proceso de "healing" QAH implementado en el motor `sm100-trellis-heal`.

El entrenamiento se apoya en RLVR (Reinforcement Learning with Verifiable Rewards), cuyo dataset público se publica junto al modelo (`JohnVaught/Synkling-2-Mini-Public-RLVR`) e incluye un "3,072-Expert Atlas", lo que sugiere una organización tipo Mixture-of-Experts con 3.072 expertos, aunque la model card no confirma explícitamente la arquitectura MoE ni el número de parámetros activos. El serving se realiza mediante `sglang-trellis v2.01`, un fork de SGLang, y existe un fork público de Halo (`ft-inkling`).

## Capacidades

- Generación de texto y razonamiento: el ajuste con RLVR está orientado a tareas con recompensa verificable (razonamiento, matemáticas, código), aunque no se detallan capacidades concretas en la model card.
- Decodificación acelerada mediante MTP (Multi-Token Prediction), que reduce la latencia de generación.
- Serving optimizado con `sglang-trellis v2.01`.
- Cuantización: existe una variante "Quant" de 9,45 GB.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de pipelines de post-entrenamiento con RLVR: investigadores pueden estudiar el dataset público `Synkling-2-Mini-Public-RLVR` y el atlas de 3.072 expertos para reproducir o auditar el proceso de RL del modelo.
- Serving de alto rendimiento con SGLang: el runtime `sglang-trellis v2.01` permite desplegar el modelo con MTP activado para reducir la latencia en entornos de producción.
- Despliegue en memoria reducida: la variante cuantizada de 9,45 GB facilita la inferencia en GPUs con menos VRAM que la versión completa.
- Investigación sobre cuantización y "healing" QAH: el motor `sm100-trellis-heal` documenta el proceso de recuperación de precisión tras cuantizar, útil para estudiar técnicas de compresión.
- Integración en forks de Halo: el fork público `ft-inkling` permite usar el modelo dentro de un stack de agentes con herramientas.
- Comparación de técnicas de decodificación especulativa: MTP frente a decodificación autoregresiva estándar en benchmarks de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un reporte interactivo (`JohnVaught/Synkling-2-Mini-Report` Space) con "full benchmark tables and serving numbers", pero esos datos no aparecen en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El tamaño de los artefactos (9,45 GB para las variantes RL y Quant) sugiere que la inferencia en cuantización reducida podría caber en GPUs consumer de 12-16 GB, pero no hay confirmación en la model card.
- GPU recomendadas: no disponible. El motor `sm100-trellis-heal` sugiere soporte para arquitecturas SM100 (Blackwell), aunque no se confirma.
- Cabe en GPU consumer: no confirmado; probablemente sí en la variante cuantizada de 9,45 GB, sujeto a verificación.
- Opciones de despliegue: `sglang-trellis v2.01` (fork de SGLang), fork de Halo (`ft-inkling`). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponible (la model card indica que las cifras de serving están en el reporte interactivo).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio (`Synkling-2-Mini-Report`) no contiene pesos: es únicamente un reporte técnico; para usar el modelo hay que acudir a `JohnVaught/Synkling-2-Mini` o `JohnVaught/Synkling-2-Mini-Quant`.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación; al ser un ajuste con RLVR, el riesgo de alucinación en dominios fuera de las recompensas verificables no está evaluado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y del runtime `sglang-trellis`.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, y no hay evidencia pública de validación independiente.
- La dependencia de runtimes específicos (`sglang-trellis`, `sm100-trellis-heal`) puede limitar la portabilidad a stacks estándar.
- No se especifica el tipo de cuantización de la variante "Quant", lo que impide estimar la pérdida de precisión.

## Enlaces

- Model card (este repositorio): https://huggingface.co/JohnVaught/Synkling-2-Mini-Report
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Synkling 2 Mini (9.45 GB RL + Healed MTP): https://huggingface.co/JohnVaught/Synkling-2-Mini
- Synkling 2 Mini Quant (9.45 GB Healed Quant): https://huggingface.co/JohnVaught/Synkling-2-Mini-Quant
- Revisión concreta de la variante Quant: https://huggingface.co/JohnVaught/Synkling-2-Mini/tree/24af7f11
- Dataset público RLVR y atlas de 3.072 expertos: https://huggingface.co/datasets/JohnVaught/Synkling-2-Mini-Public-RLVR
- Reporte interactivo (Space): https://huggingface.co/spaces/JohnVaught/Synkling-2-Mini-Report
- Serving runtime `sglang-trellis v2.01`: https://github.com/Synoros-io/sglang-trellis/releases/tag/v2.01
- Motor de healing QAH `sm100-trellis-heal`: https://github.com/Synoros-io/sm100-trellis-heal
- Fork público de Halo (`ft-inkling`): https://github.com/superninjv/halo
- Atlas interactivo de 3.072 expertos: https://synoros.io/models/
