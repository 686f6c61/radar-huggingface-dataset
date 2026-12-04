# Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4

## Resumen

Inkling-2-Mini-AWQ-W4A16-ASYM-INT4 es una cuantizacion de 4 bits del modelo thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE "looped" (capas compartidas que se ejecutan varias veces por token) de 26.400 millones de parametros totales y 3.400 millones activos, con capacidad multimodal texto e imagen de entrada y texto de salida. Lo publica el usuario Ar4ikov bajo licencia Apache 2.0 y esta pensado para ejecutar el modelo en GPUs Ampere y Ada (RTX 30xx, RTX 40xx, A100, L40), que no tienen kernels nativos para los formatos NVFP4 y MXFP8 del checkpoint original.

El problema que resuelve es de despliegue: el checkpoint original almacena los expertos en NVFP4/MXFP8, formatos que solo corren de forma nativa en Hopper y Blackwell. Esta version reempaqueta los 9.216 modulos Linear de los expertos en INT4 asimetrico con grupo 128 en formato `compressed-tensors` `pack-quantized`, reduciendo el peso del repositorio a 17,2 GB frente a los 20,2 GB del original y los aproximadamente 53 GB del equivalente en BF16. El resto de componentes (atencion, router, embeddings, `lm_head`, torre de vision y cabeza MTP/DSpark) se mantiene en BF16.

Es relevante ahora porque, en el momento de la publicacion (noviembre de 2026), la ruta rapida INT4 en vLLM todavia requiere un PR abierto pendiente de fusion, aunque el soporte de la arquitectura Inkling 2 en Ampere/Ada ya esta en `main`. Con ambos cambios aplicados, el autor reporta wikitext-2 de perplejidad 7,499 y GSM8K 5-shot strict-match de 0,816 en 2x RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (reutilizadas), multimodal texto+imagen; tarea `inkling2_loop` |
| Parametros totales | 26.388.641.280 (26,4B) |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 asimetrico con zero point, group size 128, weight-only, int4 empaquetado en int32 (`compressed-tensors` / `pack-quantized`) |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors` pack-quantized) + `mtp.safetensors` en BF16 |
| Tamano del repositorio | 17,3 GB |
| Capas cuantizadas | 24 capas x 128 expertos x `gate/up/down_proj` = 9.216 Linear (24,4B parametros) |
| Componentes en BF16 | Atencion, gates de mensajes de loop, router, embeddings, `lm_head`, torre de vision, cabeza MTP/DSpark |
| Calibracion | 64 muestras de hasta 1024 tokens: `HuggingFaceH4/ultrachat_200k` (48) + `ise-uiuc/Magicoder-Evol-Instruct-110K` (16) |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con una innovacion estructural: las capas 6 a 17 se ejecutan tres veces por token con pesos compartidos (looped transformer), lo que aumenta la profundidad efectiva sin incrementar el numero de parametros. Ademas incorpora una cabeza MTP/DSpark de decodificacion especulativa que se copia sin cambios del repositorio original en BF16. El modelo acepta texto e imagen como entrada y genera texto.

Sobre el entrenamiento del modelo base no se aporta informacion en los datos disponibles. Lo que si se documenta es el proceso de cuantizacion, con varias adaptaciones no triviales del recetario AWQ estandar de llm-compressor: los 128 expertos se linealizan desde tensores 3D fusionados a capas `gate_proj`, `up_proj` y `down_proj` individuales, conservando la activacion original de SwiGLU con softcaps `tanh` (el linealizador generico habria aplicado SiLU, alterando la funcion). Solo se aplica suavizado AWQ en el par `post_attention_layernorm -> experts.{gate,up}_proj` junto con el router, ya que el paso `up_proj -> down_proj` atraviesa un softcap `tanh` que invalidaria el suavizado; `down_proj` se cuantiza con min-max g128 simple. Para las capas repetidas, el suavizado y el calculo de parametros de cuantizacion se posponen a la tercera pasada, de modo que las estadisticas cubren las tres ejecuciones y cada peso se escala exactamente una vez. Los expertos se desconvierten del checkpoint NVFP4/MXFP8 a BF16 y se recuantizan a INT4, por lo que la perdida de precision se acumula sobre la ya introducida por NVFP4.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes junto con texto y produce respuestas textuales.
- Razonamiento multi-paso y modo de pensamiento: la arquitectura incorpora cabeza MTP/DSpark para decodificacion especulativa; el modelo base es de tipo thinking.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: el conjunto de calibracion incluye datos de instruccion de codigo (Magicoder) y el autor reporta GSM8K 5-shot, lo que indica competencia aritmetica.
- Multilingue: etiquetado como `multilingual` ademas de `en`.
- Capacidad de agentes: no disponible en la informacion proporcionada.
- Compatible con `transformers` mediante el PR abierto huggingface/transformers#51050 y el loader `inkling_w4a16.py` incluido en el repositorio.

## Casos de uso

- Despliegue en GPUs Ampere y Ada: el objetivo principal de esta cuantizacion es ejecutar un MoE de 26,4B en hardware sin soporte nativo de FP4, como 2x RTX 3090 con tensor parallelism 2, A100 o L40, manteniendo los expertos en INT4 con kernels rapidos.
- Asistentes multimodales de atencion al cliente: el modelo procesa imagenes (capturas, fotos de producto, documentos escaneados) junto con texto, lo que permite resolver consultas que requieren interpretar una imagen y responder en varios idiomas.
- Analisis de documentos con componentes visuales: extraccion y resumen de informacion de capturas de pantalla o formularios, aprovechando la torre de vision en BF16 y los expertos cuantizados para el razonamiento textual.
- Generacion de codigo asistida: el modelo base muestra competencia en tareas de codigo (dataset de calibracion Magicoder) y puede integrarse en editores o pipelines de revision, siempre que se valide el soporte de tool calling en la implementacion concreta.
- Razonamiento aritmetico y tareas de logica: el resultado GSM8K 5-shot de 0,816 en la configuracion vLLM con INT4 lo hace apto para asistentes de calculo y resolucion de problemas paso a paso.
- Investigacion sobre cuantizacion: el repositorio documenta en detalle el recetario AWQ adaptado a arquitecturas looped y MoE, lo que lo convierte en material de referencia para reproducir o extender tecnicas de cuantizacion en modelos no estandar.
- Prototipado con presupuesto de VRAM ajustado: los 17,2 GB de pesos permiten cargar el modelo en configuraciones de dos GPUs de consumo, aunque la ruta de `transformers` descomprime a BF16 y no ahorra VRAM.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor corresponden a la cuantizacion, medidos en 2x RTX 3090 con vLLM y ambos PR aplicados. Los benchmarks del modelo original que aparecen en la model card no se detallan en la informacion disponible.

| Metrica | Este quant (INT4) | Original (NVFP4/MXFP8 -> BF16) |
|---|---|---|
| wikitext-2 perplejidad | 7,499 | no disponible en detalle |
| GSM8K 5-shot strict-match | 0,816 | no disponible en detalle |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 17,2 GB (incluida la cabeza MTP de 0,6 GB). Con overhead de activaciones y cache KV, se recomienda un minimo de 20-24 GB para inferencia en una sola GPU, o 2x 24 GB en tensor parallelism 2.
- GPUs recomendadas: 2x RTX 3090 (configuracion validada por el autor con TP2), A100, L40, RTX 4090. El objetivo declarado son GPUs Ampere y Ada (SM80/86/89).
- GPUs de consumo: cabe en 2x RTX 3090 o 2x RTX 4090; en una sola RTX 4090 de 24 GB es ajustado y no esta validado en la informacion disponible.
- Opciones de despliegue: vLLM con los PR #69165 (fusionado en `main` el 2026-11-27) y #69141 (abierto, en revision) aplicados, o build nocturno de `main`; `transformers` con el PR #51050 y el loader `inkling_w4a16.py`, que funciona pero descomprime a BF16 sin ahorro de VRAM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-AWQ-W4A16-ASYM-INT4 | 26,4B | 3,4B | no disponible | Apache 2.0 | Cuantizacion INT4 para Ampere/Ada |
| thinkingmachines/Inkling-2-Mini (original) | 26,4B | 3,4B | no disponible | Apache 2.0 | Expertos en NVFP4/MXFP8, solo Hopper/Blackwell nativo |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Estado de runtime: en noviembre de 2026, vLLM no carga este checkpoint con la version publicada v0.34.0; requiere el PR #69141 (abierto) ademas del #69165 ya fusionado. Hasta su fusion, la ruta rapida INT4 no esta disponible en releases estables.
- `transformers` funciona pero descomprime INT4 a BF16 en carga, por lo que no ofrece ahorro de VRAM y anula parte del proposito de la cuantizacion.
- Perdida de precision acumulada: los expertos se desconvierten desde NVFP4/MXFP8 a BF16 y se recuantizan a INT4, de modo que la calidad debe compararse con el checkpoint original, no con un hipotetico modelo BF16 que no existe publicamente.
- Riesgo de alucinacion: no se aportan evaluaciones de fidelidad ni de tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos; el conjunto de calibracion (ultrachat y Magicoder) puede introducir sesgos de dominio en las estadisticas de cuantizacion.
- Cobertura idiomatica: la model card etiqueta `en` y `multilingual` sin detallar el rendimiento por idioma; el castellano no esta verificado.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus dependencias (vLLM, transformers) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Ar4ikov/Inkling-2-Mini-AWQ-W4A16-ASYM-INT4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- llm-compressor: https://github.com/vllm-project/llm-compressor
- PR vLLM #69165: https://github.com/vllm-project/vllm/pull/69165
- Commit de fusion #69165: https://github.com/vllm-project/vllm/commit/8c102bebd5bc6c19640be3931721be7c49a8d4b5
- PR vLLM #69141: https://github.com/vllm-project/vllm/pull/69141
- PR transformers #51050: https://github.com/huggingface/transformers/pull/51050
