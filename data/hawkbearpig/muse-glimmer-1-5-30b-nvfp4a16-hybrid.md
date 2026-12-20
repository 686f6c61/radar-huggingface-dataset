# HawkBearPig/Muse-Glimmer-1.5-30B-NVFP4A16-Hybrid

## Resumen

Muse-Glimmer-1.5-30B-NVFP4A16-Hybrid es un checkpoint comunitario multimodal de 30.000 millones de parametros publicado por el usuario HawkBearPig. Combina el transformer cuantizado en NVFP4 de Xylolabs con las matrices de embedding de entrada y la cabeza de salida en BF16 del modelo original de Meta (meta-models/Muse-Glimmer-1.5-30B), manteniendo activaciones BF16 en el modelo de texto. El resultado es un checkpoint de 21,27 GB de pesos en safetensors, con licencia Apache 2.0 y pipeline image-text-to-text.

El modelo resuelve un compromiso habitual en cuantizacion: los checkpoints W4A16 reducen drasticamente el espacio de almacenamiento respecto al BF16 completo (59,55 GB), pero degradan las predicciones. Al conservar las dos matrices de vocabulario (embedding y lm_head, 202.048 x 6.656 cada una) en BF16, el autor consigue un acuerdo top-1 del 95,38% con el BF16 de Meta, frente al 95,16% de Xylolabs W4A16, con un coste adicional de 3,87 GB.

Es relevante porque documenta de forma reproducible una mejora medible frente a alternativas de la misma familia (Xylolabs y Primitive AI) y porque incluye la pila de vision original para entradas de imagen y video. No se ha realizado ningun entrenamiento, calibracion ni recuantizacion adicional: todos los tensores retenidos se copiaron byte a byte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (muse_glimmer) con 52 capas; torre de vision con adaptador y proyeccion |
| Parametros totales | 30B segun el nombre del checkpoint (recuento de parametros sin verificar por la plataforma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (grupos de 16, activaciones BF16) en el transformer de texto; torre de vision con 50 proyecciones W4A16 NVFP4 y 250 proyecciones MXFP8; embedding y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, 21,27 GB de pesos; repo de 21,3 GB) |

## Arquitectura y entrenamiento

El checkpoint es una mezcla de dos fuentes. Del release de Xylolabs (Muse-Glimmer-1.5-30B-NVFP4) proceden las 260 proyecciones de atencion y las 156 proyecciones MLP distribuidas en 52 capas, cuantizadas en NVFP4 con escalas de tensor por grupo de 16 y activaciones BF16, asi como los pesos de normalizacion de texto en BF16 y toda la pila de vision (50 proyecciones W4A16 NVFP4, 250 proyecciones MXFP8 y el resto de tensores en BF16). Del release BF16 de Meta proceden las dos matrices de vocabulario sin atar (embedding de entrada y cabeza de salida), de 202.048 x 6.656 cada una, que sustituyen a las matrices empaquetadas de Xylolabs y cuyas escalas se eliminaron.

No hubo entrenamiento, calibracion ni recuantizacion: los tensores se copiaron byte a byte. En las dos configuraciones de cuantizacion se fijaron las 156 entradas MLP de texto a W4A16_NVFP4 y se omitieron sus escalas de activacion W4A4 no utilizadas. En las 52 capas, Q, K, V y la puerta de atencion tienen cuatro escalas de tensor NVFP4 distintas, y las proyecciones gate y up del MLP tambien tienen escalas separadas; los kernels fusionados deben preservar el efecto de cada escala. El tokenizer, la plantilla de chat, la configuracion de generacion y el procesador son los originales de Meta.

## Capacidades

- Generacion de texto conversacional en un turno directo; el ejemplo incluido usa decodificacion greedy.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) y soporte de video segun la model card, mediante la pila de vision heredada de Xylolabs.
- Razonamiento y respuesta a preguntas de opcion multiple: evaluado sobre una muestra de 1.300 preguntas con 767 aciertos.
- Inferencia de siguiente token con fidelidad cercana al BF16: 95,38% de acuerdo top-1 en 68.096 predicciones.
- Compatible con endpoints (tag endpoints_compatible) y con la libreria transformers.
- Tool calling, function calling, modo thinking y capacidades de agentes: no disponible en la informacion.

## Casos de uso

- Despliegue multimodal en una sola GPU con memoria limitada: el checkpoint ocupa 21,27 GB en disco frente a 59,55 GB del BF16, lo que permite servir tareas de imagen-texto en GPUs de 24-48 GB donde el BF16 no cabe.
- Sustitucion directa de un checkpoint W4A16 de la misma familia: al mantener el mismo esquema NVFP4 en las proyecciones de texto, puede integrarse en pipelines existentes de Xylolabs cambiando solo las matrices de vocabulario, con una mejora medida de 0,223 puntos porcentuales en acuerdo top-1 y 0,001458 nats/token menos de KL.
- Evaluacion comparativa de cuantizacion: sirve como referencia reproducible para medir el impacto de conservar el vocabulario en BF16, con 152 coincidencias adicionales frente a Xylolabs W4A16 en las mismas 68.096 predicciones.
- Generacion de texto de proposito general con fidelidad controlada: para aplicaciones donde importa que la distribucion de salida se acerque a la del modelo BF16 (perplejidad 4,526 frente a 4,460), como resumenes o respuestas factuales.
- Procesamiento de imagenes y video en entornos de investigacion: la inclusion de la torre de vision con mezcla W4A16 NVFP4 y MXFP8 permite experimentar con entradas visuales sin cargar el modelo completo en BF16.
- Verificacion de integridad en produccion: el repositorio incluye SHA256SUMS y un ejemplo de ejecucion en un solo dispositivo CUDA, adecuado para pipelines de validacion previa al despliegue.

## Benchmarks y rendimiento

Evaluacion emparejada publicada por el autor el 20 de diciembre de 2026, sobre las mismas entradas y con el mismo codigo de puntuacion. W4A16 indica activaciones BF16 en las proyecciones de texto cuantizadas; en las comparaciones W4A4 se emularon activaciones NVFP4 en el MLP con las escalas de entrada almacenadas.

| Checkpoint | Pesos (GB) | KL media (nats/token) | Acuerdo top-1 | Desacuerdo | Precision siguiente token | Perplejidad |
|---|---:|---:|---:|---:|---:|---:|
| Meta BF16 | 59,55 | 0,000000 | 100,00% | 0,00% | 67,93% | 4,460 |
| **Hybrid W4A16** | **21,27** | **0,021566** | **95,38%** | **4,62%** | **67,52%** | **4,526** |
| Xylolabs W4A16 | 17,40 | 0,023025 | 95,16% | 4,84% | 67,51% | 4,534 |
| Primitive AI W4A16 | 21,27 | 0,031227 | 94,19% | 5,81% | 67,58% | 4,550 |
| Meta NVFP4 W4A16 | 17,40 | 0,032233 | 94,15% | 5,85% | 67,54% | 4,563 |
| Xylolabs W4A4 | 17,40 | 0,046822 | 93,01% | 6,99% | 67,24% | 4,603 |
| Meta NVFP4 W4A4 | 17,40 | 0,049168 | 92,76% | 7,24% | 67,25% | 4,618 |

Frente a Xylolabs W4A16, el hibrido mejora el acuerdo en 0,223 puntos porcentuales (intervalo emparejado del 95%: +0,132 a +0,313) y reduce la KL media en 0,001458 nats/token (intervalo de reduccion: 0,001299 a 0,001626). El cambio en precision de siguiente token fue de +0,007 puntos porcentuales (-0,054 a +0,071). En una muestra separada de 1.300 preguntas de opcion multiple, el hibrido respondio correctamente 767 frente a 764 de Xylolabs W4A16; el autor indica que la diferencia de tres preguntas es demasiado pequena para establecer una mejora en precision de tarea.

## Requisitos de hardware

- VRAM para pesos sin expandir: 21,27 GB en safetensors NVFP4A16.
- El ejemplo de texto incluido expande los pesos de texto a BF16 en un solo dispositivo CUDA y requiere unos 55,8 GB solo para los pesos expandidos, mas memoria para activaciones, cache y CUDA.
- Probado en NVIDIA GB10 con PyTorch 2.15.0 con CUDA, Transformers 5.25.0, safetensors 0.8.0 y tokenizers 0.23.3.
- Para inferencia empaquetada se recomienda seguir el mapa de capas de precision mixta de ModelOpt y mantener embedding y cabeza de salida en BF16; los kernels fusionados deben respetar las escalas NVFP4 independientes de Q, K, V, puerta de atencion y proyecciones gate/up del MLP.
- GPU recomendadas, encaje en GPU de consumo, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI), latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos (GB) | Acuerdo top-1 vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4A16-Hybrid (este) | 30B | no disponible | 21,27 | 95,38% | Apache 2.0 | Hugging Face |
| Xylolabs/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | 17,40 | 95,16% (W4A16) | no disponible | Hugging Face |
| Primitive AI Muse-Glimmer-1.5-30B-NVFP4A16 | 30B | no disponible | 21,27 | 94,19% (W4A16) | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | 17,40 | 94,15% (W4A16) | no disponible | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 30B | no disponible | 59,55 | referencia | no disponible | Hugging Face |

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado ni calibrado: es una recombinacion de tensores existentes, por lo que hereda cualquier sesgo o defecto de las fuentes de Meta y Xylolabs.
- La evaluacion publicada cubre solo texto; la pila de vision no fue evaluada por el autor.
- El ejemplo de ejecucion usa un unico turno de respuesta directa y decodificacion greedy, por lo que no caracteriza el comportamiento en conversaciones multi-turno ni con muestreo.
- La diferencia de precision en la tarea de opcion multiple (767 frente a 764) no es estadisticamente concluyente segun el propio autor.
- La expansion a BF16 exige unos 55,8 GB de memoria solo para pesos, lo que impide usarlo en GPU de consumo sin kernels empaquetados que respeten las escalas NVFP4.
- Los kernels fusionados que no preserven las escalas independientes de Q, K, V, puerta de atencion y proyecciones MLP pueden degradar la calidad de forma no documentada.
- La licencia Apache 2.0 aplica al checkpoint publicado; no se especifica en la informacion disponible la licencia de los modelos base ni restricciones adicionales.
- Idiomas soportados, contexto maximo y sesgos conocidos: no disponible.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/HawkBearPig/Muse-Glimmer-1.5-30B-NVFP4A16-Hybrid
- Modelo base BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado de Xylolabs: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Release NVFP4 oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Shard BF16 de Primitive AI usado en el experimento inicial: https://huggingface.co/primitive-ai/Muse-Glimmer-1.5-30B-NVFP4A16/blob/2ac8f1c5361521024b74123da370d823e20b7a8e/bf16-tail.safetensors
