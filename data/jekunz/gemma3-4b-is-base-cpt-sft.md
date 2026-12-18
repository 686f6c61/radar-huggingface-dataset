# jekunz/Gemma3-4B-is-Base-CPT-SFT

## Resumen

Gemma3-4B-is-Base-CPT-SFT es un ajuste de Gemma 3 de 4B parametros para islandes (codigo de idioma `is`), desarrollado por el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado (CPT) en un idioma distinto del original. El punto de partida es `google/gemma-3-4b-pt`, el checkpoint preentrenado de Gemma 3 4B de Google.

El modelo aplica dos etapas: primero un preentrenamiento continuado sobre 3 millones de contextos de texto islandes extraidos de FineWeb2, y despues un ajuste supervisado (SFT) durante una epoca sobre Smol-SmolTalk traducido automaticamente al islandes. El resultado es una variante de la configuracion "Base+CPT+SFT" del estudio, pensada para evaluar si el ajuste con datos de instrucciones traducidos es suficiente para recuperar el seguimiento de instrucciones tras el CPT.

Su relevancia es metodologica mas que de producto: sirve como referencia reproducible para quienes adaptan modelos multilingues de tamano medio a idiomas de bajos recursos como el islandes, y permite comparar esa estrategia frente a alternativas como los "instruction residuals" o el CPT sobre el modelo ya instruido. El modelo conserva la arquitectura multimodal de Gemma 3 (etiqueta `image-text-to-text` en el Hub) y una ventana de contexto de 128 000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Gemma 3 (multimodal, con torre de vision en el modelo base) |
| Parametros totales | 4 299 923 312 (aprox. 4,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Gemma 3 4B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion a 8/4 bits viable con herramientas estandar de Gemma 3) |
| Idiomas soportados | islandes (`is`) como idioma objetivo; el modelo base es multilingue |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-pt`, un transformer decoder-only de la familia Gemma 3 con atencion por ventanas deslizantes y atencion global intercaladas, y con soporte multimodal en el checkpoint base. Sobre ese punto de partida se realizo un preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto en islandes procedentes del subconjunto islandes de FineWeb2 (`HuggingFaceFW/fineweb-2`), lo que adapta la distribucion linguistica del modelo al islandes.

Tras el CPT se aplico un ajuste supervisado (SFT) de una epoca sobre `liu-nlp/smol-smoltalk-icelandic`, un conjunto de conversaciones de Smol-SmolTalk traducidas automaticamente al islandes. El objetivo del estudio del que forma parte este modelo es medir hasta que punto el SFT con datos traducidos recupera el seguimiento de instrucciones perdido durante el CPT, comparandolo con tecnicas como los "instruction residuals" o el CPT aplicado directamente sobre el modelo ya instruido. No se detallan hiperparametros, composicion exacta del dataset ni si hubo fases de RLHF o DPO; esa informacion no esta disponible.

## Capacidades

- Generacion de texto en islandes, con la fluidez y el vocabulario derivados del CPT sobre FineWeb2.
- Seguimiento de instrucciones en islandes tras el SFT con Smol-SmolTalk traducido.
- Conversacion multi-turno (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 3 4B, aunque el ajuste se ha centrado en islandes.
- Soporte multimodal potencial (el modelo base es `image-text-to-text`), no verificado tras el ajuste.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` segun los metadatos del Hub.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).

## Casos de uso

- Adaptacion de modelos a idiomas de bajos recursos: sirve como referencia reproducible para investigar como recuperar el seguimiento de instrucciones tras un CPT en islandes, comparando esta configuracion con las otras variantes del estudio.
- Generacion de texto en islandes para aplicaciones locales: el modelo puede redactar contenido en islandes con una calidad superior a la del modelo base sin CPT, gracias a los 3 millones de contextos de FineWeb2.
- Asistentes conversacionales en islandes: el SFT sobre Smol-SmolTalk traducido permite mantener dialogos multi-turno, aunque la calidad depende de la traduccion automatica del dataset.
- Evaluacion comparativa de estrategias de adaptacion linguistica: util como linea base "Base+CPT+SFT" en experimentos que midan la perdida y recuperacion de capacidades de instruccion.
- Investigacion academica sobre transferencia entre idiomas: permite estudiar el efecto del CPT sobre capacidades adquiridas en el modelo original (razonamiento, codigo) cuando se cambia el idioma dominante.
- Prototipado de pipelines de generacion de texto en islandes con `transformers` o TGI, dado que el checkpoint es compatible con ambos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones en islandes; solo describe la receta de entrenamiento y remite a la coleccion "Instruction Residuals" del autor para el estudio completo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8,6 GB de pesos, por lo que se necesitan en torno a 10-12 GB de VRAM contando cache KV y overhead.
- En cuantizacion a 8 bits: alrededor de 5 GB de VRAM; en 4 bits: alrededor de 3-4 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto largo; RTX 3090/4080 o GPUs de 12-16 GB para cuantizacion a 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion a 4 u 8 bits.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, etiqueta `text-generation-inference` en el Hub), vLLM (soporte de Gemma 3), llama.cpp/Ollama si se dispone de una conversion GGUF (no publicada en este repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma3-4B-is-Base-CPT-SFT | 4,3B | 128k (heredado) | islandes (objetivo) | Gemma | Base+CPT+SFT del estudio |
| google/gemma-3-4b-pt | 4,3B | 128k | multilingue | Gemma | Modelo base sin adaptacion al islandes |
| Otras variantes del estudio (Instruction Residuals) | 4,3B | 128k | islandes | Gemma | Mismo base, distinta estrategia de recuperacion de instrucciones |
| Modelos islandeses de menor tamano (p. ej. familia IceBERT/BÍN) | variable | no disponible | islandes | variable | No directamente comparables en arquitectura ni contexto |

La comparativa mas directa es con `google/gemma-3-4b-pt` (mismo tamano y base) y con las demas variantes de la coleccion "Instruction Residuals" del mismo autor, que comparten receta pero difieren en la fase de recuperacion de instrucciones. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- El SFT se realizo sobre datos traducidos automaticamente al islandes (Smol-SmolTalk), lo que puede introducir artefactos de traduccion y sesgos en las respuestas.
- Riesgo de alucinacion propio de un modelo de 4B y de un ajuste con datos sinteticos; no hay evaluaciones publicadas que lo cuantifiquen.
- El CPT sobre FineWeb2 islandes puede degradar capacidades del modelo base en otros idiomas y tareas (razonamiento, codigo), efecto que el estudio precisamente intenta medir.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google antes de un despliegue en produccion.
- No se han publicado benchmarks ni evaluaciones en islandes, por lo que el rendimiento real es desconocido.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- La model card no detalla hiperparametros, composicion del dataset ni si se realizaron fases de alineacion adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-is-Base-CPT-SFT
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk islandes: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-icelandic
- Coleccion del estudio (Instruction Residuals): https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
