# brineylab/150M_half_checkpoint-330000

## Resumen

El modelo `brineylab/150M_half_checkpoint-330000` es un modelo de lenguaje de proteinas (protein language model) basado en la arquitectura ESM-2, desarrollado por el laboratorio brineylab en el contexto de un estudio sobre leyes de escalado (scaling laws) aplicadas a modelos de lenguaje de anticuerpos (AbLMs, Antibody Language Models). Forma parte de una familia de 15 modelos entrenados con cinco tamanos distintos (8M a 650M parametros) y tres escalas de dataset de secuencias de anticuerpos emparejadas. Este checkpoint concreto corresponde al tamano de 150M de parametros entrenado sobre el dataset "half" (824.363 secuencias pareadas de cadena pesada y ligera) en el paso de entrenamiento 330.000.

El modelo resuelve una tarea especifica de biologia computacional: el modelado de lenguaje enmascarado (masked language modeling) sobre secuencias de aminoacidos de anticuerpos, lo que permite aprender representaciones utiles para tareas downstream como prediccion de especificidad, clasificacion de pares cadena pesada-ligera y otras tareas de descubrimiento terapeutico. La relevancia actual radica en que el estudio aborda de forma sistematica como balancear el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes, una cuestion abierta en el entrenamiento de AbLMs.

Con 148.346.714 parametros reales (segun safetensors), 30 capas transformer, dimension oculta de 640 y 20 cabezas de atencion, el modelo se distribuye bajo licencia MIT, lo que facilita su reutilizacion tanto en investigacion como en entornos comerciales. Su pipeline declarado es `fill-mask` y esta integrado en la libreria `transformers` como `EsmForMaskedLM`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ESM-2 (encoder, masked language modeling) |
| Parametros totales | 148.346.714 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento; entradas rellenadas o truncadas a 320) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (secuencias de aminoacidos, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas transformer | 30 |
| Dimension oculta | 640 |
| Cabezas de atencion | 20 |
| Tokenizer | EsmTokenizer (estandar de ESM-2) |
| Dataset de entrenamiento | "Half" (824.363 secuencias de anticuerpos pareadas) |
| Paso de entrenamiento | 330.000 |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2, un transformer encoder disenado para proteinas que se entrena con el objetivo de masked language modeling: se enmascaran residuos de aminoacidos y el modelo aprende a predecirlos a partir del contexto. En este caso, la innovacion respecto al ESM-2 original es el tratamiento de secuencias de anticuerpos nativamente pareadas: la entrada combina la cadena pesada, dos tokens `<cls>` como separador y la cadena ligera, con relleno o truncado a 320 tokens durante el entrenamiento. Esta formulacion permite al modelo capturar dependencias entre ambas cadenas, algo que los modelos entrenados solo con cadenas individuales no pueden modelar.

El entrenamiento se realizo sobre el dataset "half" del estudio, compuesto por 824.363 secuencias pareadas de anticuerpos. El estudio completo entrena modelos de 8M a 650M parametros sobre tres escalas de datos para caracterizar las leyes de escalado de AbLMs. No se especifica en la informacion disponible si hubo fases de RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens procesados durante el entrenamiento. Tampoco se detalla la composicion exacta del dataset mas alla de su tamano y naturaleza (anticuerpos pareados).

## Capacidades

- Modelado de lenguaje enmascarado sobre secuencias de aminoacidos de anticuerpos (prediccion de residuos enmascarados).
- Representacion conjunta de cadena pesada y cadena ligera mediante separador de tokens `<cls>`.
- Generacion de embeddings contextualizados utiles para tareas downstream de biologia computacional.
- Fine-tuning para clasificacion de secuencias (por ejemplo, especificidad o clasificacion de pares) mediante `EsmForSequenceClassification`.
- Extraccion de caracteristicas para modelos predictivos de propiedades de anticuerpos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de proteinas, no un LLM de proposito general.
- No tiene capacidades multilingues en el sentido de lenguaje natural; su "vocabulario" son aminoacidos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de especificidad de anticuerpos: partiendo de secuencias pareadas, se puede hacer fine-tuning con `EsmForSequenceClassification` para clasificar si un anticuerpo es especifico frente a un antigeno, aprovechando las representaciones aprendidas sobre 824.363 pares.
- Clasificacion de pares cadena pesada-ligera: el formato de entrada con separador `<cls>` permite entrenar clasificadores que evaluen la compatibilidad o calidad del emparejamiento entre cadenas, util en pipelines de descubrimiento de anticuerpos.
- Filtrado de repertorios inmunitarios: usar los embeddings del modelo para agrupar o priorizar secuencias en repertorios de celulas B, reduciendo el espacio de busqueda antes de validacion experimental.
- Anotacion de residuos enmascarados: la tarea `fill-mask` permite predecir aminoacidos plausibles en posiciones desconocidas o mutadas, util para diseno racional de variantes.
- Preentrenamiento como base para modelos especializados: al estar bajo licencia MIT y en formato safetensors compatible con `transformers`, sirve como punto de partida para fine-tuning en tareas propietarias de una empresa biotech sin restricciones de licencia.
- Investigacion sobre scaling laws: el checkpoint permite reproducir o extender los experimentos del estudio comparando con los otros 14 modelos de la coleccion (8M a 650M, tres escalas de datos).
- Extraccion de embeddings para modelos de propiedades biofisicas: congelando el backbone (`requires_grad = False`) se pueden entrenar cabezas ligeras para predecir estabilidad, afinidad u otras propiedades con coste computacional reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv (doi:10.1101/2025.09.02.673765) para los resultados del estudio de scaling laws, pero no se incluyen cifras concretas (por ejemplo, accuracy en tareas de clasificacion de especificidad o perplejidad de masked language modeling) en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB solo para pesos (148M parametros x 4 bytes), mas activaciones; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB para pesos; holgado en GPUs de gama baja (GTX 1650, RTX 3050, etc.).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; para fine-tuning con batches grandes se recomienda RTX 3090, RTX 4090, A100 o H100, aunque el modelo es pequeno y probablemente quepa en GPUs de 8 GB con batch moderado.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en CPU para inferencia.
- Opciones de despliegue: `transformers` (nativo), con posibilidad de exportacion a ONNX; no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI (estas herramientas estan orientadas a LLMs generativos y no aplican directamente a un encoder de proteinas).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano (148M parametros, contexto de 320 tokens), se espera inferencia en milisegundos por secuencia en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/150M_half_checkpoint-330000 | 148M | 320 tokens | Masked LM en anticuerpos pareados | MIT | Hugging Face |
| ESM-2 (facebook/esm2_t30_150M_UR50D) | ~150M | ~1024 tokens | Masked LM en proteinas generales | MIT | Hugging Face |
| Otros checkpoints de la coleccion AbLMs Scaling Laws (8M-650M) | 8M-650M | 320 tokens | Masked LM en anticuerpos pareados | MIT | Hugging Face |
| Antiberty / AbLang (referencias del campo) | variable | variable | Modelado de anticuerpos | variable | variable |

La comparacion principal es con el ESM-2 de 150M original: misma arquitectura base y tamano similar, pero el modelo de brineylab esta especializado en anticuerpos pareados con un contexto mas corto (320 tokens) y entrenado sobre un dataset especifico de 824.363 secuencias. Frente a otros AbLMs del campo (como AbLang o AntiBERTy), la diferencia clave es el enfoque en secuencias nativamente pareadas y la disponibilidad de una familia completa de 15 modelos para estudiar scaling laws. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en secuencias de anticuerpos; su uso sobre proteinas de otra naturaleza no esta validado y probablemente degrade.
- La longitud de contexto esta limitada a 320 tokens, lo que restringe el tamano de las secuencias manejables; secuencias mas largas se truncan.
- No es un modelo generativo de texto ni un LLM: no debe emplearse para tareas de lenguaje natural, razonamiento, codigo o agentes.
- Riesgo de sesgo derivado del dataset de entrenamiento: las 824.363 secuencias pareadas pueden no representar toda la diversidad de repertorios de anticuerpos (por ejemplo, especies, subtipos o estados de maduracion concretos), lo que puede introducir sesgos en las predicciones.
- Riesgo de alucinacion en el sentido de predicciones de residuos plausibles pero biologicamente invalidos; las salidas de `fill-mask` deben validarse experimentalmente.
- No se documentan en la informacion disponible los detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni procesos de alineacion, lo que limita la reproducibilidad completa.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- El modelo tiene solo 69 descargas y 0 likes en el momento de la consulta, por lo que la comunidad de validacion es practicamente inexistente; conviene tratarlo como un artefacto de investigacion mas que como un componente listo para produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/150M_half_checkpoint-330000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2 (referencia arquitectonica): https://www.science.org/doi/10.1126/science.ade2574
