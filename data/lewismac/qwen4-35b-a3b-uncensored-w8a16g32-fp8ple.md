# lewismac/Qwen4-35B-A3B-Uncensored-W8A16G32-FP8PLE

## Resumen

Qwen4-35B-A3B-Uncensored-W8A16G32-FP8PLE es una cuantizacion y modificacion del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario lewismac. Se trata de un modelo de arquitectura MoE (mixture of experts) con capacidades de imagen-a-texto, al que se le ha aplicado una ablacion direccional (abliteration) para eliminar el alineamiento de seguridad del modelo original, obteniendo una variante "uncensored". Sobre esa base se ha realizado una cuantizacion selectiva: los expertos enrutados se almacenan en INT8 con cuantizacion por grupos de 32 pesos, la tabla n-gram (PLE) en FP8 E4M3 y el resto de componentes en BF16.

El checkpoint es relevante para desarrolladores que necesitan ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo o en configuraciones multi-GPU economicas, manteniendo una fidelidad alta respecto al modelo BF16 original (KL de primer token de 2,29e-02 y coincidencia top-1 de 23/24). El repositorio ocupa 62,2 GB repartidos en 34 shards y 95.849 tensores.

Es importante senalar que este modelo no es un lanzamiento oficial de Qwen: es una derivacion de la comunidad con fines de investigacion, y requiere una build especifica de vLLM no incluida en ninguna release etiquetada, lo que limita su uso en produccion estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con atencion lineal hibrida y cabeza MTP |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | no disponible (el nombre indica A3B, ~3 mil millones activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados INT8 grupo 32; tabla n-gram (PLE) FP8 E4M3; resto BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con capas de atencion lineal hibridas, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla n-gram (PLE) que en esta version se almacena en FP8 E4M3. La modificacion de lewismac conserva en BF16 la cabeza MTP, los expertos compartidos, la atencion, los routers, las hiper-conexiones, los embeddings y el lm_head; solo los expertos enrutados se cuantizan a INT8 con una escala simetrica por cada 32 pesos (formato `pack-quantized` de compressed-tensors).

El proceso de "abliteration" se aplica a partir del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored mediante el fichero `edit.safetensors`, que introduce una ablacion direccional sobre los pesos para eliminar la direccion de rechazo aprendida durante el alineamiento. La tabla n-gram se copia byte a byte del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8. La cabeza MTP se sustituyo por la de la revision `e45bb9529f2e6c3f4c2c91984926a3e1619f296d` del modelo base (actualizacion de pesos MTP del 7 de diciembre de 2026), manteniendo intactos los pesos objetivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Procesamiento de lenguaje natural en ingles: el modelo solo declara soporte para ingles.
- Razonamiento multi-paso: la cabeza MTP y la arquitectura MoE estan disenadas para tareas de razonamiento complejo, aunque no se detallan capacidades especificas en la informacion disponible.
- Generacion sin filtros de seguridad: la ablacion direccional elimina el comportamiento de rechazo del modelo original.
- Decodificacion especulativa: la cabeza MTP permite decodificacion con multiples borradores (2 drafts en las pruebas reportadas).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente: no disponible en la informacion.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el efecto de la ablacion direccional comparando respuestas con el Qwen4-35B-A3B original, util para analizar que direcciones de activacion codifican el rechazo.
- Despliegue multi-GPU economico: con 62,2 GB en INT8, el checkpoint cabe en cuatro RTX 3090 (24 GB cada una) mediante tensor parallelism 4, como demuestra el autor en sus pruebas, lo que abarata la experimentacion con un MoE de ~57 mil millones de parametros.
- Generacion de texto creativo sin restricciones: para proyectos de escritura que requieren respuestas sin filtros de contenido, el modelo ofrece una alternativa alineada con ese requisito (con las advertencias legales correspondientes).
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y razonar sobre contenido visual en pipelines de digitalizacion, aunque el soporte declarado se limita al ingles.
- Benchmarking de cuantizacion: el autor publica metricas de fidelidad (KL de primer token, top-1) y throughput para distintas configuraciones (INT8 grupo 32, INT8 por canal, INT4 grupo 32), lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en modelos MoE multimodales.
- Servicio de inferencia con vLLM: integrable en el servidor OpenAI-compatible de vLLM (build `vllm/vllm-openai:qwen4`) para exponer el modelo como API en entornos de investigacion controlados.

## Benchmarks y rendimiento

El autor reporta metricas de fidelidad frente al modelo BF16 y throughput de decodificacion y prefill, medidas en cuatro RTX 3090 con TP4, PCIe4 con peer-to-peer, tarjetas limitadas a 250 W, MTP con 2 borradores y prompts de prosa.

| Modelo | Expertos enrutados | KL primer token vs BF16 | Top-1 vs BF16 | Decode C=1 | Decode C=4 | Decode C=8 | Decode C=16 | Prefill @10K |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Este modelo (W8A16G32-FP8PLE) | INT8, grupo 32 | 2,29e-02 | 23/24 | 334 | 833 | 1.159 | 1.773 | 11.660 |
| W8A16-FP8PLE (por canal) | INT8, por canal | 2,00e-02 | 24/24 | 320 | 738 | 1.183 | 1.789 | 11.627 |
| W4A16-FP8PLE | INT4, grupo 32 | 7,16e-02 | 19/24 | 317 | 892 | 1.318 | 2.134 | 12.227 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 62,2 GB (58,0 GiB), por lo que se necesita al menos esa cantidad agregada de VRAM; con overhead de runtime conviene disponer de 64-70 GB.
- GPU recomendadas: cuatro RTX 3090 (24 GB) en TP4 es la configuracion validada por el autor; tambien cabe en 2x A100 40 GB o 2x H100 40 GB, aunque no se ha verificado en la informacion.
- Cabe en GPU de consumo: si, en configuraciones multi-GPU de cuatro RTX 3090; no cabe en una sola GPU de consumo.
- Opciones de despliegue: exclusivamente vLLM con la build `vllm/vllm-openai:qwen4` (PR #71659); la arquitectura (tabla PLE en FP8, capas de atencion lineal hibridas, cabeza MTP) no esta en ninguna release etiquetada de vLLM. No hay soporte indicado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion de 334 tokens/s con concurrencia 1 y 1.773 tokens/s con concurrencia 16; prefill de 11.660 tokens/s con contexto de 10K, medido en 4x RTX 3090 a 250 W.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | KL vs BF16 | Top-1 vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo | ~56,8 mil M | INT8 grupo 32 + FP8 PLE | no disponible | 2,29e-02 | 23/24 | Apache 2.0 | HF, requiere vLLM qwen4 |
| W8A16-FP8PLE (lewismac) | ~56,8 mil M | INT8 por canal + FP8 PLE | no disponible | 2,00e-02 | 24/24 | Apache 2.0 | HF, requiere vLLM qwen4 |
| W4A16-FP8PLE (lewismac) | ~56,8 mil M | INT4 grupo 32 + FP8 PLE | no disponible | 7,16e-02 | 19/24 | Apache 2.0 | HF, requiere vLLM qwen4 |
| Qwen/Qwen4-35B-A3B (base) | ~56,8 mil M | BF16 | no disponible | referencia | referencia | Apache 2.0 | HF |

Las tres variantes de lewismac comparten arquitectura y difieren solo en el esquema de cuantizacion de los expertos enrutados. La version por canal (W8A16-FP8PLE) ofrece mejor fidelidad (KL 2,00e-02, top-1 24/24) a costa de un throughput ligeramente inferior en concurrencia baja; la version INT4 reduce el tamano pero degrada la fidelidad de forma notable (KL 7,16e-02, top-1 19/24).

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de un modelo ablacionado, se eliminan los filtros de rechazo, lo que puede producir contenido ofensivo, ilegal o danino sin restriccion; no se han documentado evaluaciones de sesgo especificas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; la cuantizacion INT8 introduce una desviacion adicional respecto a BF16 (KL 2,29e-02, top-1 23/24).
- Limitaciones de idioma: el modelo solo declara soporte para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Limitaciones de contexto: la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin alineamiento puede incurrir en responsabilidades legales segun la jurisdiccion y el uso.
- Caveat de produccion: requiere una build no etiquetada de vLLM (PR #71659), lo que implica dependencia de una imagen concreta y ausencia de garantias de estabilidad; no hay soporte en llama.cpp, Ollama ni TGI.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026; no cuenta con validacion de la comunidad.
- La cabeza MTP se sustituyo por la de una revision concreta del modelo base; cambios posteriores en el modelo base no se reflejaran en este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16G32-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint uncensored de origen: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Checkpoint FP8 oficial (origen de la tabla n-gram): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante INT8 por canal: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W8A16-FP8PLE
- Variante INT4: https://huggingface.co/lewismac/Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build de vLLM requerida: `vllm/vllm-openai:qwen4` (PR #71659, no se proporciona URL directa en la informacion)
