# AdrienBrault/ThinkingCap-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 es un checkpoint cuantizado de forma mixta del modelo bottlecapai/ThinkingCap-Qwen4-35B-A3B, un fine-tune de BottleCap AI sobre Qwen/Qwen4-35B-A3B orientado a eficiencia de tokens. Lo publica AdrienBrault como cuantizacion "data-free", es decir, sin datos de calibracion, aplicando una receta reproducible byte a byte. El modelo conserva la arquitectura MoE del original (Qwen4, 35B parametros con aproximadamente 3B activos, segun la nomenclatura) y anade una tabla de n-gramas PLE de 20B que se mantiene en RAM del host.

La relevancia de este checkpoint es practica: consigue un equilibrio entre calidad y huella de memoria que no alcanzan las alternativas del mismo autor base. Frente al NVFP4 de BottleCap, reduce la divergencia KL un 10% en el corpus congelado y un 24% en el muestreado, a cambio de 4,7 GB mas de VRAM. Frente al FP8 de BottleCap, es menos fiel pero deja una KV pool de 2,86M tokens frente a 1,51M en el mismo hardware (2x RTX 5090, 32 GB cada una).

El resultado es un checkpoint pensado para servir en vLLM con dos GPUs de consumo alto, con 29,9 GB en VRAM y 20,5 GB en RAM del host, lo que lo hace viable en configuraciones de dos RTX 5090 con tensor parallelism 2. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con attention lineal GDN, vision tower y cabecera MTP |
| Parametros totales | 44.743.666.323 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, aproximadamente 3B activos) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (4/6, grupo 16) en expertos de capas 0-14 y 25-39; FP8 E4M3 per-channel en expertos de capas 15-24; BF16 en densas, attention, GDN, vision y MTP; FP8 E4M3 per-tensor en tabla n-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con atencion lineal GDN (gated delta net), vision tower y cabecera MTP (multi-token prediction), segun los tensores descritos en la model card. ThinkingCap es un fine-tune de BottleCap AI sobre Qwen4-35B-A3B orientado a eficiencia de tokens, y este checkpoint es una cuantizacion mixta del mismo.

La receta de cuantizacion es data-free: no usa datos de calibracion. Aplica FP8 E4M3 con escala por canal a los expertos enrutados de las capas 15-24 y Four-Over-Six NVFP4 (W4A16, grupo 16) al resto de expertos enrutados (capas 0-14 y 25-39). El resto de tensores (attention, atencion lineal, expertos compartidos, vision tower, router y cabecera MTP) se mantiene en BF16 como copia exacta del modelo base. La tabla n-gram PLE de 20B se guarda en FP8 E4M3 con escala por tensor y reside en RAM del host, no en VRAM. El repositorio incluye un directorio `recipe/` bajo licencia MIT que reproduce el checkpoint byte a byte.

Segun el autor, los tensores de expertos cuantizados y la tabla FP8 de n-gramas son byte-identicos a los del cuantizado equivalente de Qwen4; solo difieren attention, atencion lineal y expertos compartidos, porque el router, la vision tower y la cabecera MTP son los del modelo base sin cambios.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la vision tower en BF16.
- Tool calling y function calling: la model card reporta evaluacion especifica de "plain tool calling" y "tool calling with thinking".
- Modo de razonamiento explicito (thinking), con etiquetas think, evaluado como categoria separada en el analisis de calidad.
- Razonamiento multi-paso y comportamiento agentico, derivado del modo thinking y del soporte de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa mediante drafter DFlash2 en el stack de vLLM descrito por el autor.

## Casos de uso

- Servicio de inferencia en dos GPUs de consumo: el checkpoint cabe en 29,9 GB de VRAM mas 20,5 GB de RAM del host, por lo que puede desplegarse en 2x RTX 5090 con tensor parallelism 2 y dejar una KV pool de 2,86M tokens, adecuada para sesiones concurrentes de contexto largo.
- Atencion al cliente multi-turno: la ventana de KV amplia permite mantener conversaciones largas con historial extenso sin reencolar el contexto, y el soporte de tool calling permite consultar sistemas internos (pedidos, estado de cuenta) desde el propio modelo.
- Agentes con razonamiento multi-paso: el modo thinking y el tool calling con thinking permiten construir pipelines donde el modelo planifica, invoca herramientas y verifica resultados antes de responder.
- Procesamiento de documentos con imagen: la vision tower en BF16 permite extraer informacion de capturas, formularios o diagramas y combinarla con texto en una misma conversacion.
- Generacion de codigo asistida: el modelo soporta tool calling, lo que permite integrarlo en entornos de desarrollo que ejecutan tests o consultan documentacion, aunque la ficha no aporta benchmarks de codigo.
- Despliegue economico en produccion: al usar NVFP4 en la mayoria de expertos y mantener solo una banda FP8, el coste de VRAM por instancia es menor que el del FP8 completo de BottleCap (29,9 GB frente a 39,7 GB), lo que reduce el hardware necesario por replica.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el corpus de evaluacion y los scripts para reproducir las metricas KL, util para equipos que quieran medir el impacto de la cuantizacion en su propio dominio.

## Benchmarks y rendimiento

La model card no publica benchmarks clasicos (MMLU, HumanEval, GSM8K). Publica divergencia KL media hacia el BF16 de ThinkingCap, con acuerdo top-1 entre parentesis, sobre dos corpus: uno congelado y otro muestreado (23.482 posiciones).

| Checkpoint | Expertos | VRAM | KV pool (tokens) | KL congelado | KL muestreado |
|---|---|--:|--:|--:|--:|
| Este checkpoint | W4A16 (4/6) + 10x FP8 | 29,9 GB | 2,86M | 0,0200 (94,9%) | 0,0416 (94,7%) |
| bottlecapai NVFP4 | W4A16 | 25,2 GB | 3,29M | 0,0223 (94,5%) | 0,0551 (94,0%) |
| bottlecapai FP8 | FP8 W8A16 (bloques 128x128) | 39,7 GB | 1,51M | 0,0128 (95,9%) | 0,0309 (95,7%) |
| Cuantizado Qwen4, misma receta | W4A16 (4/6) + 10x FP8 | 29,9 GB | 2,86M | 0,0196 (95,0%) | 0,0445 (94,4%) |

Por categoria en el corpus muestreado, este checkpoint obtiene KL de 0,0839 en chat (frente a 0,1104 de NVFP4 y 0,0673 de FP8) y 0,0971 en chat-think (frente a 0,126 de NVFP4). En tool calling simple queda practicamente a la par de NVFP4 (0,0127 frente a 0,0122) y en tool calling con thinking es mejor (0,0164 frente a 0,0234). El autor reporta un 0,17% de "confident flips" frente al 0,34% de NVFP4, y que el FP8 de BottleCap tiene 22 flips de 16.873 posiciones (0,13%) con perplejidad +0,89%.

## Requisitos de hardware

- VRAM estimada: 29,9 GB para los tensores del checkpoint en GPU, mas 20,5 GB en RAM del host para la tabla n-gram PLE en FP8.
- GPU recomendadas: 2x RTX 5090 (32 GB cada una) con TP2, configuracion en la que el autor midio todas las cifras. No se documentan otras configuraciones.
- Cabe en consumer GPU: si, en dos RTX 5090. En una sola GPU de 32 GB no cabe el checkpoint completo con la KV pool reportada.
- Opciones de despliegue: vLLM con stack parcheado (NVFP4 KV cache, Humming MoE, DFlash2 drafter). La model card indica `library_name: vllm` y formato compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica. El autor indica que el NVFP4 de BottleCap decodifica mas rapido por su mayor KV pool, pero no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL muestreado) | VRAM | Licencia |
|---|---|--:|--:|--:|---|
| Este checkpoint | 44,7B totales | no disponible | 0,0416 | 29,9 GB | Apache 2.0 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4 | mismo base | no disponible | 0,0551 | 25,2 GB | Apache 2.0 |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8 | mismo base | no disponible | 0,0309 | 39,7 GB | Apache 2.0 |
| AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 | mismo base sin fine-tune | no disponible | 0,0445 | 29,9 GB | Apache 2.0 |

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16: 0,0200 de KL en el corpus congelado y 0,0416 en el muestreado, con un 5,3% de posiciones donde el token mas probable no coincide con el BF16.
- Algunos ajustes finos del modelo base no sobreviven a la cuantizacion: el autor documenta un caso donde ThinkingCap BF16 asigna 0,98 a `hail` y ambos cuantizados mantienen `-` con 0,999.
- La tabla n-gram PLE de 20,5 GB debe residir en RAM del host; un servidor con poca RAM o con swap lento degradara la latencia.
- El stack de vLLM usado para las mediciones esta parcheado (NVFP4 KV cache, Humming MoE, DFlash2). El rendimiento en vLLM estandar puede diferir.
- No se publican datos de sesgos, idiomas soportados ni evaluaciones de seguridad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente a los modelos generativos y debe mitigarse con verificacion externa en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del fine-tune original por si anaden restricciones adicionales.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AdrienBrault/ThinkingCap-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizado NVFP4 de BottleCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Cuantizado FP8 de BottleCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Cuantizado equivalente de Qwen4: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Paper Four-Over-Six NVFP4: https://arxiv.org/abs/2512.02010
