# a-rk-on/arkon

## Resumen

Arkon (Ark-On / a-rk-on, versión v1.0.7) es un motor de inferencia local recurrente escrito en Rust y C11 con aritmética de punto fijo Q14.18 (sin operaciones en coma flotante en x86_64 y ARM64) y un ecosistema de modelos y herramientas asociadas: modelos entrenados desde cero bajo la denominación Arkon-Zero, el escáner OMRI (Open LLM MRI) para capas y caché KV, y una serie de ocho preprints auto-depositados en CERN Zenodo.

El repositorio de Hugging Face distribuye pesos en formato GGUF derivados del modelo base BlinkDL/rwkv7-g1, con 7.200.194.560 parámetros (aproximadamente 7,2 mil millones) y un tamaño de repositorio de 14,3 GB. La arquitectura se apoya en RWKV-7 con atención lineal, mecanismos conv1d, componentes TRM y cuantización de punto fijo, orientada a generación de texto conversacional en 17 idiomas.

Su relevancia actual radica en la propuesta de un stack completo de inferencia local sin coma flotante, con técnicas de cuantización agresiva (hasta 1,60 bpw en paneles ARKTPN01 y 2,0 bpw con RHT+Trellis), streaming por capas para ajustar un modelo de 7,2B en 2,00 GiB de VRAM y decodificación especulativa ROSA con paridad argmax verificada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 con atención lineal, conv1d, componentes TRM y cuantización de punto fijo Q14.18 |
| Parametros totales | 7.200.194.560 (aproximadamente 7,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF; cuantizaciones propietarias ARKTPN01 (1,60 bpw, base 3), RHT+Trellis (2,0 bpw), INT4 Q4_0 con compensador Woodbury |
| Idiomas soportados | en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en el repo) |

## Arquitectura y entrenamiento

Arkon se construye sobre RWKV-7 (base_model: BlinkDL/rwkv7-g1), una arquitectura recurrente con atención lineal que sustituye la atención cuadrática clásica por un mecanismo de estado recurrente, lo que permite inferencia con coste constante por token y sin caché KV creciente. Sobre esa base, el proyecto añade componentes propios: convoluciones conv1d, módulos TRM, un motor de ejecución en Rust + C11 con aritmética Q14.18 sin coma flotante (`arkond`), y un conjunto de técnicas de cuantización y especulación descritas en sus preprints (paneles ARKTPN01, ROSA-256, Woodbury, ARKEMB01, ARKMEM02).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Los preprints del proyecto describen técnicas de inferencia y adaptación sin gradientes (cristalización de plugins `.arkplug`, compensadores Woodbury, parcheo de estado con ARKQL), así como un motor tri-engines (C11, Mojo 1.2 y JAX Pallas) y una memoria direccionable en cuatro niveles con crypto-shredding. La documentación del proyecto indica que los preprints son auto-depositados en Zenodo y no han pasado revisión por pares académica.

## Capacidades

- Generación de texto conversacional en 17 idiomas (en, ru, zh, de, fr, es, pt, it, pl, uk, ja, ko, ar, tr, hi, vi, he).
- Razonamiento y generación de código: no se documentan benchmarks específicos en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el proyecto describe infraestructura de estado y sockets de plugins que podrían habilitar flujos con estado persistente.
- Decodificación especulativa ROSA con paridad argmax verificada (384/384 = 100,0% en los preprints).
- Parcheo de estado en caliente mediante ARKQL y plugins `.arkplug` conmutables en una arena de 80 MiB.
- Memoria direccionable y "lavable" en cuatro niveles (L0-L3) con crypto-shredding, según el preprint nº4.
- Endpoints compatibles (tag `endpoints_compatible` en el Hub).

## Casos de uso

- Despliegue en GPU de consumo con VRAM limitada: gracias al streaming por capas (preprint nº5) y a cuantizaciones de 1,60-2,0 bpw, un modelo de 7,2B puede ejecutarse en aproximadamente 2 GiB de VRAM, lo que permite inferencia local en tarjetas de gama media.
- Atención al cliente multilingüe: el soporte de 17 idiomas y la arquitectura recurrente con coste constante por token lo hacen adecuado para conversaciones multi-turno largas sin crecimiento de caché KV.
- Inferencia en entornos sin coma flotante: el motor `arkond` en C11/Rust con aritmética Q14.18 permite ejecutar el modelo en plataformas x86_64 y ARM64 con reproducibilidad bit a bit, útil en sistemas embebidos o auditables.
- Aplicaciones con requisitos de privacidad y borrado de memoria: la memoria ARKMEM02 con crypto-shredding y el gate epistémico Q14.18 permiten construir asistentes que olvidan datos de forma verificable.
- Investigación en eficiencia de inferencia: el ecosistema OMRI (escáner de capas y caché KV) y los preprints asociados sirven como banco de pruebas reproducible para estudiar cuantización, especulación y parcheo de estado.
- Pipelines de generación de texto con estado persistente: los sockets de estado en vivo y la conmutación en caliente de plugins permiten mantener contexto entre sesiones y cambiar comportamientos sin recargar el modelo.
- Evaluación de cuantización extrema: los formatos ARKTPN01 (1,60 bpw) y RHT+Trellis (2,0 bpw) permiten estudiar el compromiso entre tamaño y calidad en modelos de 7B para despliegues con restricciones severas de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 14,3 GB en pesos GGUF; con cuantizaciones de 1,60-2,0 bpw el proyecto declara streaming en aproximadamente 2,00 GiB de VRAM (preprint nº5) y un modo Woodbury de 3,50 GiB.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: sí, según los datos de streaming del proyecto (aproximadamente 2 GiB de VRAM), aunque no se especifican modelos concretos de tarjeta.
- Opciones de despliegue: GGUF (compatible con llama.cpp y derivados); motor propio `arkond` (Rust + C11); endpoints compatibles según el tag del Hub. No se confirma soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada. La decodificación especulativa ROSA declara paridad argmax del 100,0% (384/384) en los preprints, pero sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkon (a-rk-on/arkon) | 7,2B | No disponible | RWKV-7 + lineal + Q14.18 | Apache 2.0 | GGUF en Hugging Face |
| BlinkDL/rwkv7-g1 (base) | No disponible | No disponible | RWKV-7 | No disponible | Hugging Face |
| Modelos Qwen de ~7B (referencia por tag qwen3.5) | No disponible | No disponible | Transformer | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. El modelo base declarado es BlinkDL/rwkv7-g1, y el tag del repositorio menciona qwen3.5 sin especificar la relación.

## Limitaciones y advertencias

- Los preprints del proyecto son auto-depositados en Zenodo y no han pasado revisión por pares académica; las afirmaciones técnicas deben tratarse como no verificadas de forma independiente.
- No hay benchmarks públicos (MMLU, HumanEval, GSM8K u otros) en la información disponible, por lo que el rendimiento real frente a modelos comparables es desconocido.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones que dependan de ventanas largas.
- El ecosistema depende de herramientas propias (`arkond`, OMRI, ARKQL, plugins `.arkplug`) con documentación mayoritariamente en ruso; la integración con stacks estándar (vLLM, TGI) no está confirmada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las técnicas de cuantización y motores propios pueden tener condiciones adicionales no detalladas en la información disponible.
- El repositorio tiene 0 likes y 10.340 descargas, lo que indica una adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/a-rk-on/arkon
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Web del proyecto: https://a-rk-on.github.io
- Mirror: https://a-rk-0n.github.io
- OMRI: https://a-rk-on.github.io/#omri
- DOI concepto Arkon: https://doi.org/10.5281/zenodo.25245857
- DOI versión Arkon v1.0.7: https://doi.org/10.5281/zenodo.25507556
- DOI concepto OMRI: https://doi.org/10.5281/zenodo.25320884
- DOI versión OMRI v1.0.7: https://doi.org/10.5281/zenodo.25330409
- Preprint nº1 (OMRI): https://doi.org/10.5281/zenodo.25321036
- Preprint nº2 (OMRI-KV): https://doi.org/10.5281/zenodo.25321394
- Preprint nº3 (Tri-Engine): https://doi.org/10.5281/zenodo.25367892
- Preprint nº4 (Memory Ark): https://doi.org/10.5281/zenodo.25373011
- Preprint nº5 (Sub-2GiB Streaming): https://doi.org/10.5281/zenodo.25380821
- Preprint nº6 (Woodbury Plugins): https://doi.org/10.5281/zenodo.25392895
- Preprint nº7 (ARKQL): https://doi.org/10.5281/zenodo.25401816
- arXiv citado en tags: https://arxiv.org/abs/2503.14456
