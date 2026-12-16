# bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_5ea56bd4

## Resumen

NovoMolGen es un modelo de lenguaje químico preentrenado orientado a la generación de moléculas representadas como cadenas SMILES. Lo desarrolla el grupo bisectgroup y se publica en Hugging Face bajo licencia Apache 2.0. El checkpoint concreto de esta ficha, `NovoMolGen_qwen3_157m_smiles_atomwise_5ea56bd4`, emplea una arquitectura basada en Qwen3 con 158.240.256 parámetros totales y un ancho de modelo (`d_model`) de 768, entrenado en modo atomwise sobre SMILES.

El modelo resuelve la tarea de generación de texto especializado en química: dado un prefijo o contexto, produce cadenas SMILES válidas que representan moléculas. Su relevancia radica en que aplica parameterización muP (maximal-update parameterization) con ancho base `d_base = 384`, lo que permite escalar el ancho del modelo manteniendo hiperparámetros de entrenamiento estables. Esto obliga a aplicar un multiplicador de lectura (`logit_mult = 384 / d_model`) durante la inferencia para preservar la temperatura efectiva correcta.

El checkpoint se distribuye en formato safetensors con la librería transformers y está etiquetado para text-generation-inference y endpoints compatibles. No se dispone de información sobre idiomas soportados más allá del propio dominio químico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (no se detalla si es decoder-only o encoder-decoder; el pipeline es text-generation) |
| Parametros totales | 158.240.256 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: SMILES / química) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura se basa en Qwen3, un transformer de la familia Qwen, con 158.240.256 parámetros y ancho de modelo `d_model = 768`. El modelo se entrena bajo parameterización muP con ancho base `d_base = 384`, lo que implica que la capa de lectura (readout) debe escalarse con `logit_mult = 384 / 768 = 0.5` para que los logits tengan la temperatura efectiva correcta. El checkpoint está especializado en generación de SMILES en modo "atomwise", es decir, generación token a token a nivel de átomo en la representación SMILES.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla si existe decodificación especulativa u otras optimizaciones de inferencia. La innovación técnica destacable es el uso de muP, que permite transferir hiperparámetros entre anchos de modelo y facilita el escalado de la familia NovoMolGen.

## Capacidades

- Generación de texto especializado en química: produce cadenas SMILES que representan moléculas.
- Generación de SMILES en modo atomwise (token a token a nivel de átomo).
- Compatible con el pipeline `text-generation` de transformers.
- Compatible con text-generation-inference y endpoints compatibles.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta razonamiento multi-paso, matemáticas ni visión.
- Capacidades multilingües: no disponibles (dominio restringido a SMILES).
- No se documenta modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Generación de librerías de moléculas para cribado virtual: el modelo puede muestrear SMILES condicionados a un prefijo para generar compuestos candidatos en pipelines de descubrimiento de fármacos, aprovechando su especialización atomwise en SMILES.
- Aumento de datos en quimioinformática: se pueden generar variantes de SMILES a partir de semillas para ampliar datasets de entrenamiento de modelos predictivos de propiedades moleculares.
- Exploración de espacio químico: partiendo de un fragmento o esqueleto molecular, el modelo completa cadenas SMILES para proponer análogos estructurales.
- Integración en pipelines de optimización molecular: el modelo actúa como generador dentro de bucles de optimización guiados por funciones de puntuación (propiedades, docking), siempre que se aplique correctamente el multiplicador muP.
- Prototipado de modelos de lenguaje químicos: sirve como checkpoint base para fine-tuning en tareas específicas de química computacional.
- Generación condicionada por prefijo en entornos de investigación: útil para estudiar la distribución aprendida sobre SMILES y comparar con otros modelos de la familia NovoMolGen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 158 M de parámetros en precisión completa (fp32) ocuparía aproximadamente 0,63 GB solo en pesos; en fp16/bf16 rondaría 0,32 GB, más el overhead de activaciones y caché KV, que no se detalla.
- GPU recomendadas: no disponible. Por tamaño, el modelo es susceptible de ejecutarse en GPU consumer, pero no se confirma en la documentación.
- Cabe en GPU consumer: no confirmado explícitamente; por el número de parámetros es plausible, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería indicada), text-generation-inference y endpoints compatibles. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI más allá de la etiqueta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían otros modelos de lenguaje químicos (por ejemplo, familias basadas en transformers para SMILES), pero no se aportan datos concretos de parámetros, contexto, rendimiento ni licencia de alternativas, por lo que no se puede establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_qwen3_157m_smiles_atomwise_5ea56bd4 | 158.240.256 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación.
- Riesgo de alucinación: al ser un modelo generativo de SMILES, puede producir cadenas que no correspondan a moléculas químicamente válidas o estables; no se documenta validación integrada.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el dominio está restringido a SMILES y química, no a lenguaje natural general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del proyecto NovoMolGen y del código asociado (`src.utils.runtime`).
- Caveat crítico de producción: es obligatorio aplicar el multiplicador muP (`logit_mult = 384 / d_model = 0.5` para este checkpoint) al muestrear. Cargar directamente con `AutoModelForCausalLM` sin el hook de escalado produce logits con temperatura efectiva incorrecta. Se debe usar `load_novomolgen` para instalar automáticamente el hook de escalado de lectura muP.
- El código de carga hace referencia a módulos internos (`src.utils.runtime`) que no están incluidos en el repositorio de Hugging Face; es necesario disponer del repositorio de código del proyecto.
- No se documenta el número de descargas ni likes (0 en el momento de la consulta), lo que sugiere un checkpoint reciente o poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_157m_smiles_atomwise_5ea56bd4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
