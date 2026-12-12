# madelponte/Emojipasta-Mixtral-8x7B-DPO

## Resumen

Emojipasta-Mixtral-8x7B-DPO es un ajuste fino mediante QLoRA del modelo Nous-Hermes-2-Mixtral-8x7B-DPO, a su vez un fine-tune del Mixtral-8x7B de Mistral AI. Lo desarrolla el usuario madelponte y su proposito declarado es especializar el modelo en la generacion de emojipastas y copypastas, es decir, texto con abundancia de emojis y estructuras repetitivas tipicas de la cultura de foros. Se publica bajo licencia Apache 2.0 y el repositorio ocupa 93,4 GB en formato safetensors.

El modelo hereda la arquitectura Mixtral, un transformer de tipo mezcla de expertos (MoE) con 46.702.809.088 parametros totales segun los pesos reales del repositorio, lo que encaja con los 8 expertos de 7B del Mixtral original. La longitud de contexto y los idiomas soportados no se detallan en la informacion disponible, aunque por herencia del modelo base cabria esperar un contexto amplio, dato que no se confirma en la model card.

Su relevancia es limitada y muy especifica: se trata de un experimento de fine-tuning tematico con cero descargas y cero likes en el momento de la consulta, orientado a un nicho concreto de generacion de texto humoristico o estilizado. No es un modelo de proposito general ni presenta benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivada de Mixtral-8x7B |
| Parametros totales | 46.702.809.088 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento fue QLoRA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de brlambert/Nous-Hermes-2-Mixtral-8x7B-DPO, que es un fine-tune de Mixtral-8x7B de Mistral AI. Mixtral es un transformer decoder-only con mezcla de expertos: cada capa dispone de varios expertos por bloque feed-forward y un router selecciona un subconjunto por token, de modo que el modelo tiene muchos mas parametros totales que activos por inferencia. Los pesos del repositorio suman 46.702.809.088 parametros, coherente con la configuracion de 8 expertos de 7B del Mixtral original.

El ajuste se realizo con QLoRA, una tecnica de fine-tuning con cuantizacion de 4 bits de los pesos base y adaptadores de bajo rango entrenables, lo que reduce los requisitos de memoria respecto a un fine-tuning completo. El dataset empleado es madelponte/emoji-pasta, orientado a emojipastas y copypastas. La model card no aporta informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, hiperparametros, ni si hubo etapas adicionales de RLHF o DPO mas alla de las ya presentes en el modelo base. No se documentan innovaciones tecnicas propias.

## Capacidades

- Generacion de texto con estilo emojipasta y copypasta, el objetivo declarado del fine-tune.
- Razonamiento general y generacion de codigo heredados del modelo base Nous-Hermes-2-Mixtral-8x7B-DPO, aunque no se garantiza su preservacion tras el ajuste.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible; el modelo base Nous-Hermes-2 tiene capacidades de instrucciones, pero no se documenta tool calling en esta ficha.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Generacion de contenido humoristico para redes sociales: el modelo puede producir textos con emojis y estructuras de copypasta para publicaciones, hilos o memes, que es exactamente el dominio del dataset de ajuste.
- Prototipado de chatbots con personalidad estilizada: util para demos o bots de comunidad que respondan con un tono emojipasta consistente, aprovechando el fine-tune tematico.
- Generacion de ejemplos sinteticos de texto estilizado: sirve para crear datasets de emojipastas o copypastas destinados a otros experimentos de NLP o de deteccion de spam estilistico.
- Investigacion sobre deriva de capacidades tras fine-tuning: permite estudiar como un ajuste QLoRA tematico afecta al rendimiento general del modelo base en tareas de razonamiento o codigo.
- Pruebas de robustez de filtros de contenido: generar texto con mucho ruido de emojis para evaluar clasificadores y moderadores.
- Experimentos educativos de QLoRA sobre MoE: como ejemplo reproducible de fine-tuning de bajo rango sobre un modelo de mezcla de expertos de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 46.700 millones de parametros, en fp16 requeriria del orden de 93 GB, en 8 bits unos 47 GB y en 4 bits unos 24-28 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: para fp16 se necesitarian varias GPU de 80 GB (A100, H100) o equivalentes; para cuantizacion de 4 bits podria caber en una unica GPU de 24 GB o mas.
- Cabe en GPU de consumo: probablemente en RTX 3090 o RTX 4090 (24 GB) solo con cuantizacion agresiva de 4 bits, sujeto a verificacion.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI, siempre que se genere una version cuantizada a partir de los safetensors, ya que el repositorio no incluye GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Emojipasta-Mixtral-8x7B-DPO | 46.702.809.088 | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Nous-Hermes-2-Mixtral-8x7B-DPO (base) | ~46.700 millones | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Mixtral-8x7B (Mistral AI) | ~46.700 millones | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia de la que deriva el modelo; no se dispone de datos de rendimiento para contrastar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar del modelo base, puede reproducir sesgos presentes en sus datos de entrenamiento.
- Riesgo de alucinacion: no evaluado; el fine-tuning tematico puede incrementar la generacion de texto incoherente fuera del dominio de emojipastas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset empleado.
- Caveat para produccion: con cero descargas y sin benchmarks, no hay evidencia de calidad ni de estabilidad; no se recomienda su uso en produccion sin una evaluacion propia.
- El ajuste QLoRA tematico puede degradar capacidades generales del modelo base (razonamiento, codigo, instrucciones), algo que no se ha medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/madelponte/Emojipasta-Mixtral-8x7B-DPO
- Modelo base: https://huggingface.co/brlambert/Nous-Hermes-2-Mixtral-8x7B-DPO
- Dataset de ajuste: https://huggingface.co/datasets/madelponte/emoji-pasta
