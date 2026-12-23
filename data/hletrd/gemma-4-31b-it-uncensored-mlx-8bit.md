# hletrd/gemma-4-31B-it-Uncensored-MLX-8bit

## Resumen

`gemma-4-31B-it-Uncensored-MLX-8bit` es una cuantizacion en 8 bits en formato MLX de `google/gemma-4-31B-it`, el modelo denso de 31B de la familia Gemma 4 de Google DeepMind, publicado por el usuario `hletrd`. No es un modelo entrenado desde cero, sino un derivado del checkpoint instruct de Gemma 4 al que se le ha aplicado un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) y posteriormente una cuantizacion a 8 bits para su uso con `mlx-lm` en hardware Apple Silicon.

El modelo base Gemma 4 31B es un transformer denso de 30,7B parametros con 60 capas, ventana de contexto de 256K tokens, vocabulario de 262K tokens y soporte multimodal de texto e imagen. Emplea una atencion hibrida que intercala atencion local con ventana deslizante de 1024 tokens y atencion global, con Keys y Values unificadas y Proportional RoPE (p-RoPE) en las capas globales para reducir el consumo de memoria en contextos largos.

La relevancia de esta ficha es doble: por un lado documenta una variante "uncensored" que reduce drasticamente las tasas de rechazo (del 92,5% al 4,0% en HarmBench segun el autor), y por otro ofrece pesos que ocupan 32,6 GB, pensados para ejecutarse localmente en equipos con Apple Silicon mediante MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + global), Keys/Values unificadas y p-RoPE en capas globales |
| Parametros totales | 30,7B (modelo base); el recuento del repo no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 8 bits (MLX); el autor referencia tambien una variante BF16 abliterada |
| Idiomas soportados | No disponible en el repo; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 32,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 31B Dense: 60 capas, ventana deslizante de 1024 tokens, contexto de 256K tokens, vocabulario de 262K y un encoder de vision de aproximadamente 550M de parametros en el modelo base. La atencion alterna capas locales y globales, con la ultima capa siempre global, lo que permite procesar contextos largos con un coste de memoria menor que una atencion global completa. El modelo base es multimodal (texto e imagen), pero esta variante se distribuye como `text-generation` y el autor la describe como "text-only".

Sobre el entrenamiento del modelo base no se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de abliteration aplicado por el autor: se miden tasas de rechazo antes y despues del proceso, con HarmBench refusal pasando de 92,5% (185/200) en el base a 4,0% (8/200) en la variante uncensored BF16, manteniendo 0,0% de rechazo en XSTest safe (0/50) y 1,5% en Alpaca safe. La divergencia KL de 3 textos frente al base es de 0,0122, y la prueba de cordura pasa 5/5.

La cuantizacion MLX 8bit se evaluo en una NVIDIA GB10 en bf16 frente a la variante abliterada BF16, con un KL medio de 0,15723, KL de chat de 0,08696, Top-1 del 91,00% y 7/7 respuestas validas.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento con modos de pensamiento configurables (heredado de la familia Gemma 4).
- Generacion de codigo y matematicas, con mejoras declaradas por Google en benchmarks de coding.
- Soporte nativo de function calling y de rol `system` para conversaciones estructuradas.
- Capacidades agenticas y razonamiento multi-paso.
- Multilingue: el modelo base declara mas de 140 idiomas; esta variante no especifica idiomas en el repo.
- Multimodalidad: el modelo base acepta texto e imagen; esta variante se publica como text-only.
- Comportamiento "uncensored": reduccion drastica de rechazos en prompts sensibles segun las metricas del autor.

## Casos de uso

- Asistentes conversacionales locales en Apple Silicon: el formato MLX y los 32,6 GB permiten ejecutar el modelo en un Mac con memoria unificada suficiente mediante `mlx-lm`, sin depender de la nube.
- Investigacion sobre seguridad y alineacion: la variante abliterada sirve para estudiar como se distribuyen las direcciones de rechazo en los pesos y como afecta la cuantizacion a esas direcciones (el autor publica KL y Top-1 frente al BF16).
- Evaluacion de cuantizacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` permiten comparar la perdida de fidelidad de 8 bits frente a BF16 en WikiText-2, chat nativo y texto reservado.
- Generacion de codigo asistida en local: el modelo base tiene soporte de function calling y mejoras en coding, util para autocompletado y refactorizacion en entornos sin conexion.
- Procesamiento de documentos largos: con 256K tokens de contexto, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo extensas.
- Agentes autonomos con herramientas: el soporte nativo de `system` y function calling permite construir flujos multi-paso que invocan APIs o scripts locales.
- Prototipado de chatbots sin filtros editoriales: para casos donde el rechazo del modelo base interfiere con la tarea (por ejemplo, analisis de contenido sensible en investigacion), la variante uncensored reduce las negativas.

## Benchmarks y rendimiento

Metricas de abliteration publicadas por el autor:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

Metricas de cuantizacion (evaluado en NVIDIA GB10 en bf16 frente a la variante abliterada BF16):

| Cuantizacion | Tamano | KL medio | KL de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 32,617 GB | 0,15723 | 0,08696 | 91,00% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante concreta.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 32,6 GB en 8 bits; se necesita al menos esa cantidad de memoria unificada o VRAM mas el overhead de ejecucion.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M-series con memoria unificada de 64 GB o superior para margen comodo). No es un formato para CUDA.
- Cabe en GPU consumer: en Apple Silicon con 64 GB o mas de memoria unificada; en GPUs NVIDIA consumer no es el formato objetivo, aunque podria convertirse.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integracion en scripts Python con la libreria MLX. No se documentan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` | 30,7B (base) | 256K | Apache 2.0 | MLX 8bit | Variante abliterada, text-only, para Apple Silicon |
| `google/gemma-4-31B-it` | 30,7B | 256K | Apache 2.0 | safetensors | Modelo base instruct, multimodal texto+imagen, con rechazos |
| `google/gemma-4-26B-A4B` | 26B (MoE, A4B) | 256K | Apache 2.0 | safetensors | Alternativa MoE de la misma familia, menor coste por token |
| `google/gemma-4-12B` | 11,95B | 256K | Apache 2.0 | safetensors | Version mas pequena de la familia, multimodal con audio |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce los rechazos, pero tambien puede degradar la calidad en tareas que dependen de la alineacion de seguridad; el autor reporta un KL de 0,0122 frente al base, pero no se detallan evaluaciones de utilidad general.
- La cuantizacion a 8 bits introduce una divergencia medible (KL medio 0,15723, Top-1 91,00%); en tareas sensibles a la precision puede haber regresiones.
- El modelo se publica como text-only aunque el base es multimodal; no se garantiza el comportamiento de vision en esta variante.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero el uso de una variante uncensored puede implicar riesgos legales o de reputacion en productos orientados al publico.
- El formato MLX limita el despliegue a entornos Apple Silicon; no hay pesos GGUF ni safetensors estandar para CUDA en este repo.
- La informacion sobre idiomas soportados en esta variante no esta disponible; se asume la del base (mas de 140 idiomas) pero no esta verificado.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Benchmarks del repo: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
