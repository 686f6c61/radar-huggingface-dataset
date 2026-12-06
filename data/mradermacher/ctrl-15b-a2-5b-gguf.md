# mradermacher/CTRL-15B-A2.5B-GGUF

## Resumen

CTRL-15B-A2.5B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por expedient-ai, publicado bajo licencia Apache 2.0. Cuenta con 15.002.556.640 parametros totales y, segun la nomenclatura del nombre, aproximadamente 2.500 millones de parametros activos por token, lo que lo situa en la categoria de modelos MoE con activacion dispersa. Esta disenado para tareas conversacionales y de contexto largo, segun indican las etiquetas de la model card (moe, long-context, conversational).

El modelo base fue entrenado aparentemente sobre el dataset NousResearch/arete-data-pairs, lo que sugiere un enfoque en pares de instruccion-respuesta de alta calidad. La ficha que nos ocupa corresponde a la version cuantizada en formato GGUF publicada por mradermacher, un conocido cuantizador de la comunidad que distribuye pesos optimizados para inferencia local con llama.cpp y herramientas compatibles.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de 15B parametros totales con solo ~2.5B activos en hardware de consumo, manteniendo una ventana de contexto potencialmente larga. Sin embargo, la informacion publicada es escasa: no se detallan la arquitectura exacta, el numero de tokens de entrenamiento ni resultados de benchmarks, por lo que muchas especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun etiqueta "moe" de la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | ~2.5B (inferido del nombre del modelo; no confirmado en la model card) |
| Longitud de contexto | no disponible (etiqueta "long-context" sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas; no hay quants con imatrix) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); pesos originales del modelo base presumiblemente en safetensors |
| Tamano del repo | 102.5 GB (incluye todas las cuantizaciones) |
| Dataset de entrenamiento | NousResearch/arete-data-pairs |
| Modelo base | expedient-ai/CTRL-15B-A2.5B |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como "moe" (mezcla de expertos) y "long-context", pero no proporciona detalles sobre el numero de expertos, la estrategia de enrutamiento, el numero de capas ni el tipo de atencion. El nombre "15B-A2.5B" sigue la convencion habitual en modelos MoE (parametros totales - parametros activos), lo que indica que en cada paso de inferencia se activan aproximadamente 2.500 millones de parametros, reduciendo el coste computacional frente a un modelo denso de 15B.

En cuanto al entrenamiento, solo se conoce el dataset utilizado: NousResearch/arete-data-pairs, un conjunto de pares de instruccion-respuesta. No se especifica el numero de tokens, la composicion del corpus, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y entrenado sobre pares de instruccion-respuesta, lo que sugiere uso en dialogos multi-turno.
- Razonamiento y respuesta a instrucciones: el formato de dataset (pares) apunta a un ajuste para seguir instrucciones, aunque no hay benchmarks que lo confirmen.
- Contexto largo: la etiqueta "long-context" indica soporte para ventanas extendidas, si bien no se especifica la longitud exacta.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`; no se declara soporte para castellano ni otros idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno gracias a su ajuste sobre pares de instruccion-respuesta y su etiqueta "conversational", adecuado para chatbots de soporte en entornos de habla inglesa.
- Inferencia local en hardware de consumo: al ser un MoE con ~2.5B parametros activos y disponer de cuantizaciones desde Q2_K (5.7 GB), puede ejecutarse en GPUs consumer con 8-16 GB de VRAM mediante llama.cpp u Ollama, lo que lo hace util para prototipado offline.
- Procesamiento de documentos largos en ingles: la etiqueta "long-context" sugiere su uso para resumir o extraer informacion de textos extensos, aunque la longitud exacta debe validarse empiricamente.
- Generacion de texto asistida en pipelines de bajo coste: al activar solo ~2.5B parametros por token, el coste de inferencia es menor que el de un modelo denso de 15B, lo que lo hace atractivo para servicios de generacion de texto a gran escala.
- Experimentacion e investigacion en MoE: util para investigadores que quieran estudiar el comportamiento de modelos MoE pequenos con licencia permisiva Apache 2.0.
- Despliegue en entornos con restricciones de licencia: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales, adecuado para productos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de archivo GGUF):
  - Q2_K: ~5.7 GB
  - Q3_K_S: ~6.7 GB
  - Q4_K_S: ~8.7 GB
  - Q4_K_M: ~9.2 GB
  - Q5_K_M: ~10.8 GB
  - Q6_K: ~12.4 GB
  - Q8_0: ~16.1 GB
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB; para Q8_0 se recomienda RTX 4080/4090 (16-24 GB) o A100/H100 en entornos de servidor.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando cuantizaciones Q2_K a Q4_K_S; con 16 GB se puede usar Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors podria servirse con vLLM o TGI si soporta la arquitectura MoE concreta (no confirmado).
- Latencia y throughput: no disponibles; al activar ~2.5B parametros por token se espera un throughput superior al de un modelo denso de 15B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| CTRL-15B-A2.5B (este) | ~15B | ~2.5B | no disponible | Apache 2.0 | GGUF, safetensors |
| Mixtral 8x7B | ~46.7B | ~12.9B | 32K | Apache 2.0 | safetensors, GGUF |
| Qwen1.5-MoE-A2.7B | ~14.3B | ~2.7B | 32K | Apache 2.0 | safetensors, GGUF |
| DeepSeek-V2-Lite | ~15.7B | ~2.4B | 32K | DeepSeek License | safetensors |

La comparativa se basa en caracteristicas publicas de modelos MoE de tamano similar; no se dispone de resultados de benchmarks de CTRL-15B-A2.5B para comparar rendimiento real. Qwen1.5-MoE-A2.7B y DeepSeek-V2-Lite son las alternativas mas cercanas en parametros activos, aunque sus licencias y contextos declarados difieren.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset no descrito en detalle, se desconoce la composicion y los posibles sesgos.
- Riesgo de alucinacion: no cuantificado; sin benchmarks ni evaluaciones publicadas, el riesgo es desconocido.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas es presumiblemente pobre.
- Limitaciones de contexto: la etiqueta "long-context" no viene acompanada de una cifra concreta, por lo que la ventana real debe validarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base (expedient-ai/CTRL-15B-A2.5B) por si hubiera terminos adicionales.
- Caveats para produccion: informacion muy escasa (sin benchmarks, sin detalles de arquitectura, sin documentacion de tool calling); no se recomienda su uso en produccion sin una evaluacion empirica previa.
- Cuantizaciones: no hay quants con imatrix disponibles; las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad segun las notas del cuantizador.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/CTRL-15B-A2.5B-GGUF
- Modelo base: https://huggingface.co/expedient-ai/CTRL-15B-A2.5B
- Dataset: https://huggingface.co/datasets/NousResearch/arete-data-pairs
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#CTRL-15B-A2.5B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
