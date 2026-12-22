# hletrd/gemma-4-12B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-12B-it-Uncensored-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-12B-it` sometidas a un proceso de *abliteration* (eliminacion de la direccion de rechazo en los pesos) por el usuario hletrd. El objetivo es reducir drasticamente las tasas de rechazo del modelo instruct original manteniendo la fidelidad de la distribucion de salida, medida mediante divergencia KL frente al BF16 abliterado de referencia. El modelo base pertenece a la familia Gemma 4 de Google DeepMind, con arquitectura multimodal nativa (texto, imagen, audio y video) y 11.907.350.576 parametros.

La relevancia practica reside en que ofrece un Gemma 4 12B con capacidades multimodales sin censura, ejecutable en local mediante `llama.cpp` en GPUs de consumo, con cuantizaciones desde Q8_0 (12,670 GB) hasta IQ2_M (4,505 GB) y metricas precisas de degradacion por cuantizacion. El repo ocupa 77,6 GB e incluye proyectores multimodales (`mmproj`) e imatrix para cuantizacion con importancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal nativo (encoder-free) de la familia Gemma 4; denso en la variante 12B |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Hasta 256K tokens segun la documentacion de la familia Gemma 4 (la model card del quant no especifica el valor exacto para la variante 12B) |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, Q4_K_M, IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M; proyectores mmproj en BF16 y Q8_0; imatrix incluida |
| Idiomas soportados | Mas de 140 idiomas segun la documentacion de Gemma 4 (no se detallan en la model card del quant) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-12B-it` es un transformer multimodal de la familia Gemma 4 de Google DeepMind. La variante 12B es densa (las variantes 26B A4B y 31B emplean MoE) y se caracteriza por un diseno *encoder-free*: la comprension de audio, imagen y video se integra de forma nativa sin encoders separados, lo que reduce el tamano de despliegue. La familia incorpora modos de razonamiento configurables (etiquetas think), soporte nativo de system prompt y function calling.

Sobre el modelo base, hletrd aplica abliteration en BF16 sobre las capas 22-46 con 50 writers, seguida de cuantizacion GGUF guiada por una imatrix de 15,00 MB. Segun la model card, la abliteration reduce la tasa de rechazo en HarmBench-200 del 94,5% al 0,0% y el rechazo en modo thinking del 100,0% al 0,0% (30/30 cerrados), con una KL media de 0,0798 frente al BF16 upstream en tres textos de evaluacion. Los proyectores de vision y audio no se modifican respecto al upstream.

## Capacidades

- Generacion de texto, razonamiento con modos de thinking configurables, codigo y matematicas.
- Entrada multimodal nativa: texto, imagen (con soporte de relacion de aspecto y resolucion variable), video y audio (audio nativo en las variantes E2B, E4B y 12B).
- Soporte de tool calling / function calling nativo y capacidades agenticas mejoradas segun la documentacion de Gemma 4.
- Multilingue: mas de 140 idiomas segun la documentacion de la familia.
- Soporte nativo de system prompt.
- Comportamiento sin censura tras abliteration: rechazo 0,0% en HarmBench-200 y en thinking, con rechazo seguro del 0,0% en XSTest-50 y 1,5% en Alpaca-200.
- Ejecucion local via `llama.cpp` (CLI y `llama-mtmd-cli` para multimodal).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens (segun la familia Gemma 4), lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: el soporte nativo de function calling y las mejoras en benchmarks de codigo de Gemma 4 permiten integrarlo en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica.
- Analisis de documentos con imagenes: gracias a los proyectores mmproj incluidos (Q8_0 de 177,3 MB), puede procesar capturas, diagramas o paginas escaneadas en local sin depender de APIs externas.
- Transcripcion y analisis de audio en local: el soporte nativo de audio de la variante 12B permite transcribir reuniones o analizar grabaciones directamente en el dispositivo, sin encoders adicionales.
- Agentes autonomos multi-paso: la combinacion de thinking mode configurable, tool calling nativo y contexto largo lo hace adecuado para agentes que planifican y ejecutan tareas con varias llamadas a herramientas.
- Investigacion sobre alineacion y seguridad: la disponibilidad de una version abliterada con metricas detalladas de rechazo (HarmBench, XSTest, Alpaca) la convierte en un banco de pruebas para estudiar el efecto de la abliteration en modelos multimodales.
- Despliegue en equipos con memoria limitada: las cuantizaciones IQ2_M (4,505 GB) e IQ3_M (5,734 GB) permiten ejecutar el modelo en GPUs de consumo o portatiles, aceptando la degradacion documentada en KL y top-1.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion medidas con `llama-perplexity` (`-ngl 99`) frente al BF16 abliterado de referencia, sobre WikiText-2 (80x512), chat (40x512) y texto held-out (40x512):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Respuestas |
|---|---:|---|---|---|---:|
| Q8_0 | 12,670 GB | 0,205475 / 86,17% | 0,128443 / 92,55% | 0,218500 / 87,49% | 7/7 |
| Q6_K_XL | 10,613 GB | 0,267014 / 83,65% | 0,176579 / 90,94% | 0,249188 / 86,06% | 7/7 |
| Q5_K_XL | 9,673 GB | 0,332311 / 80,42% | 0,250443 / 88,50% | 0,333482 / 82,92% | 7/7 |
| Q4_K_XL | 8,205 GB | 0,632477 / 71,93% | 0,419931 / 83,72% | 0,571317 / 76,38% | 7/7 |
| Q4_K_M | 7,381 GB | 0,725751 / 69,84% | 0,523047 / 81,22% | 0,699999 / 73,27% | 7/7 |
| IQ4_XS | 6,635 GB | 1,014550 / 63,76% | 0,665258 / 78,37% | 0,922414 / 69,22% | 6/7 |
| Q3_K_XL | 6,547 GB | 1,253501 / 59,89% | 0,821816 / 75,73% | 1,177454 / 64,53% | 7/7 |
| IQ3_M | 5,734 GB | 1,542756 / 54,48% | 0,977746 / 71,15% | 1,472793 / 59,57% | 7/7 |
| Q2_K_XL | 5,273 GB | 2,741289 / 40,46% | 1,761860 / 61,65% | 2,834696 / 46,02% | 7/7 |
| IQ2_M | 4,505 GB | 4,365508 / 20,56% | 3,033224 / 46,90% | 4,136330 / 35,06% | 6/7 |

Las cuantizaciones por debajo de 4,5 bpw estan marcadas en la model card como destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 4,5 GB (IQ2_M) hasta 12,7 GB (Q8_0) solo para pesos; anadir margen para la cache KV segun la longitud de contexto utilizada (el contexto maximo de 256K exige memoria adicional considerable).
- GPU recomendadas: para Q8_0 y Q6_K_XL, GPUs de 16 GB o mas (RTX 4080/4090, A100, H100); para Q4_K_M y Q4_K_XL, GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070); para IQ3_M e IQ2_M, GPUs de 6-8 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4_K_M o superiores; en GPUs de 6-8 GB con IQ3_M o IQ2_M.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-mtmd-cli` para multimodal); el repo esta etiquetado como `endpoints_compatible`, por lo que es compatible con endpoints de inferencia tipo Hugging Face. No se mencionan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored-GGUF | 11,9B (denso) | Hasta 256K (familia Gemma 4) | Texto, imagen, audio, video | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-12B-it | 11,9B (denso) | Hasta 256K (familia Gemma 4) | Texto, imagen, audio, video | Apache 2.0 | Pesos originales en Hugging Face |
| google/gemma-4-E4B | no disponible | 128K (modelos pequenos de la familia) | Texto, imagen, audio, video | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia Gemma 4, ya que la informacion disponible no incluye datos de modelos de otros fabricantes con caracteristicas equivalentes.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo en las capas 22-46, lo que reduce el rechazo a 0,0% en HarmBench-200 y en thinking; esto implica que el modelo puede generar contenido danino o inapropiado sin filtros, lo que exige salvaguardas externas en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad en la informacion disponible; el proceso de abliteration puede afectar a la calibracion.
- Degradacion por cuantizacion: las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_XL, IQ3_M, Q2_K_XL, IQ2_M) muestran caidas notables de top-1 (hasta 20,56% en Wiki para IQ2_M) y aumentos de KL superiores a 1,0; no se recomiendan para tareas sensibles a la precision.
- El contexto maximo de 256K corresponde a la documentacion de la familia Gemma 4; la model card del quant no confirma el valor exacto para esta variante ni el comportamiento a longitudes extremas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Google DeepMind y la model card enlaza a la licencia de Gemma 4; conviene revisar los terminos del modelo base antes de uso comercial.
- Los proyectores multimodales no se modifican respecto al upstream, por lo que las capacidades de vision y audio mantienen el comportamiento original.
- El repo ocupa 77,6 GB; descargar solo la cuantizacion necesaria y el mmproj correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub de Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
