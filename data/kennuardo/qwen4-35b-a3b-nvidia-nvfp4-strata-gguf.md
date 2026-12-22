# kennuardo/Qwen4-35B-A3B-NVIDIA-NVFP4-Strata-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) con 35.037.668.480 parámetros totales y 3B parámetros activos por token, desarrollado por Qwen y distribuido con licencia Apache 2.0. Este repositorio, publicado por el usuario kennuardo, contiene una conversión a formato GGUF de la cuantización NVFP4 que NVIDIA generó con su Model Optimizer (checkpoint `nvidia/Qwen4-35B-A3B-NVFP4`, revisión `00b1f612`), empaquetada específicamente para el motor de inferencia Strata.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en GPU de consumo con 16 GB de VRAM (RTX 5070 Ti, RTX 5060 Ti), gracias a la combinación de pesos en NVFP4 para los expertos enrutados (repack sin pérdida a `block_nvfp4` de ggml), Q8_0 para atención, GDN, expertos compartidos, embedding y salida, y BF16 para routers, hyper-connection e indexer. El modelo incluye además una capa de borrador MTP (multi-token prediction) para decodificación especulativa y un proyector de visión BF16, así como una tabla PLE n-gram en IQ4_NL.

Es importante señalar que se trata de un build no oficial realizado por aficionados, sin afiliación con NVIDIA, Qwen ni el equipo de Strata, y que la conversión, las pruebas y la model card fueron generadas por un agente de IA (Claude Opus 5.5 de Anthropic) según indica el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), 40 bloques, arquitectura GGUF `qwen4exp`; incluye capa MTP y proyector de visión |
| Parametros totales | 35.037.668.480 |
| Parametros activos | 3B (indicado en el nombre del modelo: A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, grupos de 16, repack sin pérdida), Q8_0 (atención, GDN, expertos compartidos, embedding, salida), BF16 (routers, hyper-connection, indexer, proyector de visión), IQ4_NL (tabla PLE n-gram), Q8_0 (capa MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multi-fichero: modelo principal 21,5 GB, MTP 0,96 GB, PLE 11,5 GB, proyector de visión 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 bloques y 35.037.668.480 parámetros totales, de los cuales aproximadamente 3B están activos por token. El checkpoint de NVIDIA (`nvidia/Qwen4-35B-A3B-NVFP4`, revisión `00b1f612`, fechada el 2026-12-17) cuantiza los expertos enrutados en NVFP4 con grupos de 16, mantiene el resto de pesos densos en BF16 y almacena la tabla PLE en FP8. La conversión a GGUF de este repositorio aplica un repack sin pérdida de los pesos NVFP4 de NVIDIA al formato `block_nvfp4` de ggml, con cada `weight_scale_2` de experto como tensor `.scale` F32 independiente; re-cuantiza a Q8_0 la atención, GDN, expertos compartidos, embedding y salida desde los pesos BF16; y conserva en BF16 routers, hyper-connection e indexer. La tabla PLE n-gram se sustituye por la versión IQ4_NL del release de Strata (`strata-engine/Qwen4-35B-A3B-Strata`), sin usar la tabla FP8 del checkpoint.

Respecto al entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card sí documenta que la capa MTP proviene del release de Qwen del 2026-12-07 y que, tras la conversión, 236 de los 1.261 tensores GGUF difieren respecto al build basado en RadixArk: los 120 tensores de pesos de expertos enrutados y 116 de los 120 tensores `input_scale`, siendo el resto byte-idéntico. La innovación técnica destacable es la decodificación especulativa mediante la capa MTP incluida como fichero separado, junto con la posibilidad de ejecutar el modelo en GPUs de 16 GB gracias a la combinación NVFP4 + Q8_0 + BF16.

## Capacidades

- Generación de texto conversacional en modo multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: capacidades inferidas del modelo base Qwen4-35B-A3B, aunque no se detallan en la información disponible.
- Generación de código: no se documenta explícitamente en la model card.
- Visión: soporte de imágenes mediante el proyector `mmproj-Qwen4-35B-A3B-BF16.gguf` (0,9 GB), que se ejecuta con el lector de imágenes `strata-vision` con `--flash-attn off`.
- Decodificación especulativa: capa MTP (`mtp/Qwen4-35B-A3B-MTP-Q8_0.gguf`, 0,96 GB) para acelerar la generación.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 5070 Ti de 16 GB sin pantalla conectada (config `one-card-16gb.json`, puerto 8090) o en una RTX 5060 Ti de 16 GB que además dibuja el escritorio (config `second-card-16gb-with-desktop.json`, puerto 8092, con 1.500 MB de VRAM libres). Es adecuado porque el empaquetado NVFP4 + Q8_0 reduce el peso del modelo a 21,5 GB en disco y permite cargarlo en VRAM de 16 GB con el motor Strata.
- Despliegue en configuración de doble GPU: la config `two-cards-2x16gb.json` reparte el modelo entre dos tarjetas de 16 GB, útil para estaciones de trabajo con dos RTX 5060 Ti o 5070 Ti.
- Asistente conversacional con imágenes: combinando el modelo principal con el proyector de visión BF16 y `strata-vision`, se puede construir un asistente local que responde preguntas sobre capturas o fotografías sin salir del equipo.
- Generación acelerada con decodificación especulativa: la capa MTP Q8_0 permite reducir la latencia de generación en entornos donde el throughput por token es crítico, como aplicaciones interactivas de chat local.
- Comparación de cuantizaciones NVFP4: al publicarse junto al build basado en RadixArk, este repositorio sirve para evaluar empíricamente el impacto de la recuantización de expertos por parte de NVIDIA frente a la de RadixArk (mismos tensores densos, distintos códigos FP4 y escalas en los expertos enrutados).
- Investigación sobre motores GGUF alternativos: el repositorio incluye `conversion-manifest.json`, `SHA256SUMS` y configuraciones de ejecución, lo que facilita reproducir la conversión y auditar el pipeline con el conversor de llama.cpp.
- Pruebas de cuantización híbrida NVFP4/Q8_0/BF16: útil para quienes estudian el equilibrio entre precisión y tamaño en modelos MoE de 35B con 3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que la comparación propia entre este build y el basado en RadixArk "no encontró un ganador claro", pero no aporta métricas numéricas.

## Requisitos de hardware

- VRAM estimada: el modelo principal pesa 21,5 GB en GGUF NVFP4/Q8_0/BF16; la model card demuestra que cabe en 16 GB de VRAM con el motor Strata (config `one-card-16gb.json` para RTX 5070 Ti, y `second-card-16gb-with-desktop.json` para RTX 5060 Ti con 1.500 MB libres para el escritorio). El pack del motor que se construye en el paso 2 añade unos 19 GB en disco.
- GPU recomendadas: RTX 5070 Ti (16 GB) y RTX 5060 Ti (16 GB) según las configs incluidas; también funciona en configuración de dos tarjetas de 16 GB (`two-cards-2x16gb.json`). No se documentan requisitos para A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en RTX 5070 Ti y RTX 5060 Ti de 16 GB, siempre que se ejecute desde terminal con el motor Strata (no desde la app de Strata).
- Opciones de despliegue: exclusivamente el motor Strata (versiones 0.2.27 / 0.2.28) en GPUs NVIDIA, compilado con `-DSTRATA_GEOMETRY=q4_lite`, mediante los pasos `iq_pack.py --gguf ... --out pack --compat-bf16` y `mtp_rt.py --gguf mtp/... --out mtp-rt`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Solo probado en Linux; no en Windows ni macOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF (este) | 35B totales, 3B activos | no disponible | GGUF, NVFP4 (expertos) + Q8_0 + BF16, motor Strata | Apache 2.0 | Hugging Face, build no oficial de aficionados |
| kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF (build RadixArk) | 35B totales, 3B activos | no disponible | GGUF, NVFP4 (expertos) + Q8_0 + BF16, motor Strata | Apache 2.0 | Hugging Face, build no oficial de aficionados |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | Checkpoint NVIDIA Model Optimizer: expertos NVFP4, resto BF16, PLE FP8 | Apache 2.0 | Hugging Face (checkpoint oficial de NVIDIA) |
| strata-engine/Qwen4-35B-A3B-Strata | 35B totales, 3B activos | no disponible | Formato `.strata` propio del motor Strata | Apache 2.0 | Hugging Face (release oficial de Strata) |

La diferencia principal entre este build y el basado en RadixArk es que NVIDIA recuantizó los expertos enrutados (distintos códigos FP4, escalas FP8 y valores `input_scale`); el resto de pesos es byte-idéntico. Frente al checkpoint de NVIDIA, este repositorio ofrece un GGUF ejecutable en el motor Strata con la tabla PLE en IQ4_NL en lugar de FP8. Frente al release oficial de Strata, este build no se carga desde la app de Strata y requiere ejecución por terminal.

## Limitaciones y advertencias

- Build no oficial: no está hecho, afiliado ni respaldado por NVIDIA, el equipo de Strata, Qwen ni RadixArk; el autor indica explícitamente que no puede ofrecer soporte.
- Generado por IA: la conversión, las pruebas y la model card fueron realizadas por Claude Opus 5.5 (Anthropic) actuando como agente en una estación de trabajo doméstica, lo que introduce un riesgo de errores no supervisados.
- No compatible con la app de Strata: la pantalla "use local model file" solo acepta ficheros `.strata` de Qwen4-35B-A3B, no GGUF; solo funciona desde terminal.
- Solo Linux: no se ha probado en Windows ni macOS.
- Requiere compilar el motor Strata con `-DSTRATA_GEOMETRY=q4_lite` y ejecutar dos scripts de empaquetado (`iq_pack.py` y `mtp_rt.py`); no hay integración con vLLM, llama.cpp, Ollama o TGI.
- Riesgo de alucinación: no se documenta, pero es inherente a cualquier modelo de lenguaje; no hay benchmarks publicados que permitan estimarlo.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe concreto.
- Longitud de contexto: no disponible; limita las aplicaciones que requieran ventanas largas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del checkpoint base de NVIDIA y del modelo Qwen4-35B-A3B debe verificarse en sus respectivos repositorios antes de un despliegue en producción.
- La tabla PLE n-gram proviene de otro repositorio (`strata-engine/Qwen4-35B-A3B-Strata`) y no de la tabla FP8 del checkpoint de NVIDIA, lo que puede introducir diferencias de calidad respecto al modelo original.
- La descarga total es de unos 35 GB y el pack del motor añade unos 19 GB en disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Build hermano basado en RadixArk: https://huggingface.co/kennuardo/Qwen4-35B-A3B-NVFP4-Strata-GGUF
- Checkpoint NVFP4 de NVIDIA (modelo base): https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release oficial de Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata (repositorio): https://github.com/Niko1221/Strata
