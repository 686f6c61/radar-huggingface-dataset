# liodon-ai/Qwen3-4B-Instruct-2507-FP8

## Resumen

Qwen3-4B-Instruct-2507-FP8 es una cuantizacion en FP8 dinamico del modelo Qwen3-4B-Instruct-2507, publicado por el usuario liodon-ai. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del modelo original de Alibaba Qwen a un formato de menor precision (FP8 E4M3) con el objetivo de reducir el espacio en memoria y acelerar la inferencia en hardware compatible, manteniendo en la medida de lo posible la calidad del modelo de referencia.

La cuantizacion se ha realizado con la libreria llm-compressor del proyecto vLLM mediante el esquema FP8_DYNAMIC: los pesos se convierten a FP8 por canal de forma anticipada y las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. Segun la model card, este esquema no requiere dataset de calibracion, por lo que los pesos cuantizados son esencialmente una conversion directa del original, sin sesgo introducido por un conjunto de calibracion. El repositorio ocupa 4,4 GB frente a los 8,0 GB del modelo original.

El modelo base Qwen3-4B-Instruct-2507 es un transformer denso de 4.022.468.096 parametros (segun los safetensors del repo) orientado a generacion de texto conversacional, con capacidades de razonamiento, codigo y multilingues. Esta version FP8 esta pensada para despliegues en produccion con vLLM, TGI o SGLang sobre GPUs NVIDIA con compute capability 8.9 o superior (Ada, Hopper o Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507); pesos cuantizados en FP8 E4M3 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 dinamico (FP8_DYNAMIC de llm-compressor): pesos FP8 E4M3 por canal, activaciones FP8 por token; lm_head sin cuantizar |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers |

## Arquitectura y entrenamiento

Esta ficha describe una cuantizacion, no un entrenamiento. El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parametros desarrollado por Alibaba Qwen. La model card no detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentacion del modelo base y no se incluyen en la informacion disponible.

La innovacion tecnica de este repositorio es el proceso de cuantizacion. Se utiliza el esquema FP8_DYNAMIC de llm-compressor: los pesos se castean a FP8 (formato E4M3) por canal de forma offline, mientras que las activaciones se cuantizan dinamicamente por token durante la inferencia. Al no requerir calibracion, los pesos resultantes son una conversion numerica directa del original, lo que minimiza la perdida de calidad asociada al proceso. La capa lm_head se deja en su precision original, practica habitual por su tamano reducido y su impacto desproporcionado en la calidad si se cuantiza. El resultado es un modelo de 4,4 GB (frente a 8,0 GB del original) que ejecuta operaciones FP8 nativas en GPUs con compute capability 8.9 o superior.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento y resolucion de problemas de varios pasos.
- Generacion de codigo y tareas de programacion, segun las capacidades del modelo base Qwen3-4B-Instruct-2507.
- Matematicas y calculo, dentro de las capacidades del modelo de referencia.
- Capacidades multilingues: no detalladas en la informacion disponible; dependen del modelo base.
- Ejecucion FP8 nativa en GPUs Ada, Hopper y Blackwell (RTX 40-series, L4/L40S, H100/H200, B100/B200/GB10).
- Compatibilidad con vLLM, TGI y SGLang como motores de inferencia.
- Soporte de tool calling y modo agente: no confirmado en la informacion disponible para esta cuantizacion.

## Casos de uso

- Despliegue de un asistente conversacional en produccion: el modelo puede servir conversaciones multi-turno en vLLM o TGI con un consumo de memoria reducido a la mitad respecto al modelo original, lo que permite alojarlo en GPUs de gama media como la L4 o la RTX 4090.
- Generacion de codigo asistida en IDE o pipelines: al ser una version instruct de Qwen3-4B, puede integrarse en herramientas de autocompletado y generacion de codigo, con la ventaja de que el formato FP8 acelera la inferencia en GPUs compatibles.
- Prototipado rapido y evaluacion de modelos: el tamano de 4,4 GB facilita descargar y probar el modelo en entornos de desarrollo sin necesidad de infraestructura de gran escala.
- Servicio de inferencia con alto throughput: el uso de FP8 dinamico reduce el coste por token en GPUs Hopper o Blackwell, adecuado para APIs internas con muchas peticiones concurrentes.
- Educacion e investigacion: permite experimentar con tecnicas de cuantizacion y comparar el rendimiento FP8 frente al modelo original en tareas de razonamiento y generacion.
- Despliegue en edge o estaciones de trabajo: en GPUs consumer de la serie RTX 40 con soporte FP8 nativo, el modelo cabe holgadamente en VRAM y permite ejecutar tareas de generacion de texto localmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB solo para pesos; con cache KV y overhead de runtime, se recomienda un minimo de 8 GB de VRAM.
- GPU recomendadas con soporte FP8 nativo (compute capability 8.9 o superior): RTX 4090 y demas RTX 40-series, L4, L40S, H100, H200, B100, B200, GB10.
- Cabe en GPU consumer: si, en RTX 40-series y superiores con soporte FP8. En GPUs anteriores, vLLM y TGI descomprimen a mayor precision para ejecutar, perdiendo la ventaja de velocidad y memoria.
- Opciones de despliegue: vLLM (`vllm serve liodon-ai/Qwen3-4B-Instruct-2507-FP8`), Text Generation Inference (contenedor oficial de Hugging Face) y SGLang (`python -m sglang.launch_server --model-path ...`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-FP8 (este) | 4,02 B | no disponible | FP8 dinamico | other | Hugging Face (liodon-ai) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | BF16/FP16 (original) | other | Hugging Face (Qwen) |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 4,02 B | no disponible | GGUF, AWQ, GPTQ | segun autor | no disponible en la informacion |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo modelo, ya que la informacion proporcionada no incluye datos de rendimiento ni de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- La cuantizacion FP8 puede introducir una degradacion leve de calidad respecto al modelo original, aunque el esquema dinamico sin calibracion minimiza este efecto.
- El rendimiento FP8 solo se aprovecha en GPUs con compute capability 8.9 o superior; en hardware anterior la descompresion anula la ventaja de velocidad y memoria.
- La licencia es "other" y hereda las restricciones del modelo base Qwen3-4B-Instruct-2507; es necesario revisar los terminos del modelo original antes de un uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o de idioma especificas de esta cuantizacion; aplican las del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del proceso de cuantizacion.
- Al ser una cuantizacion no oficial (publicada por liodon-ai, no por Qwen), no cuenta con el respaldo del desarrollador original del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liodon-ai/Qwen3-4B-Instruct-2507-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- llm-compressor (herramienta de cuantizacion): https://github.com/vllm-project/llm-compressor
- Perfil del autor: https://huggingface.co/liodon-ai
