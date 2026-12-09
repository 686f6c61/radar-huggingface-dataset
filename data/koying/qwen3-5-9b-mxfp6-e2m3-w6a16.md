# Koying/Qwen3.5-9B-MXFP6-E2M3-W6A16

## Resumen

Qwen3.5-9B-MXFP6-E2M3-W6A16 es una cuantizacion del modelo multimodal Qwen/Qwen3.5-9B, desarrollada por el usuario Koying mediante AMD Quark 0.12.post1. El checkpoint aplica cuantizacion de pesos en formato OCP MXFP6 (E2M3) con bloques de 32 elementos y escala E8M0, manteniendo las activaciones en bf16 (esquema W6A16). El objetivo declarado es servir como banco de pruebas para el kernel lineal nativo MXFP6 W6A16 en GPUs AMD gfx950 (MI350X / MI355X) dentro de vLLM.

El modelo base Qwen3.5-9B es un modelo imagen-texto-a-texto de la familia Qwen, con aproximadamente 7.925 millones de parametros reales en safetensors y una torre de vision integrada. Esta cuantizacion reduce el peso del repositorio de unos 19 GB en bf16 a unos 11 GB, lo que facilita su despliegue en memoria de GPU sin renunciar a la precision de forma significativa en tareas de razonamiento matematico.

La relevancia de este checkpoint es fundamentalmente de infraestructura: demuestra que la cuantizacion FP6 con bloques pequenos puede superar en throughput al modelo bf16 en hardware AMD cuando se dispone del kernel adecuado, manteniendo una precision casi identica en GSM8K (86,1 % frente a 86,6 %). No obstante, se trata de una cuantizacion RTN sin calibracion, planteada como linea base y no como una version optimizada para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision y modulo MTP; familia qwen3_5 |
| Parametros totales | 7.925.051.120 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | Pesos OCP MXFP6 E2M3, bloques de 32 elementos con escala E8M0; activaciones bf16 (W6A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen3.5-9B, que combina una torre de vision con un backbone de lenguaje de tipo transformer. La cuantizacion se aplica a todas las capas lineales excepto `embed_tokens`, `lm_head`, `linear_attn.in_proj_a`, `linear_attn.in_proj_b`, la torre de vision y el modulo MTP (multi-token prediction). La presencia de `linear_attn` sugiere componentes de atencion lineal en la arquitectura base, aunque la model card no detalla la composicion completa.

El metodo empleado es round-to-nearest (RTN) sin datos de calibracion, lo que constituye una linea base simple y no una cuantizacion ajustada. No se proporciona informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el uso del formato OCP MXFP6 con escala E8M0 por bloques de 32 elementos, disenado para aprovechar kernels de hardware especificos en GPUs AMD gfx950.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imagenes y texto como entrada.
- Razonamiento matematico: validado en GSM8K con 5-shot y temperatura 0.
- Procesamiento de vision: la torre de vision se mantiene sin cuantizar, preservando la calidad de las representaciones visuales.
- Soporte de decodificacion con multi-token prediction (MTP): el modulo MTP se conserva sin cuantizar.
- Compatibilidad con vLLM y transformers.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de kernels de cuantizacion en hardware AMD: el checkpoint sirve para validar el kernel lineal MXFP6 W6A16 nativo de gfx950 (MI350X / MI355X) en vLLM, comparando throughput y precision frente a bf16.
- Despliegue de inferencia multimodal con menor huella de memoria: al reducir el peso de unos 19 GB a unos 11 GB, permite servir el modelo Qwen3.5-9B en GPUs con menos VRAM manteniendo la torre de vision intacta.
- Razonamiento matematico en produccion: con un 86,1 % en GSM8K, es adecuado para tareas de resolucion de problemas aritmeticos y de varios pasos donde se prioriza el coste por token.
- Servicio de alto throughput en MI350X: con 5202,6 tok/s de salida a concurrencia 32, encaja en escenarios de generacion masiva por lotes.
- Investigacion en cuantizacion FP6: sirve como referencia reproducible (script de Quark incluido) para estudiar el impacto de RTN sin calibracion en modelos multimodales.
- Pruebas de regresion de precision: util para medir la degradacion de calidad de una cuantizacion frente al modelo bf16 en tareas estandarizadas como GSM8K.
- Prototipado de pipelines image-text-to-text: permite experimentar con entradas de imagen y texto en entornos con restricciones de memoria.

## Benchmarks y rendimiento

Resultados medidos en una MI350X con vLLM incluyendo el PR #73006, una sola ejecucion por configuracion, mismo build y tipo de nodo para bf16 y MXFP6.

| Benchmark | bf16 Qwen3.5-9B | Este checkpoint |
|---|---|---|
| GSM8K (5-shot, 1319 preguntas, temp. 0, 256 max tokens) | 86,6 % | 86,1 % |

Throughput con `vllm bench serve`, prompts aleatorios de 512 tokens de entrada y 256 de salida, `--ignore-eos`:

| Concurrencia | bf16 (tok/s salida) | Este checkpoint (tok/s salida) | Aceleracion |
|---|---|---|---|
| 1 | 241,6 | 284,4 | 1,18x |
| 8 | 1352,6 | 1883,3 | 1,39x |
| 32 | 4291,9 | 5202,6 | 1,21x |

En gfx950, las versiones de vLLM sin el PR #73006 cargan el checkpoint mediante una ruta de emulacion que descomprime cada peso a bf16 en cada llamada, decodificando a unos 8 tok/s con concurrencia 1.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 11 GB para los pesos en MXFP6, mas el coste de activaciones bf16 y cache KV (dependiente de la longitud de contexto).
- GPU objetivo: AMD gfx950, es decir, MI350X y MI355X, con el kernel MXFP6 W6A16 nativo de vLLM (PR #73006).
- En GPUs sin gfx950, vLLM sin el PR recurre a la ruta de emulacion, con decodificacion de unos 8 tok/s a concurrencia 1.
- Cabe en GPU de consumo por tamano de pesos, pero el soporte de kernel MXFP6 esta orientado a hardware AMD gfx950; no se documenta soporte en GPUs consumer.
- Opciones de despliegue: vLLM (`vllm serve <repo> --max-model-len 4096 --limit-mm-per-prompt '{"image":0,"video":0}'`) y transformers.
- Latencia y throughput: 284,4 tok/s a concurrencia 1, 1883,3 tok/s a concurrencia 8 y 5202,6 tok/s a concurrencia 32 en MI350X con el PR aplicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B (bf16) | 7.925.051.120 | no disponible | 86,6 % | Apache-2.0 | Hugging Face (Qwen) |
| Qwen3.5-9B-MXFP6-E2M3-W6A16 (este) | 7.925.051.120 | no disponible | 86,1 % | Apache-2.0 | Hugging Face (Koying) |
| Otras cuantizaciones de Qwen3.5-9B | no disponible | no disponible | no disponible | Apache-2.0 | no disponible |

No se dispone de datos de benchmarks de otras alternativas de cuantizacion del mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion RTN sin calibracion: es una linea base, no una cuantizacion ajustada, por lo que la calidad puede ser inferior a la de metodos con calibracion.
- Precision ligeramente inferior al bf16: 86,1 % frente a 86,6 % en GSM8K (una sola ejecucion, sin intervalos de confianza).
- Dependencia de hardware y software especificos: el rendimiento ventajoso requiere gfx950 y vLLM con el PR #73006; en otras configuraciones la ruta de emulacion degrada gravemente el throughput (unos 8 tok/s).
- Los benchmarks provienen de una unica ejecucion por configuracion, por lo que la variabilidad no esta caracterizada.
- El ejemplo de despliegue limita imagenes y video a 0 (`--limit-mm-per-prompt '{"image":0,"video":0}'`), lo que desactiva de facto la entrada multimodal en ese comando.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no documentado especificamente para este checkpoint; aplica el del modelo base.
- Idiomas soportados: no disponible.
- Uso comercial: permitido bajo Apache-2.0, con las condiciones del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Koying/Qwen3.5-9B-MXFP6-E2M3-W6A16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Documentacion de AMD Quark: https://quark.docs.amd.com/
- PR de vLLM con el kernel MXFP6 W6A16: https://github.com/vllm-project/vllm/pull/73006
