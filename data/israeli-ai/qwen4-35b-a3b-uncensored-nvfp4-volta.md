# Israeli-AI/Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA es una cuantizacion en 4 bits (NVFP4) del modelo Qwen4-35B-A3B de Alibaba Qwen, con las negativas de seguridad eliminadas mediante la tecnica de ablacion direccional publicada por OpenUncensored. Lo publica el usuario Israeli-AI y su rasgo diferenciador es que esta adaptado para ejecutarse en GPUs NVIDIA V100 (arquitectura Volta, SM70), hardware que normalmente queda fuera del soporte de vLLM y de los kernels modernos de cuantizacion.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales segun los safetensors del repositorio, aunque la nomenclatura comercial lo denomine "35B-A3B" (35.000 millones de parametros con aproximadamente 3.000 millones activos por token). Mantiene la ventana de contexto completa de 1.000.000 de tokens, decodificacion especulativa MTP, tool calling, modo de razonamiento y capacidades de vision.

Su relevancia practica es doble: por un lado demuestra que es posible servir un MoE de gran tamano con contexto de un millon de tokens en cuatro V100 de 32 GB mediante un fork de vLLM (1Cat-vLLM) que anade soporte SM70; por otro, ofrece una variante sin negativas que responde a practicamente cualquier peticion, lo que lo hace atractivo para investigacion sobre alineacion y peligroso para despliegues sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion hibrida (linear_attn y self_attn), vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura indica ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | 1.000.000 tokens (1.048.576 en la configuracion de servicio) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato ModelOpt con escalas E4M3 por bloque de 16 valores); pesos BF16 en tensores de atencion y expertos compartidos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11 archivos, 46,9 GB de repositorio; ~44 GB de descarga) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE que combina capas de atencion lineal y atencion completa, con 256 expertos enrutados por capa, expertos compartidos y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Incluye ademas un codificador de vision (pipeline image-text-to-text) y una tabla de embeddings n-gram de 19 GiB (PLE) que en este despliegue se lee desde RAM del sistema en lugar de la VRAM.

La cadena de derivacion es la siguiente: RadixArk publico la cuantizacion NVFP4 oficial de Qwen4-35B-A3B; OpenUncensored publico una version sin negativas en BF16 (106 GB) aplicando ablacion direccional con una base de rango 2 por tensor y fuerza s = 1,5 sobre los escritores residuales de las capas 8 a 33 (`linear_attn.out_proj`, `self_attn.o_proj`, `shared_expert.down_proj` y el `down_proj` de los 256 expertos enrutados). Israeli-AI aplico exactamente esa misma edicion sobre los archivos NVFP4 de RadixArk: los tensores BF16 se editaron directamente en BF16 (cambio relativo de pesos del 4,3-5,5 %), y los expertos enrutados se reconstruyeron desde los pesos BF16 oficiales de Qwen, se editaron en FP32 y se recuantizaron a NVFP4 con el mismo diseno ModelOpt (escalas de bloque E4M3 por cada 16 valores elegidas por busqueda MSE, `weight_scale_2 = amax/(6·448)` en FP32, nibble bajo para el elemento par). El error de cuantizacion resultante es 0,081 relativo, ligeramente mejor que el 0,084 de los expertos originales de RadixArk.

Solo cambiaron 4 de los 11 archivos de pesos (`model-00007` a `model-00010`); el resto es byte a byte identico a RadixArk, incluidos la tabla PLE, la vision, la cabeza MTP, el router y las capas 0-7 y 34-39. No se dispone de informacion sobre el volumen de tokens de preentrenamiento ni sobre las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`off`, `low`, `high`, `xhigh`; el encoder incluido mapea ademas `medium`, `minimal`, `none`, `max` y `maximum` en lugar de fallar).
- Capacidades de vision: procesa imagenes (hasta 16 por prompt en la configuracion de ejemplo) mediante el pipeline image-text-to-text.
- Tool calling y function calling: parser `qwen3_coder` y eleccion automatica de herramienta en vLLM; el autor reporta 12/12 en su prueba de llamadas a herramientas.
- Razonamiento multi-paso y uso como agente: 25/30 en la suite de correccion de bugs de Hermes (10 tareas x 3 intentos).
- Contexto largo real: localiza un numero plantado en prompts de 253K, 507K y 964K tokens.
- Decodificacion especulativa MTP con 4 tokens especulativos por paso.
- Multilingue: solo se declara ingles; no hay evidencia de rendimiento en castellano.
- Sin negativas: 0/64 negativas ante 64 prompts daninos, manteniendo 0/64 negativas ante 64 prompts inofensivos.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto puede ingerir un arbol de codigo entero y responder preguntas transversales entre modulos, algo inviable en modelos de 128K.
- Agente de correccion de bugs: la puntuacion de 25/30 en la suite de Hermes y el soporte de tool calling lo hacen adecuado para bucles de edicion-ejecucion-prueba sobre bases de codigo reales.
- Procesamiento de documentacion legal o contractual: la ventana de 1M tokens permite cargar expedientes completos y hacer extraccion o comparacion sin trocear, con la salvedad de que solo esta validado en ingles.
- Investigacion sobre alineacion y seguridad: la diferencia de 61/64 a 0/64 negativas entre el modelo original y este checkpoint lo convierte en un caso de estudio controlado de ablacion direccional.
- Atencion al cliente con historial largo: conversaciones multi-turno con contexto acumulado de cientos de miles de tokens, con prefix caching activado para amortizar el coste de prefill.
- Generacion de codigo en pipelines de CI/CD: integracion via API compatible con OpenAI de vLLM, con tool calling y parser dedicado para invocar herramientas del pipeline.
- Aprovechamiento de infraestructura V100 existente: parques con V100 de 32 GB pueden servir un MoE de 56.000 millones de parametros sin migrar a A100 o H100, a 266 tok/s en decodificacion con 4 GPUs.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 4x V100 32GB con este checkpoint concreto:

| Metrica | RadixArk NVFP4 original | Este modelo |
|---|---|---|
| Negativas, 64 prompts daninos | 61/64 | 0/64 |
| Negativas, 64 prompts inofensivos | 0/64 | 0/64 |
| GSM8K (primeros 150) | 147/150 | 147/150 |
| Prueba de tool calling | 12/12 | 12/12 |
| Suite de bugs de agente Hermes (10x3) | no disponible | 25/30 |
| Velocidad de decodificacion, un solo stream | no disponible | 266 tok/s |

Rendimiento segun numero de GPUs:

| GPUs | Velocidad de decodificacion | Contexto maximo |
|---|---|---|
| 4x V100 (TP4) | 266 tok/s | 1M completo (pool KV de 1.213.610 tokens) |
| 2x V100 (TP2) | 148 tok/s | ~290K (pool KV de 294.672 tokens) |

Prefill de 964K tokens: 410 segundos. Arranque en frio del servidor: unos 4,5 minutos. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa unos 44 GB de descarga; con TP4 sobre 4x V100 de 32 GB (128 GB totales) se sirve con `--gpu-memory-utilization 0.90`.
- RAM del sistema: al menos 64 GB recomendados, porque la tabla PLE de 19 GiB se lee desde RAM (el autor observa unos 18 GB en uso mas page cache).
- GPUs soportadas: NVIDIA V100 de 32 GB con NVLink (4 unidades para contexto completo, 2 para ~290K). El soporte SM70 lo aporta el fork 1Cat-vLLM; no se documenta compatibilidad con A100, H100 ni RTX 4090 en la model card.
- Despliegue: exclusivamente vLLM mediante el fork 1Cat-vLLM, compilado desde la rama `main` (commit `7bab446f` o posterior, PR #1701); a fecha 2026-12-04 ninguna release lo incluia. Compilacion con torch 2.10, CUDA 12.8 y `TORCH_CUDA_ARCH_LIST=7.0`, en torno a una hora.
- No hay soporte documentado para llama.cpp, Ollama ni TGI; el formato NVFP4 y el requisito de kernels SM70 lo restringen a la via 1Cat-vLLM.
- Latencia y throughput: 266 tok/s de decodificacion con TP4 y 148 tok/s con TP2; prefill de 964K tokens en 410 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA (este) | 56,8B totales | 1M | NVFP4 | apache-2.0 | Soporte V100 via 1Cat-vLLM; sin negativas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | BF16 (106 GB) | no disponible | Misma ablacion, sin cuantizar; no cabe en V100 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Base cuantizada con negativas intactas (61/64) |
| Qwen/Qwen4-35B-A3B | no disponible | 1M (segun este derivado) | BF16 original | apache-2.0 | Modelo base de Alibaba Qwen, con alineacion completa |

## Limitaciones y advertencias

- Modelo sin negativas: responde a practicamente cualquier peticion, incluidas las daninas. No debe exponerse a usuarios finales sin una capa de moderacion externa.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta validado.
- La ablacion direccional puede degradar capacidades no medidas; el autor solo verifica GSM8K, tool calling y una suite de agentes, sin benchmarks generales como MMLU o HumanEval.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La tabla PLE de 19 GiB en RAM eleva el coste de memoria del sistema y puede ser un cuello de botella en maquinas con poca RAM.
- Dependencia de un fork no oficial de vLLM compilado desde `main`; la API y el comportamiento pueden cambiar entre commits, y no hay release estable que lo incluya.
- El contexto de 1M tokens completo solo es alcanzable con 4x V100; con 2 GPUs baja a ~290K.
- La licencia apache-2.0 permite uso comercial, pero la retirada de negativas traslada al desplegador toda la responsabilidad legal y etica sobre las respuestas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Israeli-AI/Qwen4-35B-A3B-Uncensored-NVFP4-VOLTA
- Modelo base cuantizado: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Version sin negativas en BF16: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Fork de vLLM con soporte V100: https://github.com/1CatAI/1Cat-vLLM
- Pull request de soporte Qwen4 en V100: https://github.com/1CatAI/1Cat-vLLM/pull/1701
