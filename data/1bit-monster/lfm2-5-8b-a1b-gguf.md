# 1bit-MONSTER/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF de 1bit-MONSTER es un re-host del GGUF oficial Q4_K_M publicado por LiquidAI para su modelo LFM2.5-8B-A1B, un transformer hibrido con arquitectura MoE (Mixture of Experts) de 8.467.856.832 parametros totales y aproximadamente 1B activos por token. El repositorio no aplica ninguna cuantizacion propia: copia sin cambios los bytes del archivo oficial de LiquidAI en la revision 49c14831 y anade mediciones de rendimiento realizadas sobre hardware AMD Strix Halo con el motor llama.cpp de 1bit.

El modelo resuelve el problema de ejecutar localmente un MoE de 8B con huella de computo de ~1B activos en GPUs integradas y hardware consumer, manteniendo una ventana de contexto amplia y capacidad conversacional. Es relevante ahora porque 1bit-MONSTER mide explicitamente la calidad del cuantizado Q4_K_M frente al BF16 de referencia: obtiene 78.7 % de mismo top-1 y un KLD medio de 0.1771, por debajo del umbral interno del 95 %, y recomienda Q8_0 o superior para uso sensible a la calidad.

El repo ocupa 5.2 GB y se publica bajo la licencia LFM Open License v1.0, gratuita para uso no comercial, investigacion y uso comercial por debajo de 10 millones de dolares de ingresos anuales; por encima de ese umbral se requiere una licencia separada de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con MoE (segun la model card, hybrid LFM2 MoE) |
| Parametros totales | 8.467.856.832 |
| Parametros activos | ~1B (A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en el repo) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-8B-A1B, un transformer hibrido con capas de mezcla de expertos (MoE) de 8.467.856.832 parametros totales y ~1B activos por token. La model card del re-host no detalla la composicion exacta de las capas hibridas, el numero de expertos ni la distribucion de tokens de entrenamiento; esos datos no estan disponibles en la informacion proporcionada.

El unico dato tecnico medido que aporta el autor es la evaluacion de la cuantizacion: frente al LFM2.5-8B-A1B-BF16.gguf oficial de LiquidAI en la revision 49c14831 (sha256 de referencia 2b471037695ef590...), el Q4_K_M alcanza 78.7 % de mismo top-1 y un KLD medio de 0.1771, medido con `llama-perplexity --kl-divergence` sobre 8 ventanas de 512 tokens de wikitext-2 en CPU el 16 de diciembre de 2026. El autor marca el archivo como por debajo de su estandar de calidad (95 %) y recomienda Q8_0 o mayor para uso productivo.

## Capacidades

- Generacion de texto conversacional; el tag del Hub indica `conversational` y el archivo responde correctamente a preguntas conocidas segun la verificacion del autor.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Formato GGUF, ejecutable con llama.cpp y con el motor propio de 1bit-MONSTER.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision, audio, modo thinking ni idiomas concretos.

## Casos de uso

- Inferencia local en mini-PC y portatiles con GPU integrada AMD Strix Halo: el archivo Q4_K_M de ~5 GB es ejecutable con `1bit serve -m LFM2.5-8B-A1B-Q4_K_M.gguf --device hrx` y ofrece 139 tok/s de generacion y 4.560 tok/s de procesado de prompt en una Ryzen AI Max+ 395.
- Asistente conversacional en el escritorio (Linux): con llama.cpp y `-ngl 99` se obtiene una alternativa offline a APIs externas sin coste por token.
- Prototipos de aplicaciones con API compatible con endpoints del Hub: el tag `endpoints_compatible` permite enrutar peticiones tipo chat completions hacia el archivo desplegado en local.
- Experimentacion con arquitecturas MoE en hardware consumer: el modelo permite medir la relacion entre parametros totales (8.47B) y activos (~1B), algo util para validar estrategias de despliegue de MoE en GPUs integradas.
- Benchmarking reproducido con `llama-bench -p 512 -n 128 -r 3`: la model card documenta el procedimiento, lo que facilita comparar hardware y cuantizaciones.
- Flujos de investigacion no comerciales o de bajo volumen comercial (por debajo de 10M USD de ingresos anuales), amparados por la LFM Open License v1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son de calidad de cuantizacion y de rendimiento del motor:

| Metrica | Valor | Contexto |
|---|---|---|
| Mismo top-1 frente a BF16 | 78.7 % | 8 × 512 wikitext-2, CPU, 2026-12-16 |
| KLD medio frente a BF16 | 0.1771 | Mismo experimento |
| pp512 (procesado de prompt) | 4.560 ± 45 tok/s | Strix Halo (Ryzen AI Max+ 395, Radeon 8060S), llama.cpp build 5776842df, 2026-11-27 |
| tg128 (generacion) | 139 ± 1.4 tok/s | Mismo entorno |
| pp512 / tg128 anteriores | 3.448 tok/s / 166 tok/s | Backend Vulkan del motor 1bit (retirado), 2026-09 |

## Requisitos de hardware

- Tamano en disco: 5.2 GB para todo el repositorio; el archivo Q4_K_M es de aproximadamente 5 GB, por lo que en inferencia cabe comodamente en 8 GB de VRAM o memoria unificada.
- En consumer GPU: ejecuta en la GPU integrada Radeon 8060S de la Ryzen AI Max+ 395 (Strix Halo) con `--device HRX0 -ngl 99`; deberia caber igualmente en GPUs consumer de 8 GB o mas, aunque no hay mediciones publicadas para modelos concretos como RTX 4090, RTX 3090 o similares.
- Despliegue: llama.cpp (ruta probada por el autor) y el motor 1bit-MONSTER (`1bit serve`). No se documentan despliegues con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput medidos en Strix Halo: 4.560 tok/s de prompt y 139 tok/s de generacion (una ventana, maquina compartida, `-r 3`).
- Para calidad equivalente al BF16 el autor recomienda usar un GGUF Q8_0 o mayor, cuyo requisito de memoria seria considerablemente mayor que los ~8 GB del Q4_K_M (dato no disponible en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/LFM2.5-8B-A1B-GGUF | 8,47B totales, ~1B activos | Q4_K_M | no disponible | LFM 1.0 | HF, 5.2 GB |
| LiquidAI/LFM2.5-8B-A1B (BF16) | 8,47B totales, ~1B activos | BF16 | no disponible | LFM 1.0 | HF, modelo base |
| LiquidAI/LFM2.5-8B-A1B-GGUF | 8,47B totales, ~1B activos | GGUF oficial (incluye BF16, Q8_0 y sucesivos) | no disponible | LFM 1.0 | HF, repo oficial |

El unico diferenciador del re-host frente al GGUF oficial es la inclusion de mediciones de rendimiento y de calidad de cuantizacion en Strix Halo; los bytes del Q4_K_M son identicos a los oficiales de la revision 49c14831. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de cuantizacion insuficiente para uso sensible: 78.7 % de mismo top-1 y KLD 0.1771 frente al BF16, muy por debajo del umbral del 95 % que fija el propio autor; recomienda Q8_0 o superior.
- Licencia LFM 1.0 con restriccion: el uso comercial solo es gratuito por debajo de 10 millones de USD de ingresos anuales; por encima se necesita licencia separada de Liquid AI.
- Riesgo de alucinacion inherente a modelos generativos; no se documentan evaluaciones de veracidad ni de sesgos.
- No se especifican longitud de contexto ni idiomas soportados en la informacion disponible, por lo que no se puede garantizar comportamiento multilingue ni ventanas largas.
- Las mediciones de rendimiento se hicieron en una maquina compartida (`-r 3`), lo que limita su precision; los resultados previos con backend Vulkan son de personalizacion ahora retirada del motor y no son reproducibles con la version actual.
- No hay documentacion de mantenimiento futuro del re-host: un mirror sin cuantizacion propia puede quedar desactualizado respecto al repo oficial de LiquidAI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- GGUF oficial de LiquidAI: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guia de Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Lab notes semanales: https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Coleccion de familias del autor: https://huggingface.co/1bit-MONSTER#families
