# k3y5/inkling2-mini-abliterated-hillclimb

## Resumen

Inkling2-mini-abliterated-hillclimb es un repositorio de cuantizacion GGUF publicado por el usuario k3y5 que empaqueta el fichero `Inkling-2-Mini-abliterated-Mix-16G.gguf`, procedente de la publicacion de orcarouter con revision `20b83559`, que a su vez deriva del modelo original Thinking Machines Lab Inkling 2 Mini. El modelo subyacente tiene aproximadamente 26.070 millones de parametros según los metadatos del Hub, lo que lo situa en la categoria de modelos densos de tamano medio-alto, y su redistribucion se hace bajo licencia Apache 2.0.

La variante "abliterated" de orcarouter reduce los mecanismos de rechazo del modelo base, de modo que el modelo produce respuestas menos restringidas que el original. Esta cuantizacion concreta usa un fichero denominado "Mix-16G" e incluye la etiqueta `imatrix`, lo que indica que se genero con una matriz de importancia para calibrar la cuantizacion (tipicamente 4 bits o similar, dado un tamano de repositorio de 15,7 GB frente a 26.070 millones de parametros en FP16). El repositorio no es un modelo nuevo ni contiene parches de runtime: unicamente almacena el fichero GGUF.

Su relevancia es limitada pero practica para quien necesite ejecutar localmente un Inkling 2 Mini sin salvaguardas de fabricante, con el compromiso de que el fichero no ha sido re-entrenado ni modificado por k3y5: solo re-hospedado. Los "hillclimb" mencionados en el nombre se refieren a pruebas de ajuste del runtime de inferencia local y sus parametros, no a cambios en los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Inkling 2 Mini de Thinking Machines Lab); detalle de capas no disponible |
| Parametros totales | 26.070.387.712 (metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF, fichero denominado "Mix-16G" con `imatrix`; bits exactos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `Inkling-2-Mini-abliterated-Mix-16G.gguf`, 15,7 GB de repositorio) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling 2 Mini en los datos proporcionados. Los metadatos del Hub indican 26.070.387.712 parametros totales, lo que sugiere un transformer denso. La model card del repositorio no describe capas, atencion, RoPE, context length ni datos de pre-entrenamiento.

Lo relevante de esta variante es el proceso de "abliteration" aplicado por orcarouter sobre el modelo de Thinking Machines Lab, que elimina o atenua las direcciones de rechazo en el espacio de activaciones, seguido de una cuantizacion GGUF generada con matriz de importancia (imatrix). El fichero resultante conserva los pesos originales de la ablacion con la precision reducida de la cuantizacion. No consta que k3y5 haya re-entrenado, ajustado con DPO/RLHF ni modificado los pesos; el termino "hillclimb" en el nombre alude a cambios en el runtime de inferencia y sus ajustes, no al modelo.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del Hub.
- Compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`), lo que facilita su integracion en clientes que hablan la API de chat completions.
- Exposicion mediante servidores GGUF/llama.cpp, con posibilidad de usar en Ollama y otros frontales.
- Al estar "abliterada", menor tendencia a rechazar peticiones que el modelo base; esto no implica mayor fiabilidad factual, solo menos filtros integrados.
- Razonamiento, codigo, matematicas, vision o tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: evaluar el efecto de la ablacion comparando respuestas de este GGUF frente al modelo base Inkling 2 Mini en conjuntos de prompts estandarizados.
- Inferencia local en estacion de trabajo: ejecutar un modelo de ~26B en 4 bits (15,7 GB de fichero) con llama.cpp o Ollama en una GPU consumer de 24 GB, como RTX 4090 o RTX 3090, sin depender de API externa.
- Generacion de texto conversacional en prototipos: usar la compatibilidad con endpoints OpenAI para conectar directamente a clientes o frameworks existentes sin reescribir el codigo.
- Analisis de robustez del propio modelo: someterlo a conjuntos de pruebas de seguridad y sesgo para medir cuanto cambia el comportamiento respecto al modelo original.
- Pruebas de cuantizacion: comparar la calidad de este GGUF "Mix-16G" con imatrix frente a otras cuantizaciones del mismo modelo para decidir cual usar en produccion local.
- Despliegue en entornos aislados (air-gapped): permitir conversaciones con un modelo de ~26B sin conexion a internet, dado que todo el material esta en un unico fichero GGUF.
- Benchmarking de runtimes: el propio proposito del autor es probar ajustes de runtime de inferencia local ("hillclimb"), por lo que sirve como banco de pruebas para medir latencia y throughput con distintas configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al menos ~16 GB solo para cargar el fichero GGUF "16G", mas overhead de contexto y cache KV. Con contexto largo o cargas concurrentes la VRAM necesaria crece por encima de 20 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090/4080/5080 para carga completa; A100 40/80 GB, H100 o L40S para produccion con mayor concurrencia y longitud de contexto.
- GPU consumer: cabe en tarjetas de 24 GB; en tarjetas de 12 a 16 GB probablemente haya que reducir capa fuera de GPU o usar cuantizacion mas agresiva, no disponible en este repo.
- Opciones de despliegue: llama.cpp, servidor `llama-server` compatible con OpenAI, Ollama (importando el GGUF), y frontales que hablen la API OpenAI; vLLM no admite GGUF nativamente salvo conversion previa a safetensors (no disponible en el repositorio).
- Latencia y throughput: no disponibles; dependen de la GPU, del numero de capas en GPU y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| k3y5/inkling2-mini-abliterated-hillclimb | 26,07B | no disponible | Apache 2.0 | GGUF (Mix-16G, imatrix) | no disponible |
| orcarouter/Inkling-2-Mini-abliterated-GGUF (modelo base inmediato) | 26,07B (mismo origen) | no disponible | Apache 2.0 | GGUF | no disponible |
| thinkingmachines/Inkling-2-Mini (modelo original) | 26,07B (mismo origen) | no disponible | Apache 2.0 (segun model card del repo) | no disponible en este repo | no disponible |

Los tres comparten pesos de partida; la diferencia es el proceso de ablacion y cuantizacion. No se dispone de resultados de benchmarks que permitan comparar rendimiento.

## Limitaciones y advertencias

- Modelo "abliterado": presenta menos salvaguardas que el modelo base. El autor indica explicitamente que debe usarse solo para investigacion legitima y remite a la Acceptable Use Policy de Thinking Machines.
- Riesgo elevado de contenido inapropiado o danino en produccion: no es adecuado como chatbot publico sin capas adicionales de moderacion.
- Alucinacion: no hay datos publicados; en modelos conversacionales de este tamano es esperable, pero no consta medicion alguna.
- No es un modelo nuevo ni afinado por k3y5; los "hillclimb" son ajustes del runtime, no del modelo. No debe citarse como un modelo distinto al abliterated de orcarouter salvo por el empaquetado GGUF.
- 0 descargas y 0 likes en el Hub: no existe validacion de la comunidad sobre la calidad de esta cuantizacion concreta.
- Contexto, idiomas y rendimiento no disponibles: dificil justificar su uso en produccion sin pruebas propias.
- Licencia Apache 2.0 en el repo, pero el uso debe coordinarse con la Acceptable Use Policy del autor original; los terminos de la model card del progenitor pueden imponer obligaciones adicionales.
- Cualquier redistribucion debe respetar la proveniencia (fichero de orcarouter en el commit `20b83559`) y la licencia Apache 2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/k3y5/inkling2-mini-abliterated-hillclimb
- Modelo base (GGUF abliterated de orcarouter): https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF/tree/20b83559
- Model card del modelo base: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-GGUF/blob/20b83559/README.md
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://huggingface.co/k3y5/inkling2-mini-abliterated-hillclimb/blob/main/LICENSE
