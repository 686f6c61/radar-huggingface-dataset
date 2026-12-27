# jhumerz/adaption_tagalog_nostalgic_stories

## Resumen

`jhumerz/adaption_tagalog_nostalgic_stories` es un adaptador LoRA de tipo PEFT entrenado mediante SFT (supervised fine-tuning) sobre el modelo base `meta-llama/Llama-3.3-70B-Instruct`. Lo publica el usuario jhumerz con la plataforma Adaption (AutoScientist) y está orientado a la generación de historias nostálgicas en tagalo, según indica su nombre y la distribución de dominios del dataset de entrenamiento.

El adaptador no es un modelo completo: pesa 3,3 GB en el repositorio y debe cargarse junto al base de 70B parámetros en FP32/BF16. El entrenamiento se realizó con LoRA de rango 64 y alpha 128 sobre todas las proyecciones de atención y MLP, en precisión BF16 con pesos maestros FP32, durante 3 épocas sobre 388 filas de datos en formato chat, con una distribución muy concentrada en escritura, edición y comunicación (60%).

Su relevancia es limitada pero concreta: demuestra el flujo de adaptación rápida de un Llama 3.3 70B con datos muy pequeños y específicos de dominio (cultura filipina, narrativa nostálgica en tagalo), y reporta una tasa de victoria del 67% frente al modelo base en el dominio de escritura y edición. No hay información sobre el resto de dominios ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Llama 3.3 70B Instruct |
| Parametros totales | No disponible (adaptador de 3,3 GB; base de 70B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Llama 3.3: 128K tokens) |
| Tipos de cuantizacion | No disponible (adaptador en FP32; el base admite cuantizacion BF16/FP8/INT4/GGUF segun el runtime) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`; especializado en tagalo) |
| Licencia | Other (heredada de Llama 3.3 Community License) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.3-70B-Instruct`, un transformer decoder-only denso de 70B parámetros con GQA y 128K tokens de contexto. El LoRA se entrena con rango 64, alpha 128, dropout 0, y módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. La configuración de entrenamiento usa LR 5e-5, scheduler coseno con 0,5 ciclos, warmup 0,1, weight decay 0,05, grad norm 1, 3 épocas, batch máximo, evaluación cada 5 pasos y `train_on_inputs=false`.

Los datos son 388 filas en formato chat con distribución muy sesgada: writing-editing-communication 60%, roleplay 12%, science 8%, corporate-business 4%, technology 4%, entertainment 4%, history 2%, language 1%, medical 1%, agriculture 1%, y el resto (news, legal, culture, code, geography, personal-growth) en 0%. El adaptador se guarda en FP32 a partir de los pesos maestros, sin cuantización.

## Capacidades

- Generación de texto narrativo en tagalo con estilo nostálgico (ficción, historias, roleplay).
- Escritura, edición y comunicación (dominio principal del dataset, 60%).
- Hereda del base Llama 3.3 70B: razonamiento, código, matemáticas y conocimiento general.
- Soporte multilingüe y de conversación multi-turno (formato chat).
- Tool calling y function calling heredados del base Instruct (no verificados en el adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del base (no verificadas).
- Capacidad especial: adaptación específica a un dominio cultural filipino (tagalo) con fines narrativos.

## Casos de uso

- Generación de relatos breves en tagalo: el adaptador se puede usar para producir historias nostálgicas de ficción con un tono cultural filipino consistente, aprovechando los datos de escritura del entrenamiento.
- Chatbots de roleplay temático: la mezcla de 12% de roleplay en el dataset permite construir personajes conversacionales en tagalo o mezclando tagalo-inglés.
- Edición y mejora de textos narrativos: útil para pulir o reescribir borradores en tagalo con un estilo concreto.
- Contenido editorial de largo formato en tagalo: con el contexto del base (hasta 128K), se pueden escribir ensayos o capítulos extensos manteniendo la voz del adaptador.
- Sistemas de asistencia creativa para autores filipinos: integración en un editor o herramienta de escritura donde el adaptador sugiere continuaciones.
- Evaluación interna de pipelines de fine-tuning: sirve como referencia para validar el flujo de Adaption AutoScientist con datasets pequeños (388 filas) antes de escalar a corpus mayores.
- Prototipado de asistentes bilingües tagalo/inglés: el base Instruct es fuerte en inglés y el adaptador añade el registro cultural en tagalo.

## Benchmarks y rendimiento

Se ha publicado únicamente una métrica de tasa de victoria frente al modelo base, evaluada por el autor.

| Dominio | Win rate vs. base model |
| --- | --- |
| writing-editing-communication | 67% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el adaptador en FP32 ocupa ~3,3 GB; el base 70B en BF16 necesita ~140 GB (FP8 ~70 GB, INT4/GGUF Q4 ~40 GB). Con el adaptador cargado y sin fusionar, se suma el peso del adaptador a la memoria del base.
- GPU recomendadas: H100 80GB (multi-GPU o tensor paralelo), A100 80GB x2 o A100 40GB x4, H200. Para el base 70B en BF16 se recomienda al menos 2xA100 80GB o un nodo de 8x H100.
- Consumer GPU: el base 70B completo no cabe en una RTX 4090 de 24 GB; con cuantización INT4 y offloading a RAM es posible (lento). El adaptador por sí solo cabe en cualquier GPU con 8 GB o más, pero es inútil sin el base.
- Opciones de despliegue: vLLM, TGI, llama.cpp (convertir base a GGUF y aplicar el LoRA con `llama.cpp` LoRA support), Ollama (si se empaqueta el base+adaptador en GGUF), Transformers + PEFT (merge_and_unload).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| jhumerz/adaption_tagalog_nostalgic_stories | LoRA sobre 70B | 128K (base) | Win rate 67% en escritura frente al base | Other (Llama 3.3) | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct | 70B denso | 128K | Referencia base del adaptador | Llama 3.3 Community License | Hugging Face |
| Adaptadores LoRA de dominio similares (otros datasets de Adaption AutoScientist) | LoRA sobre 70B | 128K | No disponible | Other | Hugging Face (repos de Adaption) |
| Mistral Large 2 (alternativa comparable de 70B+ multilingüe) | 123B | 128K | No comparado directamente | Mistral Research License | Hugging Face / Amazon Bedrock |

No hay benchmarks cruzados publicados entre este adaptador y las alternativas.

## Limitaciones y advertencias

- El dataset es extremadamente pequeño (388 filas) y muy sesgado: 60% de escritura y edición, 0% en código, legal o cultura. Riesgo alto de sobreajuste al estilo del conjunto de entrenamiento y de degradación en otros dominios.
- Al estar fusionado con Llama 3.3, el modelo hereda sesgos culturales, de idioma y de género del base; no hay evaluación de sesgos en la información disponible.
- La tasa de victoria reportada es solo para un dominio (writing-editing-communication) y se basa en evaluación del propio autor; no hay validación independiente.
- Aunque el nombre indica tagalo, no se documenta la cobertura lingüística real ni el tamaño del vocabulario tagalo; el modelo está etiquetado como multilingüe heredando la etiqueta del base.
- Licencia "other" en Hugging Face: se hereda la Llama 3.3 Community License, con restricciones de uso (límite de 700M de usuarios activos mensuales para uso comercial exento, requerimientos de atribución y cláusula de política de uso aceptable). Verificar antes de producción.
- Al no haber benchmarks estándar, no se puede garantizar mejora en tareas generales de razonamiento o código; el adaptador solo debería usarse en el dominio para el que fue entrenado.
- No se ha probado (o publicado) con tool calling, capacidades de agente o cuantizaciones concretas; cualquier uso de esos flujos requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jhumerz/adaption_tagalog_nostalgic_stories
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Plataforma Adaption: https://adaptionlabs.ai
- Librería PEFT: https://github.com/huggingface/peft
- Llama 3.3 Community License: https://llama.meta.com/llama3_3/license/
