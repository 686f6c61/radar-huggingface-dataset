# estrema/sn92-r2-s

## Resumen

estrema/sn92-r2-s es un modelo de lenguaje de gran tamano con 31.273.088.876 parametros (aproximadamente 31,3 mil millones), publicado en Hugging Face por el usuario estrema. Se trata de un merge de pesos cuyo modelo base es MachinePulseAI/karpo-decision-31B, y que incorpora en sus metadatos referencias a "gemma4", "reax", "bittensor" y "sn92", lo que sugiere que el modelo esta orientado a su uso dentro de la subnet 92 de la red Bittensor, un ecosistema descentralizado de incentivos para modelos de IA.

La informacion publica disponible es muy limitada: el repositorio no incluye pipeline declarado, no especifica idiomas soportados y no se han publicado resultados de benchmarks ni detalles sobre el dataset de entrenamiento. El modelo se distribuye en formato safetensors con un tamano de repositorio de 62,6 GB, lo que es coherente con pesos en precision bf16/fp16 para 31,3 mil millones de parametros.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargar los pesos. La licencia declarada es Apache 2.0. Por su origen como merge derivado de un modelo base y su vinculacion a un entorno de validacion tipo subnet, debe tratarse como un artefacto experimental mas que como un modelo listo para produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "gemma4" en metadatos; probable familia transformer derivada de Gemma) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo contiene safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. Los metadatos del repositorio incluyen la etiqueta "gemma4", lo que apunta a una base de la familia Gemma, y la etiqueta "merge" junto con el campo base_model indica que los pesos se han generado mediante la combinacion de otros modelos, tomando MachinePulseAI/karpo-decision-31B como referencia principal. No se especifica si el merge se realizo mediante tecnicas como SLERP, TIES, DARE o model stock.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. La presencia de las etiquetas "reax", "bittensor" y "sn92" sugiere que el modelo se emplea o se evalua dentro de la subnet 92 de Bittensor, un contexto en el que los modelos suelen ajustarse para tareas concretas de validacion o mineria, pero no hay informacion publica que confirme el proceso. No se han publicado innovaciones tecnicas destacables (atencion lineal, decodificacion especulativa, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto: capacidad esperable por su naturaleza de modelo de lenguaje de 31 B, aunque no se documenta de forma explicita.
- Razonamiento y matematicas: no disponible; sin benchmarks ni descripcion funcional.
- Generacion de codigo: no disponible; no se confirma soporte ni rendimiento.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Integracion con Bittensor: las etiquetas "bittensor" y "sn92" indican que el modelo esta pensado para operar en el ecosistema de subnets de Bittensor, aunque no se detalla el rol concreto.

## Casos de uso

- Evaluacion dentro de la subnet 92 de Bittensor: el modelo puede desplegarse como nodo minero o validador en la subnet, ya que sus metadatos lo vinculan explicitamente a ese entorno; seria adecuado por su encaje en el ecosistema, aunque requiere validar su comportamiento frente a las metricas de la subnet.
- Experimentacion con merges de modelos: al ser un merge documentado sobre karpo-decision-31B, sirve como caso de estudio para investigadores que analicen como afecta la combinacion de pesos al rendimiento en tareas concretas.
- Generacion de texto general en entornos controlados: con 31,3 B de parametros puede emplearse para tareas de redaccion y sintesis, siempre que se valide su calidad mediante evaluacion propia al no haber benchmarks publicados.
- Fine-tuning posterior: al distribuirse en safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajuste supervisado en dominios especificos, aunque el acceso gated obliga a aceptar condiciones antes de descargarlo.
- Investigacion sobre licencias y trazabilidad de merges: util para estudiar las implicaciones de publicar pesos derivados de un modelo base con acceso restringido y licencia permisiva.
- Pruebas de infraestructura de inferencia: su tamano (~31 B) permite validar despliegues en vLLM o TGI con tensor parallelism en GPUs de 80 GB, midiendo throughput y latencia antes de adoptar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 70-80 GB o mas.
- Cuantizacion en 8 bits: alrededor de 31-35 GB de pesos, viable en una GPU de 48 GB o en dos de 24 GB.
- Cuantizacion en 4 bits: alrededor de 16-18 GB de pesos, cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism (2x A100 40 GB, 2x RTX 4090 para cuantizacion).
- Cabe en GPU consumer: si, en cuantizaciones de 4 bits sobre RTX 3090/4090; en precision completa no.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversion a GGUF, no publicada oficialmente); Ollama solo si se genera una cuantizacion compatible.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| estrema/sn92-r2-s | ~31,3 B | no disponible | Apache 2.0 | Gated en HF | Merge de karpo-decision-31B, orientado a Bittensor sn92 |
| MachinePulseAI/karpo-decision-31B | ~31 B (segun modelo base declarado) | no disponible | no disponible | no disponible | Modelo base del merge |
| Gemma 2 27B (referencia de familia) | 27 B | 8K | Gemma license | Publico | Alternativa de tamano similar en la familia Gemma, con benchmarks publicados |

La comparacion con modelos comerciales o abiertos de tamano similar (por ejemplo, Qwen2.5 32B o Gemma 2 27B) no puede completarse con datos de rendimiento porque el modelo no publica benchmarks. La principal diferencia frente a alternativas establecidas es la falta de documentacion y su vinculacion a un entorno de subnet.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publica de calidad, por lo que no debe asumirse un rendimiento equiparable a otros modelos de 31 B.
- Acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face; esto puede limitar la reproducibilidad y el uso automatizado en pipelines.
- Documentacion minima: no se especifican idiomas, contexto, dataset ni proceso de entrenamiento, lo que dificulta evaluar sesgos y riesgos.
- Riesgo de alucinacion: sin datos de evaluacion ni de alineamiento (RLHF/DPO), el riesgo es desconocido y potencialmente alto en dominios factuales.
- Sesgos conocidos: no documentados; al desconocerse la composicion del dataset no puede estimarse su sesgo.
- Limitaciones de contexto e idioma: no disponibles; no se debe asumir soporte multilingue ni ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge derivado conviene verificar que los terminos del modelo base (MachinePulseAI/karpo-decision-31B) y de la familia Gemma no impongan restricciones adicionales.
- Caveat para produccion: al tratarse de un artefacto experimental vinculado a una subnet, se recomienda una evaluacion exhaustiva propia antes de cualquier despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/estrema/sn92-r2-s
- Modelo base declarado: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (red de subnets): https://bittensor.com
- Documentacion de subnets de Bittensor: https://docs.bittensor.com
