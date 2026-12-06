# jarrelscy/GLM-5.3-Vision-NestQuant-1.75-4bit

## Resumen

GLM-5.3 Vision NestQuant 1.75-4bit es una compilacion cuantizada del modelo multimodal GLM-5.3 de Zhipu AI (zai-org), publicada por el usuario jarrelscy. Se trata de una variante de pesos del modelo base en la que los expertos enrutados de la arquitectura Mixture-of-Experts se han comprimido con NestQuant, un formato anidado de dos niveles: cada experto dispone de una base de 1,75 bits mas un plano residual que lo eleva a 4 bits en tiempo de servicio. El resto de pesos (atencion, expertos compartidos, router, torre de vision, embeddings y capa MTP) permanece en el checkpoint base sin cuantizar de forma agresiva.

La relevancia de esta build es que hace viable servir un modelo de gran tamano en hardware de gama alta pero no de centro de datos masivo: el objetivo declarado son dos estaciones NVIDIA DGX Spark con cache KV en fp8 y contexto de 128K, o alternativamente cuatro RTX PRO 6000 en tensor-parallel 4. El repositorio es autocontenido y esta empaquetado en el layout exacto que espera el servidor de streaming NestQuant, de modo que no requiere un paso de repacking previo.

El modelo resuelve el problema de desplegar inferencia multimodal con contexto largo bajo restricciones severas de memoria, a costa de una perdida de calidad medible en divergencia KL respecto al profesor BF16. La build tiene cero descargas y dos likes en el momento de la consulta, y su mantenimiento corre a cargo de un autor individual, no del laboratorio que entreno el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mixture-of-Experts (GLM-5.3), con capa MTP y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE con 256 expertos enrutados por capa) |
| Longitud de contexto | 128K (configuracion de servicio objetivo) |
| Tipos de cuantizacion | NestQuant anidado: base de 1,75 bits por experto mas plano residual hasta 4 bits (4,14 bpw efectivos); pesos no experto en el checkpoint base; cache KV en fp8 (`fp8_ds_mla`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en el checkpoint base; registros binarios propietarios `nq-p4rec-v1` y `nq-res-v2` para los expertos; indice JSON por rango |

## Arquitectura y entrenamiento

El modelo base GLM-5.3 emplea una arquitectura transformer con capas de expertos enrutados (256 expertos por capa segun el indice `NE`=256), expertos compartidos, capas densas en las primeras posiciones (capas 0-2) y una torre de vision que habilita la modalidad image-text-to-text. Incorpora ademas una capa MTP (multi-token prediction) que el servidor puede usar con decodificacion especulativa de tres tokens borrador.

Esta build no entrena el modelo: solo recomprime los pesos de los expertos. NestQuant organiza cada experto en dos niveles. El nivel base codifica 1,75 bits por peso (codigo K=1 en el formato `nq-res-v2`), acompanado de una variante de signo, escalas y planos de bajo rango. El plano residual (codigo 9, K=2,5625 en la direccion de bajada) se carga en tiempo de ejecucion sobre la base para alcanzar los 4 bits, sin modificar los bytes de la base. El resultado son 4,14 bits por peso efectivos, practicamente identicos a los 4,13 bpw de la build hermana de 2-4 bits. El repositorio incluye tambien un predictor de expertos calientes (jF) con tabla de deltas que decide que expertos mantener flotando en memoria.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni las fases de RLHF o DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: la pipeline declarada es image-text-to-text, con torre de vision integrada en el checkpoint base.
- Procesamiento de imagenes junto a texto en una unica conversacion, gracias al procesador y la plantilla de chat incluidas en `base/`.
- Contexto largo de hasta 128K tokens, validado con una prueba de aguja en 129K segun las mediciones del autor.
- Decodificacion especulativa mediante la capa MTP con tres tokens borrador (activable o desactivable segun preset).
- Servicio con expertos dinamicos: el predictor jF selecciona que expertos se cargan a 4 bits en cada paso, permitiendo ajustar el equilibrio entre calidad y memoria.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en laboratorio con hardware de gama alta no datacenter: dos DGX Spark o cuatro RTX PRO 6000 permiten servir un modelo MoE multimodal de gran tamano con 128K de contexto, algo inviable con los pesos en BF16.
- Analisis de documentos largos con imagenes intercaladas: el contexto de 128K y la torre de vision permiten procesar informes, articulos o expedientes con figuras y tablas en una sola pasada.
- Evaluacion comparativa de tecnicas de cuantizacion: la tabla de KLD por ventana y por numero de expertos flotantes facilita estudiar el compromiso entre memoria y fidelidad respecto al profesor BF16.
- Investigacion sobre decodificacion especulativa: la capa MTP con tres tokens borrador y los presets `speed` y `quality` permiten medir el impacto en throughput y calidad.
- Despliegue de prototipos de asistentes visuales en entornos con presupuesto de VRAM acotado, usando el cap de 64 GB por GPU como referencia de planificacion.
- Reproduccion de experimentos de serving con expertos en streaming: el layout autocontenido y el verificador `verify_repack.py` permiten validar la integridad del repack antes de arrancar el servidor.
- Docencia y formacion tecnica sobre arquitecturas MoE cuantizadas, dado que el repositorio documenta el formato binario exacto (`NQ_RES_V2.md`) y el flujo de repacking.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor son de divergencia KL y de throughput en el servidor en vivo, no de benchmarks academicos estandar.

| Configuracion | Expertos a 4 bits por capa (flotantes) | KLD medio | Notas |
|---|---|---|---|
| 2x DGX Spark, preset `speed` (MTP on) | 18 | ~0,064 (estimado) | No medido en vivo |
| 2x DGX Spark, preset `quality` (MTP off) | 29 | ~0,055 (estimado) | No medido en vivo |
| 4x RTX PRO 6000, cap 64 GB/GPU, ejecucion 1 | 18 | 0,0665 (medido) | Ventanas: .0489 / .1418 / .0399 / .0356 |
| 4x RTX PRO 6000, cap 64 GB/GPU, ejecucion 2 | 18 | 0,0618 (medido) | Ventanas: .0471 / .1303 / .0384 / .0315 |
| 4x RTX PRO 6000, sin cap | 45 | 0,0434 (medido) | Ventanas: .0300 / .0894 / .0261 / .0281 |
| Build 2-4 bit sobre 4x RTX PRO 6000 | 77 | 0,0256 (medido) | Referencia de la build hermana |

Rendimiento medido en 4x RTX PRO 6000 con cap de 64 GB por GPU, TP4 + DCP4, cache KV fp8 y 128K de contexto:

- Pico de memoria: 63.934 MiB por GPU, prefill incluido.
- Decodificacion con una peticion: 76,5 tok/s a contexto cero y 71,7 tok/s a 16K.
- Prefill: 1.345 tok/s.
- Prueba de aguja encontrada a 129K.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el objetivo de servicio son 256 GB agregados, ya sea en dos DGX Spark (128 GB cada una) o en cuatro RTX PRO 6000 con cap de 64 GB por GPU. El repositorio ocupa 494,1 GB en disco.
- GPU recomendadas: NVIDIA DGX Spark (2 unidades) o 4x RTX PRO 6000 en TP4. No se documenta soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer individual; el modelo requiere un pool multi-GPU con al menos 256 GB agregados.
- Despliegue: exclusivamente mediante el servidor de streaming NestQuant, rama `spark-b175` del repositorio del autor. El kernel debe soportar `nq-res-v2` con codigo base K=1 y residual K=2,5625; un servidor que solo entienda `nq-res-v1` no puede decodificar esta build. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 76,5 tok/s en decodificacion a contexto cero, 71,7 tok/s a 16K y 1.345 tok/s en prefill, con una sola peticion.
- Memoria replicada: aproximadamente 4,6 GiB por GPU de activaciones, contexto CUDA/NCCL y cudagraphs, mas unos 1,4 GiB de pesos no experto replicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KLD (medido) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.3 Vision NestQuant 1.75-4bit (esta build) | no disponible (MoE, 256 expertos/capa) | 128K | 1,75-4 bits, 4,14 bpw | 0,0618-0,0665 con 18 expertos; 0,0434 con 45 | MIT | Hugging Face, 0 descargas |
| GLM-5.3 Vision NestQuant 2-4bit | no disponible | 128K | 2-4 bits, 4,13 bpw | 0,0256 con 77 expertos | MIT | Hugging Face |
| GLM-5.3 (zai-org, base) | no disponible | no disponible | BF16 (profesor) | 0 (referencia) | no disponible en la informacion | Hugging Face |

La comparativa con modelos de otros laboratorios (por ejemplo, alternativas MoE multimodales de la misma escala) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: el KLD frente al profesor BF16 se situa entre 0,0434 y 0,0665 segun el numero de expertos flotantes, muy por encima del 0,0256 de la build de 2-4 bits. En tareas sensibles a la fidelidad esto puede traducirse en degradacion perceptible.
- Dependencia total del servidor NestQuant: no hay pesos en formato estandar (safetensors completos ni GGUF) para los expertos, lo que impide usar vLLM, llama.cpp, Ollama o TGI. El formato binario es propietario y versionado (`nq-p4rec-v1`, `nq-res-v2`).
- Madurez y mantenimiento: el repositorio lo mantiene un autor individual, tiene cero descargas y dos likes, y las cifras de DGX Spark son estimaciones, no mediciones en vivo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el incremento de KLD respecto al profesor sugiere que puede aumentar en generacion libre.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad fuera de los idiomas cubiertos por el modelo base.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia MIT declarada, lo que en principio permite uso comercial, pero conviene verificar que la licencia del modelo base GLM-5.3 de zai-org sea compatible, dato no disponible en la informacion.
- Requisito de memoria elevado incluso cuantizado: 256 GB agregados y 494 GB de disco, fuera del alcance de estaciones de trabajo convencionales.
- La build esta optimizada para un hardware concreto (DGX Spark o RTX PRO 6000); su rendimiento en otras GPU no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NestQuant-1.75-4bit
- Build hermana de 2-4 bits: https://huggingface.co/jarrelscy/GLM-5.3-Vision-NestQuant-2-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-5.3
- Repositorio NestQuant (rama spark-b175): https://github.com/jarrelscy/nestquant/tree/spark-b175
- Documentacion del formato `nq-res-v2`: `NQ_RES_V2.md` dentro del repositorio NestQuant
- Verificador de repack: `sm120/serve/tools/verify_repack.py` en el repositorio NestQuant
