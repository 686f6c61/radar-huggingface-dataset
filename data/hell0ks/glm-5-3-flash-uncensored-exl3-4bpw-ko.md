# hell0ks/GLM-5.3-Flash-Uncensored-EXL3-4bpw-ko

## Resumen

GLM-5.3-Flash-Uncensored-EXL3-4bpw-ko es un checkpoint cuantizado en formato EXL3 (ExLlamaV3) a 4 bits por peso (4bpw), derivado del modelo orcarouter/GLM-5.3-Flash-Uncensored-FP8, que a su vez es una variante "abliterated" (sin mecanismos de rechazo) de la familia GLM-5.3-Flash. Lo publica el usuario hell0ks en Hugging Face y esta pensado para su uso con el motor de inferencia ExLlamaV3 y con compatibilidad declarada con el formato upstream TensorFold. El modelo conserva la arquitectura MoE (Mixture of Experts) del original, con aproximadamente 87.811 millones de parametros totales, y se distribuye bajo licencia MIT.

Su rasgo diferenciador es la calibracion especifica para coreano: el proceso de cuantizacion EXL3 se ha realizado con un dataset de calibracion de unos 511.000 tokens, mayoritariamente en coreano, combinando ficcion (40%), prosa general (10%), codigo (35%), matematicas (10%) y STEM (5%), donde las categorias tecnicas provienen del dataset nvidia/Nemotron-SFT-Multilingual-v2 en sus variantes `code_ko`, `math_ko` y `stem_ko`. Esto lo hace relevante para desarrolladores que necesitan ejecutar un modelo grande de la familia GLM en hardware con VRAM limitada y con buen comportamiento en coreano, aunque el checkpoint no esta pensado para produccion generalista sin evaluacion previa.

El repositorio ocupa 175,7 GB y, en el momento de la consulta, no registraba descargas ni "likes", lo que indica que es una publicacion muy reciente y sin validacion comunitaria. El modelo esta etiquetado como "abliterated", es decir, con las capas de rechazo eliminadas mediante tecnicas de abliteration, lo que tiene implicaciones importantes de seguridad y uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), familia GLM-5.3-Flash (tag `glm5_next`) |
| Parametros totales | 87.811.119.966 (~87,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4 bits por peso (4bpw) |
| Idiomas soportados | ko (coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato EXL3 / ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo es un checkpoint cuantizado de la familia GLM-5.3-Flash, que emplea una arquitectura de mezcla de expertos (MoE) con 87.811.119.966 parametros totales segun los metadatos del Hub. No se dispone de informacion sobre el numero de parametros activos por token, el numero de expertos, la dimension de las capas ni la longitud de contexto nativa del modelo base. El tag `glm5_next` sugiere una generacion concreta de la arquitectura GLM, pero la model card no detalla innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

El proceso de cuantizacion es el elemento mejor documentado: se ha aplicado EXL3 (ExLlamaV3) a 4 bits por peso con un dataset de calibracion de aproximadamente 511.000 tokens, todos en coreano salvo las trazas de razonamiento. La composicion del dataset de calibracion es: ficcion de origen privado (40%), prosa general privada (10%), codigo de `nvidia/Nemotron-SFT-Multilingual-v2` variante `code_ko` (35%), matematicas de `math_ko` (10%) y STEM de `stem_ko` (5%). El modelo base es orcarouter/GLM-5.3-Flash-Uncensored-FP8, que es una version abliterated en precision FP8; este checkpoint hereda esa condicion de "uncensored" (sin rechazo) y la model card advierte explicitamente de que se trata de un checkpoint abliterated y debe usarse con responsabilidad.

## Capacidades

- Generacion de texto conversacional en coreano, con especial enfasis en ficcion, prosa general, codigo, matematicas y STEM gracias a la calibracion.
- Razonamiento y generacion de codigo en coreano, reforzados por el 35% de datos `code_ko` en la calibracion.
- Resolucion de problemas matematicos y de STEM en coreano, con un 15% combinado de `math_ko` y `stem_ko`.
- Generacion de ficcion y prosa creativa en coreano, con un 50% combinado de datos privados de ficcion y prosa general.
- Compatibilidad declarada con el formato upstream TensorFold y con el motor ExLlamaV3.
- Al ser un modelo abliterated, no aplica mecanismos de rechazo ante peticiones sensibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think), por lo que deben considerarse no disponibles.

## Casos de uso

- Generacion de ficcion y narrativa en coreano: el 40% de la calibracion procede de ficcion privada, lo que orienta el checkpoint hacia la escritura creativa en coreano con un estilo y vocabulario ajustados a ese dominio.
- Asistencia a la programacion en coreano: el 35% de datos `code_ko` permite usar el modelo para explicar codigo, generar fragmentos y resolver dudas tecnicas en coreano, siempre que se ejecute con ExLlamaV3 y se valide la calidad frente al modelo base FP8.
- Tutoria de matematicas y STEM en coreano: el 15% de datos `math_ko` y `stem_ko` lo hace adecuado para explicaciones paso a paso de problemas academicos en coreano, aunque sin garantia de exactitud numerica.
- Despliegue local en hardware con VRAM limitada: al estar cuantizado a 4bpw en EXL3, reduce el espacio de pesos respecto al checkpoint FP8 original, lo que facilita ejecutar un modelo de ~87,8 mil millones de parametros en GPUs de consumo o de gama profesional con suficiente VRAM.
- Investigacion sobre cuantizacion y calibracion multilingue: el checkpoint sirve como caso de estudio para medir el impacto de calibrar EXL3 con datos exclusivamente en coreano frente a calibraciones genericas.
- Evaluacion de modelos abliterated: util para investigadores que estudian el efecto de la abliteration en el comportamiento del modelo y en la calidad de la cuantizacion posterior.
- Prototipado de chats conversacionales en coreano: el pipeline declarado es `text-generation` con tag `conversational`, por lo que puede integrarse en prototipos de conversacion en coreano, con las cautelas propias de un modelo sin rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni comparaciones cuantitativas con el modelo base FP8 o con otros checkpoints EXL3.

## Requisitos de hardware

- VRAM estimada para inferencia: con 87.811.119.966 parametros a 4 bits por peso, los pesos ocupan aproximadamente 44 GB, a lo que hay que sumar la cache KV, los buffers de activacion y el overhead de ExLlamaV3; se estima un minimo practico en torno a 48-56 GB de VRAM, aunque la cifra exacta no esta publicada.
- GPU recomendadas: no disponible en la documentacion; por el volumen de pesos, encajan GPUs profesionales como A100 80 GB, H100 80 GB o H200, y configuraciones multi-GPU en GPUs de consumo.
- Cabe en GPU de consumo: no en una unica RTX 4090 (24 GB) ni en RTX 3090 (24 GB) por el tamano de los pesos; requeriria repartir el modelo entre varias GPUs o usar cuantizaciones adicionales no documentadas.
- Opciones de despliegue: ExLlamaV3 es el motor declarado (formato EXL3); la model card menciona compatibilidad con upstream TensorFold. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| hell0ks/GLM-5.3-Flash-Uncensored-EXL3-4bpw-ko | ~87,8 mil millones | no disponible | EXL3 4bpw | MIT | Calibracion en coreano, abliterated |
| orcarouter/GLM-5.3-Flash-Uncensored-FP8 | no disponible | no disponible | FP8 | no disponible | Modelo base del que deriva este checkpoint |
| GLM-5.3-Flash (original) | no disponible | no disponible | no disponible | no disponible | Familia base sin abliteration; datos no disponibles en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento (benchmarks) ni contexto con alternativas de la misma categoria; los unicos datos verificables son los parametros totales y el formato de cuantizacion de este checkpoint.

## Limitaciones y advertencias

- Modelo abliterated: las capas de rechazo han sido eliminadas, por lo que puede generar contenido sensible o inapropiado; la model card pide uso responsable y no se recomienda en produccion sin filtros externos.
- Calibracion exclusivamente en coreano: la cuantizacion EXL3 se ha ajustado con ~511.000 tokens en coreano (salvo trazas de razonamiento), lo que puede degradar el rendimiento en otros idiomas respecto a una calibracion multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen el riesgo; al ser un modelo abliterated y cuantizado, la fiabilidad factual no esta garantizada.
- Longitud de contexto no documentada: se desconoce la ventana nativa y si la cuantizacion EXL3 la preserva.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero la condicion abliterated y la ausencia de evaluaciones de seguridad trasladan al usuario la responsabilidad legal y etica del despliegue.
- Sin validacion comunitaria: 0 descargas y 0 "likes" en el momento de la consulta; el checkpoint es muy reciente y no ha sido contrastado por terceros.
- Compatibilidad limitada de motores: solo se declara ExLlamaV3 y TensorFold; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que restringe las opciones de despliegue.
- Parametros activos y arquitectura interna no disponibles: al ser MoE, el coste real de inferencia depende de los parametros activos, que no se han publicado.

## Enlaces

- Hugging Face: https://huggingface.co/hell0ks/GLM-5.3-Flash-Uncensored-EXL3-4bpw-ko
- Modelo base: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-FP8
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Multilingual-v2
- Repositorio ExLlamaV3: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
