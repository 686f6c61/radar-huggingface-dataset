# liodon-ai/I-Deleted-Linux-ZeroApp-2B-FP8

## Resumen

I-Deleted-Linux-ZeroApp-2B-FP8 es una version cuantizada en FP8 del modelo alesha-pro/I-Deleted-Linux-ZeroApp-2B, publicada por Liodon AI. Se trata de una cuantizacion de pesos y activaciones orientada a inferencia de alto rendimiento en GPUs modernas, no de un modelo entrenado desde cero. El repositorio contiene unicamente los pesos transformados, manteniendo la arquitectura y el comportamiento del modelo original.

La cuantizacion emplea el esquema `FP8_DYNAMIC` implementado con llm-compressor: los pesos se convierten a FP8 (formato E4M3) por canal de forma anticipada, mientras que las activaciones se cuantizan dinamicamente por token en tiempo de inferencia. Este enfoque no requiere dataset de calibracion, por lo que los pesos resultantes son esencialmente una conversion directa del original sin sesgo introducido por el conjunto de calibracion. La capa `lm_head` se deja sin cuantizar, practica habitual por su impacto desproporcionado en la calidad frente a su tamano reducido.

El modelo cuenta con 2.516.756.480 parametros (aproximadamente 2,5 mil millones) y reduce el peso del repositorio de 5,0 GB a 3,1 GB. Esta pensado para despliegues con vLLM, TGI o SGLang sobre GPUs NVIDIA con capacidad de computo igual o superior a 8.9 (Ada, Hopper o Blackwell). La licencia es "other", heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta llama en Hugging Face; detalles no confirmados) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) dinamica: pesos por canal, activaciones por token; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B en la documentacion proporcionada. La etiqueta de Hugging Face incluye `llama`, lo que sugiere una arquitectura de tipo transformer decoder-only, pero no se confirma el detalle. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF, DPO u otras tecnicas de alineacion.

La innovacion tecnica documentada corresponde exclusivamente al proceso de cuantizacion: el esquema `FP8_DYNAMIC` de llm-compressor convierte los pesos a FP8 E4M3 por canal de manera anticipada y cuantiza las activaciones dinamicamente por token durante la inferencia. Al no necesitar calibracion, se elimina el sesgo asociado a conjuntos de calibracion y se preserva la distribucion numerica original de los pesos. La ejecucion en FP8 requiere GPUs con compute capability 8.9 o superior; en GPUs anteriores, vLLM y TGI descomprimen los pesos para ejecutar, perdiendo las ventajas de velocidad y memoria.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` y la tarea `text-generation`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`, `text-generation-inference`).
- Despliegue optimizado en vLLM, TGI y SGLang.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Generacion de texto en produccion con vLLM: el modelo puede servirse con `vllm serve liodon-ai/I-Deleted-Linux-ZeroApp-2B-FP8` para obtener inferencia en FP8 con menor huella de memoria que el original de 5,0 GB, adecuado para servicios de generacion de texto de baja latencia.
- Despliegue en GPU de gama consumer Ada: al requerir compute capability 8.9, una RTX 40-series puede ejecutar el modelo directamente en FP8, lo que permite prototipado local sin hardware de datacenter.
- Servicio conversacional ligero: la etiqueta `conversational` indica uso previsto para dialogo; con 2,5 mil millones de parametros encaja en escenarios de chatbot de proposito general donde el coste por token es critico.
- Integracion en TGI: mediante el contenedor oficial de Text Generation Inference se puede desplegar el modelo detras de una API HTTP compatible con endpoints estandar, util para equipos que ya operan infraestructura TGI.
- Backend en SGLang: el modelo puede lanzarse con el servidor de SGLang para escenarios que requieran enrutamiento y ejecucion de multiples peticiones concurrentes.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de calidad de FP8 dinamico frente al modelo base en tareas de generacion de texto, dado que no se aplico calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB para los pesos en FP8, mas la memoria de activaciones y cache KV, que dependen de la longitud de contexto y del tamano de lote (no cuantificada en la documentacion).
- GPU recomendadas: NVIDIA con compute capability 8.9 o superior. Incluye RTX 40-series (Ada), L4 y L40S, H100 y H200 (Hopper), y B100, B200 y GB10 (Blackwell).
- GPUs consumer: cabe en tarjetas RTX 40-series por el tamano de pesos; en GPUs anteriores a Ada, vLLM y TGI descomprimen el modelo y se pierde la ventaja de FP8.
- Opciones de despliegue: vLLM (`vllm serve`), Text Generation Inference (contenedor oficial) y SGLang (`python -m sglang.launch_server`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| I-Deleted-Linux-ZeroApp-2B-FP8 | 2.516.756.480 | no disponible | FP8 dinamica | other | Hugging Face (20 descargas) |
| alesha-pro/I-Deleted-Linux-ZeroApp-2B (base) | no disponible | no disponible | sin cuantizar (5,0 GB) | other | Hugging Face |
| Otros modelos de ~2,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other": no se especifican los terminos exactos, por lo que el uso comercial requiere revisar la licencia del modelo base alesha-pro/I-Deleted-Linux-ZeroApp-2B antes de desplegarlo.
- No se documentan sesgos conocidos, pero al ser una cuantizacion directa del modelo base, hereda los sesgos de este, que no estan descritos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; con 2,5 mil millones de parametros es esperable una fiabilidad limitada en tareas de conocimiento factual, aunque no hay datos que lo confirmen.
- Limitaciones de contexto e idioma: no disponibles. La model card no especifica la longitud de contexto ni los idiomas soportados.
- La ejecucion en FP8 solo aporta ventajas reales en GPUs con compute capability 8.9 o superior; en hardware anterior se produce descompresion y se pierden los beneficios de memoria y velocidad.
- El repositorio tiene un volumen de descargas muy bajo (20) y cero likes, lo que sugiere poca validacion por parte de la comunidad; conviene evaluar la calidad antes de usarlo en produccion.
- No se han publicado benchmarks que permitan cuantificar la degradacion de calidad introducida por la cuantizacion FP8.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/liodon-ai/I-Deleted-Linux-ZeroApp-2B-FP8
- Modelo base: https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B
- Herramienta de cuantizacion llm-compressor: https://github.com/vllm-project/llm-compressor
- Perfil del autor Liodon AI: https://huggingface.co/liodon-ai
