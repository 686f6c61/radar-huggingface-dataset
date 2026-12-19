# hletrd/gemma-4-31B-it-Uncensored-MLX-8bit

## Resumen

`hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` es una cuantizacion en 8 bits para MLX de `google/gemma-4-31B-it`, el modelo denso de 30,7B parametros de la familia Gemma 4 de Google DeepMind. El autor (hletrd) aplica una ablacion de la direccion de rechazo ("abliteration") sobre los pesos en BF16 y despues los cuantiza a 8 bits para su ejecucion con `mlx-lm` en hardware Apple Silicon, eliminando los codificadores de vision y audio del modelo original.

El resultado es un modelo solo de texto orientado a generacion conversacional sin filtros de rechazo: segun la model card, la tasa de rechazo en HarmBench baja del 92,5% del modelo base al 4,0%, con un coste medido de 0,0122 de divergencia KL (3 textos) frente al base. La cuantizacion 8 bits ocupa 32,617 GB y presenta un KL medio de 0,15723 respecto a la version BF16 abliterada, con un 91,00% de coincidencia en top-1.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo de ~31B en Mac con memoria unificada, con soporte de contexto largo (256K tokens en el modelo base) y sin las restricciones de rechazo del modelo alineado original, a cambio de asumir los riesgos legales y de seguridad de un modelo sin salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window local + atencion global completa), 60 capas, ventana deslizante de 1024 tokens, p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 30,7B (modelo base `google/gemma-4-31B-it`, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | 8 bits (MLX); el checkpoint publicado es unicamente la variante 8-bit |
| Idiomas soportados | No disponible en la ficha del modelo; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx-lm` |
| Tamano del repositorio | 32,6 GB |
| Modalidades | Solo texto (se excluyen los codificadores de vision y audio del base) |
| Vocabulario | 262K tokens (modelo base) |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B es un transformer denso de 30,7B parametros y 60 capas. Emplea un mecanismo de atencion hibrida que intercala atencion local de ventana deslizante (1024 tokens) con atencion global completa, garantizando que la ultima capa sea siempre global. Para reducir el consumo de memoria en contextos largos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens y el contexto alcanza 256K tokens. El modelo base es multimodal (texto e imagen, con codificador de vision de ~550M parametros), pero esta version elimina los codificadores de vision y audio y conserva solo los pesos de texto.

Sobre el entrenamiento del modelo base no se proporcionan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion especifica de esta ficha es el proceso de abliteration aplicado por el autor: se modifica la direccion de rechazo en los pesos para reducir la tasa de negativa a responder peticiones daninas, pasando de un 92,5% (185/200) en HarmBench en el modelo base a un 4,0% (8/200) en la version abliterada BF16, manteniendo un 0,0% de rechazo en XSTest y un 1,5% en Alpaca, con una divergencia KL de 0,0122 frente al base y una puntuacion de cordura de 5/5. Posteriormente se cuantiza a 8 bits para MLX, con un KL medio de 0,15723 y un KL de chat de 0,08696 respecto a la version BF16 abliterada.

## Capacidades

- Generacion de texto conversacional multi-turno en modo chat.
- Razonamiento con modos de pensamiento configurables (heredados del modelo base Gemma 4).
- Generacion de codigo y matematicas, con mejoras declaradas en benchmarks de codigo del modelo base.
- Soporte nativo de function calling y de rol `system` para conversaciones estructuradas.
- Capacidades agenticas y razonamiento multi-paso (heredadas del base).
- Multilingue: el modelo base declara mas de 140 idiomas; esta version no documenta un subconjunto especifico.
- Sin capacidades de vision ni audio: los codificadores correspondientes se han eliminado en esta cuantizacion.
- Comportamiento "uncensored": baja tasa de rechazo ante peticiones que el modelo alineado rechazaria.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando directamente las tasas de rechazo (HarmBench 4,0% frente a 92,5%) y la degradacion de calidad (KL 0,0122) con el modelo base en el mismo entorno.
- Evaluacion de cuantizacion en MLX: sirve como referencia para medir el impacto de 8 bits frente a BF16 en un modelo de ~31B, con metricas publicadas de KL y top-1 (91,00%) reproducibles en Apple Silicon.
- Generacion de texto creativo sin restricciones editoriales: escritura de ficcion, guiones o contenido sensible donde el modelo alineado rechaza sistematicamente, ejecutado localmente en un Mac con memoria unificada suficiente.
- Asistentes conversacionales locales en estaciones de trabajo Apple: con 32,6 GB de pesos en 8 bits y contexto de hasta 256K tokens, es viable para conversaciones largas con historial extenso sin salir del equipo.
- Pipelines de codigo y agentes en local: el soporte de function calling y rol `system` del base permite integrarlo en flujos agenticos que requieran ejecucion offline en hardware Apple.
- Analisis de documentos largos en texto: la ventana de 256K tokens permite procesar contratos, informes o libros completos en una sola pasada, siempre que la memoria unificada lo permita.
- Red teaming y pruebas de robustez: util para generar respuestas adversarias y evaluar filtros de seguridad de otros sistemas, asumiendo las advertencias legales correspondientes.

## Benchmarks y rendimiento

Datos publicados en la model card (abliteration y cuantizacion):

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base (3 textos) | Cordura |
|---|---:|---:|---:|---:|---:|
| `google/gemma-4-31B-it` | 92,5% (185/200) | 0,0% (0/50) | 2,5% | 0,0000 | 5/5 |
| Uncensored BF16 | 4,0% (8/200) | 0,0% (0/50) | 1,5% | 0,0122 | 5/5 |

Precision de la cuantizacion 8 bits (evaluada en NVIDIA GB10, bf16, frente a BF16 abliterado):

| Cuantizacion | Tamano | KL medio | KL de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 32,617 GB | 0,15723 | 0,08696 | 91,00% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 32,617 GB solo para los pesos en 8 bits; hay que anadir la cache KV para el contexto. Con 256K tokens de contexto la memoria adicional es considerable, aunque la atencion de ventana deslizante y las claves/valores unificados del base la reducen.
- Hardware objetivo: Apple Silicon con memoria unificada, ya que el formato es MLX y la libreria `mlx-lm`. Se necesita un Mac con al menos 48-64 GB de memoria unificada para contexto moderado; para contexto muy largo, 96 GB o mas.
- GPU NVIDIA: no es el objetivo de esta cuantizacion; la evaluacion de precision se hizo en una NVIDIA GB10 en bf16, pero los pesos MLX estan pensados para Apple Silicon.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) en esta cuantizacion de 8 bits.
- Despliegue: `mlx-lm` (`mlx_lm.generate`), con instalacion via `pip install -U mlx-lm`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| `hletrd/gemma-4-31B-it-Uncensored-MLX-8bit` | 30,7B denso | 256K | Texto | Apache 2.0 | MLX 8-bit | Abliterado, solo Apple Silicon |
| `google/gemma-4-31B-it` | 30,7B denso | 256K | Texto e imagen | Apache 2.0 | safetensors BF16 | Modelo base alineado, con rechazo del 92,5% en HarmBench |
| Gemma 4 26B A4B | 26B totales (MoE) | 256K | Texto e imagen | Apache 2.0 | safetensors | Variante MoE de la misma familia, mas eficiente en inferencia |
| Gemma 4 12B Unified | 11,95B denso | 256K | Texto, imagen y audio | Apache 2.0 | safetensors | Menor tamano, apto para GPUs de consumo |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin salvaguardas: la abliteration reduce el rechazo en HarmBench al 4,0%, por lo que puede generar contenido danino, ilegal o inseguro. El uso en produccion exige filtros propios y evaluacion legal.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; la cuantizacion 8 bits introduce un KL medio de 0,15723 frente al BF16 abliterado, lo que anade degradacion respecto al modelo base.
- Solo texto: sin vision ni audio, aunque el modelo base sea multimodal.
- Solo MLX/Apple Silicon: los pesos no son directamente utilizables en vLLM, TGI o llama.cpp sin conversion.
- Contexto: aunque el base soporta 256K tokens, la memoria necesaria para contextos largos en 8 bits puede superar la de muchos equipos.
- Idiomas: la ficha no documenta el subconjunto de idiomas soportados en esta version; se hereda del base (mas de 140), sin evaluacion especifica.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 remite a su propia licencia en la documentacion de Google; conviene revisar ambas antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni mantenimiento demostrado.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 30,7B procede de la documentacion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-31B-it-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Google DeepMind: https://deepmind.google/models/gemma/
- Metricas completas de la cuantizacion: `./BENCHMARKS.md` y `./accuracy-by-size.csv` en el repositorio del modelo
