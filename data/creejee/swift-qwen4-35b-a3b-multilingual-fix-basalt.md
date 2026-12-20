# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt es un paquete de pesos cuantizados en formato Basalt para el modelo Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. Lo publica el usuario CreeJee y deriva de una fusion en FP32 de tres contribuciones: el ajuste Swift de UkisAI (que reduce un 54,2% la mediana de tokens de razonamiento), el parche langleak-fix de Baguvics y el parche Multilingual-Fix v3.2 de LPFchan.

La relevancia de esta publicacion es de infraestructura mas que de investigacion: ofrece una matriz completa de cinco niveles de cuantizacion optimizados para NVIDIA Blackwell (sm_120, RTX 50), con soporte integrado de vision, decodificacion especulativa DFlash2, prediccion multi-token (MTP) y offload de embeddings posicionales (PLE) a RAM. El pipeline declarado es image-text-to-text y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (pipeline image-text-to-text), MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 35B (segun el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | A3B, aproximadamente 3B por token |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de ejemplo (`--max-context 65536`); no se especifica el maximo nativo |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bpw), GSQ-RCO IQ3_S (3,50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8; PLE en IQ4_NL o Q8_0 |
| Idiomas soportados | No disponible (incluye un parche "Multilingual-Fix" y etiqueta "korean", pero no se lista el conjunto de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), con variantes GGUF y MLX/Splash en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales y ~3B activos, con torre de vision y prediccion multi-token (MTP). Sobre esa base se aplican tres fusiones: el ajuste Swift de UkisAI, que segun la model card reduce un 54,2% la mediana de tokens de razonamiento; el parche langleak-fix de Baguvics con `scale=1.0`, orientado a corregir fugas de contexto largo; y el parche Multilingual-Fix v3.2 de LPFchan con `rank=37` y `scale=0.80`. La fusion se realiza en una sola pasada en FP32 a partir de pesos BF16 puros.

La innovacion tecnica principal esta en el formato de empaquetado Basalt para sm_120: los packs NVFP4 y NVFP4-Q8PLE usan expertos calibrados con GPTQ en NVFP4 y verifican 20/20 secciones (coseno medio de filas activas de la cabeza de 0,998548). El pack MXFP8 usa expertos nativos de 8 bits de Blackwell y verifica 19/19 secciones (coseno T1 entre 0,999965 y 0,999985). Los packs GSQ-RCO usan cuantizacion de 3,25 y 3,50 bits por peso con tronco y cabeza en Q8_0 (coseno minimo 0,999943). Todos los packs incluyen DFlash2, MTP 1207 y el proyector multimodal `mmproj`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (etiquetas think), con reduccion declarada de tokens de razonamiento gracias al ajuste Swift.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante proyector multimodal incluido.
- Generacion de codigo y matematicas: la model card encuadra la rama estandar en "General, Coding & Agents".
- Capacidades multilingues mejoradas mediante el parche Multilingual-Fix, con mencion explicita al coreano.
- Decodificacion especulativa con DFlash2 y prediccion multi-token (MTP) para acelerar la inferencia.
- Gestion de contexto largo con mitigacion de fugas (langleak-fix) y KV cache en int8.
- Soporte de tool calling y agentes: no se detalla explicitamente en la informacion disponible, aunque la model card menciona el uso en agentes.

## Casos de uso

- Inferencia local en GPU de consumo: con los packs GSQ-RCO IQ3_XXS o IQ3_S el modelo cabe en 12-16 GB de VRAM (RTX 5070, 5070 Ti, 5080), lo que permite ejecutar un MoE de 35B en equipos de escritorio.
- Asistentes con vision en estacion de trabajo: el pipeline image-text-to-text y el proyector `mmproj` permiten describir imagenes, extraer texto o responder preguntas sobre capturas en un flujo unico de texto e imagen.
- Razonamiento con coste de tokens reducido: el ajuste Swift recorta la mediana de tokens de pensamiento un 54,2%, adecuado para pipelines donde la latencia y el coste por consulta son criticos.
- Conversaciones de contexto largo: la ventana configurable de 65.536 tokens con KV en int8 y el parche langleak-fix lo hacen apto para analisis de documentos extensos o historiales multi-turno.
- Despliegue en servidor con RTX 5090: el pack NVFP4-Q8PLE con PLE en RAM del host (Q8_0, 20,27 GiB) permite servir el modelo con 24-32 GB de VRAM y 64 GB de RAM.
- Servicio de alta calidad en Blackwell profesional: el pack MXFP8 con expertos de 8 bits nativos esta pensado para RTX PRO 6000 o configuraciones de 48 GB+ con offload a host.
- Aceleracion de inferencia en produccion: DFlash2 y MTP reducen el coste de decodificacion, util en servicios con muchas peticiones concurrentes.

## Benchmarks y rendimiento

La model card incluye una grafica de benchmarks (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) pero no se proporcionan los valores numericos en el texto disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GSQ-RCO IQ3_XXS (29,08 GiB): 12-16 GB de VRAM con PLE en IQ4_NL (10,73 GiB); recomendado para RTX 5070, 5070 Ti y 5080.
- GSQ-RCO IQ3_S (30,01 GiB): 16-24 GB de VRAM; flags de ejemplo `--max-context 65536 --kv int8 --drafter dflash --checkpoint-pool-mib 512`.
- NVFP4 (32,03 GiB): 24-32 GB de VRAM mas 32 GB de RAM; flags `--kv int8 --ple-io ram --drafter dflash`.
- NVFP4-Q8PLE (41,56 GiB): 24-32 GB de VRAM (RTX 5090) mas 64 GB de RAM, con PLE Q8_0 en RAM del host.
- MXFP8 (57,63 GiB): 48 GB+ de VRAM, RTX PRO 6000 o Blackwell de 96 GB, o multi-GPU con offload a host.
- Despliegue: motor Basalt (`bin/basalt serve`), con variantes GGUF (GSQ-RCO) y MLX/Splash para Apple Silicon (16-64 GB de memoria unificada) en repositorios hermanos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt | 35B totales, ~3B activos | Hasta 65.536 (configurado) | Apache 2.0 | Basalt; GGUF y MLX en repos hermanos |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-Basalt (base) | 35B totales, ~3B activos | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos estan empaquetados en formato Basalt y orientados a sm_120 (Blackwell); en otras arquitecturas de GPU habra que usar los repositorios GGUF o MLX hermanos.
- El repositorio ocupa 235 GB en total porque contiene cinco packs; descargar solo el pack necesario.
- El pack MXFP8 requiere 48 GB+ de VRAM o offload a host, lo que limita su uso a hardware profesional.
- No se lista el conjunto de idiomas soportados ni se detallan sesgos conocidos.
- Al ser una fusion de tres ajustes y parches, el comportamiento puede diferir del modelo base; la model card no documenta evaluaciones de seguridad ni de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base y de los LoRA fusionados.
- El soporte de tool calling y agentes no se detalla en la informacion disponible, por lo que debe validarse antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Repositorios base: ukisai/Swift-Qwen4-35B-A3B y ukisai/Swift-Qwen4-35B-A3B-Basalt
- Variante GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Variantes MLX/Splash: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit (y variantes oQ3e-mtp, oQ5e-mtp, oQ6e-mtp, oQ8e-mtp)
