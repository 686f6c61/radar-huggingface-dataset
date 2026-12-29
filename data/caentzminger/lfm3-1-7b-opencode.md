# caentzminger/LFM3-1.7B-opencode

## Resumen

LFM3-1.7B-opencode es una version modificada de LiquidAI/LFM3-1.7B en la que se ha fusionado el adaptador LoRA de harness-hub/LFM3-1.7B-opencode directamente en los pesos base. El modelo lo publica el usuario caentzminger y no implica entrenamiento nuevo: se trata de un merge mecanico que produce un checkpoint listo para usar sin necesidad de cargar el adaptador por separado. Con 1.728.801.536 parametros y pesos almacenados en FP32, es un modelo de generacion de texto orientado a tareas conversacionales y de asistencia en codigo, etiquetado con el dominio "opencode".

La relevancia de este checkpoint es practica: elimina la dependencia de PEFT en inferencia y permite cuantizar directamente el resultado de la fusion. El autor documenta la fidelidad del merge frente a la referencia `merge_and_unload` de PEFT, con una concordancia del 100,0 % en el token mas probable y una KL media de 1,2e-08. Al estar publicado en FP32 y con cuantizaciones GGUF derivadas disponibles, resulta util para quien quiera desplegar el modelo con llama.cpp u Ollama sin pasar por el proceso de fusion.

El modelo hereda la arquitectura y el tokenizador de LFM3-1.7B, con codigo personalizado que exige `trust_remote_code=True`. La licencia es LFM Open License v1.0, con umbrales que restringen el uso comercial, y no se han declarado idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | La del modelo base LiquidAI/LFM3-1.7B (requiere codigo personalizado, `trust_remote_code=True`); detalles de capas no disponibles |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en FP32 (BF16 ensanchado a FP32); cuantizaciones GGUF en caentzminger/LFM3-1.7B-opencode-GGUF (tipos concretos no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0), con umbral de uso comercial definido en LICENSE |
| Formato de pesos | safetensors en FP32; GGUF en repositorio derivado |

Metadatos adicionales: revision base `f72dfe953f534820b0cbbbff63b003fd2d43ced5`, revision del adaptador `a10630d0bff34b1a77f258174392a16662256993`, tamano del repositorio 6,9 GB, 103 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se realizo ningun entrenamiento en este repositorio. El proceso consiste en fusionar el adaptador LoRA de harness-hub/LFM3-1.7B-opencode sobre los pesos base de LiquidAI/LFM3-1.7B mediante la formula `W + (alpha / r) * B @ A`. Un script en NumPy calculo la fusion tensor a tensor: los pesos base, en BF16, se ensancharon a FP32, el producto LoRA se acumulo en FP64 y el resultado se redondeo una sola vez a FP32. Los tensores sin adaptador se convirtieron de BF16 a FP32 sin alterar su valor.

El resto de artefactos (configuracion, tokenizador y plantilla de chat) provienen de la revision base, con el unico cambio del campo `dtype` de la configuracion a `float32`. Los embeddings permanecen atados (tied). El autor incluye un fichero `MERGE_PROVENANCE.json` con checksums y detalles de la fusion.

La verificacion de fidelidad compara los pesos FP32 con la referencia `merge_and_unload` de PEFT 0.21.2 en `transformers` 5.27.1, sobre tres prompts cortos con una herramienta definida, ejecutando todo en float32:

| Comparacion con la referencia | Concordancia en token mas probable | KL media | Mayor diferencia de pesos |
|---|---|---|---|
| Estos pesos FP32 | 100,0 % | 1,2e-08 | 1,5e-08 |
| El mismo merge redondeado a BF16 (no incluido) | 97,2 % | 2,2e-03 | 2,4e-04 |
| Modelo base sin adaptador | 88,4 % | 2,6e-02 | No disponible |

Esta tabla es una comprobacion de fidelidad del merge, no una evaluacion de tarea. El autor no reevaluo el rendimiento del modelo y remite a la model card del adaptador para sus resultados y limitaciones.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (`text-generation`) y el tag `conversational`.
- Asistencia en tareas de codigo y entorno de desarrollo: el adaptador que se fusiona pertenece al dominio "opencode".
- Uso con herramientas (tool calling): la verificacion del merge se ejecuto con una herramienta definida en el prompt, lo que confirma que la plantilla de chat del modelo base admite definiciones de herramientas.
- Capacidades multilingues: no disponibles; los metadatos no declaran idiomas.
- Razonamiento, matematicas, vision o audio: no disponibles en la informacion proporcionada.
- Modo de pensamiento o etiquetas think: no disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en este repositorio.

## Casos de uso

- Autocompletado y asistencia de codigo en el editor: al estar especializado en el dominio "opencode", el checkpoint fusionado puede usarse como modelo local para sugerencias y explicaciones de codigo sin cargar un adaptador LoRA adicional, lo que simplifica la integracion en extensiones de IDE.
- Despliegue local en portatil o estacion de trabajo: con 1,7 mil millones de parametros y cuantizaciones GGUF disponibles, puede ejecutarse en llama.cpp u Ollama en equipos sin GPU dedicada, sirviendo como asistente conversacional offline.
- Servicio de chat con herramientas: la plantilla de chat admite definiciones de herramientas, por lo que el modelo puede integrarse en un bucle de function calling para tareas acotadas, como consultar una API o ejecutar acciones simples sobre archivos.
- Base para fine-tuning posterior: al estar en FP32 con todos los pesos fusionados, es un punto de partida limpio para entrenar un nuevo adaptador LoRA sobre el comportamiento resultante, sin la complejidad de mantener dos conjuntos de pesos.
- Evaluacion de fidelidad de merges: el repositorio y sus ficheros de verificacion sirven como caso de referencia para quien necesite validar su propio pipeline de fusion de LoRA en un modelo con codigo personalizado.
- Prototipado de agentes en investigación: para experimentos academicos que requieren un modelo pequeño, desplegable con `transformers` y con `trust_remote_code=True`, sin costes de API ni dependencia de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento de tarea no se ha reevaluado tras la fusion y remite a la model card del adaptador para los resultados originales. Los unicos numeros publicados son los de la tabla de comprobacion del merge (concordancia de token y KL media frente a la referencia de PEFT), que miden fidelidad de la fusion y no calidad del modelo.

## Requisitos de hardware

- VRAM en FP32: aproximadamente 6,9 GB solo para los pesos, mas memoria para el contexto y las activaciones; no se dispone de cifras oficiales de consumo pico.
- VRAM en cuantizacion GGUF: no disponible; depende del tipo de cuantizacion publicado en caentzminger/LFM3-1.7B-opencode-GGUF, que no se detalla.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: con 1,7 mil millones de parametros, el modelo es candidato a tarjetas de consumo de 8-16 GB en cuantizaciones de 4 o 8 bits, aunque no hay pruebas publicadas en este repositorio que lo confirmen.
- Opciones de despliegue: `transformers` 5.27.1 con `trust_remote_code=True` es el entorno validado por el autor (la importacion falla con 5.12.1); llama.cpp u Ollama a traves de las cuantizaciones GGUF del repositorio derivado; vLLM, TGI y otros no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| caentzminger/LFM3-1.7B-opencode | 1.728.801.536 | No disponible | No evaluado en este repositorio | LFM v1.0 con umbral comercial | Hub, FP32 y GGUF derivado |
| LiquidAI/LFM3-1.7B (base) | 1.728.801.536 (heredado) | No disponible | No disponible | LFM v1.0 | Hub oficial del modelo base |
| harness-hub/LFM3-1.7B-opencode (adaptador LoRA) | Adaptador sobre 1,7B | No disponible | Resultados y limitaciones en su model card | No disponible | Hub, requiere PEFT |

La diferencia practica entre las tres variantes es el formato de entrega: el modelo base sin el adaptador, el adaptador en PEFT y este merge en FP32 con GGUF derivado. Los datos de rendimiento de las tres opciones no estan disponibles en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia LFM Open License v1.0: el uso comercial esta limitado por el umbral que define el propio texto de la licencia; debe revisarse antes de llevar el modelo a produccion.
- No hay evaluacion de tarea tras la fusion; el comportamiento final hereda lo que el adaptador y el base ofrezcan, pero no ha sido verificado por el autor del checkpoint.
- Los metadatos no declaran idiomas soportados, por lo que no hay garantia de calidad multilingue.
- Requiere `trust_remote_code=True` y una version concreta de `transformers` (5.27.1 validada; 5.12.1 falla al importar), lo que introduce riesgo de rotura con actualizaciones de la libreria.
- El repositorio es de un tercero y no oficial de LiquidAI; la longevidad del modelo y de las cuantizaciones GGUF del repositorio derivado no esta garantizada.
- El tamano del repositorio (6,9 GB) y el formato FP32 implican un consumo de disco y de memoria superior al de un checkpoint en BF16.
- No se dispone de informacion sobre sesgos ni sobre tasas de alucinacion; al tratarse de un modelo de 1,7 mil millones de parametros, las respuestas en tareas complejas de razonamiento o codigo deben validarse en produccion.

## Enlaces

- [caentzminger/LFM3-1.7B-opencode en Hugging Face](https://huggingface.co/caentzminger/LFM3-1.7B-opencode)
- [LiquidAI/LFM3-1.7B (modelo base)](https://huggingface.co/LiquidAI/LFM3-1.7B)
- [harness-hub/LFM3-1.7B-opencode (adaptador LoRA)](https://huggingface.co/harness-hub/LFM3-1.7B-opencode)
- [caentzminger/LFM3-1.7B-opencode-GGUF (cuantizaciones GGUF)](https://huggingface.co/caentzminger/LFM3-1.7B-opencode-GGUF)
