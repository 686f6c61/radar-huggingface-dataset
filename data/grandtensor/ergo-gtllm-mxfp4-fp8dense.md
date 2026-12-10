# GrandTensor/Ergo-gTLLM-MXFP4-FP8Dense

## Resumen

Ergo-gTLLM-MXFP4-FP8Dense es una versión cuantizada y reempaquetada del modelo Amazon-FMR/Ergo, un Mixture-of-Experts de 1,1 billones de parámetros (55B activos por token) desarrollado por Amazon. La ha publicado GrandTensor, el equipo liderado por Orhun Gün (Carnegie Mellon University), y su objetivo es hacer viable el despliegue de un modelo de escala frontera en hardware mucho más modesto del que exige el checkpoint original. El repositorio contiene 598.353.673.984 parámetros en safetensors, con un tamaño total de 608 GB repartidos en 129 shards.

La propuesta técnica combina dos optimizaciones: cuantización FP8 W8A16 de las capas densas (atención y FFN compartida, 256 capas no enrutadas) y preservación íntegra de los 16.128 expertos enrutados en MXFP4, sin podar ninguno. El resultado se sirve con gTLLM, un motor de inferencia Apache-2.0 con plugin para vLLM que implementa offloading automático en tres niveles (GPU → RAM → NVMe).

La relevancia del checkpoint está en su perfil de rendimiento: según la model card, permite ejecutar el modelo en una sola GPU H100 de 80 GB con unos 160 GB de RAM y NVMe local a 1,81 tok/s, o en 4× H100 con 256 GB de RAM a 18,84 tok/s, frente a los 1,29 tok/s del vLLM estándar con offloading en 4× H100. Requiere obligatoriamente el motor gTLLM; un vLLM sin parchear no puede cargar las capas densas en FP8 ni el offloading en tres niveles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 64 capas, 16.128 expertos enrutados |
| Parametros totales | 598.353.673.984 (~598B; el autor describe el modelo base como 1,1T) |
| Parametros activos | 55B por token (según model card) |
| Longitud de contexto | 32.768 tokens (max-model-len usado en los ejemplos de servicio) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; FP8 W8A16 en capas densas (atención y FFN compartida) |
| Idiomas soportados | no disponible |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors (129 shards, 566,2 GiB, sin ficheros .pt pickle) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer con arquitectura Mixture-of-Experts de 64 capas y 16.128 expertos enrutados, con 55B parámetros activos por token sobre un total declarado de 1,1 billones. Esta versión cuantizada conserva la topología completa: no se ha podado ningún experto ni capa, y los expertos enrutados mantienen sus pesos en MXFP4 mientras las 256 capas densas no enrutadas (atención y FFN compartida) se han convertido a FP8 W8A16, ocupando 17,92 GiB y liberando unos 18 GiB de VRAM para expertos calientes y caché KV.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF, DPO u otras fases de alineación, ni en la model card del checkpoint ni en la información proporcionada sobre el modelo base. La innovación técnica documentada es de inferencia, no de entrenamiento: el empaquetado FP8 de capas densas combinado con offloading automático en tres niveles (GPU, RAM y NVMe) implementado en gTLLM, junto con un modo DSpark que permite alcanzar 39,32 tok/s en 4× H100 con RAM completa.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento matemático: 95,68% en GSM8K sobre el conjunto de test completo de 1.319 problemas.
- Generación de código: 98% en HumanEval sobre 100 problemas.
- Conocimiento general y respuesta a preguntas: 71,5% en MMLU (muestra de 200 preguntas).
- Recuperación en contexto largo: 5/5 en Needle-in-a-Haystack a 32K tokens.
- Capacidades multilingües: no disponible (no se documentan idiomas soportados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Servicio de razonamiento matemático a gran escala: con un 95,68% en GSM8K, el modelo es adecuado para resolver problemas aritméticos y de varios pasos en entornos educativos o de validación financiera, desplegado en 4× H100 con offloading en NVMe para reducir el coste por GPU frente al checkpoint original.

- Generación y revisión de código en pipelines de CI/CD: el 98% en HumanEval permite usarlo como generador de parches o tests en un servidor con una sola H100 y 160 GB de RAM, integrándolo mediante la API compatible con vLLM que expone gTLLM.

- Análisis de documentos largos: la ventana de 32K tokens y el 5/5 en Needle-in-a-Haystack lo hacen apto para resumir contratos, informes o expedientes que no caben en modelos de contexto corto, con el offloading en NVMe absorbiendo los expertos fríos.

- Asistente conversacional de dominio especializado: el formato conversational y la preservación íntegra de los expertos permiten ajustar o guiar el modelo hacia atención al cliente técnica sin degradar el rendimiento base, siempre que se respete la licencia de pesos abiertos de Amazon.

- Evaluación e investigación de técnicas de cuantización: al mantener todos los expertos y documentar comparativas pareadas contra el modelo sin pérdidas, sirve como referencia para estudiar el impacto de MXFP4 más FP8 en modelos MoE de gran escala.

- Despliegue en estaciones de trabajo con una sola GPU: el escenario de 1× H100 + 160 GB de RAM + NVMe a 1,81 tok/s permite prototipar y hacer pruebas de calidad con hardware de un solo nodo, algo inviable con el checkpoint original de ~584 GiB.

- Inferencia por lotes de baja concurrencia: con 75,9 tok/s agregados a 16 peticiones concurrentes en 4× H100 con RAM completa, encaja en tareas de generación por lotes donde la latencia por token no es crítica pero el coste de GPU sí.

## Benchmarks y rendimiento

Evaluación pareada contra el modelo base Amazon-FMR/Ergo sin pérdidas en 4× H100, decodificación greedy y sin poda, según la model card:

| Benchmark | Base sin pérdidas | Este release | Diferencia |
|---|---:|---:|---|
| GSM8K (1.319) | 95,75% | 95,68% | -0,08 pts (p=1,000) |
| HumanEval (100) | 98,00% | 98,00% | 0,00 pts (p=1,000) |
| MMLU (200) | 70,00% | 71,50% | +1,50 pts (p=0,720) |
| Needle-in-a-Haystack 32K | 100% (5/5) | 100% (5/5) | igual |
| Perplejidad multi-dominio retenida | 2,2368 | 2,2451 | +0,374% PPL, 97,08% acuerdo top-1 |

Rendimiento de servicio medido de extremo a extremo frente a Amazon-FMR/Ergo en vLLM estándar sobre 4× H100 80GB:

| Despliegue | Hardware | Huella de memoria | Decodificación | Aceleración |
|---|---|---|---:|---:|
| Base con offloading vLLM | 4× H100 + >600 GB RAM | >600 GiB RAM | 1,29 tok/s | 1,0× |
| Este modelo, 1 GPU | 1× H100 + ~160 GB RAM + NVMe | 227 GiB combinados | 1,81 tok/s | 1,4× (¼ GPUs) |
| Este modelo, 4 GPU | 4× H100 + ≤256 GB RAM + NVMe | 225 GiB host RAM | 18,84 tok/s | 14,6× |
| Este modelo + DSpark | 4× H100 + 600+ GB RAM | 557 GiB RAM | 39,32 tok/s (75,9 a 16 reqs) | 30,6× |

## Requisitos de hardware

- VRAM: el checkpoint ocupa 566,2 GiB en disco y 608 GB de repositorio; en el escenario de una GPU la huella combinada VRAM + RAM es de 227 GiB, y en el de 4 GPU la RAM host necesaria baja a 225 GiB.
- GPU recomendadas: H100 de 80 GB, en configuraciones de 1 o 4 unidades según el modo de despliegue documentado.
- GPU de consumo: no se documenta soporte para RTX 4090 ni otras GPU consumer; el motor gTLLM y el offloading en NVMe están descritos para H100.
- Despliegue: obligatorio gTLLM (motor Apache-2.0 con plugin vllm_gtllm). Se puede invocar con `gtllm serve` o con `vllm serve` una vez instalado el plugin, usando `--tokenizer-mode ergo`, `--tensor-parallel-size` y `--disable-prefix-caching`. vLLM sin parchear no puede cargar este checkpoint.
- Almacenamiento: se requiere NVMe local para el offloading cuando la RAM host es inferior a 535 GiB.
- Latencia y throughput: 1,81 tok/s en 1× H100 con 160 GB de RAM; 18,84 tok/s en 4× H100 con 256 GB de RAM; 39,32 tok/s en 4× H100 con RAM completa y DSpark, hasta 75,9 tok/s agregados con 16 peticiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Ergo-gTLLM-MXFP4-FP8Dense (este) | ~598B | 55B | 32K | amazon-ergo-open-weight-license | safetensors MXFP4+FP8, gTLLM |
| Amazon-FMR/Ergo (base) | 1,1T declarados | 55B | no disponible | amazon-ergo-open-weight-license | safetensors, vLLM con offloading |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de escala frontera con cuantización mixta) en la documentación proporcionada, por lo que la comparativa se limita al modelo base del que deriva este checkpoint.

## Limitaciones y advertencias

- Dependencia de motor: el checkpoint solo funciona con gTLLM y su plugin de vLLM; un vLLM estándar no carga las capas densas en FP8 ni el offloading en tres niveles.
- Rendimiento absoluto bajo: incluso en el mejor escenario documentado (4× H100 con RAM completa y DSpark) la decodificación es de 39,32 tok/s por usuario, y en una sola GPU cae a 1,81 tok/s, lo que limita su uso interactivo.
- Requisitos de memoria y almacenamiento elevados: 566,2 GiB en disco, 225-557 GiB de RAM host según configuración y NVMe local obligatorio en los modos con poca RAM.
- Licencia restrictiva: amazon-ergo-open-weight-license es una licencia de pesos abiertos con condiciones específicas; debe revisarse el LICENSE.md antes de cualquier uso comercial.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe, lo que desaconseja su uso en producción para idiomas distintos del inglés sin evaluación previa.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad ni de tasa de alucinación; el 71,5% en MMLU sobre una muestra de solo 200 preguntas ofrece una señal limitada.
- Benchmarks con muestras pequeñas: MMLU (200 preguntas) y HumanEval (100 problemas) tienen intervalos de confianza amplios; las conclusiones de equivalencia con el modelo base deben tomarse con cautela.
- Sin datos de sesgos, seguridad ni alineación: la model card no incluye evaluaciones de sesgo, toxicidad ni robustez adversarial.
- Fecha de creación futura en los metadatos (2026-12-10): conviene verificar la procedencia y vigencia del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/GrandTensor/Ergo-gTLLM-MXFP4-FP8Dense
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Motor gTLLM: https://github.com/orhung/gtllm
- Perfil del autor principal: https://orhungun.com
- Organización en Hugging Face: https://huggingface.co/GrandTensor
