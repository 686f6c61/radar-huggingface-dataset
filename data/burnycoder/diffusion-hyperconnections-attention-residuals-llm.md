# BurnyCoder/diffusion-hyperconnections-attention-residuals-llm

## Resumen

El modelo `BurnyCoder/diffusion-hyperconnections-attention-residuals-llm` es un conjunto de checkpoints de investigacion desarrollado por Libor "Burny" Burian (Hypercurious Lab) que explora arquitecturas residuales en difusion de texto. Se trata de modelos pequenos (6,10–6,55 millones de parametros) entrenados desde cero para continuar pasajes en ingles, comparando cuatro variantes arquitectonicas: residual estandar (Plain), hyper-connections con restriccion de variedad (mHC), Block Attention Residuals (AttnRes) y un hibrido que combina mHC y AttnRes.

El problema que aborda es si dos mecanismos distintos de transporte de informacion entre capas (mantener multiples estados con mHC y leer capas anteriores con AttnRes) pueden mejorar conjuntamente la prediccion en modelos de difusion de texto. Los resultados se evaluan en TinyStories y se transfieren a FineWeb-Edu, con tests estadisticos corregidos por Holm.

Su relevancia es puramente investigadora: no es un modelo de produccion, no tiene instruction tuning, no soporta tool calling y su licencia no esta disponible. El repo pesa 1,7 GB e incluye pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion de texto con variantes residuales (Plain, mHC, AttnRes, hibrido mHC+AttnRes) y variante autoregresiva MSAR |
| Parametros totales | 6,10–6,55 millones (segun variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y ONNX; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Los modelos son transformers pequenos entrenados desde cero con tres objetivos: difusion enmascarada (masked), difusion por bloques (block) y autoregresion (AR). Sobre esa base se anaden dos mecanismos de conexiones residuales: Manifold-constrained hyper-connections (mHC), que mantienen varios estados entre capas, y Block Attention Residuals (AttnRes), que permiten a las capas leer salidas de capas anteriores. El hibrido suma ambas senales. Existe tambien una variante Multi-Stream Attention Residuals (MSAR) para el objetivo autoregresivo.

El entrenamiento se realiza con TinyStories (`karpathy/tinystories-gpt4-clean`) para aprender continuaciones de historias en ingles. FineWeb-Edu (`HuggingFaceFW/fineweb-edu`) se usa solo para evaluacion de transferencia. No hay RLHF, DPO ni instruction tuning. Los resultados se comparan con 3 semillas emparejadas y tests post hoc apareados sobre 2.048 historias con correccion de Holm.

## Capacidades

- Generacion de continuaciones de texto en ingles para pasajes cortos de tipo cuento.
- Prediccion de tokens en tres regimenes: difusion enmascarada, difusion por bloques y autoregresion.
- Comparacion controlada de variantes arquitectonicas (Plain, mHC, AttnRes, hibrido, MSAR).
- Inferencia local en checkpoint pequeno (pocos millones de parametros).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (solo ingles).
- No dispone de modo thinking ni capacidades de vision o audio.
- No tiene instruction tuning: no responde a instrucciones, solo continua texto.

## Casos de uso

- Estudio academico de arquitecturas residuales: permite reproducir y comparar mHC, AttnRes y su hibrido en un entorno de 6–6,5 M de parametros, util para validar hipotesis antes de escalar.
- Investigacion en difusion de texto: sirve como banco de pruebas para comparar objetivos masked, block y AR con control de semillas y tests estadisticos.
- Reproduccion de resultados publicados: el repo incluye scripts y guia para re-ejecutar el primer batch de cada checkpoint.
- Docencia de arquitecturas transformer: los modelos pequenos y el material del paper animado (paper.html) facilitan explicar hyper-connections y attention residuals en clase.
- Ablacion de componentes residuales en entornos con pocos recursos: al pesar 1,7 GB el repo y tener solo millones de parametros, se puede entrenar y evaluar en una GPU consumer.
- Evaluacion comparativa de metodos de agregacion entre capas: util para grupos de investigacion que quieran adoptar mHC o AttnRes en sus propios modelos antes de integrarlos en arquitecturas mayores.

## Benchmarks y rendimiento

Perdida media (nats por token) y tiempo de entrenamiento (minutos) por variante en TinyStories, segun la model card:

| Ruta | Masked loss | Block loss | AR loss |
|---|---|---|---|
| Plain | 2,0816 (12,89 min) | 1,8711 (21,47 min) | 1,4564 (12,32 min) |
| mHC | **2,0410** (32,07 min) | **1,8322** (66,15 min) | 1,4363 (31,19 min) |
| AttnRes | 2,0558 (24,46 min) | 1,8541 (48,31 min) | 1,4454 (23,57 min) |
| Hibrido | 2,0449 (46,16 min) | 1,8323 (94,48 min) | 1,4312 (44,89 min) |
| MSAR | 2,0510 (39,27 min) | 1,8484 (76,78 min) | **1,4288** (37,84 min) |

Ganancias de comparar el hibrido frente a cada par (positivo favorece a los tres componentes):

| Modelo de dos componentes | Ganancia masked | p (ajustada) | Ganancia block | p (ajustada) |
|---|---|---|---|---|
| Difusion + mHC | −0,00393 | 0,061 | −0,00010 | 1,000 |
| Difusion + AttnRes | +0,01088 | <0,001 | +0,02176 | <0,001 |
| mHC + AttnRes (AR) | −0,61377 | <0,001 | −0,40117 | <0,001 |

En FineWeb-Edu, el hibrido masked supera a ambos pares de difusion con una ganancia de +0,03327 sobre mHC (2 de 3 semillas); el hibrido block no mostro ganancia significativa. Con 3 semillas el sign test exacto tiene p minimo 0,25, por lo que no se puede establecer equivalencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano (6–6,55 M de parametros), cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier RTX, GTX con soporte CUDA o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, ampliamente.
- Opciones de despliegue: carga directa de safeved tensors con la guia del repo y endpoints ONNX; no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el repo solo reporta tiempos de entrenamiento (minutos por variante), no de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables publicados en la informacion proporcionada con la misma combinacion de difusion de texto, mHC, AttnRes y tamano (6–6,55 M de parametros). Los modelos de la misma categoria (TinyStories) suelen ser transformers autoregresivos pequenos sin estos mecanismos residuales.

## Limitaciones y advertencias

- No hay instruction tuning: el modelo solo continua texto, no responde a instrucciones.
- Solo ingles; no hay soporte documentado para otros idiomas.
- Puede repetirse e inventar hechos, segun advierte la propia model card.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Los resultados se basan en 3 semillas (p minimo 0,25 en sign test), por lo que las conclusiones estadisticas son debiles y no permiten afirmar equivalencia entre variantes.
- Las diferencias entre el hibrido y mHC sola no resisten la correccion de Holm en varios de los tests post hoc.
- Es un artefacto de investigacion sin garantias de mantenimiento ni soporte.
- No es un modelo apto para produccion: no hay benchmarks estandar (MMLU, HumanEval, GSM8K) y su tamano no permite tareas complejas de razonamiento.
- Los tags incluyen `region:us` y varios arXiv no verificables en la informacion proporcionada; conviene comprobar enlaces antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/diffusion-hyperconnections-attention-residuals-llm
- Demo interactiva (chat): https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/chat.html
- Resultados interactivos: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/#scores
- Paper con animaciones: https://burnycoder.github.io/hyperconnections-attention-residuals-diffusion-llm/paper.html
- Repositorio GitHub: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm
- Coleccion HF: https://huggingface.co/collections/BurnyCoder/residual-architectures-in-text-diffusion-6b27136da20210a27c83e5b2
- Dataset TinyStories: https://huggingface.co/datasets/karpathy/tinystories-gpt4-clean
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- arXiv mHC (2512.24880): https://arxiv.org/abs/2512.24880
- arXiv AttnRes (2603.15031): https://arxiv.org/abs/2603.15031
- arXiv referenciados en tags: 2406.07524, 2503.09573, 2409.02908, 2610.18407, 2601.05732
- Informe pairwise: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/719ea93b9118ecc768a6f0b71933cab57e361b57/reports/pairwise.md
- Preregistro: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/719ea93b9118ecc768a6f0b71933cab57e361b57/reports/preregistration.md
- Guia de uso de checkpoints: https://github.com/BurnyCoder/hyperconnections-attention-residuals-diffusion-llm/blob/719ea93b9118ecc768a6f0b71933cab57e361b57/docs/guide.md
