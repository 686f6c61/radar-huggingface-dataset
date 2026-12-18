# jekunz/Gemma3-4B-sv-Base-CPT-SFT

## Resumen

Gemma3-4B-sv-Base-CPT-SFT es un ajuste del modelo base google/gemma-3-4b-pt orientado al sueco (sv), desarrollado por el usuario jekunz dentro de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado en un idioma distinto del original. El modelo se construye en dos fases: primero un preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto en sueco procedentes de FineWeb2, y despues un ajuste fino supervisado (SFT) durante una epoca sobre Smol-SmolTalk traducido automaticamente al sueco.

El objetivo es evaluar si esta combinacion Base+CPT+SFT es una via eficaz para adaptar Gemma 3 (4B parametros) al sueco manteniendo la adherencia a instrucciones. Pertenece a la coleccion "Instruction Residuals" del autor, donde se comparan otras estrategias como los residuos de instruccion o el ajuste directo sobre datos traducidos.

Con 4.299.923.312 parametros y un tamano de repositorio de 8,6 GB, el modelo se publica en formato safetensors bajo licencia Gemma, con pipeline text-generation y soporte declarado para image-text-to-text en las etiquetas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (transformer multimodal de google/gemma-3-4b-pt, ajustado) |
| Parametros totales | 4.299.923.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones comunitarias no documentadas) |
| Idiomas soportados | sueco (sv) como idioma objetivo; el modelo base soporta multilingue |
| Licencia | Gemma |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,6 GB |
| Modelo base | google/gemma-3-4b-pt |
| Libreria | transformers |
| Pipeline | text-generation (etiquetas incluyen image-text-to-text) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-pt, el checkpoint preentrenado de Gemma 3 de 4B parametros, una familia de transformers multimodales de Google disenada para texto e imagen. Sobre esa base se aplica un preentrenamiento continuado (CPT) con 3 millones de contextos de texto en sueco extraidos de HuggingFaceFW/fineweb-2. Posteriormente se realiza un ajuste fino supervisado (SFT) durante una epoca sobre liu-nlp/smol-smoltalk-swedish, un conjunto de conversaciones de instrucciones traducido automaticamente al sueco.

La innovacion metodologica no reside en la arquitectura sino en la receta de adaptacion linguistica: el autor compara esta configuracion Base+CPT+SFT con alternativas como el uso de residuos de instruccion, el ajuste fino sobre datos de instrucciones traducidos por maquina y el CPT del modelo ya ajustado a instrucciones. El objetivo es medir cual de estas vias recupera mejor la capacidad de seguir instrucciones en sueco sin degradar el conocimiento previo del modelo base. No se documentan en la informacion disponible detalles sobre el numero total de tokens del CPT, la composicion exacta del dataset, ni si se emplearon tecnicas como RLHF o DPO.

## Capacidades

- Generacion de texto en sueco, con capacidad de mantener conversaciones multi-turno (etiqueta conversational).
- Seguimiento de instrucciones recuperado mediante la fase SFT sobre Smol-SmolTalk en sueco.
- Capacidades heredadas del modelo base Gemma 3, que incluyen razonamiento, generacion de codigo y matematicas, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Soporte potencial de entrada imagen-texto segun las etiquetas del Hub (image-text-to-text), aunque la model card solo declara pipeline text-generation.
- Capacidades multilingues del modelo base, con el sueco como idioma objetivo del ajuste.
- No se documenta soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en sueco: el modelo puede gestionar conversaciones multi-turno en sueco gracias a la fase SFT sobre datos conversacionales traducidos, siendo adecuado para prototipos de asistentes en ese idioma.
- Generacion de contenido en sueco: redaccion de articulos, resumenes y textos divulgativos en sueco aprovechando el CPT sobre 3 millones de contextos de FineWeb2.
- Investigacion en adaptacion linguistica: sirve como punto de comparacion frente a otras estrategias del estudio (residuos de instruccion, ajuste directo sobre datos traducidos) para medir la recuperacion de la adherencia a instrucciones.
- Clasificacion y extraccion de informacion en sueco: tareas de etiquetado, extraccion de entidades o resumen estructurado sobre documentos en sueco.
- Chatbot de dominio acotado: ajuste adicional o prompting sobre el modelo para asistentes de nicho en sueco, aprovechando su tamano de 4B para despliegue en hardware modesto.
- Evaluacion comparativa de modelos pequeños: referencia para estudios sobre modelos de 4B en idiomas de bajos recursos, comparando el efecto del CPT y el SFT en el rendimiento final.
- Prototipado rapido de aplicaciones en sueco: integracion via transformers o text-generation-inference (el modelo es endpoints_compatible) para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 8-9 GB para los 4.300 millones de parametros mas overhead; en cuantizacion de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3 GB (estimaciones basadas en el numero de parametros, no documentadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa; RTX 4090 o RTX 3090 para fp16 con margen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 8 bits, y en tarjetas con 4-6 GB en cuantizacion de 4 bits (sujeto a disponibilidad de cuantizaciones GGUF no documentadas).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta text-generation-inference y endpoints_compatible); vLLM, llama.cpp u Ollama no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma3-4B-sv-Base-CPT-SFT | 4,30B | no disponible | Ajuste al sueco via CPT+SFT | Gemma | Hugging Face (jekunz) |
| google/gemma-3-4b-pt | ~4B | no disponible | Modelo base multimodal de Google | Gemma | Hugging Face (google) |
| Otros modelos de la coleccion Instruction Residuals | ~4B | no disponible | Estrategias alternativas de recuperacion de instrucciones | Gemma | Hugging Face (coleccion jekunz) |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para contrastar alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 3, hereda los sesgos del modelo base de Google.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el ajuste sobre datos traducidos automaticamente puede introducir errores de traduccion en las respuestas.
- Limitaciones de contexto o idioma: el idioma objetivo es el sueco; el rendimiento en otros idiomas no esta documentado. La longitud de contexto no se especifica.
- Restricciones de licencia: licencia Gemma, que impone terminos de uso (politica de uso prohibido de Google). Es necesario revisar las condiciones antes de un uso comercial.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria; el SFT se realizo sobre datos traducidos por maquina, lo que puede afectar la calidad linguistica; no se publican benchmarks que respalden su rendimiento.
- El ajuste se limita a una epoca de SFT, lo que puede ser insuficiente para tareas complejas de seguimiento de instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jekunz/Gemma3-4B-sv-Base-CPT-SFT
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Dataset de preentrenamiento continuado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de SFT: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-swedish
- Coleccion Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
