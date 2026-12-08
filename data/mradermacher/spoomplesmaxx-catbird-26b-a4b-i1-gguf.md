# mradermacher/spoomplesmaxx-catbird-26B-A4B-i1-GGUF

## Resumen

spoomplesmaxx-catbird-26B-A4B es un modelo de lenguaje publicado por el usuario aimeri en Hugging Face y cuantizado en formato GGUF por mradermacher. Por el nombre se infiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26 mil millones de parametros totales y 4 mil millones de parametros activos por token, aunque esta informacion no se confirma en la documentacion disponible. El repositorio objeto de esta ficha contiene unicamente los pesos cuantizados, no el modelo original.

La relevancia de esta ficha es limitada desde el punto de vista tecnico: el repositorio no incluye model card descriptiva, no declara licencia, no especifica idiomas soportados ni pipeline, y no cuenta con descargas ni interacciones en el momento de la consulta. La informacion disponible se reduce a metadatos de cuantizacion (lista de tipos de quant generados, uso de imatrix) y a la referencia al modelo base.

Se trata, por tanto, de un artefacto de cuantizacion derivado, no de un modelo con documentacion propia. Cualquier evaluacion de capacidades, entrenamiento o rendimiento debe remitirse al modelo original de aimeri, cuya model card no forma parte de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A4B del nombre; no confirmada en la documentacion) |
| Parametros totales | 28.444.095 (dato de safetensors del repo, probablemente parcial o erroneo); el nombre indica 26B |
| Parametros activos | 4B (inferido del sufijo A4B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones weighted/imatrix) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni las tecnicas de alineacion (RLHF, DPO u otras) empleadas en el modelo original. El nombre del repositorio sugiere una arquitectura de mezcla de expertos con 26B de parametros totales y 4B activos, patron habitual en modelos tipo MoE dispersos, pero no hay confirmacion documental en la informacion proporcionada.

Lo unico verificable es el proceso de cuantizacion: mradermacher ha generado las cuantizaciones GGUF a partir del modelo base de aimeri empleando pesos ponderados con matriz de importancia (imatrix), segun los metadatos del README. El repositorio ocupa 0,1 GB, un tamano coherente con un conjunto de cuantizaciones de baja calidad (Q2, Q3, IQ1, IQ2) mas que con un modelo de 26B en precision completa.

## Capacidades

- No se han documentado capacidades especificas en la informacion disponible.
- Se desconoce si soporta tool calling o function calling.
- Se desconoce si soporta razonamiento multi-paso o uso como agente.
- Se desconoce el soporte multilingue.
- Se desconoce si dispone de modo de razonamiento extendido, vision o audio.
- Por el nombre y el ecosistema de cuantizacion, se asume generacion de texto autoregresiva estandar, sin confirmacion.

## Casos de uso

- Evaluacion local en hardware de consumo: las cuantizaciones Q2 y Q3 permiten probar un modelo de supuesta arquitectura MoE de 26B en equipos con VRAM limitada, aunque con perdida de calidad significativa.
- Experimentacion con llama.cpp u Ollama: al estar en formato GGUF, puede cargarse en estos runners para pruebas de inferencia basica.
- Comparacion de degradacion por cuantizacion: util para estudiar como afectan IQ1/IQ2/Q3 a la perplejidad frente a Q4/Q5 en un mismo modelo base.
- Prototipado de pipelines de cuantizacion: sirve como ejemplo de generacion masiva de quants con imatrix para quienes automatizan este flujo.
- Investigacion sobre modelos MoE dispersos: si se confirma la arquitectura A4B, permite estudiar el comportamiento de activacion de expertos en entornos con poca memoria.
- Pruebas de integracion en herramientas de inferencia locales: validar compatibilidad de GGUF con distintos backends antes de adoptar el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion elegida. Para un modelo de 26B, Q2_K ronda los 9-11 GB, Q3_K_M los 13-15 GB, Q4_K_M los 16-18 GB y Q6_K los 21-23 GB (estimaciones orientativas, no confirmadas para este modelo).
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones Q4 y Q5; A100 40/80 GB o H100 para Q6 y precision superior.
- GPU de consumo: cabe en RTX 3090/4090 con cuantizaciones Q2 a Q5; en GPUs de 8-12 GB solo las cuantizaciones IQ1/IQ2/Q3 mas agresivas.
- Despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. vLLM y TGI requeririan los pesos originales en safetensors, no incluidos aqui.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B (este) | 26B (segun nombre) | 4B (segun nombre) | no disponible | no disponible | GGUF |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay descripcion de capacidades, limites ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial permitido; es un riesgo legal relevante.
- Idiomas no especificados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Inconsistencia en el recuento de parametros: el dato de safetensors (28,4 M) no cuadra con el nombre (26B), lo que sugiere metadatos incompletos o un repo parcial.
- Riesgo elevado de alucinacion y baja calidad en cuantizaciones IQ1/IQ2: perdida de fidelidad notable respecto al modelo original.
- Sin descargas ni validacion comunitaria: no hay evidencia de que el artefacto funcione correctamente.
- Repositorio de 0,1 GB: posible que no contenga todos los quants listados o que estos esten incompletos.
- No apto para produccion sin validacion previa contra el modelo base de aimeri.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Perfil del cuantizador: https://huggingface.co/mradermacher
