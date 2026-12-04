# adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp64

## Resumen

Celerity 504M 8K es un checkpoint de la familia Celerity, un conjunto de modelos de lenguaje entrenados por Cerebras y publicados por el usuario adpretko en Hugging Face. Este checkpoint concreto forma parte de un experimento de ablacion sobre la tasa de dropout de atencion (denominado "TPP ablation", con el identificador `ad0_ild_tpp64`), por lo que su interes es principalmente de investigacion: permite reproducir y estudiar el efecto de distintas tasas de dropout de atencion en el entrenamiento.

El modelo tiene 504 millones de parametros nominales, una longitud maxima de secuencia de 8192 tokens y utiliza embeddings posicionales de tipo ALiBi en lugar de posiciones aprendidas o RoPE. Fue entrenado sobre un total de 32 194 658 304 tokens (aproximadamente 32,2 mil millones), lo que corresponde a 64 tokens por parametro nominal, sobre el dataset CommonPile con un pool TPP de 103 mil millones de tokens globalmente mezclado.

Su relevancia es acotada: no es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion que documenta con detalle la procedencia del entrenamiento (hiperparametros, pasos, commit del conversor, version de runtime). Resulta util para quienes estudian recetas de entrenamiento a escala media, el efecto del dropout de atencion dependiente de capa, o quieren comparar checkpoints dentro de la misma familia Celerity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con embeddings posicionales ALiBi (detalles de capas y dimensiones no disponibles) |
| Parametros totales | 504M (nominal) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos PyTorch (`pytorch`), con `custom_code`; requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El checkpoint corresponde a un transformer de 504M de parametros con embeddings posicionales ALiBi y una longitud maxima de secuencia de 8192 tokens. No hay informacion sobre el numero de capas, dimension del modelo, numero de cabezas de atencion ni si emplea alguna variante de atencion eficiente; la model card solo documenta la procedencia del entrenamiento y los hiperparametros de la ablacion.

El entrenamiento se realizo en 2 sistemas CSX con el runtime `cbcore 2.6.0`, durante 36 389 pasos, con un batch global de 108 y un total de 32 194 658 304 tokens. La tasa de aprendizaje pico fue de 0,15, con weight decay de 0,001878 y `tau_ema` de 0,0975. El dataset fue CommonPile, aumentado con un pool TPP de 103 mil millones de tokens mezclado globalmente; la model card advierte de posible repeticion limitada para Pressbooks. El dropout de atencion no es uniforme: los valores indicados son los extremos de una programacion lineal dependiente de la capa, con un endpoint de dropout de atencion de 0 en este checkpoint. El dropout residual, stochastic depth y LayerDrop son todos 0,0. No se menciona RLHF, DPO ni ninguna fase de alineacion posterior al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basica, derivada del preentrenamiento sobre CommonPile.
- Modelado de lenguaje de contexto largo: ventana de hasta 8192 tokens gracias a ALiBi.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni uso como agente.
- No hay evidencia de capacidades multimodales (vision, audio) ni de modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues: no disponibles; la model card no documenta composicion linguistica.
- Al ser un checkpoint de ablacion, no se ha validado su calidad como modelo de proposito general.

## Casos de uso

- Investigacion sobre dropout de atencion: el checkpoint permite reproducir el experimento `ad0_ild_tpp64` y comparar el efecto del endpoint de dropout y de la programacion lineal por capa frente a otros checkpoints de la misma familia.
- Analisis de recetas de entrenamiento: con 64 tokens por parametro y un batch global de 108, sirve para estudiar la relacion entre tokens por parametro y calidad en modelos de escala media.
- Experimentos con ALiBi y contexto largo: permite evaluar el comportamiento de un modelo de 504M con ventana de 8192 tokens en tareas de recuperacion dentro del contexto o modelado de documentos largos.
- Baseline academico: util como referencia de preentrenamiento puro (sin RLHF) para comparar contra modelos alineados del mismo tamano.
- Estudio de datasets: al entrenarse sobre CommonPile con un pool TPP mezclado, permite analizar sesgos y cobertura derivados de esa composicion de datos.
- Pruebas de infraestructura de inferencia: su tamano (repo de 1,0 GB) facilita validar pipelines de carga con `trust_remote_code=True` y pesos PyTorch personalizados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 504M en precision fp16 requiere del orden de 1 GB solo para los pesos, mas memoria para activaciones y cache KV con contexto de 8192 tokens.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cabria en GPUs de consumo como RTX 3060/4060/4090 en fp16, aunque no esta verificado por el autor.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 504M, pero sin confirmacion oficial.
- Opciones de despliegue: la model card solo indica cargar con `trust_remote_code=True`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El uso de `custom_code` y pesos PyTorch puede complicar la conversion a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye benchmarks ni comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint de ablacion, no un modelo final validado para uso general; su calidad no esta garantizada.
- Licencia no especificada: no se puede asumir permiso de uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Riesgo de alucinacion y sesgos propio de un modelo preentrenado sin alineacion (sin RLHF/DPO documentado).
- Requiere `trust_remote_code=True` y contiene codigo personalizado, lo que implica ejecutar codigo del autor; auditar antes de usar en entornos sensibles.
- No hay informacion sobre cuantizaciones disponibles ni sobre compatibilidad con runtimes de inferencia estandar.
- El dropout de atencion debe desactivarse con `model.eval()` durante la evaluacion; no hacerlo altera los resultados.
- Posible repeticion limitada de datos para Pressbooks en el dataset, segun advierte la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-tpp-ablation-ad0-tpp64
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
