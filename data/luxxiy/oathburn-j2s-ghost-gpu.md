# luxxiy/oathburn-j2s-ghost-gpu

## Resumen

Oathburn J2S Ghost GPU es un modelo de generacion de texto publicado por el usuario luxxiy en Hugging Face, derivado de HuggingFaceTB/SmolLM2-135M mediante cuantizacion. Se trata de un checkpoint de 134.515.008 parametros encuadrado en la familia SmolLM2, una serie de modelos compactos de Hugging Face pensada para ejecucion en dispositivo y en entornos con recursos limitados.

El modelo resuelve el problema de desplegar generacion de texto conversacional en hardware modesto: al partir de un transformer decoder de 135M de parametros, su huella de memoria es minima y puede ejecutarse en CPU, en GPU de gama baja o incluso en navegador mediante transformers.js, para lo que el repositorio incluye pesos en ONNX ademas de safetensors.

Es relevante por su combinacion de licencia Apache 2.0, disponibilidad de formatos de despliegue ligeros (safetensors y ONNX) y compatibilidad con text-generation-inference y endpoints. No obstante, el repositorio no presenta descargas ni likes, no incluye model card propia mas alla de la plantilla heredada de SmolLM2 y no se han publicado benchmarks especificos de esta variante cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de SmolLM2-135M) |
| Parametros totales | 134.515.008 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada para esta variante |
| Tipos de cuantizacion | cuantizacion indicada en los tags del Hub (base_model:quantized); no se detalla el esquema exacto |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (transformers.js) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-135M: un transformer decoder con atencion causal, entrenado por Hugging Face sobre 2 billones (2T) de tokens en precision bfloat16, con una combinacion de datasets que incluye FineWeb-Edu, DCLM y The Stack, junto con conjuntos filtrados propios. El entrenamiento de la version instruct original se completo con supervisado (SFT) sobre datos publicos y curados, seguido de Direct Preference Optimization (DPO) con UltraFeedback, y se emplearon datos de Argilla como Synth-APIGen-v0.1 para tareas de reescritura, resumen y function calling en la variante de 1.7B. El entrenamiento se realizo con 64 GPUs H100.

Sobre esa base, esta variante concreta (oathburn-j2s-ghost-gpu) es un checkpoint cuantizado publicado por un tercero. La informacion disponible no detalla el procedimiento de cuantizacion aplicado, el numero de tokens adicionales de ajuste (si los hubo) ni el metodo exacto de compresion, por lo que no es posible afirmar que se haya realizado un fine-tuning posterior. El repositorio expone pesos en safetensors y ONNX y declara compatibilidad con transformers.js.

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat compatible con `apply_chat_template`.
- Razonamiento basico e imitacion de instrucciones, limitado por el tamano de 135M de parametros.
- Generacion de codigo y matematicas muy elemental; el modelo base obtiene resultados bajos en GSM8K (1,4 con 5-shot), por lo que no es fiable para tareas aritmeticas o de programacion complejas.
- Soporte de function calling y tool calling no disponible para esta variante de 135M; la model card original lo atribuye a la version de 1.7B.
- Capacidades de agente y razonamiento multi-paso no disponibles o no verificadas en esta variante.
- Capacidades multilingues limitadas al ingles; el tag de idioma del Hub es unicamente `en`.
- Ejecucion en navegador y en dispositivo via transformers.js y ONNX.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de texto en el navegador: gracias a los pesos ONNX y a la integracion con transformers.js, el modelo puede ejecutarse del lado del cliente para autocompletado, sugerencias o asistentes ligeros sin enviar datos a un servidor.
- Prototipado rapido de pipelines de chat: con 134M de parametros y licencia Apache 2.0, es adecuado para validar plantillas de chat, tokenizadores y flujos de inferencia antes de escalar a modelos mayores.
- Clasificacion y etiquetado de texto en lote: en entornos con CPU o GPU de gama baja, puede procesar grandes volumenes de textos cortos en ingles para tareas de filtrado o categorizacion simple, siempre con revision humana.
- Generacion de plantillas y texto repetitivo: util para producir respuestas de formulario, resumenes breves o reescrituras simples en aplicaciones donde la latencia y el coste importan mas que la precision.
- Educacion y demostraciones tecnicas: sirve como ejemplo didactico de cuantizacion, despliegue con transformers.js y comparacion de variantes de un mismo modelo base.
- Pruebas de integracion con text-generation-inference y endpoints compatibles: el repositorio declara compatibilidad con TGI, lo que permite validar despliegues y medir latencia en infraestructura propia antes de usar modelos de mayor tamano.
- Sistemas embebidos y edge computing: su huella de memoria permite incluirlo en dispositivos con pocos recursos para tareas de generacion de texto no criticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de esta variante cuantizada en la informacion disponible. A modo de referencia, la model card heredada de SmolLM2 incluye los resultados del modelo base y de la version instruct original:

| Metrica | SmolLM2-135M (base) | SmolLM-135M (base) | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|---|---|
| HellaSwag | 42,1 | 41,2 | 40,9 | 38,9 |
| ARC (media) | 43,9 | 42,4 | 37,3 | 33,9 |
| PIQA | 68,4 | 68,4 | 66,3 | 64,0 |
| MMLU (cloze) | 31,5 | 30,2 | 29,3 | 28,3 |
| CommonsenseQA | 33,9 | 32,7 | no disponible | no disponible |
| TriviaQA | 4,1 | 4,3 | no disponible | no disponible |
| Winogrande | 51,3 | 51,3 | no disponible | no disponible |
| OpenBookQA | 34,6 | 34,0 | no disponible | no disponible |
| GSM8K (5-shot) | 1,4 | 1,0 | 1,4 | 1,4 |
| IFEval (media) | no disponible | no disponible | 29,9 | 17,2 |
| MT-Bench | no disponible | no disponible | 19,8 | 16,8 |
| BBH (3-shot) | no disponible | no disponible | 28,2 | 25,2 |

Estos datos corresponden al modelo original de Hugging Face, no a la variante cuantizada publicada por luxxiy; la cuantizacion puede degradar ligeramente estos valores.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 270 MB en bfloat16/float16 para 134M de parametros, y aproximadamente 70-150 MB en formatos cuantizados de 4 u 8 bits, mas la memoria de activaciones y la cache KV.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) con margen amplio. En entornos de servidor puede ejecutarse en A100 o H100, aunque es sobredimensionado para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual e incluso en GPUs integradas y telefonos moviles.
- Opciones de despliegue: transformers (Python), ONNX Runtime, transformers.js (navegador/Node), text-generation-inference (declarado compatible), TRL CLI para chat en terminal y, en general, cualquier runtime que soporte safetensors u ONNX.
- Latencia y throughput estimados: no se han publicado mediciones especificas para esta variante. Por el tamano del modelo, se espera una generacion en tiempo real en CPU moderna y muy superior en GPU, pero estos valores no estan verificados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oathburn J2S Ghost GPU (esta variante) | 134,5M | no disponible | sin benchmarks propios | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| SmolLM2-135M (base original) | 135M | no disponible en la informacion proporcionada | HellaSwag 42,1; MMLU 31,5 | Apache 2.0 | Hugging Face, ampliamente usado |
| SmolLM2-135M-Instruct | 135M | no disponible en la informacion proporcionada | IFEval 29,9; MT-Bench 19,8; MMLU 29,3 | Apache 2.0 | Hugging Face |
| SmolLM-135M (generacion anterior) | 135M | no disponible | HellaSwag 41,2; MMLU 30,2 | Apache 2.0 | Hugging Face |

Frente a las variantes oficiales de SmolLM2, esta publicacion aporta pesos en ONNX y compatibilidad con transformers.js, pero carece de documentacion propia, de benchmarks verificados y de traccion en la comunidad.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base puede reproducir sesgos presentes en los datos de entrenamiento (FineWeb-Edu, DCLM, The Stack y conjuntos filtrados). No se han publicado analisis de sesgo especificos para esta variante.
- Riesgo de alucinacion: alto en relacion con su tamano. La model card original advierte de que el contenido generado puede no ser factualmente preciso ni logicamente consistente y debe usarse como herramienta de asistencia, no como fuente definitiva.
- Limitaciones de contexto e idioma: solo ingles. La longitud de contexto de esta variante no esta documentada en la informacion disponible.
- Rendimiento limitado en tareas complejas: GSM8K de 1,4 y MMLU en torno a 30 en el modelo original indican capacidad muy reducida para matematicas, razonamiento y conocimiento factual.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; no obstante, al ser una publicacion de tercero sin model card propia, conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 31 de diciembre de 2026, por lo que no existe evidencia de uso ni mantenimiento. La model card incluida es la plantilla original de SmolLM2 y no documenta cambios respecto al modelo base. No se detalla el esquema de cuantizacion ni posibles perdidas de calidad asociadas.

## Enlaces

- Hugging Face: https://huggingface.co/luxxiy/oathburn-j2s-ghost-gpu
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Paper de SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning (alignment-handbook): https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Herramienta de evaluacion lighteval: https://github.com/huggingface/lighteval
