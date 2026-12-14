# lvl12tensorboi/OLMo-2-1124-7B-Instruct-W4A16

## Resumen

OLMo-2-1124-7B-Instruct-W4A16 es una version cuantizada a INT4 de allenai/OLMo-2-1124-7B-Instruct, un modelo de lenguaje de 7.000 millones de parametros desarrollado por AI2 (Allen Institute for AI). La cuantizacion ha sido realizada por el usuario lvl12tensorboi mediante GPTQ con el formato compressed-tensors, comprimiendo unicamente los pesos a enteros de 4 bits mientras las activaciones permanecen en BF16 (esquema W4A16).

El modelo esta pensado como pieza de un estudio sobre como la cuantizacion afecta a la conformidad de los modelos de lenguaje (la tendencia a abandonar la propia respuesta cuando otros interlocutores discrepan). Todas las variantes del estudio se generaron con el mismo procedimiento para que la unica variable fuese el numero de bits.

Su relevancia practica es doble: por un lado, reduce el peso en memoria del OLMo-2-1124-7B-Instruct base (unos 14 GB en BF16) a aproximadamente 3,5-4 GB de pesos, facilitando el despliegue en GPU de consumo; por otro, sirve como referencia reproducible para investigar el impacto de la cuantizacion en el comportamiento social del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo-2-1124-7B-Instruct) |
| Parametros totales | 7.000 millones (aproximado, heredado del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 (W4A16, GPTQ, compressed-tensors), un scale por grupo de 128 pesos |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | compressed-tensors (compatible con vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del OLMo-2-1124-7B-Instruct de AI2: un transformer decoder-only denso de 7.000 millones de parametros. La cuantizacion se aplica solo a los pesos, que pasan a enteros de 4 bits con un factor de escala por cada grupo de 128 pesos; las activaciones y el calculo se mantienen en BF16. La capa `lm_head` se deja sin cuantizar.

El proceso de cuantizacion emplea GPTQ, que cuantiza los pesos uno a uno ajustando el resto para compensar el error acumulado, usando texto de calibracion. Se usaron 512 conversaciones del split `train_sft` de HuggingFaceH4/ultrachat_200k, formateadas con la plantilla de chat del modelo y truncadas a 2048 tokens. La herramienta utilizada fue llm-compressor 0.15.0, y los ajustes exactos estan en el fichero `recipe.yaml` del repositorio. No se dispone de informacion sobre los datos de entrenamiento originales del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Hereda las capacidades del OLMo-2-1124-7B-Instruct base, aunque la model card no las detalla.
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documentan capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre conformidad y sesgo social: el proposito declarado del modelo es estudiar como la cuantizacion a distintos numeros de bits altera la tendencia del modelo a mantener su respuesta ante la presion de grupo, por lo que encaja directamente en experimentos de psicologia computacional de LLM.
- Despliegue en GPU de consumo: con pesos INT4 de unos 3,5-4 GB, puede servirse en tarjetas como RTX 3060 12 GB o RTX 4070, algo inviable con el modelo base en BF16.
- Servicio de chat con vLLM: la model card indica `vllm serve lvl12tensorboi/OLMo-2-1124-7B-Instruct-W4A16` como via directa de despliegue, adecuada para entornos con memoria limitada.
- Comparativas controladas de cuantizacion: al existir un conjunto completo de copias del mismo modelo cuantizadas a distintos numeros de bits, sirve como referencia para medir degradacion de calidad.
- Prototipado academico de bajo coste: util para investigadores que necesitan un modelo instruct de 7B con licencia Apache 2.0 en hardware modesto.
- Evaluacion de calidad de cuantizacion GPTQ: permite reproducir el pipeline de llm-compressor 0.15.0 con la receta publicada y validar el impacto de W4A16 en tareas conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB para los pesos INT4, mas overhead de activaciones y KV cache en BF16; en la practica, entre 5 y 8 GB segun longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para uso interactivo; A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares.
- Opciones de despliegue: vLLM (formato compressed-tensors soportado de forma nativa, segun la model card); no se documenta compatibilidad con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lvl12tensorboi/OLMo-2-1124-7B-Instruct-W4A16 | 7B | No disponible | INT4 W4A16 GPTQ | Apache 2.0 | HF, 0 descargas |
| allenai/OLMo-2-1124-7B-Instruct | 7B | No disponible | BF16 | Apache 2.0 | HF (modelo base) |
| Otras copias de la coleccion "Conformity under quantization" | 7B | No disponible | Distintos numeros de bits | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce degradacion de calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- El modelo base OLMo-2-1124-7B-Instruct puede presentar sesgos y alucinaciones propios de un LLM de 7B; la cuantizacion puede agravarlos.
- La model card no documenta idiomas soportados ni longitud de contexto; conviene consultar la del modelo base antes de usarlo en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado por un usuario individual; no hay garantia de mantenimiento ni soporte.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece ninguna garantia sobre el rendimiento del modelo cuantizado.
- No se documenta compatibilidad con motores distintos de vLLM; el formato compressed-tensors puede no cargarse en llama.cpp u Ollama sin conversion adicional.
- El proposito declarado es experimental (estudio de conformidad), no un modelo afinado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/lvl12tensorboi/OLMo-2-1124-7B-Instruct-W4A16
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-Instruct
- Coleccion "Conformity under quantization": https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantizacion: https://github.com/vllm-project/llm-compressor
