# mradermacher/gmax-mini-2b-GGUF

## Resumen

`mradermacher/gmax-mini-2b-GGUF` es la version cuantizada en formato GGUF del modelo `GMAX-MINI/gmax-mini-2b`, publicada por el usuario mradermacher, conocido por generar y distribuir cuantizaciones GGUF de modelos abiertos. El modelo original es un modelo de 2.000 millones de parametros (segun el nombre del identificador) afinado mediante LoRA y SFT, orientado a conversacion, codigo y arabe egipcio, segun las etiquetas de la model card. La cuantizacion permite ejecutar el modelo en hardware de consumo con llama.cpp y motores compatibles con GGUF.

El modelo base se distribuye bajo licencia Apache 2.0 y soporta los idiomas arabe e ingles (`ar`, `en`). Esta version GGUF ofrece un abanico de cuantizaciones estaticas desde Q2_K (1,1 GB) hasta f16 (3,9 GB), lo que facilita su despliegue en equipos con poca VRAM o incluso en CPU. Su relevancia radica en que un modelo de 2B con soporte de arabe egipcio y codigo, cuantizado a partir de 1,1 GB, es un candidato practico para aplicaciones locales y para tareas de conversacion en entornos con recursos limitados.

La informacion disponible no incluye longitud de contexto, datos de entrenamiento, benchmarks ni detalles de arquitectura mas alla de las etiquetas de la model card; por tanto, muchos campos de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferida del uso de `transformers` y GGUF; detalles no disponibles) |
| Parametros totales | 2B (segun el identificador `gmax-mini-2b`; recuento sin verificar) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Arabe (incluye arabe egipcio) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en formato transformers |

## Arquitectura y entrenamiento

La model card solo indica que el modelo base `GMAX-MINI/gmax-mini-2b` fue afinado mediante LoRA y SFT (supervised fine-tuning), y que esta version GGUF ha sido convertida y cuantizada por mradermacher a partir del modelo en formato Hugging Face. No se proporciona informacion sobre la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las cuantizaciones son estaticas; la model card senala que las cuantizaciones ponderadas o con imatrix no estan disponibles por parte de este autor en el momento de la publicacion. Los ficheros GGUF se ofrecen en 12 variantes con tamanos desde 1,1 GB (Q2_K y Q3_K_S) hasta 3,9 GB (f16).

## Capacidades

- Generacion de texto conversacional en arabe (incluido arabe egipcio) e ingles.
- Soporte de codigo, segun la etiqueta `code` de la model card.
- Afinado mediante LoRA y SFT, lo que sugiere especializacion en instrucciones y conversacion.
- Formato compatible con `transformers` y con motores GGUF (llama.cpp, Ollama, etc.).
- No se documentan capacidades de vision, audio, tool calling, agentes, modo de razonamiento ni etiquetas think.
- Capacidades multilingues limitadas segun la model card a `ar` y `en`.

## Casos de uso

- Chat conversacional local en arabe egipcio: el modelo puede atender conversaciones en dialecto egipcio e ingles en entornos sin conexion, ejecutandose en CPU o en GPU de gama baja gracias a las cuantizaciones de 1,1-1,5 GB.
- Generacion y asistencia de codigo en entornos restringidos: la etiqueta `code` indica soporte para tareas de programacion; con Q4_K_M (1,4 GB) se puede integrar en editores o scripts locales sin depender de la nube.
- Prototipado rapido de asistentes: al ser un modelo de 2B, permite experimentar con pipelines de `transformers` y GGUF con muy poca infraestructura antes de escalar a modelos mayores.
- Investigacion sobre modelos en arabe: util como linea base de 2B para evaluar dialectos arabes en tareas de generacion, dado el escaso numero de modelos abiertos con soporte explicito de arabe egipcio.
- Despliegue en dispositivos con memoria limitada: las variantes Q2_K y Q3_K_S (1,1 GB) permiten ejecutar el modelo en ordenadores con 4-8 GB de RAM.
- Educacion y experimentacion con cuantizacion: la variedad de 12 formatos GGUF permite comparar calidad y rendimiento entre cuantizaciones en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,1-1,3 GB para Q2_K, Q3_K_S y Q4_K_S; 1,4-1,5 GB para Q4_K_M, Q5_K_S y Q5_K_M; 1,7 GB para Q6_K; 2,1 GB para Q8_0; 3,9 GB para f16 (mas overhead de contexto y KV cache no especificado).
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM para cuantizaciones Q4-Q8; GPU de consumo como RTX 3060, RTX 4060, RTX 4090 o superiores son adecuadas; tambien es viable en CPU.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4-8 GB de VRAM puede ejecutar las cuantizaciones recomendadas (Q4_K_M, Q5_K_M).
- Opciones de despliegue: llama.cpp, Ollama, motores compatibles con GGUF y `transformers` para el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gmax-mini-2b (esta ficha) | 2B | no disponible | Apache 2.0 | GGUF y transformers |
| Qwen2.5-1.5B / 3B | 1,5B / 3B | no disponible en esta ficha | Apache 2.0 (segun version) | GGUF y transformers |
| Llama 3.2 1B / 3B | 1B / 3B | no disponible en esta ficha | Licencia Llama | GGUF y transformers |
| Gemma 2 2B | 2B | no disponible en esta ficha | Gemma license | GGUF y transformers |

Los modelos comparables se citan por categoria y tamano; no se dispone de datos de rendimiento ni de contexto para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que la calidad real del modelo es desconocida.
- El soporte linguistico se limita a arabe (incluido egipcio) e ingles; no se documentan otros idiomas.
- La longitud de contexto no esta especificada, lo que impide garantizar conversaciones multi-turno largas.
- Riesgo de alucinacion inherente a modelos de 2B sin datos de evaluacion publicados.
- Las cuantizaciones de baja precision (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; la model card recomienda Q4_K_M o Q4_K_S como opciones rapidas.
- El modelo procede de un afinado LoRA/SFT del que no se detallan datos de entrenamiento, sesgos ni composicion del dataset.
- La licencia Apache 2.0 permite uso comercial, pero no se dispone de informacion sobre restricciones adicionales del modelo base.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de los pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/gmax-mini-2b-GGUF
- Modelo base: https://huggingface.co/GMAX-MINI/gmax-mini-2b
- Pagina de vision general de cuantizaciones del autor: https://hf.tst.eu/model#gmax-mini-2b-GGUF
- Repositorio de solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
