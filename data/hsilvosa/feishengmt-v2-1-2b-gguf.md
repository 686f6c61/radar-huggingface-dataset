# hsilvosa/feishengmt-v2-1.2B-GGUF

## Resumen

feishengmt-v2-1.2B-GGUF es la coleccion de cuantizaciones GGUF para llama.cpp del modelo de traduccion hsilvosa/feishengmt-v2-1.2B (version v2.5), desarrollado por el usuario hsilvosa. Se trata de un modelo especializado en traduccion automatica neuronal, orientado especialmente a novelas web chinas de genero wuxia y xianxia, con soporte para 12 idiomas de destino. Deriva de tencent/Hy-MT2-1.8B (Apache-2.0) mediante poda, destilacion y cuantizacion, reduciendo el tamano un 34,2 % respecto al modelo original de 1.8B.

El modelo cuenta con 1.178.677.248 parametros (aproximadamente 1,18B) distribuidos en 24 capas, y se distribuye en tres variantes GGUF calibradas con una imatrix equilibrada de 12 idiomas (330 bloques, 96 chunks). La version v2.5 alcanza un 99,7 % de adherencia al idioma de destino en los 12 idiomas soportados, frente al 62,8 % de la version v2.0-1.2B. Su licencia Apache-2.0 y su reducido tamano lo hacen adecuado para despliegue en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de tencent/Hy-MT2-1.8B, 24 capas) |
| Parametros totales | 1.178.677.248 (~1,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 16384) |
| Tipos de cuantizacion | GGUF: IQ4_XS-q4kemb, Q4_K_S, Q4_K_M |
| Idiomas soportados | zh, en, es, fr, pt, id, ja, ko, de, ru, th, ar, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una variante podada y destilada de tencent/Hy-MT2-1.8B, con 24 capas y 1,18B parametros, lo que supone una reduccion del 34,2 % frente al modelo base de 1.8B. La cuantizacion GGUF se ha calibrado con una imatrix equilibrada de 12 idiomas (330 bloques, 96 chunks), lo que permite mantener la calidad de traduccion multilingue tras la compresion. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La version v2.5 introduce una mejora sustancial en la adherencia al idioma de destino, pasando del 62,8 % de v2.0-1.2B al 99,7 % en los 12 idiomas objetivo. El modelo esta modificado, podado y cuantizado a partir de Hy-MT2-1.8B y no cuenta con el respaldo de Tencent.

## Capacidades

- Traduccion automatica multilingue entre chino, ingles y 10 idiomas adicionales de destino (es, fr, pt, id, ja, ko, de, ru, th, ar, vi).
- Traduccion especializada en novelas web chinas de genero wuxia y xianxia.
- Generacion de texto conversacional (tag conversational en el Hub).
- Adherencia al idioma de destino del 99,7 % en los 12 idiomas soportados.
- Inferencia via llama.cpp con soporte de servidor (llama-server) y pipeline incluido (webnovel_mt.translate).
- Compatibilidad con endpoints (endpoints_compatible).
- No se documenta soporte de tool calling, agentes, vision ni audio.

## Casos de uso

- Traduccion de novelas web chinas: el modelo esta especificamente entrenado para traducir capitulos de novelas wuxia y xianxia del chino a 12 idiomas, con un pipeline incluido (`webnovel_mt.translate`) que procesa ficheros de capitulo completos.
- Traduccion en tiempo real en servidor local: mediante `llama-server` con `-c 16384 -np 8`, se pueden atender multiples peticiones concurrentes de traduccion en una maquina de consumo, con throughput de ~247-270 tok/s en RTX 3060.
- Procesamiento por lotes de corpus multilingues: la cuantizacion IQ4_XS (643 MB) permite ejecutar traduccion masiva en CPU (~46,7 tok/s en Ryzen 7 5700X) sin necesidad de GPU.
- Integracion en pipelines de localizacion editorial: el modelo traduce contenido editorial del chino a es, fr, pt, de, ru, ar, ja, ko, id, th y vi, con alta adherencia al idioma de destino (99,7 %).
- Traduccion en entornos con recursos limitados: el modelo cabe en GPUs de consumo y en CPU, lo que permite desplegarlo en portatiles o servidores sin acelerador dedicado.
- Traduccion de contenido conversacional y subtitulado: el tag conversational y el soporte de 13 idiomas permiten traducir dialogos y guiones con contexto de hasta 16384 tokens (configuracion de ejemplo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la informacion disponible. Los unicos datos de rendimiento proporcionados son metricas de inferencia y adherencia:

| Metrica | Valor |
|---|---|
| Adherencia al idioma de destino (12 idiomas) | 99,7 % (v2.5) frente a 62,8 % (v2.0) |
| Throughput IQ4_XS en RTX 3060 | ~217 tok/s |
| Throughput IQ4_XS en Ryzen 7 5700X (8t) | ~46,7 tok/s |
| Throughput Q4_K_S en RTX 3060 | ~270 tok/s |
| Throughput Q4_K_S en CPU (8t) | ~43,3 tok/s |
| Throughput Q4_K_M en RTX 3060 | ~247 tok/s |
| Prueba de humo Q4_K_M (7 idiomas: en/es/de/ru/th/ar/vi) | 7/7 con fin=stop limpio y 0 fugas CJK |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,8 GB para las cuantizaciones Q4 (643-765 MB de pesos), mas el overhead de contexto KV (con `-ctk q8_0 -ctv q8_0` y `-c 16384`).
- GPU recomendadas: RTX 3060 (medida de referencia con ~217-270 tok/s); cualquier GPU con 2 GB o mas de VRAM es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--jinja`, `-fa on` (flash attention) y cuantizacion KV (`-ctk q8_0 -ctv q8_0`). Compatible con endpoints.
- Latencia y throughput estimados: ~46,7 tok/s en CPU (Ryzen 7 5700X, 8 hilos) con IQ4_XS; ~217-270 tok/s en RTX 3060 segun cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| feishengmt-v2-1.2B-GGUF (v2.5) | 1,18B | no disponible (ejemplo: 16384) | 13 (zh + 12 destinos) | Apache-2.0 | Poda/destilacion de Hy-MT2-1.8B; 99,7 % adherencia |
| hsilvosa/feishengmt-GGUF (v2.5) | 1,8B | no disponible | 13 | Apache-2.0 | Version mayor; mejor fluidez en ru/ar |
| tencent/Hy-MT2-1.8B | 1,8B | no disponible | no disponible | Apache-2.0 | Modelo base original de Tencent |
| feishengmt-v2-1.2B (v2.0) | 1,18B | no disponible | 12 | Apache-2.0 | 62,8 % adherencia; superado por v2.5 |

## Limitaciones y advertencias

- El modelo esta especializado en traduccion (pipeline_tag: translation); su uso como modelo generativo general no esta documentado.
- Para maxima fluidez en idiomas no ingleses (especialmente ru y ar), la model card recomienda la version de 1.8B (hsilvosa/feishengmt-GGUF).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de calidad (BLEU/COMET) en la informacion proporcionada.
- La longitud de contexto no esta documentada formalmente; el ejemplo de despliegue usa 16384 tokens.
- El modelo esta modificado, podado y cuantizado a partir de Hy-MT2-1.8B y no cuenta con el respaldo de Tencent.
- Licencia Apache-2.0: permite uso comercial, pero requiere mantener la atribucion y el fichero NOTICE.
- Al ser una cuantizacion Q4, puede haber perdida de calidad respecto al modelo base en dominios exigentes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/hsilvosa/feishengmt-v2-1.2B-GGUF
- Modelo base: https://huggingface.co/hsilvosa/feishengmt-v2-1.2B
- Version 1.8B: https://huggingface.co/hsilvosa/feishengmt-GGUF
- Modelo original de Tencent: https://huggingface.co/tencent/Hy-MT2-1.8B
