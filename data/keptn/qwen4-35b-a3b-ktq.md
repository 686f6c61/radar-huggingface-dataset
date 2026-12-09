# keptn/qwen4-35b-a3b-ktq

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Esta ficha describe `keptn/qwen4-35b-a3b-ktq`, una familia de cuantizaciones de terceros construida por el autor keptn sobre dicho modelo base, orientada al motor de inferencia Radiance y no a los runners convencionales.

La innovación principal de esta publicación es el formato KTQ-v1 (Knapsack Trellis Quant, sobre el códec EXL3-V3 `mad`), que combina cuantización de pesos con codificación trellis en pasos fraccionarios de 1/8 bpw y un solver exacto de mochila (knapsack) por programación dinámica que asigna bitrates asimétricos por capa a lo largo de la frontera de Pareto calidad-tamaño. El resultado son contenedores híbridos que mezclan expertos MoE cuantizados, tronco denso en int8 rotado y componentes sensibles en BF16 sin pérdida.

Cada nivel de cuantización se distribuye en dos ediciones de decodificación especulativa con pesos idénticos: una con la cabeza MTP nativa de Alibaba (recomendada para contextos largos y cargas agénticas) y otra con el drafter de difusión de bloques DFlash2. El repositorio ocupa 1258,9 GB en total y la licencia declarada es Apache 2.0. Es relevante ahora porque permite desplegar un MoE multimodal de 35B en GPUs de consumo y en configuraciones ROCm/RDNA4 con presupuestos de VRAM medidos en servidores reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), con capas de Hyper-Connections y torres multimodales Vision + Video; cuantizacion KTQ-v1 (EXL3-V3 `mad`) |
| Parametros totales | 35B (modelo base) |
| Parametros activos | ~3B por token (denominacion A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens en configuracion TP2; 256k en TP1 (segun tablas de VRAM del autor) |
| Tipos de cuantizacion | KTQ-v1 con niveles m700 (7.000 bpw), m594 (5.938 bpw), m523 (5.225 bpw), m464 (4.644 bpw), m401 (4.006 bpw) y m325 (3.250 bpw) sobre expertos enrutados; tronco denso en GPTQ int8 rotado (i8a8h) o BF16; PLE en FP8 E4M3 o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` para Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, e incorpora Hyper-Connections (`mix_down`, `mix_up`, `inject_w`), Per-Layer Embeddings (tabla PLE / n-gram) y torres multimodales de vision y video con pesos temporales de parches. Sobre esta base, la publicacion de keptn no reentrena el modelo: aplica una cuantizacion híbrida de precisión mixta. Los expertos enrutados usan KTQ-v1 con bitrates asimétricos por capa (por ejemplo, +0,75 bpw en `down_proj` respecto a `gate_up` en los niveles m594 a m325, y K7.0 uniforme en m700). El tronco denso y los expertos compartidos emplean GPTQ (`dyn=1, cd=3`) con rotacion FWHT128 en int8 (i8a8h) en los niveles intermedios, o BF16 sin pérdida en m700. Las Hyper-Connections y la cabeza LM tienen tratamientos especificos (BF16 sin pérdida y GPTQ int8 no rotado con grupo 128, respectivamente).

La innovacion tecnica destacable es el solver de mochila que reparte bits por capa maximizando calidad bajo un presupuesto de tamano, junto con las dos ediciones de decodificacion especulativa. La edicion `-mtp.rad` incorpora la cabeza MTP nativa de Alibaba (revision `e45bb9529f2e`, `blk.40` rotado i8a8h, `mtp.fc_*` en fp8_e4m3 y `mtp.draft_head.weight` en u2) y, segun el autor, iguala a DFlash2 en prompts cortos y lo supera entre un 10 % y un 25 % en contexto frio de 2K a 200K+, con un TTFT en cache caliente casi tres veces menor a 32K y 64K. La edicion `-dflash2.rad` incorpora el drafter de difusion de bloques DFlash2 en int8 rotado. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento sobre un MoE de 35B con ~3B activos, lo que reduce el coste por token frente a un denso equivalente.
- Procesamiento multimodal: torres de vision y video incluidas en BF16 (852 MiB), con pesos temporales de parches de video, `video_token_id` y `mrope_section`.
- Decodificacion especulativa integrada mediante dos drafters alternativos (MTP nativo y DFlash2), con pesos objetivo identicos entre ediciones.
- Soporte de contexto largo: hasta 1M tokens en TP2 y 256k en TP1, con gestion de cache KV en int8.
- Gestion eficiente de embeddings por capa (PLE) fijados en RAM de host en lugar de VRAM.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (dependen del modelo base, no documentadas aqui).
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un MoE de 35B en una unica GPU de 32 GiB: el nivel m325 (36,77 GiB de fichero, con PLE en host RAM) permite servir el modelo con cache KV int8 en una tarjeta de 32 GiB, algo inviable con pesos BF16.
- Razonamiento y generacion de texto en produccion sobre hardware de consumo: los niveles m464 y m401 (41,99 y 39,60 GiB) reducen el coste de VRAM manteniendo el tronco en int8 rotado, adecuados para pipelines de generacion con throughput moderado.
- Procesamiento de documentos largos y contextos de hasta 256k-1M tokens: la edicion `-mtp.rad` esta pensada para cargas de contexto largo y agenticas, con TTFT en cache caliente casi tres veces menor a 32K y 64K.
- Analisis de video y vision por computador: las torres multimodales en BF16 con pesos temporales permiten tareas de comprension de video y descripcion de imagenes sin degradacion por cuantizacion en esas capas.
- Servidores ROCm/RDNA4: el etiquetado `rocm` y `rdna4` y las recetas orientadas a Radiance permiten desplegar el modelo en GPUs AMD, con presupuestos de VRAM medidos en servidores reales.
- Investigacion en cuantizacion: las recetas publicadas por nivel y el solver de mochila sirven como referencia reproducible para estudiar la frontera de Pareto calidad-tamano en MoE.
- Atencion a clientes multi-turno con contexto largo: la ventana de hasta 1M tokens en TP2 permite mantener historiales extensos sin truncar, siempre que la VRAM lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta comparativas relativas de decodificacion especulativa (la edicion MTP supera a DFlash2 entre un 10 % y un 25 % en contexto frio de 2K a 200K+ y ofrece un TTFT en cache caliente casi tres veces menor a 32K y 64K), sin cifras absolutas de MMLU, HumanEval, GSM8K u otras.

## Requisitos de hardware

- VRAM estimada: depende del nivel. m700-bf16ple ocupa 71,19 GiB de fichero; m325 ocupa 36,77 GiB. En servidores reales con Vision y DFlash2 activos, m700 en TP2 usa 17,02 GiB por tarjeta y deja 8,99 GiB por tarjeta para cache KV int8 (1,56M tokens).
- RAM de host: 20,02 GiB con PLE en FP8 o 39,10 GiB con PLE en BF16, fijada fuera de la VRAM.
- GPU recomendadas: segun el autor, configuraciones TP2 sobre tarjetas de 32 GiB (por ejemplo A100 40 GB o RTX 5090 de 32 GiB) para contexto de 1M; TP1 sobre 32 GiB para 256k; m594 y m594-bf16ple en TP1 limitados a 64k de contexto.
- GPU de consumo: los niveles m464 y m325 caben en una GPU de 32 GiB; el resto requiere TP2 o mayor VRAM. Nota del autor: 2x16 GiB (TP2) no equivale a 1x32 GiB (TP1) porque TP2 replica arena de activaciones, contexto del driver, torre de vision, normas y pesos del drafter.
- Opciones de despliegue: exclusivamente el motor Radiance v2.6.0 con el plugin `radiance-ktq` (r0.6.2 para DFlash2, r0.6.3 / PR #211 para MTP). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en cifras absolutas; solo las comparativas relativas MTP frente a DFlash2 mencionadas arriba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keptn/qwen4-35b-a3b-ktq (esta ficha) | 35B totales, ~3B activos | hasta 1M (TP2) | `.rad` para Radiance | Apache 2.0 | Hugging Face, 88 descargas |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | no disponible | safetensors | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Dependencia exclusiva del motor Radiance y del plugin `radiance-ktq`: no es utilizable en vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- La edicion MTP requiere `radiance-ktq` r0.6.3 o el PR #211; con versiones anteriores solo funciona la edicion DFlash2.
- El repositorio completo ocupa 1258,9 GB, lo que exige planificacion de almacenamiento y ancho de banda de descarga considerables.
- El PLE en FP8 o BF16 debe fijarse en RAM de host (20,02 o 39,10 GiB), un requisito que no siempre esta disponible en entornos de inferencia.
- TP2 no equivale a TP1: la replicacion de la arena de activaciones, la torre de vision y el drafter en ambas tarjetas reduce el presupuesto de cache KV por tarjeta.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; heredados del modelo base Qwen4-35B-A3B, sin evaluacion publicada en esta publicacion.
- Idiomas soportados no declarados: no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- La licencia Apache 2.0 se declara sobre la cuantizacion, pero el uso comercial queda sujeto tambien a los terminos del modelo base Qwen4-35B-A3B.
- Los datos de VRAM y contexto provienen de mediciones del autor en configuraciones concretas (32 GiB por tarjeta, `max-num-seqs: 8`); otros entornos pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- PR #211 del plugin: https://codeberg.org/keptn42/radiance-ktq/pulls/211
