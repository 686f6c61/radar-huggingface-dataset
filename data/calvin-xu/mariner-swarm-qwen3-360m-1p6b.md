# Calvin-Xu/mariner-swarm-qwen3-360m-1p6b

## Resumen

MARINER swarm checkpoints: Qwen3 360M/1.6B es un conjunto de 290 checkpoints finales de modelos Qwen3 de 358,3 millones de parametros publicados por Calvin-Xu, investigador del proyecto MARINER, asociado al articulo "MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing" (arXiv:2612.28402). El repositorio no contiene un unico modelo, sino los resultados de 290 ejecuciones de preentrenamiento (proxy runs) a escala reducida, cada una entrenada sobre 1,58 mil millones de tokens con una mezcla de datos distinta.

El proposito no es ofrecer un asistente generalista, sino proporcionar material reproducible para estudiar como afectan las mezclas de datos multimas y los epochs a los resultados de preentrenamiento. Las 290 ejecuciones se dividen en 280 mezclas (238 disenos muestreados, 3 baselines y 39 eliminaciones de un unico bucket) sobre una particion de 39 buckets de los pools Dolma 3 y Dolmino, mas 10 repeticiones de la mezcla proporcional con semillas distintas.

Es relevante ahora para investigadores de scaling laws y de mezcla de datos que necesiten datos empiricos publicados y reproducibles: el repositorio ocupa 415,7 GB en formato safetensors con pesos en fp32 y la licencia Apache 2.0 facilita su uso y reutilizacion en investigacion y en produccion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 |
| Parametros totales | 358,3 millones (por checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 415,7 GB (290 checkpoints agregados) |
| Tokens de entrenamiento | 1,58 mil millones por ejecucion |
| Libreria | transformers |

## Arquitectura y entrenamiento

Cada checkpoint es un modelo Qwen3 de 358,3 millones de parametros, de arquitectura transformer decoder-only. Se entrenan 290 ejecuciones independientes a escala reducida con el objetivo de modelar el efecto de la repeticion (multi-epoch) sobre el rendimiento en funcion de la mezcla de datos. Los datos proceden de una particion en 39 buckets de los pools Dolma 3 y Dolmino, e incluyen 238 disenos de mezcla muestreados, 3 baselines y 39 eliminaciones de un unico bucket para medir la contribucion marginal de cada componente.

Las ejecuciones usan 1,58 mil millones de tokens cada una y se guardan en fp32. El articulo del que proceden ajusta modelos sobre 280 de las mezclas (las 10 repeticiones con semilla distinta se usan para medir varianza). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de postentrenamiento; se trata de checkpoints de preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva de tipo causal LM (heredada de Qwen3).
- Capacidad de razonamiento basica propia de un modelo de 358 M de parametros, orientada a investigacion mas que a despliegue productivo.
- Evaluacion reproducible de mezclas de datos: cada carpeta `run_*` corresponde a una mezcla y semilla concretas.
- Compatibilidad con la libreria `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Soporte de idiomas: no disponible en la informacion proporcionada.
- Tool calling, agentes o vision: no disponibles en la informacion proporcionada; en principio no forman parte del alcance del repositorio.
- Metadatos auxiliares: `runs.csv` mapea cada carpeta a su `observation_id`, su W&B run id y su tipo de diseno.

## Casos de uso

- Investigacion de mezcla de datos: reproducir el analisis del articulo MARINER cargando pares o series de checkpoints y comparando la perdida o el rendimiento en funcion de la mezcla y del numero de epochs.
- Estudio de repeticion (multi-epoch): las 10 repeticiones de la mezcla proporcional con semillas distintas permiten estimar la varianza entre semillas, util para cuantificar el ruido en experimentos de scaling.
- Ablacion de contribucion por bucket: las 39 eliminaciones de un unico bucket permiten medir la contribucion marginal de cada componente del dataset a una escala computacional manejable.
- Calibracion de modelos predictivos: entrenar un modelo que prediga el rendimiento final de una mezcla a partir de su composicion y de las curvas de las 280 mezclas, y validarlo con las 10 repeticiones reservadas.
- Docencia y formacion: entrenar y evaluar un modelo de 358 M de parametros sobre datos propios y comparar el efecto de cambios en la mezcla, sin necesidad de infraestructura de gran escala.
- Comparacion de metodos de seleccion de datos: usar los 280 checkpoints de mezclas aleatorias como linea base frente a metodos propuestos de seleccion o ponderacion de datos.
- Analisis de sensibilidad a la semilla: ejecutar el mismo preprocesamiento y una semejanza de evaluacion sobre las 10 repeticiones para decidir si una diferencia observada es significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones por ejecucion (pesos de mezcla, epochs y resultados de evaluacion) se almacenan en el dataset MARINER, que no se detalla en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,5 GB, aproximadamente 358 M de parametros x 4 bytes.
- VRAM estimada en bf16/fp16: ~0,8 GB, mas activaciones dependientes de la longitud de contexto.
- Caben en cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequenos.
- El repositorio completo ocupa 415,7 GB; conviene descargar solo los subdirectorios `run_*` necesarios.
- Despliegue: compatible con `transformers`; la cuantizacion a GGUF via llama.cpp u Ollama no esta declarada en la informacion disponible, aunque la arquitectura Qwen3 es habitual en esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Para entrenamiento o cargas paralelas, se recomienda GPU con al menos 16 GB para trabajar con varios checkpoints a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MARINER swarm Qwen3 360M/1.6B | 358,3 M | no disponible | Coleccion de 290 checkpoints para estudio de mezcla de datos | Apache 2.0 | Hugging Face |
| Qwen3-0.6B (familia Qwen3) | ~600 M | no disponible | Asistente generalista, tool calling | Apache 2.0 (segun la familia Qwen3) | Hugging Face |
| SmolLM3-135M o modelos Tiny del estilo | ~135 M | no disponible | Modelos pequenos de investigacion | Apache 2.0 en algunos | Hugging Face |

La comparativa con familias alternativas se puede realizar solo con datos generales; la informacion proporcionada no incluye metricas de rendimiento del modelo NI de sus competidores, por lo que no se ofrece comparacion de calidad.

## Limitaciones y advertencias

- No es un modelo para produccion: es un conjunto de checkpoints de investigacion entrenados solo con 1,58 B de tokens, orientados a estudiar mezclas de datos, no a calidad generalista.
- Riesgo alto de alucinacion y respuestas pobres por el escalado reducido del entrenamiento.
- Sesgos de los pools de datos de origen (Dolma 3 y Dolmino) no documentados en la informacion disponible.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible.
- El tamano de 415,7 GB del repositorio implica costes de almacenamiento y descarga elevados; se recomienda descargar subcarpetas `run_*` individualmente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no se ha validado para aplicaciones sensibles.
- No se ha publicado informacion sobre evaluaciones de seguridad, filtros de contenido ni alineacion.

## Enlaces

- [Hugging Face: Calvin-Xu/mariner-swarm-qwen3-360m-1p6b](https://huggingface.co/Calvin-Xu/mariner-swarm-qwen3-360m-1p6b)
- [Articulo: MARINER: Measuring and Modeling Repetition Harm for Multi-Epoch Data Mixing](https://arxiv.org/abs/2612.28402)
- Dataset MARINER referenciado en la model card: no se ha publicado un enlace directo en la informacion proporcionada.
