# MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF

## Resumen

Wicked NemoChonk 95B-A7B Mistral 5 Nano GGUF es una cuantización en formato GGUF del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por Mistral AI y distribuido por el usuario MouseWurX bajo el método propio de cuantización WickTrim. El modelo original es un transformer de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parámetros totales y 7.000 millones de parámetros activos (A7B), lo que permite inferencia con un coste computacional equivalente a un modelo de 7B pese a la capacidad de representación de uno de 95B.

La relevancia de esta publicación reside en que comprime los 53 GB del release oficial de Mistral hasta 27,3 GB (IQ2_XXS) manteniendo, según el autor, entre el 84,7 % y el 95,7 % de coincidencia en la predicción del siguiente token respecto al modelo completo, según el tipo de contenido evaluado. La versión de 45,9 GB (IQ3_M) alcanza el 94,1 % en Wikipedia y el 95,7 % en código no-C. Además, la model card indica capacidad de visión mediante un archivo adicional, lo que amplía su aplicabilidad a tareas multimodales locales.

El contexto, los idiomas soportados y la mayoría de especificaciones técnicas del modelo base no se detallan en la información disponible; la ficha recoge únicamente los datos verificables de la model card y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con cuantización mixta e imatrix: IQ2_XXS (27,3 GB y 29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license ("other") |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Tamaño del repositorio | 273,4 GB |
| Capacidad de visión | Sí, mediante un archivo adicional |
| Pipeline | text-generation |
| Descargas | 53.345 |
| Fecha de creación | 2026-12-23 |
| Fecha de actualización | 2026-12-29 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de 95.192.439.439 parámetros totales, de los cuales 7.000 millones se activan por token (A7B). Esta configuración permite que la inferencia en llama.cpp se comporte, en términos de memoria y cómputo de activaciones, como un modelo de 7B, mientras el almacenamiento de pesos requiere el espacio de un modelo de 95B. La model card etiqueta el modelo como "Capable of Vision", lo que indica la presencia de un componente multimodal activable con un archivo extra, aunque la naturaleza exacta de ese componente (encoder visual, proyección o adaptador) no se detalla.

MouseWurX aplica su técnica WickTrim, cuantización mixta con imatrix y precisión mixta (mixed-precision), implementada en las herramientas Lamplight y Lightsmith y documentada en un informe técnico con código en GitHub. El autor señala que el proceso busca minimizar la divergencia respecto al modelo original de Mistral: cuanto menor es el bit-width, mayor es la pérdida de fidelidad, y por eso publica escalones desde IQ2_XXS hasta IQ3_M de modo que el usuario elija el mayor archivo que quepa en su memoria. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO. El modelo base fue anunciado por Mistral el 17 de diciembre de 2026 y sus pesos oficiales se publicaron en el Hub el 17 de diciembre de 2026; los archivos GGUF de WickTrim aparecieron el 23 de diciembre de 2026.

## Capacidades

- Generación de texto conversacional en modalidad multi-turno, según el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento MoE con 7.000 millones de parámetros activos, orientado a tareas complejas con menor coste computacional que un modelo denso equivalente.
- Generación de código: la model card evalúa fidelidad en C y en otros lenguajes de programación, con tasas de coincidencia del 89,2 %–95,7 % según cuantización.
- Capacidad de visión mediante un archivo adicional no incluido en el repo principal (etiqueta "Capable of Vision").
- Compatible con endpoints de inferencia de Hugging Face (tag `endpoints_compatible`).
- Soporte de `llama.cpp` con la opción `--cpu-moe`, que permite descargar los expertos a memoria RAM y mantener en VRAM solo las capas densas.
- No se documenta en la información disponible soporte explícito de tool calling, función calling, agentes o modo thinking.

## Casos de uso

- Ejecución local en hardware de consumo con MoE offload: usando `--cpu-moe` en llama.cpp, los expertos residen en RAM del sistema y solo las capas densas se cargan en VRAM; el archivo 27,3 GB IQ2_XXS necesita 2,7 GB de VRAM con expertos fuera de la tarjeta, lo que hace viable el modelo en una GPU de 8–12 GB acompañada de 32 GB o más de RAM.
- Asistente de código en IDE o pipelines de CI: la versión IQ3_M alcanza el 95,2 % de coincidencia en C y el 95,7 % en otros lenguajes, ofreciendo calidad cercana al modelo completo para autocompletado y revisión de código en entornos locales sin coste de API.
- Generación de documentación y resúmenes de textos largos en un servidor modesto: el modelo comprimido permite procesar lotes de documentos con una memoria VRAM y RAM acotada, sustituyendo a modelos densos de 70B.
- Análisis multimodal local: con el archivo visual adicional, el modelo puede describir imágenes, extraer texto de capturas y responder preguntas visuales en despliegues sin conexión a servicios externos.
- Prototipado de aplicaciones conversacionales con privacidad de datos: la cantidad de 53.345 descargas sugiere un uso real en entornos que requieren que los datos no salgan de la máquina; el modelo se sirve en GGUF por llama.cpp y no requiere claves de API.
- Despliegue en servidores de inferencia con vLLM/TGI/llama.cpp: aunque el modelo está en GGUF, puede servirse con llama.cpp server o mediante conversión a otros formatos; el MoE con 7B activos mantiene un throughput alto por token generado frente a modelos densos equivalentes.
- Evaluación comparativa de cuantizaciones y benchmarking interno: las métricas de coincidencia del siguiente token en Wikipedia y código permiten al equipo elegir el archivo que mejor equilibra calidad y memoria para su aplicación.

## Benchmarks y rendimiento

La model card publica valores de coincidencia en la predicción del siguiente token respecto al modelo Mistral completo, no benchmarks estándar:

| Archivo | Descarga | VRAM (expertos en tarjeta) | VRAM (expertos fuera) | Wikipedia | C | Otros lenguajes |
|---|---|---|---|---|---|---|
| IQ2_XXS | 27,3 GB | 27,0 GB | 2,7 GB | 84,7 % | 89,2 % | 89,6 % |
| IQ2_XXS (2.º) | 29,8 GB | 29,0 GB | 4,6 GB | 85,9 % | 89,8 % | 90,3 % |
| IQ2_M | 34,0 GB | 33,1 GB | 4,6 GB | 88,7 % | 91,6 % | 92,1 % |
| IQ3_XXS | 40,0 GB | 39,1 GB | 4,6 GB | 92,4 % | 94,1 % | 94,3 % |
| IQ3_M | 45,9 GB | 45,1 GB | 4,6 GB | 94,1 % | 95,2 % | 95,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM según cuantización (con expertos en GPU): 27,0 GB (IQ2_XXS 27,3 GB), 29,0 GB (IQ2_XXS 29,8 GB), 33,1 GB (IQ2_M), 39,1 GB (IQ3_XXS), 45,1 GB (IQ3_M).
- VRAM con expertos en CPU (`--cpu-moe`): 2,7 GB en la variante IQ2_XXS de 27,3 GB; 4,6 GB en las variantes de 29,8 GB o más. Requiere suficiente RAM del sistema para alojar el resto de los pesos (hasta ~40 GB en el caso IQ3_M).
- GPU recomendadas: para IQ3_M, se necesitan tarjetas de 48 GB (A6000, L40S, RTX 6000 Ada, A100 40 GB con margen ajustado) o mayores; para IQ2_M e IQ3_XXS, tarjetas de 40–48 GB; para IQ2_XXS, tarjetas de 32 GB (RTX 5090, A100 40 GB sin holgura).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) solo combinando `--cpu-moe` con 32 GB o más de RAM; en tarjetas de 32 GB (RTX 5090) cabe IQ2_XXS con expertos en GPU.
- Despliegue: llama.cpp (formato nativo), Ollama (converted desde GGUF), endpoints de Hugging Face (tag `endpoints_compatible`); vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El autor matiza que la estimación de memoria con expertos fuera de la tarjeta se calculó a partir de los archivos y no se midió con todos los expertos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (Mistral) | 95B | 7B | No disponible | Mistral 5 Ecosystem Open Weight | Safetensors/HF | Release oficial, 53 GB |
| Wicked-NemoChonk-95B-A7B-Mistral-5-Nano GGUF (esta ficha) | 95B | 7B | No disponible | Mistral 5 Ecosystem Open Weight | GGUF, 27,3–45,9 GB | WickTrim, 84,7–95,7 % coincidencia |
| Otros archivos GGUF de la comunidad (no detallados) | No disponible | No disponible | No disponible | No disponible | GGUF | El autor afirma que otros productores se acercan más al original con archivos de ~50 GB |

No se dispone de información sobre modelos comparables en la misma categoría MoE de 95B servidos en GGUF en la información proporcionada.

## Limitaciones y advertencias

- La cuantización pierde fidelidad respecto al modelo completo: la coincidencia mínima es del 84,7 % (IQ2_XXS en Wikipedia), lo que implica divergencia en la generación fuera de esos dominios.
- El autor advierte de que los archivos de 27 y 34 GB pueden entrar en bucles de repetición; el archivo de 40 GB reduce el error a la mitad respecto al de 34 GB.
- No es un release oficial de Mistral: la model card indica explícitamente que Mistral no respalda esta versión.
- La licencia `mistral-5-ecosystem-open-weight-license` es "other"; su texto está en `LICENSE.md` del repo base. Habrá que revisarlo antes de uso comercial.
- La estimación de memoria con `--cpu-moe` no se ha medido en todos los casos; puede requerir ajuste empírico.
- No se documentan idiomas soportados, sesgos ni riesgo de alucinación específicos; el modelo base es de text-generation conversacional y por tanto sujeto a los riesgos habituales.
- La capacidad de visión requiere un archivo adicional; la naturaleza y calidad de ese componente no se detalla.
- Uso en producción: el tamaño de 273,4 GB del repo puede complicar la descarga y el almacenamiento en entornos con cuotas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio WickTrim en GitHub: https://github.com/MouseWurX/WickTrim
- Herramienta Lamplight: https://github.com/MouseWurX/lamplight
- Herramienta Lightsmith: https://github.com/MouseWurX/Lightsmith
- Informe técnico WickTrim: https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Informe Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Página del autor en Hugging Face: https://huggingface.co/MouseWurX
- Anuncio de Mistral (X/Twitter): https://x.com/MistralAI/status/2133583970558263676
- Historial de subidas del release original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/commits/main
- Historial de subidas de este repo: https://huggingface.co/MouseWurX/Wicked-NemoChonk-95B-A7B-Mistral-5-Nano-GGUF/commits/main
- Gráfico de huella de memoria (SVG): https://mousewurx-wicktrim-paper.static.hf.space/graphs/memory-nemochonk.svg
