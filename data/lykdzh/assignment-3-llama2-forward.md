# lykdzh/assignment-3-llama2-forward

## Resumen

`lykdzh/assignment-3-llama2-forward` es un adaptador LoRA entrenado sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`, publicado en Hugging Face por el usuario lykdzh. Segun la model card, se trata de un adaptador desarrollado como parte de una tarea academica ("Assignment 3") mediante QLoRA de 4 bits sobre Llama 2 7B Chat. No se trata de un modelo fundacional nuevo, sino de un conjunto de pesos de bajo rango que deben combinarse con el modelo base para su uso.

El modelo base, Llama 2 7B Chat, es un transformer decoder-only de 7.000 millones de parametros desarrollado por Meta, con una ventana de contexto de 4.096 tokens y licencia Llama 2. El adaptador hereda por tanto las capacidades y limitaciones del modelo base, y su interes es fundamentalmente educativo o experimental: demuestra el flujo de trabajo de fine-tuning con PEFT y cuantizacion de 4 bits.

La relevancia practica del artefacto es limitada: cuenta con cero descargas y cero likes en el momento de la consulta, el repositorio pesa 0.0 GB (lo que sugiere que los pesos del adaptador pueden no estar completos o son de tamano minimo) y no se documentan datos de entrenamiento, hiperparametros ni evaluacion. Debe tratarse como un experimento academico, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 2 7B Chat |
| Parametros totales | 7.000 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada de Llama 2 7B Chat) |
| Tipos de cuantizacion | QLoRA 4 bits (nf4) durante el entrenamiento; el adaptador se puede cargar con el base cuantizado en 4 bits o en otros formatos soportados por el base |
| Idiomas soportados | no disponibles (el base soporta principalmente ingles) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (adaptador PEFT); el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de 4 bits (cuantizacion nf4) sobre Llama 2 7B Chat, segun indica la model card. Llama 2 7B Chat es un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), entrenado originalmente por Meta sobre aproximadamente 2 billones de tokens y posteriormente alineado mediante RLHF (SFT seguido de optimizacion con recompensa humana). El adaptador LoRA congela los pesos del base e introduce matrices de bajo rango en determinadas capas, lo que reduce drasticamente el coste de entrenamiento y el espacio de almacenamiento.

No se dispone de informacion sobre el dataset utilizado, el numero de pasos, el rango del LoRA, el alpha, la tasa de aprendizaje ni la composicion de los datos de entrenamiento. La model card unicamente menciona que los archivos del modelo base se obtuvieron del espejo de ModelScope (`shakechen/Llama-2-7b-chat-hf`). No se documenta ninguna innovacion tecnica adicional mas alla del uso de QLoRA.

## Capacidades

- Generacion de texto conversacional, heredada de Llama 2 7B Chat.
- Razonamiento basico y respuesta a instrucciones en el estilo del chat de Llama 2.
- Generacion de codigo y matematicas a nivel de un modelo de 7B de su generacion.
- Soporte de conversaciones multi-turno con el formato de prompt de Llama 2 Chat (`[INST] ... [/INST]`).
- Capacidades multilingues limitadas, principalmente ingles (el base no fue entrenado de forma intensiva en otros idiomas).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explicito (thinking mode).
- No se documenta soporte de vision, audio ni otras modalidades.
- El comportamiento especifico del adaptador (que tarea aprende) no esta descrito en la model card.

## Casos de uso

- Experimentacion academica con PEFT/QLoRA: el adaptador sirve como ejemplo reproducible de como entrenar y cargar un LoRA de 4 bits sobre Llama 2, util en cursos y talleres de fine-tuning.
- Prototipado rapido de asistentes conversacionales: al cargarse junto al base en 4 bits, permite probar un chatbot ligero en una unica GPU de consumo sin necesidad de infraestructura dedicada.
- Evaluacion de pipelines de inferencia con cuantizacion: util para medir el impacto de la carga en nf4 sobre latencia y calidad en comparacion con el base en precision completa.
- Base para fine-tuning adicional: el adaptador puede servir como punto de partida para experimentos de composicion de LoRAs o de entrenamiento continuado en dominios concretos.
- Docencia sobre licencias y publicacion de modelos: ilustra las obligaciones de la Llama 2 Community License al redistribuir adaptadores derivados.
- Pruebas de integracion con `peft` y `transformers`: sirve para validar flujos de carga con `local_files_only=True` y `device_map="auto"` en entornos sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB con el base en 4 bits (nf4), segun la configuracion de la model card; en fp16 el base requiere unos 14 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100 40 GB o H100 para el base en precision completa; una RTX 3060 de 12 GB o superior basta para la carga en 4 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: `transformers` + `peft` + `bitsandbytes` (flujo documentado); tambien es posible fusionar el adaptador con el base y servir con vLLM, TGI o llama.cpp tras la conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `lykdzh/assignment-3-llama2-forward` | 7B (base) + adaptador LoRA | 4.096 | llama2 | Hugging Face, 0 descargas |
| `meta-llama/Llama-2-7b-chat-hf` | 7B | 4.096 | llama2 | Hugging Face, ampliamente usado |
| `mistralai/Mistral-7B-Instruct-v0.2` | 7B | 32.768 | Apache 2.0 | Hugging Face, muy popular |
| `meta-llama/Meta-Llama-3-8B-Instruct` | 8B | 8.192 | llama3 | Hugging Face, muy popular |

El adaptador no aporta ventajas medibles frente al base ni frente a alternativas mas recientes con mayor contexto y licencias mas permisivas; su unico valor diferencial es el experimento de QLoRA que documenta.

## Limitaciones y advertencias

- No se documentan datos de entrenamiento, hiperparametros ni evaluacion: imposible verificar que el adaptador mejore al base en ninguna tarea.
- Riesgo de alucinacion y de respuestas incorrectas, inherente a Llama 2 7B Chat.
- Sesgos conocidos del base: sesgos de genero, raza y religion documentados en la model card original de Llama 2.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte multilingue debil; el base esta optimizado para ingles.
- Licencia Llama 2 Community License: restricciones para uso comercial a gran escala (mas de 700 millones de usuarios mensuales) y obligacion de incluir el aviso de licencia y la politica de uso aceptable.
- Repositorio de 0.0 GB y sin descargas: posible que los pesos del adaptador no esten subidos o sean incompletos; verificar antes de usarlo.
- No apto para produccion sin una evaluacion propia y sin documentacion del comportamiento del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/lykdzh/assignment-3-llama2-forward
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Espejo de ModelScope usado para el base: https://www.modelscope.cn/models/shakechen/Llama-2-7b-chat-hf
- Paper de Llama 2: https://arxiv.org/abs/2307.09288
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Repositorio PEFT: https://github.com/huggingface/peft
