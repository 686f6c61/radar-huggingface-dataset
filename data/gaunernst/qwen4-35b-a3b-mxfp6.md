# gaunernst/Qwen4-35B-A3B-MXFP6

## Resumen

Qwen4-35B-A3B-MXFP6 es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario gaunernst bajo licencia Apache 2.0. Se trata de un checkpoint de pesos cuantizados sin calibracion (calibration-free) generado con la libreria compressed-tensors, que combina multiples formatos de cuantizacion de bajo rango (MXFP6, MXFP8, MXFP4, NVFP4 y BF16) segun el tipo de capa. El resultado es un modelo de aproximadamente 28,1 GiB de pesos principales mas una tabla PLE de 10,7 GiB que vLLM mantiene en memoria del host.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 38.096.854.083 parametros totales, del cual el nombre indica 35B de parametros y 3B activos por token. Incorpora componentes propios de las arquitecturas recientes de Qwen: atencion con proyecciones cuantizadas, capas GDN (gated delta network), un modulo MTP (multi-token prediction) y un codificador de vision, lo que sugiere capacidades multimodales.

Su relevancia practica es la reduccion de huella de memoria respecto al modelo original en BF16, manteniendo una parte importante de los pesos en formatos de 6 y 8 bits, con el objetivo declarado de servir en vLLM. No obstante, la ficha del autor es extremadamente escasa: no aporta datos de entrenamiento, benchmarks ni idiomas soportados, y el repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion, capas GDN, modulo MTP y vision; derivada de Qwen4-35B-A3B |
| Parametros totales | 38.096.854.083 |
| Parametros activos | 3B (segun la denominacion A3B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP6, MXFP8, MXFP4, NVFP4 y BF16 combinados por capa (calibration-free) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors |

## Arquitectura y entrenamiento

El checkpoint no se ha entrenado: es una cuantizacion post-entrenamiento del modelo Qwen/Qwen4-35B-A3B. La model card indica que la conversion es calibration-free, es decir, no requiere un conjunto de calibracion para calcular escalas, y que se reproduce de forma determinista mediante el script `quantize.py` incluido en el repositorio. La asignacion de formatos es granular: los expertos enrutados y compartidos y el `lm_head` van en MXFP6 con activaciones MXFP8; las proyecciones q/k/v de atencion y las `in_proj_qkv`/`in_proj_z` de las capas GDN en MXFP8; las `o_proj` de atencion y `out_proj` de GDN en BF16; los expertos enrutados del modulo MTP en MXFP4; la atencion y el experto compartido del MTP, asi como las capas de vision (`attn.qkv`, `linear_fc1`, `linear_fc2`), en MXFP8; la tabla PLE en NVFP4; y el resto en BF16.

La presencia de capas GDN (gated delta network) apunta a una arquitectura hibrida que combina atencion clasica con mecanismos de estado lineal, y el modulo MTP (multi-token prediction) es una tecnica de decodificacion especulativa integrada en el propio modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, aunque no documentadas en esta ficha.
- Codigo y matematicas: presumiblemente soportadas por el modelo base; sin datos especificos en la informacion disponible.
- Vision: la cuantizacion incluye capas de vision (`attn.qkv`, `linear_fc1`, `linear_fc2`), lo que indica que el modelo base es multimodal.
- Tool calling / function calling: no documentado en la model card.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Modo thinking: no documentado; la model card no menciona etiquetas think.
- Decodificacion especulativa: el modulo MTP cuantizado sugiere soporte de multi-token prediction, pero no se detalla su uso.

## Casos de uso

- Despliegue en vLLM con memoria limitada: el checkpoint esta disenado explicitamente para vLLM, que mantiene la tabla PLE de 10,7 GiB en memoria del host, reduciendo la presion sobre la VRAM de la GPU y permitiendo servir el modelo en aceleradores con menos memoria que el original en BF16.
- Servicio de inferencia multimodal en produccion: al conservar las capas de vision en MXFP8, puede utilizarse para tareas de comprension de imagenes y texto en pipelines que ya usen vLLM como backend.
- Experimentacion con cuantizacion de precisión mixta: sirve como referencia reproducible (via `quantize.py`) para investigadores que quieran estudiar el impacto de combinar MXFP6, MXFP8, MXFP4 y NVFP4 en distintas capas de un MoE.
- Evaluacion comparativa de calidad frente al modelo base: util para medir la degradacion introducida por la cuantizacion en tareas de razonamiento, codigo o vision, comparando contra Qwen4-35B-A3B en BF16.
- Prototipado de asistentes con contexto largo: si el modelo base soporta ventanas de contexto amplias, esta version permite probar dichos escenarios con menor huella de memoria, aunque la longitud exacta no esta documentada.
- Investigacion sobre decodificacion especulativa: el modulo MTP cuantizado en MXFP4 permite estudiar el rendimiento de la prediccion multi-token en entornos de bajo rango numerico.
- Fine-tuning o destilacion sobre pesos cuantizados: como punto de partida para tecnicas de adaptacion sobre checkpoints comprimidos con compressed-tensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos principales ocupan aproximadamente 28,1 GiB; la tabla PLE de 10,7 GiB se mantiene en memoria del host segun la model card, por lo que la VRAM necesaria ronda los 28-30 GiB mas el espacio para KV cache y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB o L40S 48 GB para un despliegue holgado; una RTX 4090 de 24 GB probablemente no sea suficiente para los pesos principales sin offloading adicional.
- Cabe en GPU de consumo: no de forma directa con 24 GB; requeriria offloading a CPU o una GPU con 32 GB o mas.
- Opciones de despliegue: vLLM es el backend previsto por el autor; no se mencionan llama.cpp, Ollama ni TGI, y el formato compressed-tensors limita la compatibilidad a motores que lo soporten.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP6 (este) | 38,1B totales / 3B activos | no disponible | MXFP6/8/4, NVFP4, BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 38,1B totales / 3B activos | no disponible | BF16 | Apache 2.0 (segun este repo) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card es minima: no documenta idiomas, contexto, benchmarks, datos de entrenamiento ni sesgos conocidos.
- La cuantizacion calibration-free puede degradar la calidad respecto al modelo base en tareas sensibles a la precision numerica; no se aportan evaluaciones que lo cuantifiquen.
- El repositorio registra cero descargas y cero likes, y fue creado y actualizado el mismo dia (7 de diciembre de 2026), lo que sugiere que no ha sido validado por la comunidad.
- El formato compressed-tensors con precision mixta limita el numero de motores de inferencia compatibles; fuera de vLLM el soporte puede ser inexistente.
- La tabla PLE en memoria del host implica que el despliegue depende de la RAM del servidor ademas de la VRAM, lo que complica entornos contenedorizados con limites estrictos.
- Riesgo de alucinacion: inherente al modelo base; no cuantificado en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado.
- No se confirma la longitud de contexto ni el conjunto de idiomas, por lo que no debe asumirse ningun dato no listado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gaunernst/Qwen4-35B-A3B-MXFP6
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria compressed-tensors: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
