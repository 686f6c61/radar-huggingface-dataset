# garciarsdiego/qwen4-tuned-capylabs

## Resumen

`garciarsdiego/qwen4-tuned-capylabs` es un ajuste fino (fine-tune) del modelo base `Qwen/Qwen4-35B-A3B`, publicado por el usuario garciarsdiego bajo licencia Apache 2.0. Se trata de una variante afinada orientada, por el nombre del repositorio, a tareas o dominios relacionados con "capylabs", aunque la model card no detalla el corpus ni el procedimiento de ajuste empleado. El modelo base pertenece a la familia Qwen4 de Alibaba, con una arquitectura de mezcla de expertos (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun la nomenclatura del identificador.

La relevancia de esta publicacion radica en que ofrece una version afinada de un modelo MoE de gran tamano con licencia permisiva y pesos disponibles en safetensors y GGUF, lo que facilita su despliegue tanto en infraestructura de servidor como en entornos de inferencia optimizados. Sin embargo, el acceso esta restringido (gated) en Hugging Face, lo que obliga a aceptar condiciones antes de descargar los pesos. El repositorio ocupa 495.3 GB, un tamano coherente con un modelo de decenas de miles de millones de parametros en precision completa o alta.

La informacion publica disponible es limitada: no se especifican la longitud de contexto, los idiomas soportados mas alla de `en` y `pt`, ni los resultados de benchmarks. Esta ficha se limita a los datos verificables del repositorio y a las caracteristicas conocidas del modelo base cuando la informacion lo permite, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun el identificador del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (segun el identificador del modelo base; no verificado en el repositorio) |
| Parametros activos | ~3B (segun el identificador del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (precision original) y GGUF (cuantizaciones no especificadas) |
| Idiomas soportados | en, pt (segun los tags del repositorio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en `Qwen/Qwen4-35B-A3B`, un modelo de arquitectura MoE con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, segun la convencion de nombres de la familia Qwen. La arquitectura MoE permite activar solo una fraccion de los parametros en cada paso de inferencia, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano total, a cambio de un mayor consumo de memoria para almacenar todos los expertos.

No se dispone de informacion sobre el procedimiento de ajuste fino aplicado por garciarsdiego: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, si se emplearon tecnicas de RLHF, DPO o SFT supervisado, ni si se congelaron o actualizaron los expertos. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4.
- Capacidad de codigo y matematicas, presumiblemente conservada del modelo base, aunque no verificada en esta variante.
- Soporte multilingue limitado a los idiomas declarados: ingles (en) y portugues (pt).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- El ajuste fino podria haber especializado el modelo en el dominio "capylabs", pero no se detalla en la model card.

## Casos de uso

- Generacion de texto en ingles y portugues: el modelo puede emplearse para redaccion, resumen y parafraseo en estos dos idiomas, que son los unicos declarados en el repositorio.
- Despliegue en servidores con GPU de gran memoria: al ser un MoE de 35B, requiere infraestructura con suficiente VRAM para alojar todos los expertos, lo que lo hace adecuado para entornos de servidor mas que para estaciones de trabajo.
- Inferencia con llama.cpp u Ollama mediante los pesos GGUF: la disponibilidad de formato GGUF permite ejecutar el modelo en entornos de inferencia optimizados para CPU y GPU, aunque el tamano del repositorio sugiere cuantizaciones de gran tamano.
- Experimentacion academica con modelos MoE afinados: investigadores pueden comparar el comportamiento de esta variante frente al modelo base para estudiar el efecto del ajuste fino en dominios especificos.
- Procesamiento de texto en portugues: dado que el modelo declara soporte de portugues, puede emplearse en tareas de generacion y analisis de texto en ese idioma, un caso menos comun en modelos afinados de nicho.
- Integracion en pipelines de generacion con vLLM o TGI: el formato safetensors permite cargar el modelo en servidores de inferencia de alto rendimiento, siempre que se disponga de hardware suficiente.
- Fine-tune adicional sobre el modelo ya ajustado: al tener licencia Apache 2.0, otros desarrolladores pueden partir de esta variante para sus propios ajustes, aunque el acceso gated limita la distribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Un modelo MoE de 35B parametros totales requiere almacenar todos los expertos; en precision de 16 bits esto supone aproximadamente 70 GB solo para los pesos, a lo que hay que anadir la cache KV y el overhead del runtime. En cuantizaciones de 8 bits o 4 bits el requisito se reduce, pero no se especifican las cuantizaciones GGUF disponibles.
- GPU recomendadas: para precision completa, se necesitan GPUs de servidor como A100 80GB, H100 80GB o multiples GPUs. No se dispone de datos verificados sobre el rendimiento en configuraciones concretas.
- ¿Cabe en GPU de consumo? Un modelo de 35B totales no cabe en una unica GPU de consumo (RTX 4090 con 24 GB) en precision completa; podria caber en cuantizaciones agresivas con offloading a RAM, pero no se dispone de datos verificados.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama (gracias a los pesos GGUF), aunque no se documenta compatibilidad explicita con cada uno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| garciarsdiego/qwen4-tuned-capylabs | 35B totales / ~3B activos (segun modelo base) | no disponible | apache-2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos | no disponible | no disponible en esta ficha | Publico en Hugging Face (segun el repositorio) |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre esta variante y el modelo base ni con otras alternativas, por lo que la comparativa se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede retrasar o impedir el uso en pipelines automatizados.
- Informacion de entrenamiento ausente: no se documenta el dataset, el procedimiento de ajuste ni las metricas de evaluacion, lo que dificulta evaluar la calidad y los sesgos introducidos.
- Idiomas limitados: solo se declaran ingles y portugues; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos generativos; sin benchmarks ni evaluaciones publicadas, no es posible cuantificar este riesgo.
- Sesgos desconocidos: al no documentarse el corpus de ajuste, no se puede evaluar que sesgos podria haber adquirido o amplificado la variante.
- Tamano del repositorio (495.3 GB): requiere almacenamiento considerable y ancho de banda elevado para la descarga.
- Licencia Apache 2.0: permisiva para uso comercial, pero el acceso gated y la falta de documentacion sobre el modelo base deben tenerse en cuenta antes de integrarlo en produccion.
- Sin soporte documentado de tool calling ni agentes: no se recomienda asumir estas capacidades sin verificacion previa.
- Modelo de nicho con 0 likes y 297 descargas: comunidad reducida, lo que limita el soporte y la validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/garciarsdiego/qwen4-tuned-capylabs
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
