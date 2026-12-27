# dihazkawsar/Nemotron-Cascade-OpenFrontier

## Resumen

Nemotron-Cascade-OpenFrontier es un ajuste fino de parametros completos en BF16 del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, un modelo de mezcla de expertos (MoE) de 31,58 mil millones de parametros totales con 3 mil millones activos, combinando bloques Mamba-2 y atencion GQA. Lo publica el usuario `dihazkawsar` y se distribuye junto con un borrador de decodificacion especulativa DFlash2 de 528 M de parametros, tambien ajustado.

El modelo resuelve tareas de razonamiento y codigo agentico mediante un SFT completo sobre el split verificado del dataset `aimar00/OpenFrontier-10K` (10.051 filas, 9.713 de entrenamiento y 97 de validacion estratificada). La relevancia practica reside en que reduce la perdida de validacion de 1,1784 a 0,9463 (perplejidad de 3,25 a 2,58) tras 303 pasos y unos 31,3 M de tokens, y en que el drafter DFlash2 eleva la aceptacion especulativa de 56,7 % (2,73 tokens por ronda) a 69,1 % (3,23 tokens por ronda), alcanzando 318,3 tokens/s en `llama.cpp` sobre H200. Dispone ademas de builds GGUF de 1 y 4 bits en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida NemotronH (`nemotron_h`): bloques Mamba-2 y atencion GQA, con drafter DFlash2 de difusion por bloques |
| Parametros totales | 31.577.940.288 (31,58 B) en el modelo objetivo; 528 M en el drafter DFlash2 |
| Parametros activos | 3 B (modelo objetivo, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF de 1 bit y 4 bits en `dihazkawsar/Nemotron-Cascade-OpenFrontier-GGUF` |
| Idiomas soportados | ingles (`en`) |
| Licencia | OpenMDW-1.1 (`other`, con enlace a openmdw.ai) |
| Formato de pesos | safetensors (13 shards en BF16), `chat_template.jinja`, scripts de modelado con codigo personalizado (`trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo objetivo es un `NemotronHForCausalLM` de arquitectura hibrida que combina capas Mamba-2 con atencion por grupos de consultas (GQA) y capas de mezcla de expertos con 31,58 B de parametros totales y 3 B activos por token. El drafter asociado, en el subdirectorio `dflash2/`, es un `DFlash2DraftModel` de difusion por bloques de 528 M con `block_size=8`, `target_layer_ids=[20, 27, 34, 43, 49]`, `sliding_window=2048`, `selector_rank=256` y `selector_top_k=16`.

El entrenamiento consta de dos procesos diferenciados. Por un lado, SFT de parametros completos con FSDP2, AdamW en FP32, tasa de aprendizaje de 5,0e-06 con decaimiento coseno hasta 5,0e-07, una epoca, 303 pasos y 31,3 M de tokens sobre 9.713 ejemplos de entrenamiento del dataset `aimar00/OpenFrontier-10K` (licencia MIT). Por otro, ajuste del drafter en BF16 con perdida Soft-KL en linea (0,80 KL + 0,20 CE) y selector de candidatos top-16 durante 800 pasos contra el objetivo en BF16, lo que mejora la validacion en politica de 56,7 % a 69,1 % de acierto en el slot 1 y de 2,73 a 3,23 tokens por ronda, con 73,5 % de cobertura top-16 y 72,8 % en dinamico a 0,65. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento de tipo matemetico y demostrativo, con ejemplo en la model card sobre medida de Lebesgue del conjunto de Cantor.
- Codigo agentico: los tags del modelo incluyen `agentic-coding` y `reasoning`.
- Decodificacion especulativa integrada mediante el drafter DFlash2 de difusion por bloques, con seleccion de candidatos top-16.
- Despliegue compatible con `llama.cpp` mediante cuantizaciones GGUF de 1 y 4 bits.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Soporte multilingue limitado a ingles.
- No se declaran capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Despliegue de inferencia de alto rendimiento: usar el modelo junto con el drafter DFlash2 en `llama.cpp` para alcanzar hasta 318,3 tokens/s en H200, adecuado para servicios con requisitos estrictos de latencia.
- Pruebas en hardware de consumo: las cuantizaciones GGUF de 1 y 4 bits permiten ejecutar un MoE de 31,58 B totales con solo 3 B activos por token en GPU de gama media o alta, reduciendo requisitos de VRAM y ancho de banda.
- Razonamiento matematico asistido: el ajuste sobre OpenFrontier-10K, orientado a verificacion y problemas abiertos, permite generar demostraciones paso a paso con perplejidad de validacion de 2,58.
- Generacion de codigo agentico: los tags `agentic-coding` y `reasoning` indican que el SFT se ha orientado a tareas de programacion con varios pasos, util para pipelines de asistencia de codigo.
- Evaluacion de decodificacion especulativa: el repositorio incluye `eval/eval_metrics.json` con metricas de aceptacion por slot, lo que permite replicar experimentos sobre cobertura top-16 y tasas de acierto del drafter.
- Investigacion de arquitecturas hibridas Mamba-2 con MoE: al ser un ajuste de parametros completos publicado en BF16 con 13 shards, sirve como referencia para estudiar la interaccion entre capas Mamba-2, GQA y mezcla de expertos.
- Base para nuevos ajustes SFT: el dataset de entrenamiento es MIT y el flujo FSDP2 esta documentado, por lo que puede reutilizarse para nuevos dominios con un presupuesto de 31,3 M de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay cifras de MMLU, HumanEval, GSM8K ni similares).

Metricas de entrenamiento y evaluacion propias del autor:

| Metrica | Antes | Despues |
|---|---|---|
| Perdida de validacion (modelo objetivo) | 1,1784 | 0,9463 |
| Perplejidad de validacion | 3,25 | 2,58 |
| Acierto slot 1 del drafter | 56,7 % | 69,1 % |
| Tokens aceptados por ronda | 2,73 | 3,23 |
| Cobertura top-16 | no disponible | 73,5 % |
| Dinamico @ 0,65 | no disponible | 72,8 % |
| Velocidad en H200 con `llama.cpp` | no disponible | 318,3 tokens/s |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 63,2 GB solo para los pesos del modelo objetivo (31,58 B a 2 bytes por parametro), mas el drafter de 528 M (unos 1,1 GB) y la memoria de activaciones y contexto. Requiere GPU de 80 GB o reparto en multiples GPU.
- Cuantizacion de 4 bits: pesos en torno a 16 GB para el modelo objetivo, con lo que cabe en una Ada Lovelace de 24 GB (RTX 4090) o en una A6000 de 48 GB con margen.
- Cuantizacion de 1 bit: los pesos bajan por debajo de 5 GB, lo que permite uso en GPU de consumo de 8 a 12 GB, a costa de degradacion de calidad no documentada.
- GPU recomendadas: H100 o H200 de 80 GB para BF16 y para las cifras publicadas (el autor reporta 318,3 tokens/s en H200 con `llama.cpp`); A100 de 80 GB o dos GPU de 48 GB para BF16.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `dtype=torch.bfloat16`, `llama.cpp` con los GGUF de 1 y 4 bits, y endpoints del Hub compatibles (`endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no se proporcionan cifras de latencia; el unico dato publicado es el rendimiento de 318,3 tokens/s en H200.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Cascade-OpenFrontier | 31,58 B / 3 B (MoE) | no disponible | Perdida val. 0,9463; 318,3 tok/s en H200 con llama.cpp | OpenMDW-1.1 | Hugging Face (repo propio + GGUF) |
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` | 31,58 B / 3 B (MoE) | no disponible | no disponible en esta informacion | OpenMDW-1.1 | Hugging Face |
| `leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2` | 528 M (drafter sobre el mismo base de 31,58 B) | no disponible | Acierto slot 1 56,7 % antes del ajuste | OpenMDW-1.1 | Hugging Face |
| Alternativas de otros fabricantes de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa es limitada: la informacion proporcionada solo cubre los modelos base y el drafter de la misma familia, sin modelos de terceros con cifras verificables.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran otros idiomas.
- El repositorio usa `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor al cargar el modelo.
- La licencia es OpenMDW-1.1 con campo `license: other`; conviene revisar los terminos en openmdw.ai antes de uso comercial en produccion.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la calidad fuera del dominio de OpenFrontier-10K no esta documentada.
- El ajuste SFT se realizo con una sola epoca sobre 9.713 ejemplos y 31,3 M de tokens: existe riesgo de sobreajuste al estilo del dataset y de degradacion de capacidades generales respecto al modelo base.
- Riesgo de alucinacion no cuantificado; el caso de uso de demostraciones matematicas requiere verificacion adicional.
- Las cifras de velocidad (318,3 tokens/s) corresponden a H200 con `llama.cpp` y decodificacion especulativa; no se trasladan directamente a otros equipos ni a BF16 en `transformers`.
- No se documenta la longitud de contexto, lo que impide planificar cargas de contexto largo.
- El rendimiento maximo depende del drafter DFlash2: si se descarta, se pierde la aceleracion especulativa y la aceptacion de tokens cae a valores no publicados para el objetivo aislado.
- La cuantizacion a 1 bit tiene un impacto de calidad no medido en la informacion disponible.
- Dataset de entrenamiento y validacion muy pequenos (97 filas de validacion estratificada), por lo que las metricas tienen alta varianza.

## Enlaces

- Hugging Face: https://huggingface.co/dihazkawsar/Nemotron-Cascade-OpenFrontier
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Drafter base: https://huggingface.co/leventct/Nemotron-Labs-Cascade-3-30B-A3B-DFlash2
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- GGUF 1 y 4 bits: https://huggingface.co/dihazkawsar/Nemotron-Cascade-OpenFrontier-GGUF
- Arquitectura DFlash2 (blog): https://inco.ai/blog/dflash2/
- Paper DFlash (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
