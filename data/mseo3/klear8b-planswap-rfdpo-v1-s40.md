# mseo3/klear8b-planswap-rfdpo-v1-s40

## Resumen

klear8b-planswap-rfdpo-v1-s40 es un modelo de lenguaje de 8.190.735.360 parametros (aproximadamente 8,19 mil millones) desarrollado por el usuario mseo3, publicado en Hugging Face bajo el identificador mseo3/klear8b-planswap-rfdpo-v1-s40. Se trata de un checkpoint intermedio de un proceso de entrenamiento mas largo: concretamente, una copia en bf16 (cast exacto) del guardado FSDP fusionado en el paso 40 de un total de 134. El modelo parte de la familia Qwen3, segun la etiqueta qwen3 del repositorio, y se ha sometido a un ajuste fino con DPO (Direct Preference Optimization) orientado a corregir comportamientos de repeticion.

La model card describe el proceso como "Repeat-fix DPO v1", con inicializacion y modelo de referencia fijados al checkpoint RL v7 s60 (mseo3/klear8b-planswap-rl-v7-s60). Los pares de preferencia se generaron a partir de los propios rollouts de entrenamiento DAPO-Math del modelo v7 s60, sin datos de evaluacion ni ground truth, y cubren cuatro tipos de comportamiento en los limites de turno: parar, continuar, verificar una vez y reabrir. La perdida se calcula unicamente sobre el token de frontera y la linea de plan, con beta 2.0, learning rate 1e-6 y 32 pares por paso.

El interes de esta ficha es limitado pero concreto: se trata de un artefacto de investigacion intermedio, no de un modelo listo para produccion. Su relevancia radica en documentar una tecnica especifica de correccion de repeticiones mediante DPO sobre rollouts propios, y en servir como referencia para quienes sigan la serie klear8b de este autor. No hay informacion publicada sobre licencia, idiomas, pipeline ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun etiqueta del repo); detalles no disponibles |
| Parametros totales | 8.190.735.360 (aprox. 8,19 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el checkpoint se distribuye en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, cast exacto del guardado FSDP fusionado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta qwen3, que situa el modelo en la familia Qwen3 de Alibaba. Con 8,19 mil millones de parametros, encaja en el rango de tamano de los modelos densos de esa familia, aunque no se confirma si es denso o MoE ni se especifican dimensiones de capas, cabezas de atencion o vocabulario. Tampoco se indica la longitud de contexto nativa.

El entrenamiento documentado en la model card es un ajuste DPO sobre el checkpoint RL v7 s60. Los pares de preferencia no provienen de un dataset externo ni de anotacion humana: se generan a partir de los rollouts de entrenamiento DAPO-Math del propio modelo v7 s60, sin datos de evaluacion ni ground truth. Las categorias de pares son cuatro reglas de frontera (parar, continuar, verificar una vez y reabrir), y la perdida se aplica exclusivamente al token de frontera y a la linea de plan. Los hiperparametros declarados son beta 2.0, learning rate 1e-6, 32 pares por paso y un fichero de entrenamiento con md5 5937c84d. El checkpoint publicado corresponde al paso 40 de 134, por lo que el proceso de DPO no esta completado en esta version.

## Capacidades

- Generacion de texto y razonamiento en el dominio matematico, heredadas del checkpoint base Qwen3 y del entrenamiento RL previo sobre DAPO-Math.
- Control de fronteras de turno: el objetivo explicito del DPO es decidir cuando parar, continuar, verificar una vez o reabrir una linea de plan, lo que sugiere capacidades de planificacion multi-paso y de verificacion.
- Razonamiento multi-paso y agentes: la nocion de "linea de plan" y de reapertura de planes apunta a un uso en pipelines de razonamiento estructurado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre DPO aplicado a correccion de repeticiones: el checkpoint permite reproducir y analizar como evoluciona la tasa de repeticion entre el paso 0 y el paso 40 de un DPO con beta 2.0 y lr 1e-6, comparando contra el modelo de referencia v7 s60.
- Estudio de fronteras de turno en razonamiento matematico: util para analizar cuando un modelo decide parar o continuar una cadena de razonamiento en problemas tipo DAPO-Math, gracias a que la perdida se concentra en el token de frontera.
- Baseline para ablaciones de hiperparametros DPO: al ser un checkpoint intermedio con hiperparametros documentados, sirve como punto de comparacion frente a versiones con distinto beta o distinto numero de pares.
- Analisis de la relacion entre RL y DPO: permite medir si el DPO sobre rollouts propios degrada o preserva las capacidades adquiridas en el RL v7 s60, sin necesidad de datos externos.
- Generacion de datos sinteticos de preferencia: los pares derivados de rollouts propios pueden reutilizarse para entrenar correctores de repeticion en otros modelos de la misma familia.
- Evaluacion de tecnicas de verificacion en agentes: el comportamiento "verificar una vez" puede probarse en entornos de resolucion de problemas donde se requiere una comprobacion acotada antes de emitir la respuesta final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- Cuantizacion a 8 bits: alrededor de 8,2 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantizacion a 4 bits: alrededor de 4,1 GB de pesos, viable en GPUs consumer de 8 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia de alta concurrencia; RTX 4090 (24 GB) para bf16 en single-GPU; RTX 3090, 4080 o 4070 Ti para cuantizacion 8 o 4 bits.
- Cabe en GPU consumer: si, en cuantizacion 4 u 8 bits; en bf16 requiere 24 GB o mas.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se genere el formato GGUF a partir de los safetensors, ya que el repo solo distribuye bf16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rfdpo-v1-s40 | 8,19 B | no disponible | no disponible | Hugging Face, safetensors bf16 | Checkpoint intermedio de DPO, paso 40/134 |
| Qwen3 8B (familia base) | aprox. 8 B | no disponible en esta ficha | segun version Qwen | Hugging Face, amplia difusion | Base de la que parte la serie klear8b |
| klear8b-planswap-rl-v7-s60 | no disponible | no disponible | no disponible | Hugging Face (mseo3) | Modelo de referencia e inicializacion del DPO |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 40 de 134) de un proceso DPO; no representa el resultado final del entrenamiento y puede presentar comportamientos inestables.
- Los pares de preferencia se generan a partir de rollouts del propio modelo, sin ground truth, lo que puede amplificar sesgos y errores preexistentes del checkpoint v7 s60.
- Riesgo de alucinacion y de repeticion residual: el objetivo del DPO es precisamente corregir repeticiones, pero al no haber evaluacion publicada no puede confirmarse la eficacia.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas y contexto no documentados: no se recomienda su uso en escenarios multilingues o de contexto largo sin validacion previa.
- Ausencia de benchmarks: cualquier afirmacion sobre calidad relativa carece de respaldo empirico publicado.
- El modelo se distribuye unicamente en bf16 safetensors; no hay GGUF ni cuantizaciones oficiales, lo que traslada al usuario la responsabilidad de generarlas y validarlas.
- Fecha de creacion futura en los metadatos (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rfdpo-v1-s40
- Modelo de referencia e inicializacion (RL v7 s60): https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Repositorio del autor en Hugging Face: https://huggingface.co/mseo3
- Paper de DPO (referencia metodologica): https://arxiv.org/abs/2305.18290
- Paper de DAPO (referencia metodologica): https://arxiv.org/abs/2503.14476
