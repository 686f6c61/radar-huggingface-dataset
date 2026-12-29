# 1bit-MONSTER/LFM2.5-2.6B-GGUF

## Resumen

LFM2.5-2.6B-GGUF es un repositorio que redistribuye sin modificar los pesos cuantizados en formato GGUF (Q4_K_M) del modelo LFM2.5-2.6B desarrollado por Liquid AI. El autor del mirror es 1bit-MONSTER, que parte del repositorio oficial `LiquidAI/LFM2.5-2.6B-GGUF` en una revision concreta (commit `e7caca5d835a3901a8e0d63e94009429bafafdfc`) y publica los mismos bytes, acompanados de mediciones de rendimiento propias en hardware AMD Strix Halo.

El modelo base, LFM2.5-2.6B, es un modelo de lenguaje conversacional de 2.697.198.592 parametros con arquitectura hibrida LFM2 de Liquid AI, disenado para ejecucion local en dispositivos con recursos moderados. Su relevancia radica en que permite desplegar un LLM de ~2,7B en GPUs integradas y consumer hardware mediante cuantizacion de 4 bits (Q4_K_M), con un fichero unico que cabe holgadamente en memoria.

No obstante, el propio autor del mirror advierte de que la cuantizacion Q4_K_M publicada queda por debajo de su umbral de calidad: mide un 81,7 % de coincidencia top-1 (KLD media de 0,1389) frente a la version BF16 del repositorio oficial, cuando su criterio para aceptar una cuantizacion es del 95 %. Recomienda usar Q8_0 o superior si se prioriza la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida LFM2 (familia LFM2 de Liquid AI; detalles de atencion/SSM no disponibles en la informacion proporcionada) |
| Parametros totales | 2.697.198.592 (~2,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unico fichero incluido en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso no comercial y de investigacion libre; uso comercial permitido por debajo de 10 M USD de ingresos anuales; por encima requiere licencia separada de Liquid AI) |
| Formato de pesos | GGUF (fichero `LFM2.5-2.6B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La model card del mirror identifica el modelo como un modelo hibrido de la arquitectura LFM2 de Liquid AI, re-hospedado en su cuantizacion Q4_K_M oficial. La informacion proporcionada no detalla la composicion interna de bloques (atencion, capas recurrentes/SSM, dimensiones de capas o cabezas), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El autor del mirror tampoco ha realizado cuantizacion ni conversion propias: redistribuye los bytes de Liquid AI correspondientes al commit `e7caca5d`.

La innovacion destacable del repositorio no es arquitectonica sino metodologica: el autor mide la fidelidad de la cuantizacion frente a BF16 utilizando `llama-perplexity --kl-divergence` con un fork de llama.cpp (build `345dbad3c`), sobre 8 ventanas de 512 tokens de wikitext-2 y en CPU. El resultado reportado es una media de KLD de 0,1389 y un 81,7 % de coincidencia top-1 frente a la referencia BF16 `LFM2.5-2.6B-BF16.gguf` (sha256 de referencia `590b1534d5ec57db…`), medicion fechada el 16 de diciembre de 2026.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub); el modelo esta etiquetado como compatible con endpoints.
- Ejecucion local mediante llama.cpp y el motor 1bit, con ruta GGUF en el dispositivo HRX (GPU integrada de Strix Halo).
- Soporte de tool calling, function calling, razonamiento multi-paso, vision, audio y modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el Hub no lista idiomas).
- Capacidades especiales: no disponibles.

## Casos de uso

- Asistente conversacional local en portatiles o mini-PC con GPU integrada: el modelo puede servirse como endpoint compatible con la API de chat mediante llama.cpp o el motor 1bit, con un unico fichero Q4_K_M que permite inferencia en hardware sin GPU dedicada (medido a 101 tok/s de generacion en un Ryzen AI Max+ 395).
- Evaluacion e investigacion de cuantizaciones: el repositorio proporciona un punto de comparacion medido (KLD 0,1389, 81,7 % top-1 frente a BF16) util para estudiar el impacto de Q4_K_M en modelos hibridos LFM2 y para calibrar umbrales de aceptacion de cuantizaciones en pipelines propios.
- Prototipado rapido de aplicaciones conversacionales: el fichero GGUF se carga con llama.cpp sin conversion adicional y permite iterar sobre prompts y flujos conversacionales antes de escalar a un modelo mayor o a una cuantizacion de mayor calidad.
- Pruebas de inferencia en plataformas AMD Strix Halo: el autor publica mediciones reproducibles (`llama-bench -p 512 -n 128 -r 3 --device HRX0 -ngl 99`) que sirven de referencia para validar configuraciones de despliegue en Ryzen AI Max+ 395 con Radeon 8060S.
- Generacion de respuestas en entornos con restricciones de memoria: con un repositorio de 1,7 GB y un modelo de 2,7B en 4 bits, es adecuado para prototipos en contenedores o dispositivos con pocos GB de RAM/VRAM, aceptando la perdida de calidad documentada.
- Benchmarking de motores de inferencia: el par de metricas pp512 (2.633 ± 294 tok/s) y tg128 (101 ± 3,8 tok/s) permite comparar backends (llama.cpp con HRX frente al antiguo backend Vulkan, que midio 3.297 tok/s en pp512 y 107 tok/s en tg128 en septiembre de 2026).

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible corresponde a mediciones del autor del mirror en AMD Ryzen AI Max+ 395 (Radeon 8060S), con el llama.cpp del payload de 1bit OS (build `5776842df`, `--device HRX0 -ngl 99`) y 3 repeticiones:

| Metrica | Valor | Contexto |
|---|---|---|
| pp512 (prefill, 512 tokens) | 2.633 ± 294 tok/s | Strix Halo, HRX, 2026-11-27 |
| tg128 (generacion, 128 tokens) | 101 ± 3,8 tok/s | Strix Halo, HRX, 2026-11-27 |
| pp512 (backend Vulkan, retirado) | 3.297 tok/s | Strix Halo, 2026-09 |
| tg128 (backend Vulkan, retirado) | 107 tok/s | Strix Halo, 2026-09 |
| Coincidencia top-1 vs BF16 | 81,7 % | 8 x 512 wikitext-2, CPU, 2026-12-16 |
| KLD media vs BF16 | 0,1389 | 8 x 512 wikitext-2, CPU, 2026-12-16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el fichero Q4_K_M ocupa 1,7 GB (tamano total del repositorio), por lo que la inferencia requiere aproximadamente esa cifra de memoria mas el overhead de contexto del runtime.
- GPU recomendadas: el autor valida el despliegue en AMD Ryzen AI Max+ 395 con Radeon 8060S (Strix Halo) usando `--device HRX0 -ngl 99`; no se publican mediciones en A100, H100 o RTX 4090.
- Consumer GPU: cabe en GPUs de consumo por tamano (un fichero de 1,7 GB entra en cualquier GPU con 4 GB o mas de VRAM), aunque no hay mediciones publicadas en esas tarjetas.
- Opciones de despliegue: llama.cpp (ruta GGUF), motor 1bit (`1bit serve -m LFM2.5-2.6B-Q4_K_M.gguf --device hrx`) y, por la etiqueta `endpoints_compatible`, servidores compatibles con la API de endpoints. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput medidos: 2.633 tok/s en prefill y 101 tok/s en generacion en Strix Halo con HRX; 3.297 y 107 tok/s respectivamente con el antiguo backend Vulkan.

## Comparativa con modelos similares

La informacion disponible solo permite comparar este fichero con la version BF16 del mismo modelo y con el propio modelo base. No se han proporcionado datos de modelos equivalentes de otros autores.

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Referencia de calidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/LFM2.5-2.6B-GGUF | ~2,7B | Q4_K_M | no disponible | LFM1.0 | 81,7 % top-1 y KLD 0,1389 vs BF16 |
| LiquidAI/LFM2.5-2.6B-GGUF (Q4_K_M oficial) | ~2,7B | Q4_K_M | no disponible | LFM1.0 | Mismos bytes redistribuidos (commit `e7caca5d`) |
| LiquidAI/LFM2.5-2.6B-GGUF (BF16) | ~2,7B | BF16 | no disponible | LFM1.0 | Referencia (sha256 `590b1534d5ec57db…`) |

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral del propio autor: 81,7 % de coincidencia top-1 y KLD media de 0,1389 frente a BF16, cuando su criterio para aceptar una cuantizacion es del 95 %. El autor recomienda Q8_0 o superior para uso en calidad.
- Licencia restrictiva en uso comercial: la LFM Open License v1.0 es libre para uso no comercial y de investigacion, y permite uso comercial solo por debajo de 10 M USD de ingresos anuales; por encima se requiere una licencia separada de Liquid AI.
- No es una cuantizacion propia del autor: el mirror re-hospeda los bytes de Liquid AI sin conversion ni cuantizacion, por lo que los problemas de calidad del Q4_K_M provienen del fichero original.
- Exclusion de responsabilidad sobre el modelo base: ni los sesgos, ni el riesgo de alucinacion, ni las limitaciones de idioma o de contexto del modelo LFM2.5-2.6B estan documentados en la informacion proporcionada.
- Datos de benchmark muy limitados: no hay resultados de MMLU, HumanEval, GSM8K ni de tareas conversacionales; las unicas metricas son perplejidad/divergencia KL y velocidad en una unica plataforma.
- Mediciones de rendimiento en una sola maquina compartida ("one window on a shared box"), por lo que la varianza puede afectar a la reproducibilidad.
- Repositorio con muy poca traccion (622 descargas y 1 like en el momento de la consulta), lo que reduce la validacion comunitaria del mirror.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/LFM2.5-2.6B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Repositorio GGUF oficial: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF (revision `e7caca5d835a3901a8e0d63e94009429bafafdfc`)
- Motor 1bit en GitHub: https://github.com/1bit-MONSTER/engine
- Guia Strix Halo: https://1bit.gg/strix-halo.html
- Modelos medidos: https://1bit.gg/models.html
- Metodologia de medicion: https://1bit.gg/bench.html
- Notas semanales de laboratorio (Space en Hugging Face): https://huggingface.co/spaces/1bit-MONSTER/weekly-milestones
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
