# lvl12tensorboi/gemma-2-9b-it-W4A16

## Resumen

`lvl12tensorboi/gemma-2-9b-it-W4A16` es una version cuantizada a INT4 del modelo `google/gemma-2-9b-it`, publicada por el usuario `lvl12tensorboi`. Se trata de una copia del Gemma 2 de 9.241.705.984 parametros en la que unicamente se comprimen los pesos a 4 bits enteros, manteniendo las activaciones en BF16 (esquema W4A16). El objetivo declarado por el autor no es la eficiencia en produccion, sino un estudio academico sobre como la cuantizacion afecta a la conformidad del modelo, es decir, a la frecuencia con la que el modelo abandona su propia respuesta cuando otros interlocutores simulados discrepan.

La cuantizacion se realizo con GPTQ mediante la herramienta `llm-compressor` 0.15.0, con escalas por grupo de 128 pesos y calibracion sobre 512 conversaciones de `HuggingFaceH4/ultrachat_200k` en formato chat del propio modelo, con una longitud maxima de 2048 tokens. La capa `lm_head` se mantiene a tamano completo para preservar la calidad de la distribucion de salida. El repositorio ocupa 6,2 GB en safetensors.

Es relevante porque permite ejecutar un Gemma 2 de 9B en hardware con menos VRAM que la version BF16 original, manteniendo la arquitectura y el comportamiento del modelo base. Al estar etiquetado como `compressed-tensors`, esta pensado para servirse con vLLM, que soporta de forma nativa este formato de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), pesos cuantizados a INT4 con GPTQ |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 2, 8192 tokens) |
| Tipos de cuantizacion | INT4 con escalas por grupo de 128 pesos, activaciones BF16 (W4A16), GPTQ |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-2-9b-it` es un transformer decoder-only denso de aproximadamente 9,2 mil millones de parametros, preentrenado y ajustado con instrucciones por Google. Esta version no modifica la arquitectura: solo comprime los pesos lineales a INT4 mediante GPTQ, un metodo de cuantizacion post-entrenamiento que procesa los pesos por rondas, ajustando los restantes para compensar el error introducido, usando texto de calibracion. Las activaciones permanecen en BF16, de modo que los calculos se realizan en 16 bits y solo se descomprimen los pesos en el momento de la multiplicacion.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF/DPO) no se incluyen en la informacion proporcionada. La calibracion de la cuantizacion uso 512 conversaciones de `HuggingFaceH4/ultrachat_200k` (`train_sft`) formateadas con la plantilla de chat de Gemma 2 y truncadas a 2048 tokens. La innovacion tecnica destacable es el uso del formato `compressed-tensors` con escalas por grupo de 128, que reduce el ruido de cuantizacion respecto a esquemas por tensor, y la preservacion de `lm_head` en BF16.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada del modelo base ajustado con instrucciones.
- Razonamiento y respuesta a preguntas de proposito general.
- Generacion de codigo y matematicas, en la medida en que lo soporta el modelo base.
- Soporte multilingue heredado del modelo base (idiomas exactos no disponibles en la informacion proporcionada).
- No se documenta soporte explicito de tool calling, function calling ni modos de razonamiento extendido en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.
- Capacidad especial del repositorio: servir como punto de comparacion en un estudio controlado sobre conformidad bajo distintos niveles de cuantizacion.

## Casos de uso

- Estudio de robustez ante cuantizacion: el proposito declarado del autor es medir como cambia la conformidad del modelo (abandonar su respuesta ante desacuerdo simulado) al reducir los bits, comparando esta version con las demas de la coleccion "Conformity under quantization".
- Despliegue en vLLM con menor huella de VRAM: al ser un checkpoint `compressed-tensors`, se sirve directamente con `vllm serve lvl12tensorboi/gemma-2-9b-it-W4A16`, reduciendo el espacio de pesos frente a BF16.
- Generacion de texto conversacional en entornos con GPU de gama alta consumer: el formato W4A16 permite cargar el modelo en GPUs con menos memoria que la version BF16, manteniendo calculos en 16 bits.
- Experimentos de investigacion sobre calibracion: util para reproducir el pipeline GPTQ con `llm-compressor` y comparar el efecto de distintas recetas de calibracion sobre la calidad.
- Evaluacion comparativa de metodos de cuantizacion: sirve como referencia INT4 frente a copias INT8 o BF16 del mismo modelo base en estudios controlados.
- Prototipado de asistentes conversacionales: al heredar el ajuste de instrucciones de Gemma 2, puede usarse para pruebas de dialogo multi-turno en fase de desarrollo, siempre que se respete la licencia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 6,2 GB, por lo que los pesos en INT4 requieren aproximadamente 6-7 GB de VRAM; el espacio adicional depende de la longitud de contexto, el tamano de lote y el overhead del runtime.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM; RTX 4090, RTX 3090 o GPUs con 12-24 GB para inferencia local.
- Cabe en GPU consumer: si, en GPUs con al menos 8-12 GB de VRAM, dependiendo de la longitud de contexto y del backend.
- Opciones de despliegue: vLLM es el backend documentado y recomendado por el formato `compressed-tensors`. Otros backends con soporte para GPTQ/compressed-tensors pueden funcionar, pero no se documentan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvl12tensorboi/gemma-2-9b-it-W4A16 | 9,24 B | No disponible (base: 8192) | INT4 W4A16 GPTQ | Gemma Terms of Use | Hugging Face |
| google/gemma-2-9b-it | 9,24 B | 8192 | BF16 | Gemma Terms of Use | Hugging Face |
| Otras copias de la coleccion "Conformity under quantization" | 9,24 B | No disponible | Distintos niveles de bits | Gemma Terms of Use | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce perdida de calidad respecto al modelo BF16 original; el grado exacto de degradacion no se documenta en la informacion disponible.
- El modelo es una copia de investigacion creada para un estudio de conformidad; no se presenta como un artefacto optimizado para produccion.
- Riesgo de alucinacion heredado del modelo base, potencialmente amplificado por la cuantizacion.
- Idiomas soportados no especificados en la informacion proporcionada; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Restricciones de licencia: se aplican los Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial esta sujeto a dichos terminos.
- La capa `lm_head` se mantiene en BF16, por lo que el ahorro de memoria no es proporcional al de un esquema totalmente cuantizado.
- El autor no documenta evaluaciones de seguridad, sesgos ni robustez especificas para esta variante cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/gemma-2-9b-it-W4A16
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Coleccion "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
