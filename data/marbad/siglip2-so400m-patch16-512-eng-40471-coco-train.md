# MarBad/siglip2-so400m-patch16-512-eng-40471-coco-train

## Resumen

El modelo `MarBad/siglip2-so400m-patch16-512-eng-40471-coco-train` es un derivado de `google/siglip2-so400m-patch16-512`, el encoder multimodal de vision y texto de la familia SigLIP 2 de Google. Se trata de un ajuste fino (finetune) sobre el modelo base en el que se ha aplicado una tecnica de recorte de vocabulario (vocabulary trimming): el vocabulario del tokenizer de texto se ha reducido a 40.471 tokens, seleccionados a partir de los tokens presentes en el split de entrenamiento del dataset COCO. El resto de los pesos del modelo permanece identico al original.

La relevancia de esta variante es practica: al reducir el vocabulario del tokenizer, se disminuye el tamano de la matriz de embedding de texto y, con ello, el numero total de parametros y el peso del checkpoint. El autor indica que los textos totalmente cubiertos por el vocabulario recortado producen exactamente los mismos vectores que el modelo base, lo que permite usar esta version como sustituto directo en tareas de retrieval o clasificacion imagen-texto sobre dominios cubiertos por COCO.

El modelo tiene 888.266.290 parametros segun los pesos en safetensors, un repositorio de 3,6 GB y esta pensado para tareas de vision-lenguaje (contrastive image-text matching, zero-shot classification, retrieval). No se dispone de informacion sobre licencia, idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer + text encoder, entrenamiento contrastivo sigmoide) |
| Parametros totales | 888.266.290 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible (el tokenizer aplica minusculas; vocabulario en ingles segun el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `google/siglip2-so400m-patch16-512`: un vision transformer con parches de 16x16 y resolucion de entrada de 512x512, junto con un encoder de texto, entrenados con una funcion de perdida contrastiva sigmoide (sigmoide en lugar de softmax, caracteristica de la familia SigLIP). El sufijo "so400m" indica el tamano del backbone de vision (aproximadamente 400 millones de parametros en el encoder visual).

La unica modificacion respecto al modelo base es el recorte del vocabulario del tokenizer de texto a 40.471 tokens, seleccionados a partir de los tokens que aparecen en el split de entrenamiento de COCO. Esto reduce la matriz de embedding de texto y el numero de parametros del modelo. El autor senala que el tokenizer convierte el texto a minusculas, tal como se hizo durante el entrenamiento de SigLIP 2, y que los textos completamente cubiertos por el vocabulario recortado generan exactamente los mismos vectores que el modelo base. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Representacion conjunta de imagenes y texto (image-text matching) mediante embeddings contrastivos.
- Clasificacion zero-shot de imagenes usando prompts de texto.
- Retrieval imagen-texto y texto-imagen.
- Generacion de embeddings multimodales para busqueda semantica.
- Procesamiento de texto con tokenizer en minusculas y vocabulario reducido a 40.471 tokens.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo thinking.

## Casos de uso

- Busqueda semantica de imagenes: indexar un catalogo de imagenes con el encoder visual y consultar con texto en lenguaje natural, aprovechando el espacio de embeddings compartido del modelo.
- Clasificacion zero-shot de imagenes: definir categorias mediante prompts de texto y asignar etiquetas a imagenes sin entrenamiento adicional, util en moderacion de contenido o etiquetado automatico.
- Filtrado de datasets multimodales: calcular similitud entre pares imagen-texto para detectar pares mal alineados o ruido en corpus de entrenamiento.
- Retrieval en dominios cubiertos por COCO: al haber recortado el vocabulario sobre COCO, el modelo es adecuado para tareas de recuperacion sobre escenas cotidianas y vocabulario comun en ingles.
- Sistemas de recomendacion visual: generar embeddings de productos e imagenes de usuario para calcular similitud y ordenar resultados.
- Deduplicacion y agrupamiento de imagenes: usar los embeddings visuales para agrupar imagenes similares en pipelines de curacion de datos.
- Evaluacion comparativa de modelos de vision-lenguaje: servir como variante ligera del modelo base para experimentos de ablation sobre tamano de vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3,5 GB solo para pesos, mas memoria para activaciones; en fp16/bf16, alrededor de 1,8 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para inferencia por lotes a gran escala; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, incluyendo RTX 3060, RTX 4060, RTX 4070 y superiores.
- Opciones de despliegue: al ser un modelo SigLIP 2, puede servirse con la libreria `transformers` de Hugging Face y con `optimum`; no se ha documentado soporte especifico en vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MarBad/siglip2-so400m-patch16-512-eng-40471-coco-train | 888.266.290 | no disponible | no disponible | Hugging Face (0 descargas) |
| google/siglip2-so400m-patch16-512 | no disponible en la informacion | no disponible | no disponible | Hugging Face (modelo base) |
| SigLIP (familia original) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El vocabulario recortado a 40.471 tokens puede no cubrir textos fuera del dominio de COCO; los textos con tokens fuera del vocabulario recortado no producirian los mismos vectores que el modelo base.
- El tokenizer aplica minusculas, lo que puede afectar a tareas sensibles a mayusculas (entidades, acronimos).
- No se dispone de informacion sobre la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base `google/siglip2-so400m-patch16-512`.
- Riesgo de sesgos heredados del dataset de entrenamiento original (COCO y datos de SigLIP 2), no documentados en la ficha.
- Riesgo de alucinacion en tareas generativas: el modelo es un encoder contrastivo, no un modelo generativo, por lo que no produce texto libre.
- Solo 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de calidad.
- No se han documentado limitaciones de contexto ni de idioma mas alla de la reduccion de vocabulario.

## Enlaces

- Hugging Face: https://huggingface.co/MarBad/siglip2-so400m-patch16-512-eng-40471-coco-train
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
