# DebasishDhal99/Llama-3.2-3B-Instruct-synthetic-agriculture-lora

## Resumen

El repositorio `DebasishDhal99/Llama-3.2-3B-Instruct-synthetic-agriculture-lora` contiene un adaptador LoRA entrenado por DebasishDhal99 sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta. El objetivo es especializar un modelo instructivo de proposito general en tareas de preguntas y respuestas del dominio agricola, incluyendo formato de opcion multiple (MCQ), mediante ajuste fino supervisado sobre un dataset sintetico propio. No se publica una copia fusionada del modelo, sino unicamente los pesos del adaptador en formato PEFT/safetensors.

El modelo base Llama 3.2 3B Instruct es un transformer decoder-only de 3.210 millones de parametros con una ventana de contexto de 128.000 tokens, entrenado por Meta con datos multilingues y alineamiento por RLHF. Este adaptador hereda esas capacidades y anade una capa de especializacion agricola con un coste de entrenamiento reducido (1.000 ejemplos de entrenamiento, 2 epocas, rango LoRA 16).

La relevancia del proyecto es acotada: se trata de una contribucion de nicho, con 19 descargas y sin resultados de benchmarks publicados en la informacion disponible. Resulta util como ejemplo reproducible de pipeline de ajuste fino LoRA con datos sinteticos y como punto de partida para especializaciones agricolas, pero no como un modelo listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptador LoRA sobre modelo base |
| Parametros totales | 3.210 millones (modelo base); adaptador LoRA con r=16 sobre 7 modulos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base); entrenamiento del adaptador limitado a 1.024 tokens |
| Tipos de cuantizacion | No disponible en el repositorio; el adaptador se publica sin cuantizar. El modelo base admite cuantizacion (4-bit, 8-bit, GGUF) segun el ecosistema Llama |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Dataset de entrenamiento | DebasishDhal99/agriculture-synthetic-finetuning-dataset (config v0) |
| Epocas | 2 |
| Learning rate | 0,0002 |
| Optimizador | AdamW (weight decay 0,01) |
| Batch efectivo | 16 (batch 2 x acumulacion 8) |
| LoRA rank / alpha / dropout | 16 / 32 / 0,05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only con atencion causal estandar (arquitectura Llama 3.2), sin modificaciones estructurales. El ajuste fino emplea LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado a los siete modulos lineales principales de cada capa (proyecciones de atencion y de la MLP). No se cuantiza el modelo base durante el entrenamiento segun la model card.

El dataset es sintetico y consta de 1.000 ejemplos de entrenamiento, 100 de validacion y 300 de benchmark, con el split de benchmark reservado exclusivamente para evaluacion final y no usado en seleccion de checkpoints. El entrenamiento se limita a 2 epocas con longitud maxima de secuencia de 1.024 tokens, learning rate lineal de 2e-4 sin warmup y batch efectivo de 16. No se documenta el proceso de generacion del dataset sintetico, la composicion tematica ni si hubo filtrado de calidad. Tampoco se menciona uso de RLHF, DPO u otras tecnicas de alineamiento posteriores al ajuste supervisado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama 3.2 3B Instruct.
- Respuesta a preguntas del dominio agricola (agricultural QA) y formato de opcion multiple, segun el objetivo declarado del ajuste.
- Instrucciones de un solo turno o multi-turno corto; el entrenamiento con secuencias de 1.024 tokens limita la practica en contextos largos pese a la ventana teorica de 128.000 tokens.
- Soporte de tool calling y function calling: heredado del modelo base Llama 3.2 Instruct, aunque no se ha validado tras el ajuste.
- Capacidades de razonamiento y codigo: presentes en el modelo base, no evaluadas en el adaptador.
- Capacidades multilingues: el modelo base soporta varios idiomas, pero la model card declara solo ingles y el dataset es presumiblemente en ingles.
- No se documentan capacidades de vision ni audio (el modelo base Llama 3.2 3B Instruct es solo texto).

## Casos de uso

- Asistente de consultas agricolas para tecnicos de campo: el adaptador responde preguntas frecuentes sobre cultivos, plagas y practicas agricolas en ingles, con un coste de inferencia bajo al apoyarse en un modelo de 3B.
- Generacion de preguntas tipo test para formacion agraria: el ajuste incluye formato MCQ, lo que permite generar bancos de preguntas de evaluacion para cursos o certificaciones del sector.
- Prototipado de chatbots sectoriales: util para validar rapidamente la viabilidad de un asistente agricola antes de invertir en datasets y entrenamientos mayores.
- Base para ajuste adicional con datos reales: el adaptador sirve como punto de partida (continued fine-tuning) para incorporar conocimiento agronomico verificado de una region o cultivo concreto.
- Clasificacion y respuesta guiada en formularios agricolas: integrado en un pipeline con prompts estructurados para normalizar respuestas de agricultores en encuestas o registros de explotacion.
- Experimentacion academica sobre datos sinteticos: ejemplo reproducible de pipeline LoRA con split de benchmark separado, util para estudiar el efecto de datos sinteticos en dominios especializados.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un modelo de 3B, puede servirse en una unica GPU consumer con cuantizacion, para demos internas o entornos de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un split de benchmark de 300 ejemplos, pero no reporta metricas (accuracy, F1 u otras) sobre el mismo ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,5 GB en bf16/fp16 para el modelo base de 3B; en torno a 2-3 GB con cuantizacion 4-bit (QLoRA/GGUF). El adaptador anade un consumo marginal (<0,2 GB).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM en cuantizacion 4-bit, y con 12-16 GB en bf16.
- Opciones de despliegue: transformers + peft (carga directa del adaptador), vLLM y TGI tras fusionar el adaptador con el modelo base, llama.cpp/Ollama tras convertir a GGUF. La fusion del adaptador es necesaria para la mayoria de servidores de inferencia de alto rendimiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia orientativa del modelo base 3B, se espera un throughput del orden de decenas de tokens por segundo en GPUs consumer, pero no hay mediciones publicadas para este adaptador.
- Requisito de acceso: el modelo base esta sujeto a gating en Hugging Face; es necesario solicitar acceso a Meta y disponer de un token con permisos de lectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.2 3B + LoRA agricola) | 3,21 B (base) + LoRA r=16 | 128.000 tokens (teorico); 1.024 en entrenamiento | QA agricola, MCQ | No disponible | Hugging Face, 19 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | Proposito general, instruct | Llama 3.2 Community License | Hugging Face, gated |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (ampliable) | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | Proposito general, razonamiento | MIT | Hugging Face |

La comparacion con alternativas especializadas en agricultura no esta disponible en la informacion proporcionada. Frente al modelo base, este adaptador no aporta mejoras verificadas en benchmarks y solo anade especializacion declarada por el autor.

## Limitaciones y advertencias

- No se han publicado metricas de evaluacion: se desconoce si el ajuste mejora, mantiene o degrada el rendimiento del modelo base en tareas generales y agricolas.
- Dataset sintetico de solo 1.000 ejemplos: riesgo alto de sobreajuste al estilo y sesgos de la generacion sintetica, con posible perdida de diversidad y de fidelidad agronomica.
- Riesgo de alucinacion: en un dominio tecnico como la agricultura, respuestas incorrectas sobre dosis de productos, plagas o calendarios de cultivo pueden tener consecuencias economicas o de seguridad; se requiere validacion por expertos.
- Idiomas: la model card declara solo ingles; el uso en castellano no esta validado y probablemente degrade la calidad.
- Contexto practico limitado: aunque el modelo base admite 128.000 tokens, el adaptador se entreno con secuencias de 1.024 tokens, por lo que el comportamiento en contextos largos no esta garantizado.
- Licencia no disponible: no se especifica la licencia del adaptador, lo que impide confirmar el uso comercial. Ademas, el modelo base esta sujeto a la Llama 3.2 Community License de Meta, con sus propias restricciones.
- Repositorio con muy poca traccion (19 descargas, 0 likes) y sin mantenimiento documentado; el nombre del adaptador en el codigo de ejemplo (`Llama-3.2-3B-Instruct-agriculture-lora`) no coincide exactamente con el ID del repositorio, lo que puede provocar errores de carga.
- El codigo de ejemplo usa `trust_remote_code=True`, practica que conviene revisar antes de ejecutar en produccion.
- No hay informacion sobre sesgos demograficos o geograficos del dataset sintetico; el conocimiento agricola puede estar sesgado hacia una region o tipo de explotacion no declarada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/DebasishDhal99/Llama-3.2-3B-Instruct-synthetic-agriculture-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de ajuste fino: https://huggingface.co/datasets/DebasishDhal99/agriculture-synthetic-finetuning-dataset
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de Llama 3.2 de Meta: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
