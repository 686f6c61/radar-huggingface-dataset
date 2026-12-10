# Koying/Qwen3.5-9B-MXFP6-E3M2-W6A16

## Resumen

Qwen3.5-9B-MXFP6-E3M2-W6A16 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B publicada por el usuario Koying. El checkpoint cuantiza los pesos de todas las capas lineales a formato OCP MXFP6 (E3M2) con bloques de 32 elementos y escala E8M0, manteniendo las activaciones en bf16 (esquema W6A16). No se cuantizan `embed_tokens`, `lm_head`, las proyecciones `linear_attn.in_proj_a` e `linear_attn.in_proj_b`, la torre de vision ni el modulo MTP.

El objetivo declarado del autor es servir como banco de pruebas del kernel nativo de linear MXFP6 W6A16 para AMD gfx950 (MI350X / MI355X) en vLLM, integrado a traves del PR vllm-project/vllm#73006. La cuantizacion se realizo con AMD Quark 0.12.post1 mediante round-to-nearest (RTN) sin datos de calibracion, por lo que es una linea base simple y no una cuantizacion ajustada.

El modelo conserva la licencia Apache-2.0 del modelo base y reduce el tamano del repositorio a unos 10,9 GB frente a los aproximadamente 19 GB del checkpoint bf16. Su relevancia actual es doble: por un lado demuestra que la cuantizacion FP6 en hardware AMD puede superar en latencia al modelo bf16 sin degradacion apreciable en GSM8K; por otro, documenta el estado del soporte de MXFP6 en vLLM sobre ROCm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5; incluye torre de vision y modulo MTP |
| Parametros totales | 7.925.051.120 (~7,9 mil millones, segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 4096`) |
| Tipos de cuantizacion | Pesos OCP MXFP6 E3M2 en bloques de 32 elementos con escala E8M0; activaciones bf16 (W6A16); RTN sin calibracion |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint no aporta entrenamiento propio: es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-9B. La arquitectura subyacente es un transformer multimodal de la familia Qwen3.5 que procesa imagen y texto (pipeline image-text-to-text) e incluye una torre de vision y un modulo MTP (multi-token prediction). El autor excluye explicitamente de la cuantizacion las capas de embedding, la cabeza de salida, dos proyecciones de atencion lineal (`linear_attn.in_proj_a` e `in_proj_b`), la torre de vision y el MTP, lo que sugiere que el modelo base incorpora atencion lineal hibrida ademas de atencion estandar.

La cuantizacion se aplica a todas las capas lineales restantes con AMD Quark 0.12.post1, usando la especificacion `OCP_MXFP6E3M2Spec` con `ch_axis=-1` y `is_dynamic=False`, y exportando a safetensors. El metodo es round-to-nearest puro, sin datos de calibracion ni ajuste fino posterior, por lo que las perdidas de precision son las tipicas de una cuantizacion RTN de linea base. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text); la torre de vision se mantiene sin cuantizar.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, con un 85,9 % en la evaluacion 5-shot realizada por el autor.
- Prediccion multi-token mediante el modulo MTP del modelo base (no cuantizado).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue en hardware AMD MI350X / MI355X con vLLM: el checkpoint esta disenado para aprovechar el kernel nativo MXFP6 W6A16 de gfx950, reduciendo el uso de memoria a unos 11 GB frente a 19 GB en bf16 y mejorando la latencia de decodificacion (1,17x a 1,38x segun el benchmark del autor).
- Evaluacion de kernels de cuantizacion en ROCm: sirve como referencia para comparar la ruta nativa del PR #73006 frente a la ruta de emulacion, que descomprime los pesos a bf16 en cada llamada y decodifica a unos 8 tok/s con concurrencia 1.
- Servicio de inferencia multimodal ligero: al mantener la torre de vision sin cuantizar, puede usarse para tareas de image-text-to-text en entornos con presupuesto de VRAM ajustado.
- Razonamiento aritmetico en produccion: con un 85,9 % en GSM8K 5-shot, es adecuado para asistentes de calculo, validacion de operaciones y tareas educativas donde la precision aritmetica es critica.
- Investigacion en cuantizacion de precisión reducida: permite reproducir el pipeline completo con Quark 0.12.post1 y comparar variantes E3M2 y E2M3 (esta ultima con 86,1 % en GSM8K) sobre el mismo modelo base.
- Chat conversacional con contexto moderado: el ejemplo oficial limita `--max-model-len` a 4096 y desactiva imagen y video (`--limit-mm-per-prompt '{"image":0,"video":0}'`), configuracion valida para asistentes de texto en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Resultados publicados por el autor. GSM8K con `evaluate_gsm8k_offline` de vLLM (5-shot, 1319 preguntas, temperatura 0, 256 tokens maximos), una sola ejecucion por configuracion, en una MI350X con vLLM y el PR #73006.

| Modelo | GSM8K |
|---|---|
| bf16 Qwen/Qwen3.5-9B | 86,6 % |
| Este checkpoint (MXFP6 E3M2) | 85,9 % |
| Variante MXFP6 E2M3 | 86,1 % |

Latencia con `vllm bench latency` (512 tokens de entrada, 256 de salida, 10 iteraciones):

| Tamano de batch | Latencia bf16 | Latencia este checkpoint | Aceleracion |
|---|---|---|---|
| 1 | 1,056 s | 0,900 s | 1,17x |
| 8 | 1,529 s | 1,107 s | 1,38x |
| 32 | 1,883 s | 1,558 s | 1,21x |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 11 GB de pesos en MXFP6, frente a unos 19 GB en bf16. A esto hay que sumar la cache KV y el overhead de vLLM, por lo que en la practica se necesitan mas de 11 GB.
- GPU objetivo: AMD Instinct MI350X y MI355X (gfx950), donde esta disponible el kernel nativo MXFP6 W6A16.
- En gfx950 sin el PR #73006, vLLM carga el checkpoint por la ruta de emulacion, que descomprime los pesos a bf16 en cada llamada y decodifica a unos 8 tok/s con concurrencia 1.
- GPU consumer: no se documenta soporte en tarjetas consumer (RTX 4090, etc.) ni en ROCm consumer. El autor solo valida gfx950.
- Opciones de despliegue: vLLM (con el PR #73006 para rendimiento nativo); el checkpoint se distribuye en safetensors y usa `library_name: transformers`, pero no se documenta un flujo de llama.cpp, Ollama o TGI.
- Comando de servicio recomendado: `vllm serve <repo> --max-model-len 4096 --limit-mm-per-prompt '{"image":0,"video":0}'`.
- Throughput: no se publican cifras de tokens por segundo agregados; solo latencias por batch y el dato de ~8 tok/s en la ruta de emulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (MXFP6 E3M2) | ~7,9 B | no disponible | 85,9 % | Apache-2.0 | Hugging Face, safetensors |
| Qwen/Qwen3.5-9B (bf16) | ~7,9 B | no disponible | 86,6 % | Apache-2.0 | Hugging Face |
| Variante MXFP6 E2M3 (mismo autor) | ~7,9 B | no disponible | 86,1 % | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion RTN sin calibracion: es una linea base simple, no una cuantizacion ajustada; puede haber degradacion en tareas mas alla de GSM8K no evaluadas.
- Perdida de precision medida: 0,7 puntos porcentuales en GSM8K frente a bf16 (85,9 % frente a 86,6 %).
- Dependencia de hardware: el rendimiento nativo requiere gfx950 (MI350X / MI355X) y el PR vllm-project/vllm#73006; sin el, la ruta de emulacion es muy lenta (~8 tok/s a concurrencia 1).
- Soporte limitado fuera de vLLM/ROCm: no se documentan rutas para llama.cpp, Ollama, TGI ni GPU NVIDIA.
- Capacidades multimodales desactivadas en el ejemplo oficial: el comando de servicio desactiva imagen y video, aunque la torre de vision no esta cuantizada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Contexto: no disponible; el ejemplo limita a 4096 tokens, pero no se especifica la ventana nativa del modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la model card; aplican los del modelo base Qwen3.5-9B.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y las condiciones de uso de Qwen.
- Benchmark con una sola ejecucion por configuracion: las cifras de latencia y GSM8K no incluyen intervalos de confianza.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/Koying/Qwen3.5-9B-MXFP6-E3M2-W6A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Variante MXFP6 E2M3: https://huggingface.co/Koying/Qwen3.5-9B-MXFP6-E2M3-W6A16
- PR de vLLM con el kernel MXFP6 W6A16: https://github.com/vllm-project/vllm/pull/73006
- Documentacion de AMD Quark: https://quark.docs.amd.com/
