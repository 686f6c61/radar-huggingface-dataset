# Appleblue17/llama2-7b-self-curated-lora-hw3

## Resumen

`Appleblue17/llama2-7b-self-curated-lora-hw3` es un adaptador LoRA publicado en Hugging Face por el usuario Appleblue17, construido sobre el modelo base `meta-llama/Llama-2-7b-chat-hf`. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango (0,2 GB) que deben combinarse con el modelo base de Meta para su uso. El adaptador se ha generado como parte de un trabajo academico (NLP HW3) orientado a reproducir el metodo de autoalineamiento con retrotraduccion de instrucciones descrito en el paper arXiv:2308.06259 (*Self-Alignment with Instruction Backtranslation*).

La relevancia de esta ficha es limitada: se trata de un artefacto educativo sin descargas ni interacciones en el momento de la consulta, sin model card detallada sobre datos de entrenamiento, sin resultados de evaluacion publicados y sin licencia declarada. Resulta util como referencia para quienes quieran inspeccionar una implementacion practica de LoRA sobre Llama 2 Chat con `r=16`, `alpha=32` y modulos objetivo en todas las capas lineales, o como punto de partida para reproducir el pipeline de autoalineamiento.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset auto-curado ni hiperparametros mas alla de los indicados en la model card. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer decoder-only Llama 2 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Llama-2-7b-chat-hf tiene 7 000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base, 4 096 tokens en Llama 2) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Modulos objetivo | todas las capas lineales |
| Modelo base | meta-llama/Llama-2-7b-chat-hf |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 2 7B Chat, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE), con 32 capas y una dimension oculta de 4 096. La intervencion LoRA congela los pesos del modelo base e inserta matrices de bajo rango en todas las capas lineales, con `r=16` y `alpha=32` (escala efectiva `alpha/r = 2`). La perdida se calcula unicamente sobre los tokens de respuesta, lo que es coherente con el paradigma de ajuste por instrucciones.

El metodo de entrenamiento sigue la propuesta de *Self-Alignment with Instruction Backtranslation* (Li et al., 2023): a partir de un corpus de texto sin etiquetar se generan instrucciones sinteticas mediante retrotraduccion, se filtra la calidad de los pares instruccion-respuesta auto-curados y se afina el modelo sobre esa seleccion. La model card no especifica el numero de ejemplos, el corpus fuente, el criterio de filtrado ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documenta la duracion del entrenamiento, el hardware empleado ni la evolucion de la perdida.

## Capacidades

- Generacion de texto conversacional en ingles (heredada del modelo base Llama 2 Chat).
- Seguimiento de instrucciones en formato pregunta-respuesta de un solo turno, segun el objetivo declarado del entrenamiento.
- Razonamiento basico y respuesta a preguntas abiertas, limitado por el tamano del modelo base (7B).
- Generacion de codigo y matematicas elementales, sin garantias especificas por parte del autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta capacidad de vision ni audio.
- Capacidades multilingues no verificadas; el modelo base Llama 2 tiene cobertura limitada fuera del ingles.

## Casos de uso

- Reproduccion academica del pipeline de autoalineamiento: el adaptador sirve como artefacto de referencia para comparar la implementacion propia de instruction backtranslation con una ya publicada, inspeccionando los pesos LoRA y la configuracion de PEFT.
- Experimentos de ajuste eficiente: dado su tamano reducido (0,2 GB), permite probar la carga y fusion del adaptador sobre Llama 2 Chat en entornos de investigacion con recursos limitados, sin necesidad de reentrenar.
- Base para comparativas de metodos de alineamiento: util para contrastar cualitativamente las respuestas de este adaptador frente a un ajuste supervisado clasico o a DPO sobre el mismo modelo base.
- Prototipado de asistentes conversacionales de un solo turno: para demos internas donde se requiera un modelo de 7B afinado por instrucciones y el contexto no supere unos pocos miles de tokens.
- Docencia y formacion: ejemplo didactico de como se estructura un repositorio PEFT (`adapter_config.json`, `adapter_model.safetensors`) y de como se combina con el modelo base mediante `PeftModel.from_pretrained`.
- Evaluacion de riesgos de modelos auto-curados: permite estudiar como el filtrado de datos sinteticos afecta a la calidad y a los sesgos de las respuestas, comparandolo con el modelo base sin adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade unos 0,2 GB a los pesos del modelo base. Llama 2 7B en fp16 requiere aproximadamente 14 GB de VRAM; en 8 bits, en torno a 7-8 GB; en 4 bits (GGUF/AWQ/GPTQ), alrededor de 4-5 GB.
- GPU recomendadas: A100 40 GB o H100 para fp16 con contexto largo y batch alto; RTX 4090 (24 GB) o A10G (24 GB) para fp16 con batch moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en fp16, y en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070) si se cuantiza el modelo base a 4 u 8 bits.
- Opciones de despliegue: `transformers` + `peft` (ruta oficial de la model card), vLLM (previa fusion del adaptador o uso de LoRA adapters), TGI, llama.cpp/Ollama (requiere fusionar el adaptador y convertir a GGUF).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y el backend. Como referencia orientativa para un 7B en fp16 sobre A100, cabria esperar decenas de tokens por segundo por peticion, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Appleblue17/llama2-7b-self-curated-lora-hw3 | 7B (base) + LoRA r=16 | 4 096 (heredado del base) | Adaptador LoRA | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-2-7b-chat-hf | 7B | 4 096 | Modelo completo afinado | Llama 2 Community License | Hugging Face, ampliamente usado |
| meta-llama/Meta-Llama-3-8B-Instruct | 8B | 8 192 | Modelo completo afinado | Llama 3 Community License | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 | 7B | 32 768 | Modelo completo afinado | Apache 2.0 | Hugging Face |

La comparativa es estructural: no existen datos de rendimiento publicados para este adaptador que permitan contrastar calidad frente a las alternativas. Frente a los modelos completos, la principal diferencia practica es que este repositorio solo contiene el delta LoRA y exige descargar el base por separado, ademas de carecer de licencia declarada.

## Limitaciones y advertencias

- Artefacto academico: la model card lo identifica como trabajo de un curso (NLP HW3), sin garantias de calidad ni mantenimiento.
- Ausencia de licencia: no se especifica licencia del adaptador; el uso comercial queda en un limbo legal, agravado por las restricciones de la Llama 2 Community License del modelo base.
- Sin evaluacion: no hay benchmarks, evaluaciones humanas ni analisis de sesgos publicados.
- Datos de entrenamiento opacos: se desconoce el corpus fuente, el volumen y el criterio de filtrado de la auto-curacion, lo que impide auditar sesgos o contaminacion.
- Riesgo de alucinacion: inherente a los modelos de 7B, y potencialmente amplificado si los datos auto-curados contienen respuestas sinteticas no verificadas.
- Contexto limitado: hereda los 4 096 tokens de Llama 2, insuficiente para tareas de contexto largo.
- Cobertura multilingue no verificada; el modelo base rinde claramente mejor en ingles.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones que permitan validar su funcionamiento.
- Requiere combinar con el modelo base: no es desplegable de forma autonoma; hay que respetar los terminos de Meta para Llama 2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Appleblue17/llama2-7b-self-curated-lora-hw3
- Paper de referencia (Self-Alignment with Instruction Backtranslation): https://arxiv.org/abs/2308.06259
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Libreria PEFT: https://github.com/huggingface/peft
