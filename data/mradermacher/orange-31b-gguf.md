# mradermacher/orange-31b-GGUF

## Resumen

orange-31b es un modelo de lenguaje conversacional de aproximadamente 30.700 millones de parametros, publicado por el usuario selfembargo y cuantizado a formato GGUF por mradermacher. Segun las etiquetas de su model card, esta disenado especificamente para mantener una "persona persistente" a lo largo de conversaciones de largo horizonte (long-horizon), un caso de uso orientado a asistentes con identidad estable y coherencia en dialogos prolongados. La etiqueta "gemma4" sugiere que se construye sobre la familia Gemma de Google, si bien no se detalla el proceso de entrenamiento ni la arquitectura exacta en la informacion disponible.

El repositorio que nos ocupa no contiene los pesos originales, sino las cuantizaciones estaticas generadas por mradermacher a partir del modelo base selfembargo/orange-31b. Se ofrecen once variantes GGUF que van desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB), lo que permite desplegar el modelo en un espectro amplio de hardware, desde equipos con GPU de consumo hasta servidores. El modelo base se distribuye bajo licencia Gemma y esta etiquetado unicamente para ingles.

La relevancia de esta ficha radica en que facilita la evaluacion rapida de un modelo orientado a personalidad persistente, un nicho poco cubierto por los modelos generalistas, y en que ofrece una ruta practica de despliegue local mediante llama.cpp u Ollama gracias a las cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" en la model card; presumiblemente transformer de la familia Gemma, sin confirmar) |
| Parametros totales | 30.697.345.596 (30,7 B, dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (estaticas); existe tambien un repositorio de cuantizaciones ponderadas/imatrix (i1-GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | gemma |
| Formato de pesos | GGUF (cuantizaciones); el modelo base original presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base. La etiqueta "gemma4" en la model card apunta a un modelo derivado de la familia Gemma 4 de Google, lo que implicaria una arquitectura transformer decoder-only, pero este extremo no se confirma en la informacion proporcionada. Tampoco se especifican el numero de capas, la dimension oculta, el numero de cabezas de atencion ni la longitud de contexto nativa.

En cuanto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Las etiquetas "personality", "persistent-persona" y "long-horizon" indican que el ajuste esta orientado a mantener una identidad conversacional estable, pero no se detalla la metodologia. El repositorio de mradermacher documenta el proceso de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y confirma que las cuantizaciones son estaticas, con una variante adicional ponderada/imatrix publicada por separado.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en mantener una persona persistente y coherente a lo largo de interacciones largas.
- Dialogo multi-turno de largo horizonte (long-horizon), segun las etiquetas del modelo.
- Capacidades de razonamiento y codigo: no documentadas en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Asistentes con personalidad estable: el modelo esta etiquetado como "persistent-persona", por lo que es adecuado para chatbots que deben mantener un tono, estilo y caracter consistentes durante sesiones prolongadas, sin deriva de identidad entre turnos.
- Companeros conversacionales de largo plazo: aplicaciones de acompanamiento o role-play donde la coherencia de la persona a lo largo de dias o semanas es el requisito principal, apoyandose en la orientacion "long-horizon" del modelo.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M (18,8 GB) y Q5_K_M (21,9 GB) permiten ejecutar el modelo en GPUs de consumo de gama alta con 24 GB de VRAM, sin depender de servicios en la nube.
- Prototipado rapido de agentes conversacionales: la disponibilidad de variantes desde Q2_K (12,0 GB) hasta Q8_0 (32,7 GB) permite ajustar el equilibrio calidad/recursos segun la fase de desarrollo.
- Investigacion sobre personalidad en LLM: el modelo sirve como objeto de estudio para medir la estabilidad de la persona y la coherencia en dialogos extensos, dado su enfoque declarado en ese aspecto.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece once variantes GGUF del mismo modelo, lo que facilita experimentos controlados sobre el impacto de la cuantizacion en la calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de cuantizacion): Q2_K ~12 GB, Q3_K_S ~14 GB, Q3_K_M ~15,4 GB, Q3_K_L ~16,7 GB, IQ4_XS ~17 GB, Q4_K_S ~17,9 GB, Q4_K_M ~18,8 GB, Q5_K_S ~21,4 GB, Q5_K_M ~21,9 GB, Q6_K ~25,3 GB, Q8_0 ~32,7 GB. Estas cifras corresponden al tamano del archivo; la VRAM real requerida anade el espacio para el contexto KV cache.
- GPU recomendadas: para Q4_K_M y Q5_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda A100 40 GB, H100 o RTX 6000 Ada (48 GB).
- Cabe en GPU de consumo: si, en modelos con 24 GB de VRAM para cuantizaciones hasta Q5_K_M; las variantes Q2_K a Q4_K_S podrian caber en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers, por lo que tambien puede servirse con vLLM o TGI a partir de los pesos originales (no incluidos en este repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, arquitectura) que permitan una comparativa rigurosa con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo derivado de Gemma, podria heredar sesgos de esa familia, pero no se confirma.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks ni evaluaciones publicadas.
- Limitaciones de contexto o idioma: el modelo esta etiquetado unicamente para ingles; la longitud de contexto no se especifica, lo que impide garantizar el comportamiento en dialogos muy largos pese a la orientacion "long-horizon".
- Restricciones de licencia: la licencia es "gemma", sujeta a los terminos de uso de Gemma de Google; es necesario revisar dichos terminos antes de un uso comercial, ya que pueden incluir restricciones de uso aceptable y obligaciones de atribucion.
- Caveats para produccion: no hay informacion sobre tool calling, agentes ni capacidades de codigo, por lo que no deberia asumirse su idoneidad para esos casos; el repositorio contiene solo cuantizaciones GGUF, no los pesos originales; y la ausencia de benchmarks impide estimar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/orange-31b-GGUF
- Modelo base: https://huggingface.co/selfembargo/orange-31b
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/orange-31b-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#orange-31b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
