# markldn/Inkling-2-Mini-3D-Coder-NVFP4

## Resumen

Inkling-2-Mini-3D-Coder-NVFP4 es una conversión a Safetensors en precisión mixta (NVFP4 y MXFP8) del modelo ccore/Inkling-2-Mini-3D-Coder, un fine-tune especializado en la generación de escenas interactivas de Three.js. El modelo base subyacente es Inkling 2 Mini, desarrollado por Thinking Machines Lab, del que hereda arquitectura, tokenizador, pesos de visión y el borrador MTP opcional. Esta conversión la publica el usuario markldn bajo licencia Apache 2.0.

El interés de esta variante reside en la cuantización selectiva: los expertos enrutados de las capas 0 a 19 usan NVFP4 y los de las capas 20 a 23 usan MXFP8, mientras que el resto de tensores de texto conservan los tipos del checkpoint original. Con 26.388.646.440 parámetros totales y un repositorio de 20,2 GB, el objetivo es reducir el peso en memoria y acelerar la inferencia en hardware compatible sin reentrenar el modelo.

Es una ficha relevante para quienes despliegan generación de código 3D en producción y necesitan un formato Safetensors compatible con vLLM y sus kernels de expertos en precisión mixta, en lugar del GGUF F16 de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE), basada en Inkling 2 Mini; incluye torre de visión y borrador MTP opcional |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23); resto de tensores de texto en los dtypes del checkpoint original; origen F16 GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt), etiqueta 8-bit en el repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE), según se deduce de la descripción de "expertos enrutados" en la model card. No se especifican el número de capas totales, el número de expertos por capa ni los parámetros activos por token. La conversión conserva del checkpoint base el tokenizador, los pesos de visión y el borrador MTP (multi-token prediction) opcional, que fue entrenado para el modelo base y no para este fine-tune.

El proceso de cuantización se realizó con ModelOpt sobre el GGUF F16 de CCORE (SHA-256 `6c6b84dff631bb38ed2c56bc0c8cbb6ae20cf3ab66a4baff892ed32e50261a8a`). La estrategia es granular por capas: NVFP4 en los expertos de las capas 0 a 19 y MXFP8 en los de las capas 20 a 23, manteniendo el resto de tensores de texto en sus tipos originales. No se dispone de información sobre el dataset de entrenamiento del fine-tune, el número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de código para escenas interactivas de Three.js, que es el caso de uso validado por el autor.
- Generación de texto conversacional (pipeline text-generation).
- Capacidades de visión heredadas de los pesos del checkpoint base.
- Decodificación especulativa mediante el borrador MTP opcional, entrenado para el modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Generación de escenas Three.js para prototipado web: el modelo produce código de escenas interactivas, lo que permite a estudios pequeños generar maquetas 3D directamente desde una descripción textual y revisarlas en el navegador.
- Herramientas de autoría 3D asistida: integrado en un editor, el modelo puede generar y modificar fragmentos de escena a partir de instrucciones en lenguaje natural, aprovechando su especialización en Three.js.
- Docencia de gráficos 3D: sirve para generar ejemplos de código comentados de escenas Three.js que los alumnos pueden ejecutar y modificar.
- Generación de demos para portafolios: creación rápida de visualizaciones 3D interactivas para webs personales o campañas, reduciendo el tiempo de desarrollo front-end.
- Automatización de pruebas de renderizado: el modelo puede generar variantes de escenas para validar pipelines de renderizado y detectar regresiones visuales.
- Despliegue en infraestructura con vLLM: al estar en Safetensors con kernels de expertos en precisión mixta, encaja en servicios de inferencia que ya usan vLLM y necesitan pesos cuantizados para reducir memoria.
- Experimentación con cuantización NVFP4/MXFP8: útil para investigadores que evalúan el impacto de la precisión mixta por capas en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos; el espacio adicional para caché KV y activaciones no está especificado.
- GPU recomendadas: no disponible en la información proporcionada; la model card solo indica que se requiere una build de vLLM con soporte para Inkling 2 Mini y sus kernels de expertos en precisión mixta (verificada con la build vLLM RedShift de Inkling 2 Mini).
- ¿Cabe en GPU de consumo? Con 20,2 GB de pesos, encajaría en GPUs con 24 GB o más (por ejemplo, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: vLLM con la build específica mencionada; llama.cpp, Ollama o TGI no están indicados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| markldn/Inkling-2-Mini-3D-Coder-NVFP4 | 26,4 B | no disponible | NVFP4 + MXFP8 | Apache 2.0 | safetensors |
| ccore/Inkling-2-Mini-3D-Coder | no disponible | no disponible | F16 (GGUF) | no disponible | GGUF |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card solo valida la generación de texto como caso de uso; otras capacidades (visión, tool calling) no están verificadas en esta conversión.
- El borrador MTP fue entrenado para el modelo base, no para el fine-tune de Three.js, por lo que su uso en decodificación especulativa puede degradar la calidad.
- La cuantización NVFP4/MXFP8 puede introducir pérdida de precisión respecto al checkpoint F16 original; no se han publicado evaluaciones comparativas.
- Requiere una build específica de vLLM; no es compatible con stacks de inferencia estándar sin los kernels de expertos en precisión mixta.
- No se especifican los idiomas soportados, lo que dificulta planificar despliegues multilingües.
- Riesgo de alucinación en la generación de código Three.js: el código puede ser sintácticamente válido pero no ejecutable o visualmente incorrecto.
- Licencia Apache 2.0 permite uso comercial, pero se desconoce la licencia del modelo base y del fine-tune original, lo que conviene verificar antes de producción.
- El modelo tiene 117 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación por parte de la comunidad.

## Enlaces

- [Hugging Face: markldn/Inkling-2-Mini-3D-Coder-NVFP4](https://huggingface.co/markldn/Inkling-2-Mini-3D-Coder-NVFP4)
- [Modelo base del fine-tune: ccore/Inkling-2-Mini-3D-Coder](https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder)
- [Modelo original: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
