# jekunz/Qwen3-4B-sv-Base-CPT-IR

## Resumen

Qwen3-4B-sv-Base-CPT-IR es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen3-4B, publicado por el usuario jekunz como parte de un estudio sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado (continued pre-training, CPT). El modelo parte de Qwen3-4B-Base, se somete a CPT sobre 3 millones de contextos de texto en sueco extraidos de FineWeb2 y, posteriormente, se le suma el "residuo de instruccion" definido como la diferencia de pesos entre Qwen3-4B (instruido) y Qwen3-4B-Base, con un factor alpha igual a 1.

El resultado es un modelo especializado en sueco que combina el conocimiento del dominio linguistico adquirido durante el CPT con la capacidad conversacional e instructiva del modelo original, sin necesidad de un ajuste supervisado adicional sobre datos traducidos. Es relevante porque propone una alternativa computacionalmente barata frente a la traduccion automatica de datasets de instrucciones, un cuello de botella habitual al adaptar modelos a idiomas de menor recursos como el sueco.

La ficha se basa en la informacion publicada en el Hub; el autor no detalla hiperparametros de entrenamiento, composicion exacta del corpus ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, derivada de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base, un transformer denso de aproximadamente 4.000 millones de parametros. El proceso de construccion tiene dos fases documentadas: primero, continued pre-training sobre 3 millones de contextos de texto en sueco procedentes del dataset FineWeb2 (HuggingFaceFW/fineweb-2); segundo, la adicion del residuo de instruccion theta(Qwen3-4B) menos theta(Qwen3-4B-Base) a los pesos resultantes, con alpha igual a 1.

Este enfoque (instruction residuals) busca restaurar el comportamiento de seguimiento de instrucciones que se degrada durante el CPT, evitando el coste de traducir datos instruccionales al sueco. El autor lo compara en su coleccion "Instruction Residuals" con otras dos estrategias: ajuste fino sobre datos de instrucciones traducidos automaticamente y CPT sobre el propio modelo ya instruido. No se publican detalles sobre el numero total de tokens de entrenamiento, la mezcla del dataset, la tasa de aprendizaje, el esquema de RLHF/DPO ni innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en sueco, con las capacidades subyacentes heredadas de Qwen3-4B.
- Seguimiento de instrucciones recuperado mediante la suma del residuo de instruccion.
- Conversacion multi-turno (pipeline declarado como text-generation y conversacional).
- Razonamiento y generacion de codigo: no verificado en la model card; se asume la herencia del modelo base.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: la model card declara unicamente sueco como idioma; el resto de idiomas de Qwen3-4B no se garantizan tras el CPT.
- Modo "thinking": no documentado para esta variante.

## Casos de uso

- Generacion de contenido en sueco: redaccion de articulos, resumenes y textos corporativos en sueco aprovechando el CPT sobre FineWeb2, con la ventaja de un vocabulario y estilo ajustados al idioma.
- Atencion al cliente en sueco: conversaciones multi-turno en sueco donde el modelo mantiene el seguimiento de instrucciones recuperado por el residuo de instruccion; la ventana de contexto efectiva debe validarse empiricamente antes de produccion.
- Traduccion y localizacion asistida: apoyo a traductores con borradores en sueco a partir de instrucciones, aunque la calidad frente a modelos bilingues dedicados no esta evaluada.
- Prototipado de asistentes conversacionales en sueco: despliegue ligero en GPUs de consumo para pruebas internas antes de escalar a modelos mayores.
- Investigacion sobre adaptacion linguistica: reproduccion del experimento de instruction residuals para comparar estrategias de recuperacion de instrucciones tras CPT en idiomas de bajos recursos.
- Generacion de datos sinteticos en sueco: creacion de corpus y pares instruccion-respuesta en sueco para entrenar otros modelos, siempre que se valide la calidad de las salidas.
- Educacion y tutoria en sueco: explicaciones y ejercicios generados en sueco, con supervision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 8-9 GB solo para pesos (4.022 millones de parametros), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16 con contexto moderado; GPUs de 8-12 GB (RTX 3060, RTX 4070) para cuantizacion 4/8 bits.
- Cabe en GPU de consumo: si, en cuantizacion de 4 u 8 bits; en BF16 requiere al menos 12-16 GB para margen comodo.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag text-generation-inference), endpoints compatibles; vLLM, llama.cpp u Ollama no estan confirmados por el autor para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-sv-Base-CPT-IR | 4.022 M | no disponible | sueco | Apache 2.0 | CPT en sueco + residuo de instruccion |
| Qwen/Qwen3-4B | 4.022 M | no disponible en esta ficha | multilingue | Apache 2.0 | Modelo original instruido, sin adaptacion al sueco |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible en esta ficha | multilingue | Apache 2.0 | Base sin instrucciones, sin adaptacion al sueco |
| Otros modelos de 4B ajustados al sueco | no disponible | no disponible | sueco | variable | No se dispone de datos comparables en la informacion proporcionada |

La comparativa cuantitativa de rendimiento entre estas variantes no esta disponible; el autor no publica metricas comparativas en la model card.

## Limitaciones y advertencias

- El modelo esta orientado unicamente al sueco; el rendimiento en castellano u otros idiomas puede degradarse respecto a Qwen3-4B original.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros; no hay evaluaciones publicadas de fidelidad.
- La recuperacion de instrucciones mediante residuos con alpha igual a 1 es una tecnica experimental; el comportamiento en tareas complejas de razonamiento o tool calling no esta verificado.
- No se documentan sesgos especificos, pero el CPT sobre FineWeb2 puede heredar sesgos del corpus web.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no obstante, el modelo base Qwen3-4B tiene su propia licencia Apache 2.0, compatible.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no ha sido validado por la comunidad.
- No se publican hiperparametros de entrenamiento ni evaluaciones, lo que dificulta la reproducibilidad.
- El tamano del repo (16,1 GB) sugiere pesos en BF16; no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-sv-Base-CPT-IR
- Modelo base (Base): https://huggingface.co/Qwen/Qwen3-4B-Base
- Modelo base (instruido): https://huggingface.co/Qwen/Qwen3-4B
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Coleccion "Instruction Residuals": https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
