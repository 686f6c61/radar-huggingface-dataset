# AyushSingh360/Atheris-1.5B-GRPO-Reasoning-900-LoRA

## Resumen

Atheris-1.5B-GRPO-Reasoning-900-LoRA es un adaptador LoRA publicado en Hugging Face por el usuario AyushSingh360 sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`. Se trata, por tanto, de un fine-tuning ligero mediante PEFT (Parameter-Efficient Fine-Tuning) del modelo Qwen2.5-1.5B-Instruct, orientado a tareas de razonamiento y entrenado con GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo popularizada por DeepSeek para mejorar capacidades de razonamiento en modelos pequenos.

El repositorio tiene un tamano de 0,2 GB, coherente con un adaptador LoRA y no con pesos completos. La model card esta practicamente vacia (plantilla por defecto de Hugging Face sin rellenar), por lo que la mayor parte de los metadatos tecnicos (datos de entrenamiento, hiperparametros, evaluacion, licencia, idiomas) no estan disponibles. El interes de la ficha radica en documentar que es un adaptador experimental de razonamiento sobre Qwen2.5-1.5B y en advertir de la ausencia de informacion verificable.

La relevancia actual es limitada pero ilustrativa: muestra el patron habitual de la comunidad open source para aplicar RL (GRPO) sobre modelos pequenos de 1,5B con el objetivo de mejorar el razonamiento a bajo coste computacional, un enfoque en auge desde la publicacion de DeepSeek-R1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-1.5B-Instruct (transformer decoder-only) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el base Qwen2.5-1.5B soporta hasta 32K tokens, segun documentacion publica de Qwen) |
| Tipos de cuantizacion | El base de referencia esta en bnb-4bit; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT) |
| Libreria | peft 0.22.0, transformers, trl, unsloth |
| Tamano del repo | 0,2 GB |
| Pipeline | text-generation |
| Modelo base | unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con GRPO sobre Qwen2.5-1.5B-Instruct cuantizado en 4 bits (bnb-4bit) mediante Unsloth. Qwen2.5-1.5B-Instruct es un transformer decoder-only de 1,5 mil millones de parametros desarrollado por Alibaba Qwen, con soporte de contexto largo (hasta 32K tokens en la familia Qwen2.5) y entrenamiento post-ajuste con instrucciones.

GRPO es un algoritmo de refuerzo que estima la ventaja relativa de las respuestas dentro de un grupo de muestras generadas para la misma pregunta, eliminando la necesidad de un modelo critico separado. Es la tecnica empleada en DeepSeek-R1 y se ha popularizado en la comunidad para entrenar razonamiento en modelos pequenos con recursos modestos. El nombre del repositorio sugiere 900 pasos o iteraciones de entrenamiento, aunque no se confirma en la model card.

No se dispone de informacion sobre el dataset de entrenamiento, la composicion de los datos, el numero de tokens vistos, hiperparametros (learning rate, rango LoRA, alpha, batch size), ni sobre si hubo etapas adicionales de DPO o RLHF. Tampoco se documenta ninguna innovacion tecnica especifica mas alla del uso de GRPO.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento potenciado mediante GRPO: se espera que el adaptador mejore la capacidad de resolver problemas paso a paso, aunque no hay evaluacion publicada que lo confirme.
- Soporte de instrucciones en formato chat (conversational), segun los tags del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el base Qwen2.5 tiene soporte multilingue amplio, pero el adaptador no documenta que idiomas conserva).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento con GRPO sugiere orientacion a razonamiento, pero sin evidencia publicada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.
- Vision y audio: no soportados (modelo de texto).

## Casos de uso

- Prototipado de razonamiento en modelos pequenos: util para experimentar con GRPO y LoRA sobre un modelo de 1,5B en una unica GPU consumer, evaluando si el adaptador mejora tareas de aritmetica o logica respecto al base.
- Investigacion academica sobre RL para razonamiento: sirve como punto de partida reproducible para comparar configuraciones de GRPO (rango LoRA, numero de pasos, recompensas) en modelos de baja escala.
- Generacion de cadenas de razonamiento en entornos con recursos limitados: al ser un adaptador sobre un modelo de 1,5B cuantizable en 4 bits, puede desplegarse en portatiles o GPUs de 8 GB para tareas de razonamiento ligero.
- Fine-tuning adicional sobre el adaptador: al ser PEFT, permite seguir entrenando con nuevos datos sin tocar los pesos completos del base, util en pipelines de investigacion.
- Educacion y demostraciones de RLHF/GRPO: el repositorio puede usarse como ejemplo practico en cursos o talleres sobre tecnicas de refuerzo en LLMs.
- Evaluacion comparativa de adaptadores comunitarios: util para estudios que midan la variabilidad de resultados entre adaptadores LoRA publicados sin documentacion.
- No se recomienda su uso en produccion sin evaluacion previa, dado que no hay benchmarks ni model card completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B en 4 bits ocupa aproximadamente 1-1,5 GB de pesos; con el adaptador LoRA y overhead de contexto, se estima un consumo de 2-4 GB de VRAM para secuencias moderadas.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien cabe en GPUs de datacenter como A100 o H100, aunque es sobredimensionado para ellas.
- Cabe en GPU consumer: si, en la mayoria de GPUs modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, TGI con soporte de adaptadores.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,5B, se espera alta velocidad (decenas de tokens por segundo en GPUs consumer), pero no hay mediciones publicadas.
- Nota: el adaptador debe cargarse junto con el modelo base `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit` o fusionarse con Qwen2.5-1.5B-Instruct en precision completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atheris-1.5B-GRPO-Reasoning-900-LoRA | 1,5B (base) + LoRA | No disponible (base: 32K) | GRPO + LoRA sobre Qwen2.5-1.5B | No disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Instruccion estandar | Apache 2.0 (segun Qwen) | Ampliamente disponible |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K | Destilacion de R1 sobre Qwen2.5 | MIT (segun DeepSeek) | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8K | Instruccion | Apache 2.0 | Hugging Face |

El modelo de referencia mas cercano en proposito es DeepSeek-R1-Distill-Qwen-1.5B, que aplica un enfoque de destilacion de razonamiento sobre el mismo base Qwen2.5-1.5B y cuenta con evaluaciones publicadas. Atheris no documenta comparaciones ni benchmarks frente a el.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni uso previsto, lo que impide validar su calidad.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor y al modelo base (Qwen2.5-1.5B-Instruct se distribuye bajo Apache 2.0, pero el adaptador no declara licencia).
- Riesgo de alucinacion: inherente a modelos de 1,5B; el entrenamiento con GRPO puede aumentar la generacion de cadenas de razonamiento largas sin garantizar correccion.
- Sesgos: no documentados; hereda los sesgos del modelo base y de los datos de entrenamiento no especificados.
- Idiomas: no se documenta que idiomas conserva tras el fine-tuning; el adaptador podria degradar capacidades multilingues del base.
- Sin benchmarks: no hay evidencia de mejora real sobre el modelo base; el nombre sugiere razonamiento, pero no se ha verificado.
- Repositorio con 0 descargas y 0 likes: no hay senales de uso comunitario ni validacion externa.
- Compatibilidad: requiere cargar el adaptador con PEFT sobre el base especifico (bnb-4bit de Unsloth) o fusionarlo; no es un modelo autonomo.
- Advertencia de produccion: no se recomienda su uso en entornos productivos sin una evaluacion propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/AyushSingh360/Atheris-1.5B-GRPO-Reasoning-900-LoRA
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de referencia citado en tags (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL (GRPO): https://huggingface.co/docs/trl
- Unsloth: https://github.com/unslothai/unsloth
