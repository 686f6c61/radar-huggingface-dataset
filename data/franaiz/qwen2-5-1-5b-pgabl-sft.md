# franaiz/qwen2.5-1.5b-pgabl-sft

## Resumen

`franaiz/qwen2.5-1.5b-pgabl-sft` es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario franaiz y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto de tipo conversacional, entrenado mediante la libreria Unsloth y TRL de Hugging Face, que permite un entrenamiento aproximadamente el doble de rapido que los pipelines convencionales. El modelo parte de la version cuantizada en 4 bits (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`) como base para el ajuste.

Con 1.543.714.304 parametros totales y un tamano de repositorio de 11,6 GB, este modelo hereda la arquitectura transformer densa de la familia Qwen2.5, disenada para tareas de generacion de texto, razonamiento basico y conversacion. Al estar basado en la variante Instruct de Qwen2.5-1.5B, incorpora las capacidades del modelo original (soporte multilingue, tool calling basico, generacion de codigo) y anade un ajuste especifico sobre un dataset no documentado en la model card.

La relevancia de este modelo radica en su tamano reducido (1.5B parametros), que lo hace desplegable en hardware de consumo, combinado con la licencia permisiva Apache 2.0. Sin embargo, la informacion publicada por el autor es muy escasa: no se detalla el dataset de entrenamiento, los hiperparametros, ni se publican resultados de evaluacion, lo que limita su adopcion en entornos de produccion sin una validacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct: 32.768 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (base entrenada en bnb-4bit; pesos publicados en safetensors) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) sobre `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, que a su vez es una version cuantizada en 4 bits (bitsandbytes) del Qwen2.5-1.5B-Instruct original de Alibaba. La arquitectura subyacente es un transformer denso decoder-only con atencion por causalidad, tipica de la familia Qwen2. No se trata de un modelo MoE ni hibrido; todos los parametros estan activos en cada forward pass.

El entrenamiento se realizo con Unsloth y TRL, segun indica la model card, lo que sugiere el uso de tecnicas de eficiencia como LoRA o QLoRA (habituales en Unsloth), aunque no se especifica si el ajuste fue completo o mediante adaptadores. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct base.
- Razonamiento basico y respuesta a instrucciones en ingles.
- Generacion de codigo y matematicas a nivel de modelo pequeno (1.5B), con limitaciones frente a modelos mayores.
- Soporte de tool calling / function calling heredado de Qwen2.5-1.5B-Instruct (no verificado tras el ajuste).
- Capacidades multilingues limitadas segun la model card (solo se declara ingles, aunque el modelo base soporta mas idiomas).
- No se documentan capacidades de vision, audio ni modo thinking.
- No se documenta soporte explicito de agentes o multi-step reasoning mas alla de lo heredado del base.

## Casos de uso

- Prototipado rapido de asistentes conversacionales: el modelo puede gestionar dialogos multi-turno en ingles con un coste computacional bajo, adecuado para validar ideas antes de escalar a modelos mayores.
- Despliegue en hardware de consumo: con 1.5B parametros, cabe en GPUs de gama media (8-12 GB VRAM en cuantizacion 4-bit), lo que permite ejecutar un chatbot local en un portatil o estacion de trabajo.
- Generacion de texto asistida en entornos con recursos limitados: redaccion de borradores, resumenes y respuestas a preguntas frecuentes donde no se requiere maxima precision.
- Filtrado y clasificacion de texto: al ser un modelo pequeno, puede usarse para tareas de etiquetado o moderacion en pipelines de bajo coste.
- Educacion y experimentacion: util como base para aprender tecnicas de fine-tuning con Unsloth y TRL, dado que el autor documenta el flujo de entrenamiento.
- Integracion en aplicaciones edge o embebidas: su tamano permite despliegue en dispositivos con recursos moderados mediante llama.cpp u Ollama, si se convierte a GGUF.
- Base para nuevos ajustes especificos: al estar bajo Apache 2.0, puede servir como punto de partida para fine-tunings en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en cuantizacion 4-bit (heredada del base bnb-4bit), 6-8 GB en FP16 (los pesos safetensors publicados suman ~11,6 GB en el repo, lo que sugiere pesos en mayor precision o multiples archivos).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas VRAM en cuantizacion 4-bit; en FP16 requiere al menos 8-12 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp (previa conversion a GGUF), Ollama (previa conversion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| franaiz/qwen2.5-1.5b-pgabl-sft | 1.543.714.304 | no disponible | apache-2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1.5B | 32.768 tokens | apache-2.0 | Hugging Face, ModelScope |
| Llama-3.2-1B-Instruct (Meta) | 1.2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face |
| SmolLM2-1.7B-Instruct (Hugging Face) | 1.7B | 8.192 tokens | apache-2.0 | Hugging Face |

El modelo de franaiz no aporta mejoras documentadas frente a su base Qwen2.5-1.5B-Instruct; la comparativa se basa en caracteristicas conocidas de los modelos alternativos, no en benchmarks del modelo evaluado.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento: no se puede evaluar que sesgos o comportamientos especificos se han introducido con el SFT.
- Riesgo de alucinacion: inherente a modelos de 1.5B parametros, especialmente en tareas de razonamiento complejo o hechos verificables.
- Limitacion de idioma: la model card solo declara ingles, aunque el base soporta mas idiomas; el ajuste podria haber degradado el multilingue.
- Contexto no confirmado: aunque el base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, no se confirma que el ajuste preserve esta ventana.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica "tal cual".
- Sin resultados de evaluacion: no hay benchmarks que permitan comparar su calidad frente al base u otras alternativas.
- El repositorio tiene 11,6 GB, lo que sugiere pesos en precision completa o multiples archivos; verificar el formato antes de desplegar.
- Solo 168 descargas y 0 likes en el momento de la consulta: baja validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/franaiz/qwen2.5-1.5b-pgabl-sft
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio TRL: https://github.com/huggingface/trl
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
