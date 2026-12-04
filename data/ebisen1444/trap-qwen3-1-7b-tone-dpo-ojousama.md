# ebisen1444/trap-qwen3-1.7b-tone-dpo-ojousama

## Resumen

El modelo `trap-qwen3-1.7b-tone-dpo-ojousama` es un adaptador LoRA de tipo DPO (con variante RPO) entrenado sobre el modelo base Qwen3-1.7B-Base. Lo desarrolla el usuario ebisen1444 en el contexto de un taller de QLoRA denominado "traP QLoRA Workshop", y su objetivo es ajustar el tono de las respuestas del modelo para que adopte el registro lingüístico japonés conocido como "ojousama" (お嬢様口調), es decir, la forma de hablar refinada y elegante asociada a personajes de clase alta en la ficción japonesa. Se trata de un ajuste puramente estilístico de persona, no de capacidades.

El adaptador se construye en dos etapas: primero un SFT (etapa previa, publicada como `trap-qwen3-1.7b-tone-sft`) y después esta etapa de DPO/RPO sobre pares de preferencia que contrastan respuestas en tono ojousama frente a respuestas estándar. El resultado es un adaptador ligero (repo de 0,2 GB) que debe cargarse junto al modelo base Qwen3-1.7B-Base mediante PEFT, no un modelo autónomo.

Su relevancia es acotada y de nicho: demuestra un flujo completo de ajuste de estilo con QLoRA, DPO y RPO sobre un modelo pequeño, útil como referencia metodológica para quien quiera reproducir la técnica de ajuste de tono con pares de preferencia en modelos de 1-2 mil millones de parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3-1.7B-Base |
| Parámetros totales | No disponible (el adaptador LoRA no declara su recuento; el base tiene 1,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; el entrenamiento usó MAX_LENGTH=640 y MAX_PROMPT_LENGTH=320 |
| Tipos de cuantización | No disponible de forma explícita; entrenado con QLoRA (cuantización de 4 bits del base durante el entrenamiento). El adaptador puede combinarse con el base cuantizado en GGUF/AWQ si el usuario lo convierte |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-1.7B-Base, un transformer decoder-only de 1,7 mil millones de parámetros. El ajuste se realizó mediante QLoRA, es decir, con el modelo base cuantizado en 4 bits y entrenando únicamente los pesos del adaptador LoRA. La etapa descrita en esta ficha es la segunda: un entrenamiento DPO con variante RPO (loss_type=["sigmoid", "sft"], loss_weights=[1.0, 3.0]), con hiperparámetros lr=1.2e-4, beta=0.20, 75 pasos, MAX_LENGTH=640 y MAX_PROMPT_LENGTH=320, sobre 250 pares de preferencia (chosen=ojousama frente a rejected=estándar), de los cuales 160 son de dominio general y 90 de un dominio denominado CS.

La combinación de las pérdidas sigmoid y sft en RPO busca preservar la calidad general del modelo mientras se desplaza la distribución hacia el estilo objetivo, evitando el colapso que a veces produce un DPO puro sobre pares de estilo. El dataset de entrenamiento es `ebisen1444/trap-qwen3-1.7b-tone-data`. Las herramientas declaradas son TRL y Unsloth. No se especifica el número total de tokens de entrenamiento ni la composición detallada del corpus más allá del desglose general/CS de los pares.

## Capacidades

- Generación de texto conversacional en japonés con un registro estilístico concreto (ojousama).
- Ajuste de persona y tono: el adaptador modifica la forma de expresarse, no los conocimientos del modelo base.
- Conversación multi-turno heredada del base Qwen3-1.7B-Base.
- Razonamiento y generación de código básicos, limitados por el tamaño del modelo base (1,7B).
- Capacidad multilingüe limitada: el entrenamiento de estilo es exclusivamente en japonés; el resto de idiomas conserva solo lo que aporta el base.
- No se documenta soporte de tool calling, function calling ni modo thinking específico en este adaptador.
- No se documenta capacidad de visión ni audio.

## Casos de uso

- Prototipado de personajes conversacionales: el adaptador permite dotar a un chatbot de un registro ojousama coherente en japonés sin reentrenar el modelo base, útil para demos de juegos narrativos o ficción interactiva.
- Investigación sobre ajuste de estilo con DPO/RPO: sirve como caso reproducible de cómo pares de preferencia de tono (chosen/rejected) desplazan la distribución estilística en modelos pequeños.
- Evaluación de metodologías QLoRA: al ser un repo de 0,2 GB y entrenarse en una Tesla T4, es un ejemplo de bajo coste para estudiar flujos Unsloth + TRL.
- Generación de diálogo para doblaje o localización de personajes: puede emplearse para producir líneas con registro formal-elegante en japonés en pipelines de preproducción.
- Base para ajustes posteriores de persona: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores para experimentar con mezclas de estilo.
- Docencia y talleres: material de referencia para un taller de QLoRA sobre ajuste de tono en dos etapas (SFT y luego DPO).

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son evaluaciones internas del autor, no benchmarks estándar de la comunidad:

| Evaluación | Resultado |
|---|---|
| CS Benchmark 15 / Persona | 9/15 (60,0%) |
| TM | 4/5 |
| SKI | 2/5 |
| Hamming | 3/5 |
| Tasa de EOS | 15/15 |
| Marcadores CS | 5,50 |
| Marcadores Gen | 1,50 |
| Tiempo en Tesla T4 | 313,4 s |
| Held-out Eval 12 | 12/12 paradas limpias con `<|endoftext|>`; 3/6 CS resueltos en persona |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,2 GB; el modelo base Qwen3-1.7B-Base en precisión completa requiere aproximadamente 3,4 GB en FP16, y en cuantización de 4 bits alrededor de 1-1,5 GB.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, e incluso en tarjetas de 6-8 GB con cuantización del base.
- El autor reporta evaluación en una Tesla T4, lo que confirma viabilidad en GPUs de gama media con 16 GB.
- Despliegue: al ser un adaptador PEFT, se carga con transformers + peft sobre el base; para producción puede fusionarse con el base y servirse con vLLM o TGI, o convertirse a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles más allá del tiempo de evaluación (313,4 s para el conjunto CS Benchmark 15 en T4, sin desglose de tokens por segundo).

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables publicados para este adaptador. Como referencia estructural, se compara con el base y con la etapa previa:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trap-qwen3-1.7b-tone-dpo-ojousama | Adaptador LoRA DPO/RPO | No disponible (base 1,7B) | No disponible (entreno a 640) | Apache 2.0 | Hugging Face, 18 descargas |
| Qwen/Qwen3-1.7B-Base | Modelo base | 1,7B | No disponible en la información | Apache 2.0 | Hugging Face |
| trap-qwen3-1.7b-tone-sft | Adaptador LoRA SFT (etapa 1) | No disponible (base 1,7B) | No disponible | Apache 2.0 | Hugging Face |

No se identifican en la información proporcionada otros adaptadores de estilo ojousama directamente comparables.

## Limitaciones y advertencias

- Es un adaptador de estilo, no un modelo de conocimiento: no mejora las capacidades del base y puede degradar ligeramente la coherencia factual al forzar el registro.
- Entrenado solo en japonés: el tono ojousama no se transfiere a otros idiomas; en castellano o inglés el comportamiento será el del base sin ajuste.
- Riesgo de alucinación heredado del base de 1,7B, agravado por el ajuste de persona, que prioriza el estilo sobre la precisión.
- Dataset de preferencias pequeño (250 pares) y entrenamiento corto (75 pasos): la robustez del estilo fuera de los prompts de evaluación es limitada; el propio autor reporta 9/15 en el benchmark de persona.
- No se documentan salvaguardas específicas ni evaluación de sesgos; el registro ojousama puede arrastrar estereotipos de género y clase propios del arquetipo.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Qwen3-1.7B-Base al redistribuir.
- Para producción conviene fusionar el adaptador con el base y validar el comportamiento en dominios ajenos al de entrenamiento, dado el escaso volumen de datos.
- El repositorio tiene muy poca tracción (18 descargas, 0 likes) y no ha pasado revisión de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-dpo-ojousama
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Etapa previa SFT: https://huggingface.co/ebisen1444/trap-qwen3-1.7b-tone-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/ebisen1444/trap-qwen3-1.7b-tone-data
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
