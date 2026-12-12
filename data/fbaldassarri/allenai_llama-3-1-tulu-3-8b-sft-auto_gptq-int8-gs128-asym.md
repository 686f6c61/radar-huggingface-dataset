# fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs128-asym

## Resumen

Este repositorio contiene una version cuantizada a INT8 del modelo `allenai/Llama-3.1-Tulu-3-8B-SFT`, publicado por el usuario fbaldassarri. Se trata de un artefacto de cuantizacion, no de un modelo entrenado desde cero: parte del checkpoint SFT de la familia Tulu 3 de AI2 (Allen Institute for AI), construido sobre la arquitectura Llama 3.1 de 8B parametros y afinado para seguir instrucciones y mantener conversaciones. El resultado es un checkpoint de pesos cuantizados en 8 bits con grupo de 128 y esquema asimetrico, generado con la herramienta Intel AutoRound en su version 0.16.1.

El interes practico del artefacto es que reduce el peso en disco del modelo base (el repositorio ocupa 11,4 GB) y esta pensado explicitamente para inferencia en hardware Intel: CPU, iGPU Arc mediante intel-extension-for-pytorch y NPU (AI Boost en la serie Core Ultra) mediante OpenVINO. Para desarrolladores que despliegan en equipos sin GPU dedicada, esta es la via directa para ejecutar un Tulu 3 8B sin renunciar al formato de pesos de transformers.

Conviene subrayar que el autor no publica resultados de evaluacion del modelo cuantizado frente al original, y que la model card incluye telemetria de perdida de reconstruccion por bloque con valores a cero, lo que limita el juicio sobre la fidelidad de la cuantizacion. El modelo hereda la licencia Llama 3.1 y esta declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Llama 3.1), decoder-only |
| Parametros totales | 2.865.238.016 segun safetensors del repo cuantizado (el modelo base Tulu 3 8B declara 8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B soporta 128.000 tokens) |
| Tipos de cuantizacion | INT8, group size 128, asimetrica (sym=false), WoQ con algoritmo GPTQ via AutoGPTQ/AutoRound |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors con configuracion de cuantizacion auto_gptq; compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only con atencion causal, normalizacion RMSNorm y activaciones SwiGLU, sobre el que AI2 aplico un proceso de ajuste supervisado (SFT) para producir Tulu 3 8B SFT. La model card de este repositorio no detalla la composicion del dataset de SFT ni el numero de tokens empleados; esa informacion corresponde al modelo base y no se reproduce aqui.

La innovacion tecnica de este artefacto es exclusivamente la cuantizacion. Se aplico Intel AutoRound 0.16.1 con calibracion en CPU sobre 128 muestras, secuencia de 512 tokens, batch de 4 y 200 iteraciones de ajuste SignSGD, partiendo de pesos en bfloat16. El proceso completo duro 24.201,3 segundos (unas 403 minutos). La telemetria por bloque registra un factor de mejora medio de 1,37x y maximo de 1,56x en el bloque 31, aunque los valores absolutos de perdida inicial y final aparecen como 0.00000 en todos los bloques, lo que impide verificar la calidad real de la reconstruccion. El autor documenta una receta de replicacion completa mediante el pipeline `auto-round-pipeline` y un script standalone con la llamada exacta a `AutoRound`.

## Capacidades

- Generacion de texto conversacional: el checkpoint es de tipo instruct/chat y debe usarse con su plantilla de chat integrada, no con prompts de texto plano.
- Seguimiento de instrucciones: heredado del ajuste SFT de Tulu 3 sobre Llama 3.1.
- Razonamiento y respuesta multi-turno: soportado por la plantilla de chat y el formato de mensajes rol/contenido.
- Tool calling y function calling: no disponible en la informacion proporcionada para este artefacto.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language` del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible; no se declaran.
- Inferencia en hardware Intel: CPU, iGPU Arc (via intel-extension-for-pytorch) y NPU AI Boost en Core Ultra (via OpenVINO).

## Casos de uso

- Asistente conversacional en equipos de sobremesa sin GPU dedicada: al estar cuantizado a INT8 y orientado a CPU Intel, permite ejecutar un 8B instruct localmente con un consumo de memoria muy inferior al del checkpoint en bfloat16, usando la plantilla de chat del tokenizer.
- Despliegue en portatiles con NPU Intel Core Ultra: la ruta OpenVINO permite descargar la inferencia del asistente a la NPU, liberando CPU para el resto de la aplicacion y reduciendo el consumo energetico en sesiones largas.
- Prototipado rapido de aplicaciones de chat en transformers: el repositorio se carga con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"` sin pasos adicionales, lo que facilita integrarlo en notebooks y scripts de evaluacion.
- Generacion de texto por lotes en servidores CPU: para tareas de resumen, reescritura o clasificacion generativa donde no hay GPU disponible, el formato INT8 reduce el ancho de banda de memoria y permite mantener varias instancias en el mismo host.
- Educacion e investigacion sobre cuantizacion: el repositorio documenta la receta exacta de AutoRound (bits, grupo, calibracion, iteraciones) y la telemetria por bloque, por lo que sirve como caso de estudio reproducible para comparar tecnicas WoQ.
- Base para ajuste fino ligero en entornos con recursos limitados: al ocupar 11,4 GB el repositorio, es viable cargarlo en maquinas con 16 GB de RAM para experimentos de evaluacion o de adaptacion con tecnicas de bajo rango, siempre respetando la licencia Llama 3.1.
- Evaluacion comparativa de fidelidad de cuantizacion: util para medir la degradacion frente al checkpoint original de AI2 en tareas de instrucciones en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye telemetria interna de AutoRound (perdida de reconstruccion por bloque y factor de mejora), sin valores absolutos utilizables y sin comparacion con el modelo sin cuantizar ni con alternativas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el repositorio pesa 11,4 GB en INT8, por lo que se necesita al menos ese espacio en memoria mas el overhead de activaciones y cache KV; en la practica, 16 GB de RAM o VRAM son un minimo razonable para contextos moderados.
- GPU recomendadas: el artefacto esta optimizado para hardware Intel (CPU, iGPU Arc, NPU AI Boost). En GPU NVIDIA no se documenta soporte especifico; en teoria podria cargarse con transformers y kernels compatibles con auto_gptq, pero no esta validado en la informacion disponible.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090), aunque el soporte de kernels INT8 de auto_gptq en CUDA no se detalla para este checkpoint.
- Opciones de despliegue: transformers (ruta documentada), intel-extension-for-pytorch para CPU/iGPU Arc, OpenVINO para NPU. No se documenta vLLM, llama.cpp, Ollama ni TGI; el tag `text-generation-inference` aparece en los metadatos pero sin instrucciones.
- Latencia y throughput: no disponible. El unico dato temporal publicado es el de la cuantizacion (403,4 minutos en CPU), no el de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Tulu 3 8B SFT INT8) | 8B (2,87B declarados en safetensors del repo) | no disponible | INT8 gs128 asimetrica, auto_gptq | llama3.1 | Hugging Face, 48 descargas |
| allenai/Llama-3.1-Tulu-3-8B-SFT (original) | 8B | no disponible en esta ficha | bfloat16 | llama3.1 | Hugging Face, oficial de AI2 |
| Llama 3.1 8B Instruct (Meta) | 8B | 128.000 tokens | multiples (oficiales y comunitarias) | llama3.1 | Hugging Face, oficial de Meta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce degradacion respecto al checkpoint original; el autor no publica evaluaciones que cuantifiquen esa perdida y la telemetria de perdida aparece a cero, por lo que la fidelidad no esta verificada.
- Modelo declarado solo para ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 8B, agravado por la falta de datos de evaluacion del artefacto cuantizado.
- Licencia Llama 3.1: impone restricciones de uso comercial, obligaciones de atribucion y una politica de uso aceptable; es necesario revisar el texto completo antes de desplegar en produccion.
- El repositorio es una publicacion de un tercero (fbaldassarri), no oficial de AI2 ni de Intel; no hay garantia de mantenimiento ni de soporte.
- El campo `inference: false` en los metadatos y la falta de validacion en GPU NVIDIA desaconsejan asumir compatibilidad con stacks de inferencia de alto rendimiento como vLLM o TGI.
- El contexto maximo no se declara en este repositorio; no debe asumirse el contexto del modelo base sin verificarlo en la configuracion.
- El numero de parametros reportado por safetensors (2,87B) no coincide con el tamano nominal de 8B del modelo base, lo que sugiere que el recuento corresponde a los tensores cuantizados empaquetados; conviene tenerlo en cuenta al planificar memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fbaldassarri/allenai_Llama-3.1-Tulu-3-8B-SFT-auto_gptq-int8-gs128-asym
- Modelo base: https://huggingface.co/allenai/Llama-3.1-Tulu-3-8B-SFT
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Intel AutoRound: https://github.com/intel/auto-round
- Pipeline de cuantizacion citado por el autor: https://git.epicdynamic.com/auto-round-pipeline
