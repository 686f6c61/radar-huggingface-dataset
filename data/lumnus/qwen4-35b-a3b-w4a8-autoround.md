# Lumnus/Qwen4-35B-A3B-W4A8-AutoRound

## Resumen

Qwen4-35B-A3B-W4A8-AutoRound es un checkpoint cuantizado del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario Lumnus mediante una bifurcación propia de la herramienta Intel AutoRound. El modelo base es un transformer de tipo MoE (Mixture of Experts) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, orientado a tareas de imagen-texto-a-texto (image-text-to-text) y conversación. La cuantización aplicada es W4A8: los expertos enrutados se almacenan en int4, mientras que las partes densas, la cabeza MTP (multi-token prediction) y la tabla n-gram PLE se guardan en INT8, con activaciones dinámicas INT8 por token. El router y la torre de visión permanecen en BF16, igual que en el modelo base.

La relevancia de este checkpoint radica en que reduce el tamaño del repositorio a 42,9 GB (frente al peso completo en BF16 del modelo base) manteniendo un formato estándar `compressed-tensors` que puede ejecutarse en GPUs con soporte de matemáticas INT8 e INT4: Intel, AMD y NVIDIA Ampere (RTX 3090) en adelante. Sin embargo, requiere un motor de inferencia modificado (la bifurcación `l35` de Lumnus/vllm) para cargar la tabla PLE en INT8, ya que vLLM estándar no incluye un loader para ella en ninguna GPU. El checkpoint está pensado para despliegues en Intel Arc Pro B70 y entornos con vLLM personalizado, y su licencia es Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y tabla n-gram PLE |
| Parametros totales | 35B (aproximado, segun nombre del modelo; recuento sin verificar) |
| Parametros activos | ~3B (A3B, segun nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 262.144 tokens en configuracion de 1 tarjeta Arc Pro B70 (segun kit); no especificado en la model card para otras configuraciones |
| Tipos de cuantizacion | W4A8: int4 en expertos enrutados, INT8 en partes densas, cabeza MTP y tabla PLE; activaciones INT8 dinamicas por token; router y vision tower en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato compressed-tensors; tabla PLE en `ple_ngram_int8_rowscale.safetensors` (21,1 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token. Incluye una cabeza MTP (multi-token prediction) para decodificacion especulativa integrada y una tabla n-gram PLE (probablemente "positional language embedding" o similar) que actua como componente adicional de modelado. La torre de vision permite el procesamiento de imagenes en la pipeline image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card proporcionada no lo detalla.

La cuantizacion se realizo con una bifurcacion de Intel AutoRound desarrollada por Lumnus, que incorpora el redondeo de activaciones INT8 dentro del bucle de ajuste (200 iteraciones). El resultado es un checkpoint universal no ligado a una GPU concreta: los pesos INT4/INT8 en formato compressed-tensors pueden ejecutarse en cualquier GPU con matematicas INT8 e INT4 (Intel, AMD, NVIDIA Ampere RTX 3090 y posteriores). La innovacion tecnica destacable es la tabla PLE en INT8 con escala float32 por fila (`x = q * scale`), que reduce el almacenamiento a 21,1 GB, pero exige un loader especifico que solo esta implementado en la bifurcacion `l35` de Lumnus/vllm para GPUs Intel; para NVIDIA o AMD seria necesario portar dicho loader. Ademas, se soporta decodificacion especulativa mediante un drafter externo (Lumnus/Qwen4-35B-A3B-Dflash2-INT8) o mediante la cabeza MTP INT8 integrada.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo "thinking" desactivable (los resultados reportados se midieron con thinking off).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la vision esta presente en el checkpoint pero no ha sido probada segun la model card.
- Generacion de codigo y matemáticas (se reportan resultados en MMLU y TruthfulQA, y un conjunto de codigo para decodificacion).
- Decodificacion especulativa mediante cabeza MTP integrada o drafter DFlash2 INT8 externo.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Contexto largo: hasta 262.144 tokens en configuracion de 1 tarjeta Arc Pro B70 segun el kit; capacidad de KV cache de 2.533.834 tokens en configuracion de 2 tarjetas.
- Modo de razonamiento: la model card advierte que el encoder de chat del modelo base rechaza algunos valores de `reasoning_effort`, por lo que deben mapearse en la pasarela.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 262.144 tokens (en configuracion Intel Arc Pro B70) y su naturaleza conversacional, lo que permite mantener historiales extensos sin truncamiento agresivo.
- Generacion de codigo en produccion: el checkpoint reporta 373,7 tok/s en decodificacion sobre un conjunto de codigo con 5,58 tokens por paso de draft, lo que lo hace adecuado para asistentes de codigo integrados en pipelines de CI/CD o IDEs con requisitos de baja latencia.
- Despliegue en hardware Intel Arc: el kit Lumnus/b70-flash-next incluye presets ajustados para Arc Pro B70 (1 o 2 tarjetas), permitiendo ejecutar el modelo en estaciones de trabajo con GPUs Intel y contexto de 262.144 tokens.
- Procesamiento de documentos con imagenes: al ser un modelo image-text-to-text, puede emplearse en extraccion de informacion de documentos escaneados o capturas, aunque la vision no ha sido validada y requiere pruebas previas en produccion.
- Razonamiento y respuesta a preguntas con contexto largo: los resultados de MMLU (0,789) y TruthfulQA MC1 (0,799) indican un rendimiento solido en tareas de conocimiento y veracidad, adecuado para sistemas de QA sobre corpus extensos.
- Decodificacion especulativa de alto rendimiento: combinado con el drafter DFlash2 INT8, alcanza 373,7 tok/s en codigo y 133,4 tok/s en prosa, lo que lo hace apto para servicios de generacion de texto en tiempo real con throughput elevado.
- Prototipado de agentes con contexto masivo: la capacidad de KV cache de 2,5 millones de tokens en 2 tarjetas permite experimentar con agentes que mantienen estado a largo plazo, aunque el soporte de tool calling no esta documentado.

## Benchmarks y rendimiento

Resultados medidos en 2 x Intel Arc Pro B70 con el motor `l35` (linea vLLM 0.35.0rc2), atencion densa, drafter DFlash2 INT8 y thinking desactivado:

| Medida | Resultado |
|---|---|
| MMLU (800) | 0,789 |
| TruthfulQA MC1 (790) | 0,799 |
| Decodificacion, conjunto de codigo | 373,7 tok/s (5,58 tokens por paso de draft) |
| Decodificacion, conjunto de prosa | 133,4 tok/s (2,05 tokens por paso de draft) |
| Prompt de 32K, tiempo hasta primer token | 3,36 s (9.477 tok/s) |
| Capacidad de KV cache | 2.533.834 tokens |

No se han publicado resultados de benchmarks adicionales (como HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 42,9 GB, de los cuales 21,1 GB corresponden a la tabla PLE en INT8. Con cuantizacion W4A8, se estima que la inferencia requiere al menos ~45-50 GB de VRAM para pesos mas overhead, aunque no se proporciona una cifra oficial.
- GPU recomendadas: Intel Arc Pro B70 (configuracion validada con 1 o 2 tarjetas), NVIDIA Ampere (RTX 3090) o posteriores, AMD con soporte INT8/INT4. La model card indica que es un checkpoint universal para GPUs con matematicas INT8 e INT4.
- Cabe en consumer GPU: si, en GPUs consumer con suficiente VRAM (por ejemplo, RTX 3090 de 24 GB no seria suficiente para el checkpoint completo de 42,9 GB; se requeririan GPUs de 48 GB o configuraciones multi-GPU). No se confirma compatibilidad con GPUs de 24 GB.
- Opciones de despliegue: vLLM (bifurcacion `l35` de Lumnus/vllm con `--trust-remote-code` y configuracion `--engram-config`), kit Lumnus/b70-flash-next para Intel Arc Pro B70. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3,36 s de tiempo hasta primer token para un prompt de 32K (9.477 tok/s de prefill); 373,7 tok/s en decodificacion de codigo y 133,4 tok/s en prosa, medidos en 2 x Arc Pro B70 con drafter DFlash2 INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-AutoRound (este) | 35B totales / ~3B activos | Hasta 262.144 tokens (config. Arc Pro B70) | MMLU 0,789; TruthfulQA 0,799; 373,7 tok/s en codigo | Apache 2.0 | Hugging Face; requiere vLLM fork `l35` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face; formato BF16, tabla PLE BF16 |
| Lumnus/Qwen4-35B-A3B-Dflash2-INT8 (drafter) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face; drafter para decodificacion especulativa |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento se limita al checkpoint cuantizado.

## Limitaciones y advertencias

- La vision esta presente en el checkpoint pero no ha sido probada; el motor medido solo ejecuta lenguaje. No se recomienda su uso en produccion para tareas de imagen sin validacion previa.
- El encoder de chat del modelo base rechaza algunos valores de `reasoning_effort`; es necesario mapearlos en la pasarela de inferencia.
- La tabla PLE en INT8 requiere un loader especifico que solo esta implementado en la bifurcacion `l35` de Lumnus/vllm para GPUs Intel; para NVIDIA o AMD es necesario portar el loader. vLLM estandar no puede cargarla en ninguna GPU.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir del nombre del modelo.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No hay informacion sobre sesgos conocidos ni sobre riesgos de alucinacion especificos del checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es derivado de Qwen4-35B-A3B y conserva la licencia del base; Lumnus no esta afiliado a Qwen, Intel ni al proyecto vLLM.
- El checkpoint es una modificacion de pesos del modelo base; los resultados de benchmarks corresponden a la configuracion concreta medida (2 x Arc Pro B70, drafter DFlash2 INT8, thinking off) y pueden variar en otros entornos.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos agenticos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Lumnus/Qwen4-35B-A3B-W4A8-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bifurcacion AutoRound de Lumnus: https://github.com/Lumnus/auto-round
- Kit para Intel Arc Pro B70: https://github.com/Lumnus/b70-flash-next
- Documentacion de la tabla PLE INT8: https://github.com/Lumnus/b70-flash-next/blob/main/docs/ple-int8.md
- Bifurcacion vLLM `l35`: https://github.com/Lumnus/vllm/tree/l35
- Drafter DFlash2 INT8: https://huggingface.co/Lumnus/Qwen4-35B-A3B-Dflash2-INT8
- Drafter upstream (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Intel AutoRound: https://github.com/intel/auto-round
