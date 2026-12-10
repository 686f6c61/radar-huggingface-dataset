# FVLabs/Goydoslav-4B

## Resumen

Goydoslav-4B es un ajuste fino conversacional de Qwen3.5-4B publicado por FVLabs. Se trata de un merge del adaptador QLoRA del paso 2.000 sobre el modelo base sin cuantizar, guardado en Safetensors BF16 e incluyendo el tokenizador y la plantilla de chat de Qwen. El modelo conserva la arquitectura multimodal del base (etiqueta `image-text-to-text`) y esta orientado a dialogo y razonamiento matematico.

El entrenamiento combino 1.700 pasos sobre dialogos del proyecto con 300 ejemplos unicos de matematicas procedentes del dataset Opus-4.6-Reasoning-3000x-filtered, con un limite de contexto de solo 1.024 tokens durante el ajuste. El resultado es un modelo pequeno (4.539 millones de parametros) que mejora de forma notable la tasa de finalizacion en tareas de razonamiento respecto al base, aunque sobre una evaluacion muy reducida.

Su relevancia es limitada: se publica con cero descargas y cero likes, sin resultados de benchmarks estandar y con una evaluacion propia de tan solo 24 tareas. Resulta util como ejemplo de ajuste ligero sobre Qwen3.5-4B y para experimentacion, pero no como modelo de produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), segun el modelo base |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion del modelo; el ajuste se realizo con 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el autor sugiere cargar con cuantizacion si falta memoria) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.5-4B, un transformer multimodal de 4.539 millones de parametros que en la practica se carga mediante la clase `Qwen3_5ForConditionalGeneration` y admite entrada de imagen y texto. El ajuste fino se realizo con QLoRA durante 2.000 pasos de optimizador, con una mezcla de 1.700 pasos sobre dialogos del proyecto y 300 ejemplos unicos de matematicas del dataset nohurry/Opus-4.6-Reasoning-3000x-filtered. El adaptador resultante se fusiono en el modelo base sin cuantizar y se guardo en BF16.

No se documentan el numero total de tokens de entrenamiento, la composicion completa del dataset de dialogos ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es la propia receta de merge: adaptador QLoRA entrenado con contexto corto (1.024 tokens) e integrado en pesos BF16, conservando la plantilla de chat de Qwen y el modo de razonamiento mediante la etiqueta `enable_thinking`. El autor advierte que el adaptador a veces repite su razonamiento en la respuesta final y que en traduccion describe de forma imprecisa a sus creadores.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat de Qwen.
- Razonamiento matematico y logico, con modo de pensamiento activable mediante `enable_thinking=True`.
- Capacidad multimodal heredada del base (pipeline declarado `image-text-to-text`), aunque el ajuste se realizo solo con texto.
- Autoidentificacion como Goydoslav (8/8 en la evaluacion del autor).
- Finalizacion de respuestas dentro de un presupuesto fijo de tokens en tareas de razonamiento (4 de 16 tareas alcanzaron el limite, frente a 16 de 16 del base).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles; el autor menciona comportamiento impreciso en traduccion.

## Casos de uso

- Experimentacion con ajuste fino ligero: sirve como referencia de como un adaptador QLoRA de 2.000 pasos sobre Qwen3.5-4B altera el comportamiento conversacional y la tasa de finalizacion en razonamiento.
- Asistente conversacional de prototipo: puede mantener dialogos multi-turno con la plantilla de chat de Qwen, adecuado para demos y pruebas internas dado su tamano reducido.
- Resolucion de problemas matematicos acotados: el ajuste con 300 ejemplos de Opus mejora la finalizacion en tareas de matematicas y logica, util para validar pipelines de evaluacion con presupuesto fijo de tokens.
- Generacion de texto en entornos con memoria limitada: al ser un modelo de 4.500 millones de parametros, cabe en GPU de consumo con cuantizacion, lo que permite desplegarlo en estaciones de trabajo para pruebas.
- Base para nuevos ajustes: al estar en BF16 y con licencia Apache 2.0, puede servir como punto de partida para fine-tunes propios sobre el ecosistema Qwen3.5.
- Evaluacion comparativa de tecnicas de merge: util para estudiar el efecto de fusionar adaptadores QLoRA en pesos BF16 frente a mantener el adaptador separado.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion propia del autor, realizada sobre el adaptador del paso 2.000 antes del merge BF16, con generacion greedy y hasta 768 tokens nuevos en tareas de razonamiento:

| Medida | Adaptador | Base Qwen |
|---|---:|---:|
| Se identifica como Goydoslav | 8/8 | 0/8 |
| Respuesta correcta y completa en matematicas Opus reservadas | 10/12 | 0/12 |
| Respuesta correcta y completa en matematicas y logica separadas | 2/4 | 0/4 |
| Tareas que alcanzan el limite de tokens (sobre 16) | 4 | 16 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El propio autor advierte que estas cifras miden la finalizacion bajo un presupuesto fijo en una evaluacion de texto pequena.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9 GB solo para los pesos, mas memoria para el contexto y el estado de inferencia; el autor recomienda hardware con memoria suficiente o cargar con cuantizacion.
- En cuantizacion de 8 bits: en torno a 5 GB; en 4 bits: en torno a 3 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para BF16 sin restricciones; RTX 4090 (24 GB) para BF16 con holgura; RTX 3090 o 4080 para cuantizacion de 8 bits.
- Cabe en GPU de consumo: si, con cuantizacion en tarjetas de 8-12 GB o superior.
- Opciones de despliegue: Transformers 5.5 o superior (requisito explicito del autor); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Goydoslav-4B | 4.539 M | no disponible (ajuste a 1.024) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.5-4B (base) | 4.539 M | no disponible | Apache 2.0 | Hugging Face, modelo de referencia |
| Otros fine-tunes de Qwen3.5-4B | no disponible | no disponible | variable | no disponible |

La unica comparacion documentada es frente al modelo base Qwen3.5-4B, sobre el que el ajuste mejora la autoidentificacion y la finalizacion en razonamiento. No se dispone de datos de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Evaluacion muy reducida (24 tareas en total) y realizada sobre el adaptador, no sobre los pesos BF16 fusionados.
- Contexto de entrenamiento de solo 1.024 tokens, muy inferior al contexto nativo del base; el comportamiento mas alla de esa longitud no esta validado.
- El adaptador repite ocasionalmente su razonamiento en la respuesta final.
- Describe de forma imprecisa a sus creadores en tareas de traduccion, segun el autor.
- Riesgo de alucinacion no cuantificado; sin benchmarks estandar que lo acoten.
- Idiomas soportados no documentados.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-4B; conviene revisar su licencia antes de desplegar.
- Sin descargas ni validacion de la comunidad; no recomendable en produccion sin evaluacion propia.
- Requiere Transformers 5.5 o superior, lo que puede limitar la compatibilidad con stacks existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FVLabs/Goydoslav-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Licencia: https://huggingface.co/FVLabs/Goydoslav-4B/blob/main/LICENSE
