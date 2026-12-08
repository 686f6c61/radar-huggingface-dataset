# beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP

## Resumen

Qwen4-35B-A3B-NVFP4-CodeMTP es una variante comunitaria del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario beanscrack. Se trata de una cuantizacion NVFP4 (formato de 4 bits de NVIDIA para GPUs Blackwell) del modelo base, con una modificacion concreta: la cabeza MTP (multi-token prediction) de decodificacion especulativa ha sido reajustada para generar borradores especializados en codigo. El modelo principal permanece byte a byte identico al release NVFP4 original; solo cambian 28 de los 31 tensores `mtp.*`.

La relevancia de esta ficha no reside en una mejora de capacidades, sino en el rendimiento de inferencia: al usar una cabeza de borrador mejor entrenada para codigo, la decodificacion especulativa acepta mas tokens por paso y se obtiene entre un 14% y un 15% mas de throughput en vLLM con la misma configuracion, sin alterar las salidas. Es, por tanto, un artefacto de optimizacion de despliegue para entornos Blackwell con vLLM o llama.cpp.

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B (35B parametros nominales, ~3B activos), con capacidades multimodales image-text-to-text, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 47,3 GB y contiene 56.823.261.843 parametros segun los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP de decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales en la nomenclatura del modelo |
| Parametros activos | ~3B (A3B en el nombre del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (los benchmarks usan hasta 18K tokens de entrada) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA ModelOpt); cabeza MTP opcional en FP8; GGUF para llama.cpp |
| Idiomas soportados | no disponible en la model card; los benchmarks incluyen chino, japones, ruso, espanol, frances, coreano y arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, `model-00004-of-00004.safetensors` contiene los tensores MTP); cabeza suelta en safetensors (1,7 GB); GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 35B parametros nominales y unos 3B activos por token, con capacidad multimodal image-text-to-text. Sobre esa arquitectura, la release NVFP4 aplica cuantizacion de 4 bits mediante ModelOpt de NVIDIA, pensada para GPUs Blackwell (SM120). La innovacion de esta variante concreta es la cabeza MTP: un modulo de prediccion multi-token que actua como modelo borrador en decodificacion especulativa, verificada token a token por el modelo principal.

El reajuste de la cabeza se ha realizado sobre tres datasets de codigo: `nvidia/OpenCodeReasoning`, `nvidia/Nemotron-SFT-OpenCode-v1` y `deepmind/code_contests`. Segun la model card, la cabeza se entreno solo con secuencias de hasta 2K tokens, aunque su ganancia se mantiene en contextos de 15K. El modelo principal no se ha tocado: los tensores del cuerpo son identicos al release NVFP4 base, y solo difieren 28 tensores `mtp.*` (el indexador de atencion dispersa queda intacto). No se documentan en la informacion disponible detalles sobre RLHF, DPO ni composicion exacta del dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Generacion de codigo y razonamiento sobre codigo, con especial enfasis por el ajuste de la cabeza de borrador en dominios de programacion.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Decodificacion especulativa con MTP: la cabeza genera borradores que el modelo principal verifica, acelerando la inferencia sin cambiar las salidas.
- Modo thinking (razonamiento extendido) del modelo base; los benchmarks de esta ficha se midieron con thinking desactivado salvo donde se indica.
- Soporte multilingue heredado: los benchmarks cubren chino, japones, ruso, espanol, frances, coreano y arabe.
- Compatibilidad con vLLM como reemplazo directo del release NVFP4 base, sin flags adicionales.
- Compatibilidad con llama.cpp como GGUF borrador separado.

## Casos de uso

- Servicio de generacion de codigo en produccion: desplegado en vLLM sobre GPUs Blackwell, el modelo ofrece entre un 14% y un 15% mas de throughput que la cabeza MTP original con la misma configuracion, lo que reduce coste por token en asistentes de programacion.
- Autocompletado y generacion de tests en IDE: los benchmarks de contexto largo (5K-18K tokens de codigo Python real) muestran un 22% mas de velocidad generando modulos pytest, un escenario tipico de integracion en editores.
- Pipelines de CI/CD con revision de codigo: el modelo puede integrarse como paso de generacion o analisis en flujos automatizados, aprovechando el mayor throughput en cargas concurrentes (4 peticiones simultaneas).
- Atencion al cliente tecnica multilingue: el modelo base conserva capacidades multilingues y multimodales; la cabeza ajustada mantiene ganancias de velocidad tambien en prompts en espanol, frances, chino y otros idiomas (hasta +13% en una peticion).
- Procesamiento de documentacion con imagenes: al ser image-text-to-text, puede extraer y razonar sobre diagramas, capturas de pantalla o documentacion escaneada junto a texto.
- Despliegue en llama.cpp sobre hardware consumer: la cabeza se distribuye tambien como GGUF borrador separado, con un +20% de velocidad de decodificacion en codigo, util para entornos sin GPUs Blackwell.
- Evaluacion e investigacion de decodificacion especulativa: el repositorio incluye la cabeza suelta (1,7 GB) y un script de empalme, lo que facilita experimentar con cabezas de borrador especializadas por dominio.

## Benchmarks y rendimiento

Los datos proceden de la model card, medidos en una RTX PRO 6000 Blackwell (96 GB) con vLLM (commit `ce124f7`), MTP con `num_speculative_tokens: 3`, decodificacion greedy y thinking desactivado salvo donde se indica.

| Escenario | Cabeza MTP original | Cabeza coding (esta) | Ganancia |
|---|---|---|---|
| Codigo, 1 peticion (tok/s) | 280,9 | 323,8 | +15,3% |
| Codigo, 4 peticiones concurrentes (tok/s total) | 700,8 | 801,9 | +14,4% |
| Longitud media de aceptacion (codigo) | 2,69 | 3,24 | +0,55 |
| GSM8K, 200 preguntas, thinking off | 2,90 aceptacion | 3,44 aceptacion | +0,54 |
| GSM8K, thinking on, 32 peticiones (tok/s total) | 2.004 | 2.254 | +12% |
| Multilingue, 1 peticion (tok/s) | 259 | 292 | +13% |
| Multilingue, 4 peticiones (tok/s) | 642 | 668 | +4% |
| Sampling (temp 1.0), 1 peticion (tok/s) | 273 | 313 | +15% |
| Contexto largo de codigo (15,3K tokens medios, tok/s) | 291 | 354 | +22% |
| Con parche de vocabulario de borrador, 1 peticion (tok/s) | 318,1 | 394,6 | +24,1% |

La precision en GSM8K se mantiene en el 98,5%-99,5% (thinking off) y 97,5%-98,5% (thinking on); la model card atribuye las diferencias de uno o dos puntos a no determinismo del batching a temperatura 0, no a cambios reales de calidad. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, etc.) del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM: el repositorio completo ocupa 47,3 GB en NVFP4; se necesita una GPU con al menos 48 GB para cargar los pesos, mas margen para KV cache y overhead de vLLM.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es el hardware de referencia de los benchmarks; cualquier GPU Blackwell (SM120) con suficiente VRAM.
- Cabeza MTP suelta: 1,7 GB adicionales si se empalma manualmente sobre una copia local del release base.
- Consumer GPU: el formato NVFP4 esta pensado para Blackwell; en GPUs consumer anteriores no es el camino recomendado. Para consumer existe la via llama.cpp con GGUF, aunque la model card no detalla requisitos de VRAM para esa ruta.
- Despliegue: vLLM (comando identico al release base, sin parche ni flag extra); llama.cpp como GGUF borrador separado.
- Throughput medido: 323,8 tok/s con 1 peticion y 801,9 tok/s con 4 peticiones concurrentes en codigo (RTX PRO 6000 Blackwell, greedy). En contexto largo de codigo, 354 tok/s incluyendo prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-CodeMTP (este) | 56,8B totales, ~3B activos | no disponible | NVFP4 + MTP | Apache 2.0 | Cabeza MTP ajustada a codigo; +14-15% throughput |
| beanscrack/Qwen4-35B-A3B-NVFP4 (base) | 56,8B totales, ~3B activos | no disponible | NVFP4 | Apache 2.0 | Cabeza MTP original; referencia de velocidad |
| Qwen/Qwen4-35B-A3B (upstream) | 35B nominales, ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar; capacidades y limitaciones de referencia |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de la misma categoria (por ejemplo, alternativas MoE cuantizadas de otros fabricantes) con datos de rendimiento verificables.

## Limitaciones y advertencias

- Release comunitaria: no esta hecha ni respaldada por Qwen ni por NVIDIA; para capacidades, uso previsto y limitaciones debe consultarse la model card upstream de Qwen4-35B-A3B.
- La mejora afecta solo a la velocidad de decodificacion; las salidas son identicas al release NVFP4 base por construccion, ya que el modelo principal no se modifica.
- La cabeza se entreno con secuencias de hasta 2K tokens; aunque los benchmarks muestran que la ganancia se mantiene a 15K, no hay garantia documentada mas alla de ese rango.
- El formato NVFP4 requiere GPUs Blackwell; en otro hardware hay que usar otras rutas (GGUF con llama.cpp) cuyas cifras no se detallan.
- La model card corrige un error previo de medicion (benchmarks con thinking activado por error en `vllm bench serve`); las cifras de la version actual deben tomarse como las validas, pero el throughput con sampling varia hasta un 14% entre ejecuciones.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible; se heredan los del modelo base, no descritos aqui.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto derivado conviene verificar las condiciones del modelo base upstream.
- Las diferencias de precision en GSM8K (1-2 puntos) son ruido de batching, no una mejora real de calidad; no debe interpretarse esta release como un modelo mas capaz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-CodeMTP
- Release NVFP4 base: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4
- Modelo upstream Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de vLLM usado en los benchmarks: https://github.com/vllm-project/vllm/pull/71659
- PR de vLLM con el parche de vocabulario de borrador: https://github.com/vllm-project/vllm/pull/67897
- PR de vLLM con la correccion del cliente de benchmark: https://github.com/vllm-project/vllm/pull/72293
- Dataset nvidia/OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset nvidia/Nemotron-SFT-OpenCode-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-OpenCode-v1
- Dataset deepmind/code_contests: https://huggingface.co/datasets/deepmind/code_contests
