# bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_5178c5b9

## Resumen

NovoMolGen es un modelo de lenguaje químico de tipo encoder-decoder basado en la arquitectura t5gemma, desarrollado por bisectgroup para la generación de moléculas representadas como cadenas SMILES. El checkpoint concreto, `NovoMolGen_t5gemma_12m_smiles_atomwise_5178c5b9`, cuenta con 12.489.216 parámetros y está entrenado en modalidad atomwise sobre SMILES, lo que lo orienta a tareas de generación molecular condicionada y no condicionada en el ámbito del descubrimiento de fármacos y la química computacional.

Su relevancia radica en dos aspectos técnicos: por un lado, emplea parametrización muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que exige aplicar un multiplicador de lectura `logit_mult = 384 / d_model` (en este caso 1.5, ya que `d_model = 256`) para obtener temperaturas efectivas correctas durante el muestreo; por otro, se distribuye bajo licencia Apache 2.0 con pesos en safetensors, lo que facilita su integración en pipelines de generación molecular con la librería transformers.

El modelo está pensado para investigadores que necesitan un generador de SMILES ligero, reproducible y de código abierto, con un tamaño que permite inferencia en GPU de consumo y que sirve como base para fine-tuning en tareas específicas de química medicinal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 12.489.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura t5gemma, una variante encoder-decoder de la familia T5 adaptada con componentes de Gemma, orientada a tareas de text2text-generation. Con 12,5 millones de parámetros y un ancho de modelo `d_model = 256`, se trata de un checkpoint compacto entrenado bajo parametrización muP con ancho base `d_base = 384`. Esta parametrización implica que los logits deben escalarse por `logit_mult = 384 / d_model = 1.5` antes del muestreo; la model card advierte explícitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar dicho multiplicador, y recomienda cargar el modelo mediante `load_novomolgen`, que instala el hook de escalado de lectura muP automáticamente.

El entrenamiento se realiza en modalidad atomwise sobre representaciones SMILES, según indica el sufijo `smiles_atomwise` del identificador. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es el uso de muP, que permite escalar hiperparámetros de forma controlada al variar el ancho del modelo, facilitando el entrenamiento de checkpoints de distintos tamaños con la misma receta.

## Capacidades

- Generación de texto en el dominio químico, específicamente cadenas SMILES de moléculas.
- Generación molecular atomwise, orientada a la construcción incremental de estructuras.
- Tareas text2text-generation propias de la arquitectura t5gemma (encoder-decoder).
- Compatibilidad con la librería transformers y con endpoints compatibles (`endpoints_compatible`).
- Soporte de carga mediante la utilidad `load_novomolgen` del repositorio del autor, que aplica el escalado muP.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Generación de moléculas candidatas en descubrimiento de fármacos: el modelo puede muestrear SMILES válidos a partir de prompts o de forma no condicionada, sirviendo como generador inicial en pipelines de cribado virtual donde se requieren grandes volúmenes de estructuras candidatas.
- Fine-tuning para química medicinal: al ser un checkpoint de 12,5 M de parámetros con licencia Apache 2.0, es adecuado como base para ajuste fino supervisado en tareas como generación condicionada a propiedades (logP, solubilidad, actividad frente a dianas) usando datasets propios.
- Aumento de datos para modelos predictivos: la generación de SMILES sintéticos permite ampliar conjuntos de entrenamiento de modelos de propiedad molecular o de predicción de toxicidad, reduciendo el sesgo hacia moléculas ya conocidas.
- Optimización de leads en pipelines de diseño molecular: el modelo puede integrarse en bucles de generación-evaluación donde un oráculo de propiedades puntúa cada SMILES y se reinyecta como prompt para refinar la generación.
- Prototipado rápido en investigación académica: su tamaño reducido permite experimentar en GPU de consumo, facilitando la reproducción de experimentos de generación molecular en entornos con recursos limitados.
- Integración en servicios de quimioinformática: al ser compatible con transformers y endpoints, puede desplegarse como microservicio que recibe una petición y devuelve SMILES generados, integrándose en plataformas de diseño de compuestos.
- Enseñanza y benchmarking de modelos de lenguaje químico: sirve como referencia reproducible para comparar estrategias de tokenización atomwise frente a tokenización por caracteres o por fragmentos en tareas de generación molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 12,5 M de parámetros, en precisión completa (fp32) ocuparía aproximadamente 50 MB de pesos, y en fp16/bf16 alrededor de 25 MB, por lo que la VRAM necesaria es mínima (menos de 1 GB incluyendo overhead de activaciones y contexto).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no se requiere A100, H100 ni RTX 4090. Una RTX 3060, RTX 4060 o incluso una GPU integrada con soporte CUDA son adecuadas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la model card indica carga mediante `load_novomolgen` sobre `torch.device("cuda")`; al ser compatible con transformers, es desplegable con TGI o con scripts propios basados en transformers. No se dispone de información sobre soporte en vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_12m_smiles_atomwise | 12,5 M | no disponible | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular en HF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para establecer una comparativa cuantitativa con modelos alternativos de generación molecular (por ejemplo, modelos basados en GPT para SMILES o modelos de difusión molecular). Se recomienda al lector consultar benchmarks publicados en la literatura de generación molecular para contextualizar el rendimiento de este checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos en la distribución de moléculas generadas; al entrenarse sobre un dataset químico concreto, el modelo puede reproducir sesgos hacia clases de compuestos sobrerrepresentadas en dicho dataset.
- Riesgo de alucinación: como todo modelo generativo de SMILES, puede producir cadenas sintácticamente inválidas o químicamente inestables; se recomienda validación con RDKit u otra herramienta de quimioinformática antes de usar las moléculas generadas.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible en la información proporcionada; el modelo está orientado al dominio químico y no se ha verificado su comportamiento en otros idiomas o dominios.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, modificación y redistribución con atribución, sin restricciones copyleft.
- Caveat crítico de producción: es obligatorio aplicar el multiplicador muP `logit_mult = 384 / d_model = 1.5` antes del muestreo; muestrear directamente con clases estándar de transformers sin este escalado produce temperaturas efectivas incorrectas y degrada la calidad de la generación. La carga debe realizarse mediante `load_novomolgen`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint reciente y sin validación comunitaria extensa.
- No se dispone de información sobre el dataset de entrenamiento ni sobre evaluación de validez química de las moléculas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_12m_smiles_atomwise_5178c5b9
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
