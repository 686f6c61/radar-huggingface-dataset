# EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W3A8-Paiton-RDNA4 es una cuantizacion de 3 bits (pesos de expertos en W3, resto en W8) del modelo Qwen/Qwen4-35B-A3B, publicada por EliovpAI. Su proposito no es otro que hacer viable el despliegue del modelo base en una unica GPU de consumo profesional AMD, concretamente la Radeon AI PRO R9700 de 32 GB, mediante el runtime propietario Paiton (plugin sobre vLLM 0.29 con kernels HIP propios). El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos, aunque el dato de parametros del repositorio (1.534.110.464) resulta inconsistente con esa denominacion y debe tratarse con cautela.

La relevancia de esta ficha es doble: por un lado ilustra el estado del ecosistema de cuantizacion para hardware AMD ROCm/RDNA4, historicamente menos cubierto que CUDA; por otro, documenta el coste de compresion agresiva (3 bits) con metricas de fidelidad frente al modelo de 16 bits (KL de 0.0593, coincidencia del token top del 90,65 %). No es un modelo nuevo, sino una distribucion de pesos optimizada para inferencia de alto rendimiento en un target de hardware muy concreto.

El repositorio ocupa 41,2 GB, declara licencia Apache 2.0 heredada del modelo base y una ventana de contexto de 499.712 tokens por peticion. Los pesos no cargan en vLLM estandar: requieren la imagen de runtime Paiton y su plugin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa de prediccion multi-token (MTP); pesos cuantizados para runtime Paiton |
| Parametros totales | 1.534.110.464 segun safetensors del repo (inconsistente con la denominacion 35B-A3B del modelo base; no disponible el desglose real) |
| Parametros activos | 3B (segun denominacion A3B del modelo base; no verificado en la informacion disponible) |
| Longitud de contexto | 499.712 tokens por peticion; cache KV total de 811.634 tokens (fp8 QSA), 701.294 con `--vision`, 645.636 con `--fast-prefill` |
| Tipos de cuantizacion | W3A8: expertos enrutados a 3 bits con grupo de escala de 64 pesos (down projections de capas 20-39 en 4 bits, ~3,29 bits por peso de experto); atencion, experto compartido y densos en FP8 e4m3 con escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, organizados por capas (`layers/`), `mtp/`, `common/`, con `manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35B de parametros totales y 3B activos por token, segun la nomenclatura del modelo base Qwen/Qwen4-35B-A3B. Incluye una capa de prediccion multi-token (MTP), cuyos expertos se distribuyen en el directorio `mtp/` del repositorio, y una tabla n-gram (PLE) en `common/`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card del modelo base, no incluida en la informacion proporcionada.

La innovacion de esta distribucion es el esquema de cuantizacion y el runtime. Los expertos enrutados se codifican a 3 bits con grupos de escala de 64 pesos, con una excepcion: las proyecciones down de las capas 20 a 39 se mantienen en 4 bits, lo que resulta en aproximadamente 3,29 bits por peso de experto. Atencion, experto compartido y pesos densos se guardan en FP8 e4m3 con una escala por fila. El autor reporta una divergencia KL de 0.0593 [0.0537, 0.0652] frente al modelo de 16 bits (referencia de ruido: 0.0142 del 16 bits contra si mismo) y un 90,65 % de coincidencia en el token top. La inferencia usa decodificacion especulativa con un drafter propio (Paiton-Q4-35B-Draft) activado por defecto.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo, con hasta 499.712 tokens por peticion.
- Razonamiento y matematicas en modo thinking opcional, activable por peticion mediante `chat_template_kwargs` con `enable_thinking: true`.
- Generacion de codigo: el autor reporta 98,8 % en HumanEval con el drafter activo.
- Procesamiento de imagenes: soportado arrancando el servidor con `--vision`; los ficheros del procesador de imagen estan en el repositorio.
- Servidor compatible con la API de OpenAI en el puerto 8000 bajo el nombre de modelo `qwen4`, lo que facilita integracion con clientes existentes.
- Decodificacion especulativa integrada (drafter Paiton-Q4-35B-Draft) para reducir latencia.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni flujos de agente multi-paso; deben validarse empiricamente sobre el modelo base.

## Casos de uso

- Asistente conversacional de contexto muy largo: con 499.712 tokens por peticion, el modelo puede mantener conversaciones multi-turno sobre documentacion extensa, historiales de incidencias o bases de codigo completas sin truncar, algo inusual en GPUs de 32 GB.
- Generacion de codigo en produccion: el 98,8 % en HumanEval con drafter y el soporte de servidor OpenAI-compatible permiten integrarlo en pipelines de CI/CD o editores con autocompletado, siempre que el backend sea la imagen Paiton.
- Procesamiento de documentos con imagenes: arrancando con `--vision`, sirve para extraccion y resumen de documentos escaneados o capturas, con el coste de reducir la cache KV a 701.294 tokens.
- Despliegue en infraestructura AMD: es una de las pocas opciones documentadas para servir un MoE de esta escala en una R9700 (32 GB) con ROCm y vLLM, util para equipos con hardware AMD que no quieren depender de CUDA.
- Servicio de alto throughput en una sola tarjeta: los 713,8 tok/s agregados con 8 peticiones concurrentes lo hacen adecuado para APIs internas de baja/media concurrencia en un unico nodo.
- Evaluacion e investigacion de cuantizacion: las metricas de KL y coincidencia de token top publicadas permiten estudiar el impacto de W3A8 en tareas de razonamiento sin reentrenar el modelo.
- Prototipado de agentes con contexto masivo: la ventana de ~500k tokens habilita experimentos de memoria a largo plazo y recuperacion sobre corpus grandes antes de invertir en hardware mayor.

## Benchmarks y rendimiento

Rendimiento de inferencia en una R9700 (BetterBench 0.6.0, temperatura 0.7, thinking off, drafter on, imagen r2.2, tarjeta a 300 W):

| Metrica | Valor |
|---|---|
| Decode, 1 peticion (ponderado) | 346,3 tok/s |
| Total con 1 / 2 / 4 / 8 peticiones | 286,8 / 403,7 / 561,0 / 713,8 tok/s |
| Lectura de prompt a 1.528 / 5.906 / 11.813 / 23.560 / 47.028 tokens | 10.650 / 10.742 / 10.664 / 10.536 / 10.311 tok/s |
| Igual con `--fast-prefill` | 11.893 / 13.275 / 13.273 / 13.285 / 12.941 tok/s |
| Primer token, prompt corto | 52 ms |

Calidad frente al modelo de 16 bits y al set de 4 bits (thinking on):

| Tarea | 3 bits, drafter on / off | 4 bits, drafter on / off |
|---|---|---|
| GSM8K (1.319 preguntas) | 94,2 / 94,1 % | 93,3 / 94,0 % |
| HumanEval (164) | 98,8 / 97,0 % | 95,7 / 95,7 % |
| MMLU-Pro (subconjunto emparejado) | 84,5 / 84,5 % | 84,2 / 83,8 % |

El autor indica que ninguna de las diferencias es significativa (todos los intervalos del 95 % contienen cero). La evaluacion de fidelidad uso 118 conversaciones de chat y agente (169.310 tokens puntuados) comparando log-probabilidades con el modelo de 16 bits.

## Requisitos de hardware

- GPU objetivo: una AMD Radeon AI PRO R9700 con 32 GB de VRAM; el autor menciona una segunda tarjeta en la maquina de medida, pero el modelo esta pensado para una sola.
- VRAM estimada: los pesos ocupan 41,2 GB en disco; en VRAM deben caber pesos mas cache KV (hasta 811.634 tokens en fp8 QSA), por lo que 32 GB es el minimo practico documentado y no hay margen para reducir drasticamente el contexto sin ajustar la cache.
- No cabe en GPUs de consumo de 24 GB ni en RTX 4090; no se documenta soporte para CUDA ni para GPUs NVIDIA.
- Software obligatorio: imagen de runtime Paiton (etiqueta `qwen4-35b-a3b-rocm10-vllm029-20261209-r2.2`), vLLM 0.29 con plugin `paiton-vllm-plugin` y kernels HIP propios; no carga en vLLM estandar.
- Despliegue: script `models/Qwen4-35B-A3B/run-qwen4-35b.sh` desde el checkout del plugin; servidor OpenAI-compatible en el puerto 8000.
- Latencia y throughput: 52 ms hasta el primer token con prompt corto; 346,3 tok/s en decodificacion de una peticion; 713,8 tok/s agregados con 8 peticiones.
- Opciones de rendimiento: `--fast-prefill` sube la lectura de prompt a ~13.285 tok/s pero es lossy (KL 0.0617 frente a 0.0593) y reduce la cache KV a 645.636 tokens; `--vision` la reduce a 701.294.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W3A8-Paiton-RDNA4 | 35B totales / 3B activos (segun base) | 499.712 tokens | W3A8 (3,29 bits/expertos) | Apache 2.0 | AMD R9700 32 GB, runtime Paiton |
| Qwen/Qwen4-35B-A3B (16 bits) | 35B totales / 3B activos | no disponible | BF16/FP16 | Apache 2.0 | Multi-GPU o GPU de 80 GB+ |
| Set de 4 bits del mismo autor (mencionado en la model card) | 35B totales / 3B activos | no disponible | 4 bits | Apache 2.0 | AMD R9700 32 GB, runtime Paiton |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del propio modelo base porque la informacion proporcionada no incluye datos de modelos competidores de la misma categoria.

## Limitaciones y advertencias

- Dependencia total del runtime Paiton: los pesos no cargan en vLLM estandar ni en llama.cpp, Ollama o TGI; el despliegue queda atado a una imagen y un plugin concretos.
- Cuantizacion agresiva: KL de 0.0593 frente al 16 bits y solo 90,65 % de coincidencia en el token top implican divergencias medibles en generacion libre, aunque las tareas evaluadas no muestren degradacion significativa.
- `--fast-prefill` es lossy (KL 0.0617) y reduce la cache KV; debe activarse con conocimiento del trade-off.
- El dato de parametros del safetensors (1.534 millones) no cuadra con la denominacion 35B-A3B; conviene verificar el desglose real antes de planificar capacidad.
- Idiomas soportados no documentados en esta distribucion; el comportamiento multilingue depende del modelo base y no esta validado aqui.
- No se documenta soporte de tool calling ni de flujos de agente; los resultados de HumanEval y GSM8K son de tareas aisladas, no de uso agentico en produccion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; aplican los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del runtime Paiton (imagen y plugin) deben revisarse por separado.
- Hardware muy especifico: sin soporte documentado para NVIDIA ni para GPUs AMD de menos de 32 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W3A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de vLLM Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (opciones, requisitos y tabla de velocidades completa): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261209-r2.2/models/Qwen4-35B-A3B/README.md
