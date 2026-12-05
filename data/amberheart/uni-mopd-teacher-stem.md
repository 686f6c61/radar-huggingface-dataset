# AmberHeart/Uni-MOPD-Teacher-STEM

## Resumen

Uni-MOPD-Teacher-STEM es un especialista multimodal de razonamiento STEM (ciencia, tecnologia, ingenieria y matematicas) publicado por el autor AmberHeart dentro del banco Uni-MOPD. Se trata de uno de los cinco especialistas de dominio que acompañan al articulo "Strong Starts, Simple Recipes: Unified Multi-Teacher On-Policy Distillation from Multimodal Specialists". El modelo parte del checkpoint base Qwen/Qwen3-VL-30B-A3B-Instruct, un modelo vision-lenguaje instruido con arquitectura de mezcla de expertos (MoE), y se post-entrena siguiendo una ruta propia de dominio que culmina con aprendizaje por refuerzo sobre tareas STEM.

El modelo resuelve el problema de disponer de un experto de dominio aislado y reutilizable para tareas de razonamiento cientifico y matematico sobre entradas multimodales (imagen y texto). Su relevancia actual radica en que forma parte de una metodologia de destilacion multi-profesor on-policy (MOPD) que busca integrar especialistas en un estudiante unificado; este repositorio expone el profesor concreto de STEM, util como referencia, como componente de destilacion o como punto de partida para experimentos de merging de pesos.

Cuenta con 31.070.754.032 parametros totales reportados en safetensors, pesos en bfloat16 distribuidos en 14 shards y un tamano de repositorio de 62,2 GB. La longitud de contexto no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje con mezcla de expertos (MoE), clase Qwen3VLMoeForConditionalGeneration |
| Parametros totales | 31.070.754.032 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (14 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base Qwen3-VL-30B-A3B-Instruct: un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto y genera texto. La nomenclatura "30B-A3B" del modelo base sugiere del orden de 30 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, aunque el numero exacto de parametros activos no se detalla en la informacion proporcionada. El repositorio contiene 31.070.754.032 parametros en bfloat16 repartidos en 14 shards.

El entrenamiento sigue la receta del banco Uni-MOPD: todos los especialistas parten del mismo checkpoint base y siguen rutas de post-entrenamiento distintas, cada una terminando con aprendizaje por refuerzo sobre su dominio. En este caso, el dominio es el razonamiento STEM. El articulo propone ademas una inicializacion del estudiante unificado mediante un merge uniforme libre de entrenamiento de los especialistas (Uni-MOPD-Merge) y un refinamiento posterior con MOPD, muestreo uniforme de dominios y KL inversa sobre vocabulario completo. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del esquema de RL empleado.

## Capacidades

- Razonamiento STEM multimodal: resolucion de problemas de matematicas, fisica, quimica y otras disciplinas cientificas a partir de imagenes y texto.
- Comprension de imagen y texto combinados (image-text-to-text) mediante la clase Qwen3VLMoeForConditionalGeneration.
- Generacion de texto conversacional con plantilla de chat aplicada por el procesador.
- Especializacion de dominio: segun la model card, lidera su propio dominio entre los cinco especialistas del banco.
- Integracion en pipelines de destilacion como profesor de dominio STEM.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, audio ni modo thinking explicito.

## Casos de uso

- Resolucion de problemas matematicos a partir de fotografias: el modelo recibe la imagen de un enunciado o de una pizarra y genera la resolucion paso a paso, aprovechando su especializacion STEM.
- Tutoria cientifica multimodal: un estudiante envia la foto de un experimento o de un diagrama y el modelo explica el fenomeno y responde preguntas de seguimiento en conversacion multi-turno.
- Extraccion de razonamiento en graficos y figuras cientificas: interpretacion de graficas de laboratorio o diagramas de ingenieria para obtener conclusiones cuantitativas.
- Profesor en destilacion on-policy: se usa como uno de los profesores de dominio en la receta Uni-MOPD para supervisar las respuestas del estudiante en consultas de tipo STEM.
- Generacion de material didactico tecnico: produccion de explicaciones y ejercicios resueltos de asignaturas cientificas a partir de figuras o esquemas aportados por el usuario.
- Evaluacion comparativa de especialistas: sirve como referencia de dominio STEM al comparar el rendimiento del estudiante unificado Uni-MOPD frente al profesor original.
- Experimentos de merging de pesos: al compartir arquitectura y vocabulario con el resto del banco, permite probar tecnicas de fusion de modelos sobre una base comun.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 62 GB solo para pesos, mas memoria para cache KV y activaciones; se recomienda un entorno con al menos 80 GB de VRAM para ejecucion comoda.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map="auto".
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en bfloat16; requeriria cuantizacion, que no se documenta en la informacion disponible.
- Opciones de despliegue: transformers (version >= 4.57.1) con Qwen3VLMoeForConditionalGeneration y AutoProcessor; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia. No se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-MOPD-Teacher-STEM | 31.070.754.032 | no disponible | STEM multimodal | apache-2.0 | Hugging Face, ModelScope |
| Uni-MOPD-Teacher-VQA | no disponible | no disponible | VQA general | apache-2.0 | Hugging Face, ModelScope |
| Uni-MOPD-Teacher-OCR | no disponible | no disponible | Documentos/OCR/graficos | apache-2.0 | Hugging Face, ModelScope |
| Uni-MOPD-Teacher-GUI | no disponible | no disponible | GUI grounding | apache-2.0 | Hugging Face, ModelScope |
| Qwen/Qwen3-VL-30B-A3B-Instruct (base) | del orden de 30B (segun nomenclatura) | no disponible | Vision-lenguaje general | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Es un especialista de dominio: su rendimiento fuera de STEM puede ser inferior al del modelo base o al del estudiante unificado.
- Riesgo de alucinacion en razonamientos matematicos y cientificos, especialmente con enunciados ambiguos o imagenes de baja calidad.
- No se documentan los idiomas soportados; el comportamiento multilingue no esta garantizado.
- La longitud de contexto no se especifica, lo que dificulta planificar cargas con entradas largas.
- No se documentan cuantizaciones oficiales; el despliegue en hardware limitado requiere conversion propia.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen subyacente antes de produccion.
- Modelo con pocas descargas (114) y sin likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/AmberHeart/Uni-MOPD-Teacher-STEM
- Modelo unificado: https://huggingface.co/AmberHeart/Uni-MOPD
- Merge inicial: https://huggingface.co/AmberHeart/Uni-MOPD-Merge
- Coleccion HF: https://huggingface.co/collections/AmberHeart/uni-mopd
- Coleccion ModelScope: https://modelscope.cn/collections/AmberHeart/Uni-MOPD
- ModelScope del especialista: https://modelscope.cn/models/AmberHeart/Uni-MOPD-Teacher-STEM
- Paper: https://arxiv.org/abs/2611.34397
- Codigo: https://github.com/AmberHeart/Uni-MOPD
- Pagina del proyecto: https://amberheart.github.io/Uni-MOPD/
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
