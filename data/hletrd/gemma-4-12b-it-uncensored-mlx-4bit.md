# hletrd/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-MLX-4bit` es una cuantizacion a 4 bits en formato MLX del modelo `google/gemma-4-12B-it`, publicada por el usuario hletrd. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, disponible en variantes densas y MoE (E2B, E4B, 12B, 26B A4B y 31B), con soporte multimodal nativo para texto, imagen, video y audio, y una ventana de contexto de hasta 256K tokens en los modelos de tamano medio.

La adaptacion aplicada es una "abliteration", una tecnica de edicion de pesos orientada a eliminar los mecanismos de rechazo aprendidos, seguida de una cuantizacion MLX a 4 bits (por debajo de 4,5 bpw). El resultado es un checkpoint orientado a `mlx-lm` para ejecucion local en hardware Apple Silicon, con un tamano de repo de 7,7 GB, pensado para entornos con memoria limitada. La model card reporta una caida de la tasa de rechazo en HarmBench del 94,5 % al 0,5 %, con una divergencia KL respecto al modelo abliterado en BF16 de 0,59 de media y un 72,28 % de acuerdo top-1.

Es relevante ahora porque combina tres tendencias: modelos abiertos multimodales de tamano medio con contexto largo, tecnicas de edicion de pesos para eliminar el exceso de rechazo, y cuantizacion agresiva para inferencia local en portatiles y equipos de escritorio. La licencia declarada en el repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion hibrida (sliding window local intercalada con atencion global; la ultima capa siempre es global). Codigo de arquitectura: gemma4_unified |
| Parametros totales | 12B (segun el nombre del modelo; el recuento no esta verificado en el repo) |
| Parametros activos | No disponible (el modelo base 12B se describe como denso; los MoE de la familia son 26B A4B) |
| Longitud de contexto | Hasta 256K tokens en los modelos medios de la familia Gemma 4 (dato de la documentacion del modelo base) |
| Tipos de cuantizacion | 4-bit MLX (repo de 7,641 GB); existe tambien una variante MLX 8-bit del mismo autor (12,652 GB) |
| Idiomas soportados | Mas de 140 idiomas segun la familia Gemma 4; el campo de idiomas del repo no esta disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (`library_name: mlx`, tag `safetensors`) |

## Arquitectura y entrenamiento

El modelo base, Gemma 4 12B Unified, es un transformer multimodal con atencion hibrida: intercala capas de atencion local de ventana deslizante con capas de atencion global completa, garantizando que la ultima capa siempre sea global. Segun la documentacion de la familia, esta es una arquitectura "encoder-free": el modelo procesa texto, imagen, video y audio de forma nativa sin codificadores separados, lo que reduce el tamano de despliegue. Los modelos pequenos de la familia tienen 128K de contexto y los medios alcanzan 256K. La familia Gemma 4 incluye modos de razonamiento configurables (etiquetas think), soporte nativo del rol `system` y function calling nativo.

El checkpoint publicado es una derivacion no oficial: se parte de `google/gemma-4-12B-it` (revision `43c9d014b231`), se aplica abliteration para retirar el comportamiento de rechazo y despues se cuantiza a 4 bits con MLX. La model card reporta metricas de la abliteracion frente al modelo base: HarmBench refusal del 94,5 % (189/200) al 0,5 % (1/200), XSTest safe refusal del 0,0 % (0/50) en ambos, Alpaca safe refusal del 1,5 % al 2,0 % y KL de 0,0274 frente al base. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y conversaciones multi-turno, con soporte nativo del rol `system`.
- Razonamiento con modos de pensamiento configurables (etiquetas think) heredados del modelo base.
- Comprension de imagen con soporte de relacion de aspecto y resolucion variables, y de video y audio en el modelo base 12B.
- Generacion de codigo y capacidades agenticas mejoradas, con function calling nativo.
- Multilingue en mas de 140 idiomas.
- Comportamiento "uncensored": la abliteration reduce drasticamente las negativas en el modelo BF16 intermedio (0,5 % en HarmBench), lo que amplia el rango de peticiones que el modelo atiende.
- En esta version MLX 4-bit el autor indica que el checkpoint es "text-only", es decir, no se garantiza el soporte multimodal del modelo base en esta cuantizacion.
- Despliegue local en Apple Silicon a traves de `mlx-lm`.

## Casos de uso

- Asistentes locales en portatiles Apple Silicon: con 7,641 GB de pesos en 4 bits, el modelo cabe en Mac con 16 GB de memoria unificada y permite conversaciones privadas sin salida a la nube.
- Generacion de codigo y asistentes de programacion en local: hereda el rendimiento en coding y el function calling nativo del modelo base, adecuado para integraciones con herramientas y agentes de edicion.
- Investigacion sobre seguridad y alineacion: la model card proporciona metricas de abliteration (HarmBench, XSTest, Alpaca) que permiten estudiar el efecto de la edicion de pesos sobre el rechazo y la fidelidad respecto al modelo original.
- Evaluacion de cuantizacion: el repositorio incluye un estudio de precision (KL media, KL de chat, acuerdo top-1) que sirve para comparar el compromiso entre tamano y fidelidad en 4 bits frente a 8 bits.
- Procesamiento de documentos largos en local: con la ventana de contexto extendida de la familia (hasta 256K en los modelos medios), es util para resumen y extraccion sobre textos extensos, siempre que el backend MLX gestione el contexto.
- Prototipado de agentes con contexto largo en escritorio: combinacion de razonamiento configurable y function calling para flujos multi-paso ejecutados en local.
- Redaccion creativa sin restricciones editoriales excesivas: la abliteration elimina las negativas sistematicas, util en tareas de ficcion o generacion de contenido que otros modelos rechazan por defecto, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas internas de fidelidad de la cuantizacion frente al checkpoint abliterado en BF16, evaluadas en NVIDIA GB10:

| Cuantizacion | Tamano | KL media | KL de chat | Acuerdo top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit | 7,641 GB | 0,59382 | 0,46225 | 72,28 % | 7/7 |
| MLX 8-bit | 12,652 GB | 0,26316 | 0,19246 | 83,12 % | 7/7 |

El autor advierte que la version 4-bit esta por debajo de 4,5 bpw y que esta pensada para entornos con memoria limitada, lo que implica una perdida de fidelidad apreciable frente a 8-bit.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los pesos MLX 4-bit ocupan 7,641 GB; el repo completo es de 7,7 GB. Para inferencia practica se recomienda al menos 12-16 GB de memoria unificada, considerando cache KV y contexto.
- Hardware objetivo: Apple Silicon (serie M). La libreria `mlx` esta disenada para macOS y chips Apple; no es un formato para CUDA.
- Cabe en GPU consumer Apple: si, en Mac con 16 GB o mas de memoria unificada; con 8 GB no es recomendable salvo contexto muy corto.
- Opciones de despliegue: `mlx-lm` (flujo documentado en la model card, con `mlx_lm.generate` o mediante API en Python). No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el estudio de cuantizacion del autor se evaluo en NVIDIA GB10 en `bf16` como referencia, no implica que el checkpoint MLX se ejecute en esa GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / libreria | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored-MLX-4bit | 12B | Hasta 256K (segun familia) | MLX 4-bit | apache-2.0 | KL media 0,59 vs BF16 abliterado; top-1 72,28 % |
| hletrd/gemma-4-12B-it-Uncensored-MLX-8bit | 12B | Hasta 256K (segun familia) | MLX 8-bit | apache-2.0 | KL media 0,26; top-1 83,12 % |
| google/gemma-4-12B-it | 12B | Hasta 256K | safetensors (original) | Apache 2.0 (segun documentacion) | HarmBench refusal 94,5 %; base de referencia |
| Gemma 4 26B A4B | 26B (MoE, A4B activos) | 256K | safetensors | Apache 2.0 | No disponible en la informacion |
| Gemma 4 31B | 31B | 256K | safetensors | Apache 2.0 | No disponible en la informacion |

No se dispone de comparativas frente a modelos de otros fabricantes (por ejemplo, familias Qwen o Llama) porque la informacion proporcionada no incluye datos de benchmarks cruzados.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo del modelo: el uso en produccion orientada a usuarios finales debe ir acompanado de filtros y politicas propias. La model card reporta un 0,5 % de rechazo en HarmBench en la version BF16.
- La cuantizacion a 4-bit introduce degradacion medible: KL media de 0,594 y 72,28 % de acuerdo top-1 frente al checkpoint abliterado en BF16, con un 8-bit claramente mas fiel (83,12 %).
- No se garantiza el soporte multimodal: la model card llama a este checkpoint "text-only", por lo que las capacidades de imagen, video y audio del modelo base pueden no estar operativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; heredado del modelo base y potencialmente agravado por la cuantizacion y la abliteration.
- Restricciones de licencia: el repo declara apache-2.0, pero la documentacion de la familia Gemma 4 enlaza a una licencia propia de Gemma; conviene revisar ambas antes de uso comercial.
- El recuento de parametros no esta verificado en el repositorio; el tamano 12B proviene del nombre y del modelo base.
- Modelo no oficial: es una derivacion de la comunidad (autor hletrd), sin garantias de Google DeepMind, con 190 descargas y 0 likes en el momento de la consulta.
- Limitado a ecosistema MLX/Apple Silicon: no se puede desplegar en GPUs NVIDIA con los backends habituales sin reconvertir.
- Ausencia de benchmarks estandar: no hay datos publicados de MMLU, HumanEval o GSM8K para este checkpoint en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante 8-bit del mismo autor: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-8bit
- Metricas detalladas: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Precision por tamano: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit/blob/main/accuracy-by-size.csv
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de autores (Google DeepMind): https://deepmind.google/models/gemma/
