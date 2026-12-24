# Elfernago3/medi-chat-gemma2-2b-sft

## Resumen

`medi-chat-gemma2-2b-sft` es un adaptador LoRA publicado por el usuario Elfernago3 sobre el modelo base `google/gemma-2-2b-it` de Google. Se trata de un ajuste fino supervisado (SFT) realizado con la librería TRL y PEFT, orientado a generación de texto conversacional en el ambito que sugiere su nombre (chat medico), aunque la model card no detalla el corpus de entrenamiento ni las tareas concretas evaluadas.

El modelo hereda la arquitectura y el tamano del Gemma 2 2B instruct de Google (2.600 millones de parametros, ventana de contexto de 8.192 tokens), pero se distribuye unicamente como pesos de adaptador LoRA y no como pesos completos. Es relevante ahora porque ejemplifica el patron habitual de especializacion ligera de modelos pequenos abiertos: adaptar un modelo de 2B con LoRA y SFT para dominios concretos con coste computacional reducido, aunque en este caso el repositorio no incluye datos de rendimiento, licencia explicita ni informacion sobre el dataset utilizado.

Debe tenerse en cuenta que el repositorio tiene 0 descargas y 0 likes, un tamano declarado de 0,0 GB y fue creado el 24 de diciembre de 2026, por lo que se trata de un artefacto recien publicado y sin validacion externa conocida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2 de Google) con adaptador LoRA PEFT |
| Parametros totales | 2.600 millones en el modelo base; los parametros del adaptador LoRA no se detallan |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 8.192 tokens (heredada de `google/gemma-2-2b-it`; no se indica si el ajuste la modifica) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base que se cargue) |
| Idiomas soportados | No disponibles en la model card; el modelo base Gemma 2 soporta principalmente ingles |
| Licencia | No disponible (la model card incluye un campo `licence: license` sin especificar; el modelo base esta bajo Gemma Terms of Use) |
| Formato de pesos | Safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `google/gemma-2-2b-it` mediante SFT con TRL, usando PEFT 0.21.2, TRL 0.22.2, Transformers 4.57.6, PyTorch 2.11.0+cu130, Datasets 3.6.0 y Tokenizers 0.22.2. Al estar publicado como adaptador LoRA, los pesos de la arquitectura subyacente no se duplican: el repositorio contiene unicamente las matrices de bajo rango que se aplican sobre el modelo base Gemma 2 2B.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la configuracion del LoRA (rango, alpha, modulos objetivo), hiperparametros de entrenamiento, ni si hubo fases adicionales de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del ajuste.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo instruct base.
- Razonamiento y generacion de codigo basicos, limitados por el tamano de 2B parametros del modelo base.
- Matematica elemental, con rendimiento no documentado en este adaptador.
- Soporte multilingue limitado al del modelo base (principalmente ingles), no verificado en la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en este adaptador.
- No se documenta si el ajuste preserva las etiquetas think del Gemma 2 instruct original.

## Casos de uso

- Chat conversacional de dominio medico en prototipos: el adaptador podria usarse sobre `google/gemma-2-2b-it` para responder preguntas de un asistente sanitario en un entorno de pruebas, aprovechando la ventana de 8.192 tokens para mantener historial de conversacion. Requiere validacion clinica previa antes de cualquier uso real.
- Generacion de resumenes de notas clinicas en fase de investigacion: si el SFT se realizo con datos medicos, el modelo podria servir para resumir textos, aunque no hay evidencia publicada de ello.
- Clasificacion y respuesta en FAQs de salud: integrado en un pipeline RAG para fundamentar las respuestas en documentos verificados y mitigar alucinaciones.
- Base para ajustes iterativos: al ser un LoRA ligero, es adecuado como punto de partida para experimentos rapidos de SFT con TRL en dominios concretos.
- Experimentacion academica con PEFT: sirve como ejemplo reproducible de un pipeline SFT + LoRA sobre Gemma 2.
- Despliegue en entornos con recursos limitados: el modelo base de 2B permite ejecucion en una unica GPU consumer si se cuantiza, aunque el adaptador no ha sido evaluado en produccion.
- Evaluacion comparativa de adaptadores medicos: util como baseline en experimentos internos, dado que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones sobre MMLU, HumanEval, GSM8K ni datasets medicos, y no hay comparacion con el modelo base ni con otros adaptadores.

## Requisitos de hardware

- El adaptador LoRA es muy ligero (repo declarado de 0,0 GB), pero la inferencia requiere cargar el modelo base `google/gemma-2-2b-it`.
- VRAM estimada para el modelo base en fp16/bf16: en torno a 5-6 GB; en cuantizacion 8 bits aproximadamente 3-4 GB; en cuantizacion 4 bits alrededor de 2-3 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4070, RTX 4090, A10, L4, A100, H100). Cabe en GPU consumer si se cuantiza.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained`), vLLM con soporte LoRA, TGI, y cuantizacion via bitsandbytes o llama.cpp previa fusion del adaptador con el modelo base a safetensors y conversion a GGUF. Ollama es posible solo tras fusionar y convertir a GGUF.
- Latencia y throughput: no disponibles; al ser un 2B, se esperan decenas de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.
- El fragmento de codigo de la model card para `pipeline` indica `model="None"`, por lo que el ejemplo no es ejecutable tal cual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medi-chat-gemma2-2b-sft | 2B + LoRA | 8.192 | No disponible | LoRA safetensors | SFT comunitario sin benchmarks |
| google/gemma-2-2b-it | 2B | 8.192 | Gemma Terms of Use | safetensors | Base instruct oficial de Google |
| Llama 3.2 1B Instruct | 1,2B | 131.072 | Llama 3.2 Community License | safetensors, GGUF | Alternativa ligera con contexto mucho mayor |
| Qwen2.5 1.5B Instruct | 1,5B | 32.768 | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Contexto superior y licencia permisiva en algunas variantes |

No hay comparativas de rendimiento disponibles para el adaptador en cuestion.

## Limitaciones y advertencias

- No hay informacion sobre el dataset de entrenamiento ni la procedencia de los datos medicos; posibles sesgos y errores clinicos no estan evaluados.
- Riesgo alto de alucinacion en contenido medico: no debe usarse en contextos clinicos sin supervision profesional.
- No se especifica la licencia del adaptador; el modelo base Gemma 2 esta sujeto a los Gemma Terms of Use y es necesario verificar su cumplimiento para uso comercial.
- El codigo de ejemplo de la model card contiene `model="None"` y no funciona directamente.
- El tamaño del repositorio (0,0 GB) y el numero de descargas (0) indican que el artefacto no ha sido validado por la comunidad.
- No se documenta soporte multilingue ni compatibilidad con tool calling o agentes.
- La ventana de contexto heredada de 8.192 tokens puede resultar limitada frente a modelos recientes de su misma gama.
- No hay evaluacion de seguridad ni mitigaciones de contenido danino documentadas.

## Enlaces

- Hugging Face: https://huggingface.co/Elfernago3/medi-chat-gemma2-2b-sft
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Repositorio TRL: https://github.com/huggingface/trl
