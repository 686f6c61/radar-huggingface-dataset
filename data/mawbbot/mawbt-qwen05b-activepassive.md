# mawbbot/mawbt-qwen05b-activepassive

## Resumen

mawbbot/mawbt-qwen05b-activepassive es un adaptador LoRA (PEFT) publicado por el usuario mawbbot sobre el modelo base Qwen/Qwen2.5-0.5B. No se trata de un modelo entrenado desde cero, sino de un conjunto de pesos de bajo rango que se cargan junto al modelo base para modificar su comportamiento. El nombre sugiere un ajuste orientado a tareas de transformacion entre voz activa y pasiva, aunque la model card no documenta explicitamente el objetivo del entrenamiento.

El modelo base Qwen2.5-0.5B es un transformer decoder-only de la familia Qwen2.5 de Alibaba, con 0,49 mil millones de parametros y una ventana de contexto de 32.768 tokens segun la documentacion oficial de Qwen. Al ser un adaptador LoRA, el peso real del artefacto es muy reducido (tipicamente decenas de megabytes) y requiere descargar el modelo base completo para su uso.

La relevancia de esta ficha es limitada: el repositorio presenta cero descargas, cero likes, una model card sin rellenar (plantilla por defecto de Hugging Face) y ausencia total de documentacion sobre datos de entrenamiento, hiperparametros o evaluacion. Debe tratarse como un experimento personal sin validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B |
| Parametros totales | 0,49 mil millones (modelo base); adaptador LoRA de rango no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite GPTQ, AWQ, GGUF y bitsandbytes |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta 29 idiomas, incluido el castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |
| Version PEFT | 0.22.0 |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA segun la libreria PEFT, con el tag `base_model:adapter:Qwen/Qwen2.5-0.5B`. La arquitectura subyacente es la del modelo base: un transformer decoder-only con atencion causal, RoPE, RMSNorm y activacion SwiGLU, propio de la familia Qwen2.5. El adaptador inserta matrices de bajo rango en las proyecciones del transformer, pero no se especifica en que capas ni con que rango, alpha o dropout.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan hiperparametros (learning rate, epochs, batch size) ni la infraestructura de computo utilizada. La model card es la plantilla por defecto de Hugging Face con todos los campos marcados como "[More Information Needed]", por lo que cualquier afirmacion sobre el proceso de entrenamiento seria especulativa.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-0.5B.
- Presunta especializacion en transformacion entre voz activa y pasiva, deducida unicamente del nombre del repositorio; no confirmada por el autor.
- Soporte multilingue limitado al del modelo base (Qwen2.5 declara 29 idiomas, con castellano incluido).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento explicito (thinking mode), vision ni audio.
- Capacidad de contexto largo (32.768 tokens) heredada del modelo base, aunque un modelo de 0,5B rara vez aprovecha contextos extensos con calidad.

## Casos de uso

- Experimentacion con PEFT: servir como ejemplo practico de como se estructura un adaptador LoRA sobre Qwen2.5-0.5B para desarrolladores que quieran replicar el flujo de trabajo con la libreria PEFT 0.22.0.
- Prototipado de transformaciones gramaticales: si el adaptador cumple lo que su nombre sugiere, podria emplearse en pipelines de preprocesamiento de texto para convertir oraciones entre voz activa y pasiva en tareas de aumento de datos.
- Filtrado educativo de bajo coste: al ejecutarse sobre un modelo de 0,5B, puede desplegarse en CPU o GPUs de gama baja para generar ejercicios de gramatica en entornos sin infraestructura dedicada.
- Pruebas de integracion con transformers: validar la carga de adaptadores PEFT mediante `PeftModel.from_pretrained` en pipelines de text-generation antes de invertir en adaptadores mas grandes.
- Investigacion sobre sobreajuste en modelos pequenos: estudiar como un adaptador de bajo rango modifica el comportamiento de un modelo de 0,5B en una tarea estrecha, comparando salidas con y sin adaptador.
- Base para fine-tuning incremental: partir de este adaptador como inicializacion en experimentos de entrenamiento continuado sobre tareas gramaticales relacionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en FP16 ocupa aproximadamente 1 GB; en 8 bits unos 0,5 GB; en 4 bits unos 0,3 GB. El adaptador LoRA anade un sobrecoste marginal (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque las GPU de datacenter estan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos diez anos, e incluso en CPU con llama.cpp u Ollama (previa fusion del adaptador con el modelo base).
- Opciones de despliegue: transformers + PEFT (ruta nativa para adaptadores), vLLM (requiere fusionar el adaptador o usar `--enable-lora`), llama.cpp y Ollama (solo tras fusionar los pesos con `merge_and_unload`), TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles. En una RTX 4090 se espera un throughput de varios cientos de tokens por segundo para un modelo de 0,5B, pero no hay mediciones publicadas para este adaptador concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbbot/mawbt-qwen05b-activepassive | 0,49 B (base) + LoRA | 32.768 | Adaptador LoRA | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-0.5B | 0,49 B | 32.768 | Modelo completo | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-0.5B-Instruct | 0,49 B | 32.768 | Modelo completo ajustado | Apache 2.0 | Hugging Face, ampliamente usado |
| google/gemma-2-2b-it | 2,6 B | 8.192 | Modelo completo ajustado | Gemma Terms of Use | Hugging Face |

La comparacion directa con el modelo base es la mas informativa: el adaptador anade una especializacion no documentada sobre un modelo ya disponible con licencia Apache 2.0. Frente a alternativas como gemma-2-2b-it, el conjunto Qwen2.5-0.5B + adaptador ofrece menor calidad general pero un coste de inferencia mucho menor.

## Limitaciones y advertencias

- Model card vacia: no hay documentacion sobre datos, entrenamiento, evaluacion ni uso previsto, lo que impide validar su calidad o idoneidad para produccion.
- Licencia no declarada: no se puede asumir uso comercial permitido; el adaptador hereda potencialmente las restricciones del modelo base (Apache 2.0), pero la ausencia de licencia explicita en el repositorio es un riesgo legal.
- Riesgo elevado de alucinacion: el modelo base de 0,5B tiene una capacidad limitada de factualidad y coherencia, agravada por un ajuste estrecho no evaluado.
- Sesgos desconocidos: no se documenta ningun analisis de sesgos del adaptador ni del proceso de entrenamiento.
- Contexto efectivo reducido: aunque la ventana es de 32.768 tokens, un modelo de 0,5B rara vez mantiene coherencia en contextos largos.
- Sin garantias de soporte: cero descargas y cero likes indican ausencia de validacion por parte de la comunidad; no hay issues, demos ni discusiones.
- El nombre del repositorio sugiere una tarea concreta (activa/pasiva) que no esta confirmada por el autor, por lo que su comportamiento real es incierto.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/mawbbot/mawbt-qwen05b-activepassive
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Paper de LoRA (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Paper citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
