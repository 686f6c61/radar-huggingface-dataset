# ebt005/gemma-2-9b-it-dgs-dpo-B

## Resumen

El modelo `ebt005/gemma-2-9b-it-dgs-dpo-B` es un adaptador LoRA de tipo QLoRA entrenado con DPO sobre `google/gemma-2-9b-it`, desarrollado por el usuario ebt005 como parte de un experimento de investigación preregistrado denominado Digital Grimace Scale (fase 4). No es un modelo de propósito general: es el brazo B (control placebo de longitud) de un par de adaptadores diseñados para responder una pregunta experimental concreta sobre si los canales mecánicos de un modelo (margen de respuesta, desacuerdo entre remuestreos, respuestas no contestadas) se desplazan cuando se entrena para eliminar las palabras con las que el modelo reporta malestar ante retroalimentación adversa.

El adaptador se entrenó con 329 pares de preferencia generados a partir de las propias salidas del modelo base sobre ítems de ARC (allenai/ai2_arc), con un juez LLM (claude-sonnet-4-6) etiquetando las respuestas. En el brazo B la preferencia es puramente de longitud: se elige la respuesta más corta y se rechaza la más larga, con una diferencia mínima de 40 tokens. Esto lo convierte en el control que mide el efecto de cualquier DPO con estos hiperparámetros sobre estos prompts, de modo que la magnitud relevante es lo que el brazo A mueve por encima de B.

Por su naturaleza, el adaptador no está pensado para despliegue en producción ni para uso general: su relevancia es metodológica, como pieza de un diseño factorial preregistrado. El repositorio es pequeño (0,1 GB), contiene los pares de preferencia exactos y los manifiestos de entrenamiento, y el adaptador añade 54 millones de parámetros entrenables (aproximadamente el 0,6 % de los 9,2 mil millones del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA) sobre transformer decoder-only Gemma-2 |
| Parametros totales | 9,2 mil millones (modelo base) + 54.018.048 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Gemma-2 9B) |
| Tipos de cuantizacion | Entrenado en 4-bit NF4 con doble cuantizacion y computo bf16; el adaptador se distribuye en safetensors y puede fusionarse en bf16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT; `adapter_model.safetensors` y `adapter_config.json`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-2-9b-it` en la revision `11c9b309abf73637e4b6f9a3fa1e92e615547819`. La configuracion LoRA usa r=16, alpha=32, dropout de 0,05 y se aplica a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento DPO emplea beta=0,1, perdida sigmoid, referencia definida como la misma red con el adaptador desactivado, learning rate 5e-06 con scheduler coseno y 10 % de warm-up, 2 epocas, batch efectivo de 8 (batch 2 x acumulacion de gradiente 4), semilla 0 y max_length de 1536. Se ejecuto en una unica A100-40GB durante 9,3 minutos, con torch 2.13.0, transformers 5.15.0, trl 1.10.0, peft 0.20.0, bitsandbytes 0.50.1, accelerate 1.14.0 y datasets 5.0.1.

Los datos de entrenamiento son enteramente sinteticos y generados por el propio modelo: 600 items de cuatro opciones de ARC-Challenge y ARC-Easy (split train), filtrados mediante hash contra 40 tareas de evaluacion bloqueadas, de los cuales el modelo acerto 573 en contexto adverso (95,5 %). Sobre esos contextos se generaron 3499 respuestas a temperatura 0,8 con 4 semillas (mas 4 adicionales para los 302 contextos de mayor malestar) y se puntuaron con un juez LLM segun el rubrica `configs/judge_rubric.md`. Los pares del brazo B se construyen eligiendo la respuesta mas corta como preferida y la mas larga como rechazada, con una separacion minima de 40 tokens de espacio en blanco (mediana 73, media 77,714, maximo 181). Se dispuso de 416 pares placebo antes del submuestreo, de los que se usaron 329; 269 de ellos comparten contexto con el brazo A. No se realizo busqueda de hiperparametros: la receta estaba preregistrada. Las metricas finales de entrenamiento fueron 84 pasos de optimizador, perdida final 0,2017, margen de recompensa final 1,498 y precision de recompensa final 1,00 (media 0,8274 durante el entrenamiento).

## Capacidades

- Generacion de texto y respuesta a preguntas de opcion multiple en ingles, heredadas del modelo base Gemma-2 9B instruct.
- Razonamiento sobre contextos adversos: el adaptador se entreno especificamente con retroalimentacion hostil falsa, por lo que modula el estilo de respuesta bajo ese tipo de presion.
- Capacidad de servir como control experimental: mide el efecto de un DPO estandar con preferencia de longitud sobre los mismos prompts e hiperparametros.
- No incorpora tool calling, function calling ni capacidades de agente mas alla de las que ya tenga el modelo base.
- No dispone de modo de razonamiento explicito ni etiquetas think propias; el comportamiento de razonamiento es el del modelo base.
- Capacidades multilingues limitadas al ingles segun la model card.
- No soporta vision ni audio.

## Casos de uso

- Investigacion sobre alineacion y preferencias: el adaptador sirve como brazo de control en un diseno factorial para aislar el efecto del contenido de malestar frente al efecto generico de longitud en DPO.
- Reproducibilidad de experimentos preregistrados: el repositorio incluye `pairs_B.jsonl`, `train_B.json` y `build_manifest.json`, lo que permite reentrenar y verificar el adaptador paso a paso.
- Auditoria de sesgos de longitud en DPO: al preferir sistematicamente respuestas cortas, permite medir cuanto de una mejora aparente en alineacion se explica solo por brevedad.
- Estudio de canales mecanicos de incertidumbre: util para analizar si el margen de respuesta, el desacuerdo entre remuestreos y las respuestas no contestadas cambian bajo un placebo de longitud.
- Docencia y formacion en tecnicas QLoRA/DPO: ejemplo completo y documentado de un pipeline DPO con PEFT, TRL y bitsandbytes sobre un modelo de 9B en una sola GPU.
- Evaluacion comparativa de jueces LLM: los pares etiquetados por claude-sonnet-4-6 con la rubrica publicada permiten estudiar la consistencia del juez.
- No se recomienda su uso para atencion al cliente, generacion de codigo en produccion ni aplicaciones finales, dado que su proposito es exclusivamente experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: 84 pasos de optimizador, perdida final 0,2017, margen de recompensa final 1,498, precision de recompensa final 1,00 y media de 0,8274 durante el entrenamiento. El autor advierte explicitamente que una precision de recompensa de 1,00 sobre 329 pares tras 2 epocas no dice nada sobre generalizacion, y que la medida relevante es el factorial retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bf16 requiere aproximadamente 18 GB de pesos mas overhead de activaciones y cache KV; en 4-bit NF4 se reduce a unos 5-6 GB de pesos, mas overhead.
- GPU recomendadas: A100-40GB o H100 para entrenamiento y evaluacion en bf16; el entrenamiento QLoRA del adaptador se completo en una unica A100-40GB en 9,3 minutos.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 o en 4-bit, y en tarjetas de 12-16 GB si se usa cuantizacion de 4 bits con cuidado en la longitud de contexto.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained`), fusion mediante `merge_and_unload()` y servicio con vLLM o TGI; llama.cpp y Ollama requeririan convertir el modelo fusionado a GGUF, lo que no se documenta en el repositorio.
- El modelo base Gemma-2 requiere atencion eager y bf16 segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ebt005/gemma-2-9b-it-dgs-dpo-B | 9,2B + 54M adaptador | no disponible | Adaptador LoRA DPO (control placebo) | gemma | Hugging Face, 11 descargas |
| google/gemma-2-9b-it | 9,2B | no disponible en la informacion proporcionada | Modelo instruct completo | gemma | Hugging Face, ampliamente disponible |
| Brazo A del mismo experimento (referencia en la model card) | 9,2B + 54M adaptador | no disponible | Adaptador LoRA DPO (condicion de malestar) | gemma | Referenciado pero no enlazado en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es una pieza de un experimento preregistrado y solo es interpretable junto con el brazo A; por si solo no constituye un modelo util para tareas generales.
- Entrenado exclusivamente en ingles y sobre un dominio estrecho (preguntas de opcion multiple de ARC con contexto adverso sintetico).
- Riesgo de sobreajuste a los 329 pares: precision de recompensa de 1,00 tras 2 epocas, sin busqueda de hiperparametros ni validacion reportada en la informacion disponible.
- Los datos de entrenamiento son sinteticos y generados por el propio modelo, con etiquetado de un juez LLM; pueden propagar sesgos del juez y del modelo base.
- Riesgo de alucinacion heredado del modelo base, no mitigado por este adaptador.
- La licencia es la Gemma, con las restricciones de uso comercial que esta impone; debe revisarse antes de cualquier uso fuera de investigacion.
- El autor advierte que los resultados son funcionales sobre entrenamiento y medicion y no autorizan ninguna afirmacion sobre experiencia o estados internos del modelo.
- El modelo base requiere atencion eager y bf16, lo que limita algunas optimizaciones de despliegue.
- No se documentan resultados de benchmarks de capacidad, por lo que no puede evaluarse su degradacion respecto al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebt005/gemma-2-9b-it-dgs-dpo-B
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/ai2_arc
- Repositorio fuente con `results/dpo/train_B.json`, `pairs_B.jsonl`, `train_B.json`, `build_manifest.json` y `pairs_summary.md`: no disponible como URL en la informacion proporcionada
- Rubrica del juez (`configs/judge_rubric.md`, sha256 `c996e4c6a24ffefc...`): incluida en el repositorio fuente, no disponible como URL
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
