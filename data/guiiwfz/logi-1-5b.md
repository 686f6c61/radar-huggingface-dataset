# guiiwfz/logi-1.5b

## Resumen

logi-1.5b es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario guiiwfz en Hugging Face. Se trata de un modelo de generacion de texto de tipo transformer decoder-only, con 1.543.714.304 parametros totales (aproximadamente 1,5 mil millones), derivado concretamente de la variante cuantizada en 4 bits de Unsloth del modelo base. El ajuste se realizo empleando Unsloth y la libreria TRL de Hugging Face, segun indica el propio autor en la model card.

El modelo hereda la arquitectura Qwen2 y esta pensado para tareas conversacionales de generacion de texto. Su relevancia practica es limitada: se trata de un fine-tune de caracter personal o experimental, con solo 96 descargas y ningun "like" en el momento de redactar esta ficha, y sin documentacion tecnica sobre el dataset de entrenamiento, los hiperparametros o los resultados obtenidos. La model card es practicamente la plantilla por defecto que genera Unsloth.

Por tanto, debe evaluarse con cautela: no hay evidencia publicada de mejoras respecto al modelo base, ni benchmarks, ni descripcion del corpus de ajuste. Su interes principal es como ejemplo de flujo de trabajo de fine-tuning ligero con Unsloth sobre un modelo pequeno de la familia Qwen2.5, mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero el autor no lo confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (el modelo base de partida estaba cuantizado en 4 bits con bitsandbytes; los pesos publicados son safetensors) |
| Idiomas soportados | la model card declara "en"; la ficha de Hugging Face lista "pt". Existe discrepancia entre ambas fuentes |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura Qwen2, la misma familia que Qwen2.5. El punto de partida declarado es `unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit`, es decir, una version del modelo instruct de Qwen2.5 de 1,5 B cuantizada en 4 bits mediante bitsandbytes y distribuida por Unsloth. El ajuste se realizo con Unsloth y TRL, segun la model card, lo que sugiere un entrenamiento de tipo supervisado (SFT) o posiblemente con preferencias, aunque el autor no especifica la tecnica concreta ni si se aplico LoRA/QLoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la mezcla de idiomas ni la existencia de fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias; las unicas menciones tecnicas son el uso de Unsloth (que acelera el entrenamiento y reduce el uso de memoria) y la herencia de la arquitectura Qwen2. Cualquier afirmacion adicional sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct de Qwen2.5.
- Razonamiento basico y respuesta a instrucciones en el rango propio de un modelo de 1,5 B.
- Generacion de codigo y resolucion de problemas matematicos sencillos, con las limitaciones tipicas de su tamano.
- Soporte de tool calling / function calling: no confirmado por el autor para este fine-tune; el modelo base Qwen2.5-Instruct si lo soporta, pero no hay garantia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: la model card declara solo ingles, mientras que la ficha de Hugging Face indica portugues; no hay evidencia de evaluacion multilingue.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado rapido de chatbots: el modelo cabe en GPU de consumo y permite iterar sobre un asistente conversacional en local sin coste de API, adecuado para pruebas de concepto.
- Fine-tuning experimental y educacion: sirve como ejemplo reproducible de ajuste con Unsloth y TRL sobre un modelo de 1,5 B, util para aprender el flujo QLoRA/SFT.
- Generacion de texto asistida en ingles: redaccion de borradores, resumenes y reformulaciones de textos cortos, aprovechando su naturaleza instruct.
- Tareas de clasificacion y extraccion ligera: con prompts adecuados puede etiquetar textos o extraer campos simples en entornos con recursos limitados.
- Despliegue en edge o entornos sin GPU dedicada: por su tamano, es viable en CPU con cuantizacion GGUF (previa conversion) para tareas de baja latencia no critica.
- Base para experimentos de alineacion: al ser un fine-tune pequeno, puede emplearse como punto de partida para estudiar efectos de distintos datasets de instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1,5 B x 2 bytes), mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 1 GB para pesos, con un consumo total tipico de 2-3 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas en fp16 (RTX 3060, RTX 4060, RTX 4090); en 4 bits cabe en GPUs de 4 GB (GTX 1650, RTX 3050). Para despliegue a escala, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4-8 GB de VRAM.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta presente en el repo), vLLM, llama.cpp u Ollama previa conversion a GGUF. El repo no incluye pesos GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| logi-1.5b | 1,54 B | no disponible (base: 32.768) | Apache 2.0 | Hugging Face, 96 descargas | Fine-tune comunitario sin benchmarks |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Llama 3.2 1B Instruct | 1,24 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta | Requiere aceptar licencia; buen rendimiento en su clase |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens (ampliable) | Apache 2.0 | Hugging Face, HuggingFaceTB | Alternativa abierta con evaluaciones publicadas |

La comparacion directa con el modelo base es la mas relevante: logi-1.5b no documenta mejoras medibles sobre Qwen2.5-1.5B-Instruct y carece de evaluaciones, por lo que en la practica el modelo base oficial es la opcion recomendada salvo que se busque especificamente este fine-tune.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar que sesgos o comportamientos se han introducido en el ajuste.
- Riesgo de alucinacion elevado, como en cualquier modelo de 1,5 B, agravado por la falta de evaluaciones.
- Discrepancia de idiomas entre la model card (ingles) y la ficha de Hugging Face (portugues); el soporte real de otros idiomas no esta verificado.
- Longitud de contexto no confirmada para este fine-tune; no asumir los 32.768 tokens del modelo base sin probarlo.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar tambien las condiciones del modelo base y de la variante de Unsloth.
- Sin garantias de calidad: solo 96 descargas y ningun "like" sugieren poca validacion por parte de la comunidad.
- No se recomienda su uso en produccion sin una evaluacion propia previa frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guiiwfz/logi-1.5b
- Modelo base: https://huggingface.co/unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl
- Modelo oficial Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
