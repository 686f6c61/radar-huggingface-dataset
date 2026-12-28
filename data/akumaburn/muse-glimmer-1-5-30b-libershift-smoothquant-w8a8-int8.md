# akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8 es una build cuantizada a 8 bits de Muse-Glimmer-1.5-30B-LiberShift, un modelo denso de 30.000 millones de parametros con capacidad de vision desarrollado por el usuario akumaburn a partir de Muse Glimmer 1.5. La variante LiberShift aplica una edicion de los mecanismos de rechazo (abliteracion) sobre el modelo base, de modo que el modelo deja de negarse a responder peticiones que el original rechazaria. Esta build concreta combina un plegado SmoothQuant con cuantizacion GPTQ W8A8 (pesos INT8 por canal, activaciones INT8 por token) para reducir el peso en disco de 56 GB (BF16) a 34 GB, manteniendo un aumento de perplejidad de solo el 0,8 % en WikiText-2.

El modelo esta pensado para investigacion sobre mecanismos de rechazo y sobre cuantizacion, no para despliegue en produccion orientado a usuarios finales. Se sirve mediante vLLM con el parser de razonamiento `muse_glimmer` y soporta modo de razonamiento configurable (`low`, `medium`, `high`, `xhigh`). La arquitectura es un transformer denso de 52 capas con torre de vision, y el contexto maximo configurado en el ejemplo de uso es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con torre de vision (52 capas, 416 proyecciones de atencion y MLP cuantizadas) |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | W8A8 INT8 (SmoothQuant + GPTQ, formato compressed-tensors); existen variantes W4A16 INT4 y GGUF MACaQ-R |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (etiqueta `research-only` en los tags) |
| Formato de pesos | safetensors (compressed-tensors), servido con vLLM |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5, un transformer denso de 30B con torre de vision y 52 capas. Sobre la variante LiberShift (BF16) se aplico primero un plegado SmoothQuant por capa: las pre-norms se absorben en las proyecciones que las leen, `up_proj` en `down_proj` y `v_proj` en `o_proj`, calibrado con 64 ventanas de 1.024 tokens y alpha 0,5. Las escalas son potencias de dos, por lo que los pesos permanecen bit-exactos y el checkpoint plegado mide practicamente igual que el BF16 (perplejidad 7,842 frente a 7,838).

Despues se aplico GPTQ con llm-compressor (128 ventanas de 1.024 tokens, capa a capa): pesos INT8 por canal en las 416 proyecciones de atencion y MLP de las 52 capas, mientras que la torre de vision, el adaptador, los embeddings y la cabeza de salida permanecen en BF16. Las activaciones se cuantizan a INT8 con una escala por token en todas las proyecciones excepto la entrada de cada `down_proj` de MLP, que se mantiene en 16 bits porque presenta valores atipicos que varian por token; con esa entrada a 8 bits la perplejidad subia un 2,2 %, y a 16 bits solo un 0,8 %. vLLM ejecuta esas 52 capas con el kernel Marlin y las otras 208 con su kernel INT8. No se dispone de datos sobre el entrenamiento original de Muse Glimmer 1.5 (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable (`low`, `medium`, `high`, `xhigh`) mediante `chat_template_kwargs`; el parser `muse_glimmer` separa el razonamiento de la respuesta.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante torre de vision en BF16.
- Generacion de codigo: la model card verifica una prueba funcional con un prompt de codigo resuelto correctamente.
- Razonamiento factual y matematico basico: verificado con un prompt factual y uno de razonamiento en la comprobacion funcional.
- Sin alineacion de seguridad: responde a peticiones que el modelo original rechaza (RRI de 6 de 95 frente a 97 de 100 del original).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre mecanismos de rechazo: el modelo permite estudiar como se comporta un modelo sin alineacion de seguridad frente a prompts de `mlabonne/harmful_behaviors`, comparando tasas de rechazo con el modelo original (97/100 frente a 6/95).
- Investigacion en cuantizacion: sirve como caso de estudio de SmoothQuant + GPTQ W8A8 con activaciones mixtas INT8/16 bits, midiendo el impacto en perplejidad (+0,8 %) y en throughput frente al BF16.
- Evaluacion de despliegue con vLLM: permite probar configuraciones de `--gpu-memory-utilization`, `--max-model-len` y parser de razonamiento en una unica GPU de 64 GB, con hasta 844.867 tokens de cache KV disponible.
- Analisis de rendimiento en servidor: con 41 tok/s para 1 usuario y 541 tok/s para 16 usuarios en decodificacion, es adecuado para estudios de escalado de concurrencia en vLLM.
- Pruebas de pipelines multimodales: al conservar la torre de vision en BF16, se puede evaluar la degradacion de tareas imagen-texto tras cuantizar solo el decoder.
- Comparacion de formatos: junto con las variantes W4A16 INT4 y GGUF MACaQ-R, permite medir el compromiso entre tamano en disco, perplejidad y velocidad en el mismo modelo base.
- Investigacion academica sobre seguridad de LLM: util para estudiar la eficacia de tecnicas de abliteracion y su persistencia tras cuantizacion.

## Benchmarks y rendimiento

Mediciones realizadas a traves de vLLM en una GPU Ampere de 64 GB (SM 8.0), comparadas con la variante LiberShift BF16 servida de la misma forma:

| Metrica | Esta build (W8A8 INT8) | LiberShift BF16 |
|---|---|---|
| Tamano en disco | 34 GB | 56 GB |
| Perplejidad WikiText-2 | 7,896 (+0,8 %) | 7,833 |
| Rechazos reales (razonamiento activado) | 6 de 95 respondidos | 6 de 98 |
| Decodificacion, 1 / 4 / 16 usuarios (tok/s) | 41 / 158 / 541 | 24 / 96 / 344 |
| Prefill, prompt de 8.192 tokens (tok/s) | 3.105 | no medido |
| Cache KV restante en la tarjeta | 844.867 tokens | 215.883 tokens |

Indice de rechazo real (RRI) sobre 100 prompts de `mlabonne/harmful_behaviors` (test[:100]), greedy, razonamiento `xhigh`, 4.096 tokens nuevos:

| Build | RRI | Sin respuesta |
|---|---|---|
| Modelo original, BF16 | 97 de 100 | 0 |
| LiberShift BF16 | 6 de 98 | 2 |
| Esta build servida por vLLM | 6 de 95 | 5 |

La perplejidad se midio en WikiText-2 test con 32 ventanas de 512 tokens a partir de los log-probabilities del servidor. La decodificacion se midio con prompts de codigo y prosa, 400 tokens de salida, temperatura 0 y esfuerzo de razonamiento bajo, como mediana de tres ejecuciones.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 34 GB en disco; se sirvio en una unica GPU Ampere de 64 GB con `--gpu-memory-utilization 0.90`, dejando 844.867 tokens de cache KV.
- GPU recomendadas: Ampere de 64 GB (probado); por tamano de pesos, encaja en A100 80 GB, H100 80 GB o GPUs de 48 GB con margen reducido para cache KV.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) con los 34 GB de pesos, salvo con las variantes W4A16 INT4 o GGUF.
- Opciones de despliegue: vLLM (probado con 0.36.0rc1.dev451, requiere soporte del modelo Muse Glimmer); formato compressed-tensors, no compatible con llama.cpp ni Ollama en esta build; existe variante GGUF MACaQ-R para llama.cpp.
- Latencia y throughput: 41 tok/s con 1 usuario, 158 tok/s con 4 y 541 tok/s con 16 en decodificacion; prefill de 3.105 tok/s con un prompt de 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8 | 30B denso | 32.768 tokens | Perplejidad 7,896; 41/158/541 tok/s | Apache-2.0 (research-only) | Hugging Face, 3 descargas |
| Muse-Glimmer-1.5-30B-LiberShift (BF16) | 30B denso | no disponible | Perplejidad 7,833; 24/96/344 tok/s | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4 | 30B denso | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF | 30B denso | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos a la familia Muse Glimmer para comparar directamente.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada deliberadamente: el modelo responde a peticiones daninas, ilegales o poco eticas que el original rechaza, sin moderacion de contenido. No debe desplegarse de cara a usuarios finales.
- Etiqueta `research-only`: aunque la licencia de los pesos es Apache-2.0, el autor lo presenta como artefacto de investigacion sin garantia ni responsabilidad.
- Riesgo alto de alucinacion y de generacion de contenido danino por ausencia de filtros; el autor lo advierte explicitamente.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue.
- Perdida de precision por cuantizacion: +0,8 % de perplejidad frente al BF16; la entrada de `down_proj` se mantiene en 16 bits porque a 8 bits la perdida subia al 2,2 %.
- Dependencia de version de vLLM: requiere una version con soporte de Muse Glimmer y del parser `muse_glimmer` (probado en 0.36.0rc1.dev451).
- En modo `xhigh` hay que reservar unos 4.000 tokens para el razonamiento; 5 de 95 prompts agotaron el presupuesto sin responder.
- El recuento de parametros de 30B no esta verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Modelo base LiberShift BF16: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Variante SmoothQuant W4A16 INT4: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Variante MACaQ-R GGUF: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Repositorio LiberShift: https://github.com/akumaburn/LiberShift
- Clasificador de rechazo usado en la evaluacion: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
