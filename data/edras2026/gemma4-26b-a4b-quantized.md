# Edras2026/gemma4-26b-a4b-quantized

## Resumen

`Edras2026/gemma4-26b-a4b-quantized` es una cuantizacion en formato GGUF, generada con la tecnica de imatrix, del modelo base `limloop/waifu-heretic-26b-a4b`. El nombre del repositorio sugiere que el modelo subyacente pertenece a la familia Gemma 4 en su variante 26B-A4B, es decir, una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y unos 4.000 millones activos por token. El autor de la cuantizacion es el usuario Edras2026 y el modelo se publica bajo licencia Apache 2.0.

El modelo esta etiquetado como conversacional y compatible con endpoints, lo que indica que esta pensado para su despliegue en servidores de inferencia que aceptan el formato GGUF. El repositorio tiene un tamano de 69,2 GB, coherente con un conjunto de cuantizaciones de un modelo MoE de ~26B de parametros. El acceso es restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar los pesos.

La relevancia de esta ficha radica en que documenta una cuantizacion de terceros de un modelo base derivado, con informacion limitada sobre el proceso de entrenamiento original y sin resultados de benchmarks publicados en la informacion disponible. Cualquier evaluacion de produccion deberia remitirse al modelo base y a sus cuantizaciones de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun el nombre del modelo y las etiquetas `moe` y `gemma4` |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (segun el sufijo `a4b` del nombre; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | `limloop/waifu-heretic-26b-a4b` |
| Tamano del repositorio | 69,2 GB |
| Acceso | Restringido (gated) |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es, segun las etiquetas del repositorio, una mezcla de expertos de la familia Gemma 4 con 26B de parametros totales y aproximadamente 4B activos por token. En una MoE de este tipo, cada token se enruta a un subconjunto de expertos, de modo que el coste computacional por token se aproxima al de un modelo denso de ~4B mientras la capacidad total de parametros se mantiene en ~26B. Esta combinacion suele ofrecer un buen equilibrio entre calidad y coste de inferencia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas concretas del modelo base. El proceso de cuantizacion documentado es el uso de imatrix, una tecnica que calibra los factores de cuantizacion por capa utilizando estadisticas de activacion, lo que habitualmente reduce la perdida de calidad en cuantizaciones agresivas respecto a la cuantizacion uniforme. El modelo base `limloop/waifu-heretic-26b-a4b` parece ser un fine-tuning de caracter conversacional o de rol, a juzgar por su nombre, aunque no se proporcionan detalles del dataset de ajuste.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational`.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible, aunque es esperable en un modelo de la familia Gemma.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints de inferencia: si, segun la etiqueta `endpoints_compatible`.

## Casos de uso

- Despliegue conversacional en servidor: el formato GGUF y la etiqueta `endpoints_compatible` permiten servirlo con motores como llama.cpp o vLLM (con soporte GGUF) detras de una API compatible con OpenAI. La naturaleza MoE con ~4B activos reduce el coste por token frente a un denso de 26B.
- Prototipado local en estaciones de trabajo: al ser GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con suficiente RAM o VRAM, lo que facilita pruebas de calidad antes de escalar a produccion.
- Evaluacion de cuantizaciones: el uso de imatrix permite comparar la calidad de esta cuantizacion frente a otras del mismo modelo base, un caso de uso habitual en equipos que buscan el mejor compromiso tamano/calidad.
- Fine-tuning o adaptacion posterior: al estar bajo Apache 2.0, el modelo puede servir como punto de partida para ajustes especificos de dominio, siempre que se respeten las condiciones de acceso del repositorio gated.
- Chat de rol o asistente personal: el nombre del modelo base (`waifu-heretic`) sugiere un ajuste orientado a conversacion de personaje; puede usarse en aplicaciones de chat con personalidad definida.
- Integracion en pipelines de inferencia con cuantizacion: el formato GGUF permite integrarse en flujos de despliegue que ya utilizan llama.cpp o servidores GGUF, sin necesidad de conversion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del nivel de cuantizacion elegido. Para un modelo MoE de ~26B totales con ~4B activos, una cuantizacion Q4_K_M suele requerir del orden de 15-18 GB de VRAM/RAM; Q8_0 se aproxima a 26-28 GB. No se dispone de niveles concretos en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano, una RTX 4090 (24 GB) podria ejecutar cuantizaciones Q4 con offload parcial; A100 40/80 GB y H100 permitirian cuantizaciones mayores y mayor throughput.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantizaciones Q4 y offload de capas a CPU; no confirmado.
- Opciones de despliegue: llama.cpp, Ollama, servidores GGUF compatibles con endpoints; vLLM con soporte GGUF segun version.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Edras2026/gemma4-26b-a4b-quantized | ~26B totales / ~4B activos (MoE) | No disponible | Apache 2.0 | GGUF (imatrix) | Cuantizacion de terceros, acceso gated |
| limloop/waifu-heretic-26b-a4b | ~26B totales / ~4B activos (MoE) | No disponible | No disponible | No disponible | Modelo base del que deriva esta cuantizacion |
| Gemma 4 26B-A4B (referencia de familia) | ~26B totales / ~4B activos (MoE) | No disponible | Apache 2.0 (segun familia Gemma) | Safetensors / GGUF | Modelo original de la familia; datos no confirmados en esta ficha |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Informacion incompleta: no se documentan contexto, idiomas, niveles de cuantizacion ni detalles de entrenamiento en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; como cualquier modelo generativo, debe validarse en el dominio de uso.
- Sesgos conocidos: no disponibles. El nombre del modelo base (`waifu-heretic`) sugiere un ajuste de rol que puede introducir sesgos de estilo o contenido; se recomienda revision antes de uso en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del acceso gated y las licencias del modelo base.
- Cuantizacion de terceros: al no ser una cuantizacion oficial, la calidad puede variar respecto a las publicadas por el autor original; conviene validar con evaluaciones propias.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estandar, por lo que no debe asumirse calidad sin evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Edras2026/gemma4-26b-a4b-quantized
- Modelo base: https://huggingface.co/limloop/waifu-heretic-26b-a4b
