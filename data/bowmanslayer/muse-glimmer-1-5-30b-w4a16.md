# bowmanslayer/Muse-Glimmer-1.5-30B-W4A16

## Resumen

Muse-Glimmer-1.5-30B-W4A16 es una cuantizacion de 4 bits generada con AutoRound (formato GPTQ, esquema W4A16 con grupos de 128 y cuantizacion simetrica) del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario bowmanslayer. El modelo base es multimodal: la cuantizacion preserva en BF16 el codificador de vision, el adaptador y la proyeccion, ademas de los embeddings y la cabeza de salida, de modo que solo se cuantizan las 416 capas lineales del modelo de lenguaje.

El objetivo de esta ficha es ofrecer una version reducida en memoria del modelo de 30.000 millones de parametros para servir en GPUs con menos VRAM, manteniendo las capacidades de vision, tool calling y modo de razonamiento. La model card reporta una velocidad de decodificacion de 70,87 tok/s en una NVIDIA RTX PRO 6000 Blackwell, 2,80 veces superior a la version BF16 (25,35 tok/s), con una ventana de contexto configurable de hasta 65.536 tokens en vLLM.

Su relevancia practica radica en que permite desplegar un modelo multimodal de 30B con soporte de agentes y razonamiento en una unica GPU profesional de gama alta, a costa de la perdida de precision propia de una cuantizacion de 4 bits en los pesos de las capas lineales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer multimodal con torre de vision y adaptador; detalles internos no disponibles) |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens (configuracion de ejemplo en vLLM); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | W4A16 (W4G128, sym=True, desc_act=False) para 416 capas lineales del LM; BF16 para vision, embed_tokens y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (quant_method gptq) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo multimodal que combina un modelo de lenguaje de 30B parametros con una torre de vision y un adaptador/proyeccion (305 capas lineales de vision, 809 tensores de vision en total). La model card de la cuantizacion no detalla la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO, por lo que esos datos figuran como no disponibles.

La cuantizacion se realizo con AutoRound en configuracion W4A16 (pesos de 4 bits, activaciones de 16 bits), con grupos de 128, simetrica y sin desc_act. Se calibró con NeelNanda/pile-10k, muestras de 256x2048, batch size 4, 200 iteraciones y semilla 42. Se cuantizaron 416 capas lineales del LM (tensores qweight/scales/qzeros) y se mantuvieron en BF16 lm_head, embed_tokens y todos los tensores de la torre de vision, adaptador y proyeccion. La model card indica que los 809 tensores de vision son byte a byte identicos a los de BF16.

El despliegue requiere transformers>=5.27 y una version de vLLM con soporte para la arquitectura muse_glimmer y sus parsers de tool calling y razonamiento. En GPUs Blackwell (sm_120) con driver 580.82.07 puede ser necesario definir VLLM_DISABLED_KERNELS=MarlinLinearKernel si gptq_marlin_repack falla con cudaErrorUnsupportedPtxVersion, para que vLLM seleccione HummingLinearKernel.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento (la model card menciona etiquetas think y una comprobacion no_think_leak).
- Aritmetica basica: la prueba smoke reporta infer_arith=1591.
- Tool calling y function calling con parser dedicado muse_glimmer; la evaluacion BFCL v3 sobre 600 items en BF16 reporta 91,00 % de exito de llamada y 67,33 % de abstencion (32,67 % de sobrellamada).
- Capacidad de abstenerse de llamar a herramientas cuando no procede (comprobacion tool_abstain).
- Razonamiento multi-paso y uso en agentes, segun el soporte de parsers de razonamiento y tool choice automatico en vLLM.
- Vision: la prueba smoke reporta la descripcion "left: red. right: blue." sobre una imagen con dos regiones de color.
- Rechazo de peticiones inseguras (comprobacion safety_refusal=true).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas o imagenes adjuntas junto con texto y mantener conversaciones multi-turno con una ventana de hasta 65.536 tokens, gracias a la torre de vision preservada en BF16 y al contexto largo configurado en vLLM.
- Agentes con herramientas en produccion: con tool calling nativo y parser muse_glimmer, puede integrarse en flujos de automatizacion que consultan APIs, bases de datos o sistemas internos, con la opcion de abstenerse cuando la herramienta no es necesaria.
- Asistentes de razonamiento con modo de pensamiento: util para tareas de analisis, planificacion o resolucion de problemas donde se requiere una cadena de razonamiento antes de la respuesta final, controlable mediante las etiquetas think.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de capturas de pantalla, diagramas o figuras combinada con preguntas en texto, aprovechando la preservacion de la precision del codificador de vision.
- Generacion de codigo asistida en pipelines de desarrollo: el modelo puede integrarse en herramientas de autocompletado o revision con llamadas a funciones para ejecutar tests o consultar documentacion.
- Despliegue en una unica GPU profesional: al ocupar aproximadamente 22,3 GB en el repositorio, es adecuado para entornos con una sola GPU de gama alta (por ejemplo, RTX PRO 6000 Blackwell) donde la version BF16 no cabria con margen para el contexto largo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la perdida de calidad de W4A16 frente a BF16 en tareas de tool calling y QA factual (SimpleQA), con los datos reportados por el autor.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a pruebas smoke y evaluaciones parciales; no hay resultados publicados de MMLU, HumanEval o GSM8K.

| Metrica | W4A16 | BF16 |
|---|---|---|
| Smoke checks | 6/6 PASS (load, infer_arith=1591, tool_call, tool_abstain, no_think_leak, vision, safety_refusal) | 6/6 PASS |
| Decodificacion single-stream | 70,87 tok/s | 25,35 tok/s |
| TTFT | 0,062 s | no disponible |
| BFCL v3 (600 items) | no disponible | 91,00 % call success; 67,33 % abstain; 32,67 % over-call |
| SimpleQA (400 items) | no disponible | 12,25 % correct; 79,50 % incorrect; 8,25 % not attempted |

Hardware de la medicion: NVIDIA RTX PRO 6000 Blackwell (Colab G4), con HummingLinearKernel en W4A16.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 22,3 GB en safetensors W4A16; con overhead de activaciones, KV cache y contexto de 65.536 tokens, se recomienda una GPU con al menos 48 GB para aprovechar el contexto maximo configurado en el ejemplo de vLLM (gpu-memory-utilization 0.90).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (hardware de las pruebas reportadas); GPUs profesionales con 48 GB o mas (A6000, L40S, A100 80GB, H100) para contexto largo.
- Cabe en GPU consumer: no hay datos de pruebas en GPUs consumer; por el tamano del repositorio (22,3 GB) no cabe en GPUs de 24 GB con contexto largo, y solo seria viable en modelos de 32 GB o mas con contexto reducido.
- Opciones de despliegue: vLLM con transformers>=5.27 y soporte muse_glimmer (comando de ejemplo en la model card); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70,87 tok/s de decodificacion single-stream con TTFT de 0,062 s en W4A16 sobre RTX PRO 6000 Blackwell; 25,35 tok/s en BF16. No hay datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-W4A16 (esta ficha) | 30B (no verificado) | hasta 65.536 en configuracion vLLM | safetensors GPTQ W4A16 | Apache-2.0 | Hugging Face, 1 descarga |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B (no verificado) | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Alternativas de 30B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni especificaciones de otras alternativas en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a esta cuantizacion.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce perdida de precision en los pesos de las 416 capas lineales del LM; no hay evaluaciones de calidad del modelo cuantizado en BFCL o SimpleQA (solo del BF16), por lo que el impacto real en tareas complejas no esta cuantificado.
- SimpleQA en BF16 reporta solo 12,25 % de respuestas correctas y 79,50 % incorrectas, lo que indica un riesgo alto de alucinacion en preguntas factuales; no debe usarse como fuente de verdad sin verificacion.
- BFCL v3 en BF16 muestra un 32,67 % de sobrellamada de herramientas, lo que puede provocar llamadas innecesarias en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni calidad multilingue.
- El modelo tiene 1 descarga y 0 likes, y la fecha de creacion indicada es 2026-12-20; el alcance del recuento de parametros no esta verificado.
- El despliegue exige transformers>=5.27 y una version de vLLM con soporte muse_glimmer; en Blackwell puede requerir la variable VLLM_DISABLED_KERNELS=MarlinLinearKernel.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la model card del modelo base para condiciones adicionales no reflejadas aqui.
- El contexto maximo de 65.536 tokens es la configuracion de ejemplo en vLLM; el contexto nativo del modelo base no esta confirmado.

## Enlaces

- Hugging Face (cuantizacion): https://huggingface.co/bowmanslayer/Muse-Glimmer-1.5-30B-W4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
