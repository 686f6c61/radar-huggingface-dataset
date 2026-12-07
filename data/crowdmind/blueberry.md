# CrowdMind/Blueberry

## Resumen

Blueberry es un modelo de lenguaje decoder-only de 125,8 millones de parametros desarrollado por Dustin Loring bajo la organizacion CrowdMind. Su particularidad arquitectonica es el uso de un bloque Transformer repetido: dispone de ocho bloques distintos y ejecuta los cuatro centrales tres veces con pesos compartidos, lo que da lugar a 16 ejecuciones de bloque en total. En cada frontera del bucle, una compuerta aprendida por token mezcla el estado que entra en la iteracion con el de la pasada anterior. Esta construccion, inspirada en la idea de "recurrencia en profundidad" que se ha popularizado en modelos recientes, le permite aumentar la profundidad efectiva sin incrementar el numero de parametros.

El modelo es un ajuste fino supervisado (SFT) del checkpoint base [CrowdMind/Blueberry-base](https://huggingface.co/CrowdMind/Blueberry-base), orientado a conversacion. El checkpoint publicado corresponde al paso 1.867 del entrenamiento y registra una perdida de validacion de 0,4138 bits por byte en esa etapa. La ventana de contexto de entrenamiento es de 2.048 tokens, un valor reducido en comparacion con los modelos actuales, coherente con su tamano y su proposito experimental.

Su relevancia es principalmente educativa y de investigacion: se trata de un proyecto pequeno, con codigo de entrenamiento abierto en GitHub y construido sobre NanoChat de Andrej Karpathy, que sirve para estudiar tecnicas de comparticion de pesos y recurrencia en profundidad en un presupuesto de computo muy bajo. No esta pensado como modelo de produccion ni compite con modelos de su misma categoria en capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloques recurrentes en profundidad (8 bloques, los 4 centrales ejecutados 3 veces; 16 ejecuciones de bloque) |
| Parametros totales | 125.830.379 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Blueberry es un transformer decoder-only de 125,8 millones de parametros con una modificacion estructural clave: en lugar de apilar capas independientes, define ocho bloques y reutiliza los cuatro intermedios en tres pasadas con los mismos pesos, alcanzando 16 ejecuciones de bloque. En cada punto de reentrada, una compuerta aprendida por token combina el estado de entrada al bucle con el estado de la pasada anterior, lo que permite al modelo modular cuanto del calculo previo conserva en cada iteracion. Este esquema de recurrencia en profundidad con compuerta por token es una variante de las tecnicas de "looped transformers" que buscan mejorar la capacidad de razonamiento efectivo sin aumentar el numero de parametros.

El checkpoint publicado es la etapa de ajuste fino supervisado (SFT) para conversacion, iniciada desde Blueberry-base. El autor reporta un entrenamiento de 1.867 pasos en esta fase y una perdida de validacion de 0,4138 bits por byte. No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El codigo de entrenamiento esta disponible en el repositorio del proyecto Blueberry, que se apoya en NanoChat de Karpathy. La implementacion requiere Transformers 5.24.0 y carga con codigo remoto.

## Capacidades

- Generacion de texto conversacional en formato de chat, con plantilla de chat aplicada mediante `apply_chat_template`.
- Generacion determinista disponible (`do_sample=False`) y muestreo configurable.
- Razonamiento basico de un solo turno y respuesta a instrucciones cortas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Capacidad de continuacion de texto y finalizacion de secuencias cortas.

## Casos de uso

- Experimentacion academica con transformers recurrentes en profundidad: el modelo sirve como banco de pruebas para medir el efecto de la comparticion de pesos y las compuertas por token en tareas de lenguaje, comparando contra un transformer de profundidad fija con el mismo presupuesto de parametros.
- Prototipado rapido de asistentes conversacionales de un solo turno: con 125,8 millones de parametros y pesos en safetensors de 0,5 GB, se puede cargar en CPU o en una GPU consumer modesta para validar plantillas de chat y flujos de inferencia antes de migrar a un modelo mayor.
- Educacion y docencia sobre arquitecturas de lenguaje: el codigo abierto basado en NanoChat y el tamano reducido permiten reproducir el entrenamiento y la inferencia en un portatil, lo que lo hace util para cursos de aprendizaje automatico.
- Generacion de texto corto en entornos con recursos limitados: respuestas de una o dos frases, resumenes de titulares o completado de plantillas donde el contexto no supere los 2.048 tokens.
- Investigacion sobre perdida en bits por byte: el valor reportado de 0,4138 bpb en validacion permite usar el checkpoint como referencia para comparar variantes de entrenamiento con la misma tokenizacion.
- Pruebas de integracion de `trust_remote_code` en pipelines de Transformers: util para verificar el comportamiento de la carga de codigo remoto y la compatibilidad con la version 5.24.0 en entornos de CI.
- Base para ajuste fino posterior en dominios concretos: al ser un checkpoint SFT pequeno, se puede reentrenar con LoRA en una unica GPU consumer para tareas de clasificacion o generacion acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la perdida de validacion de 0,4138 bits por byte en el paso 1.867 de la etapa SFT.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (125,8 M de parametros x 4 bytes), mas overhead de activaciones y cache KV segun la longitud de contexto (hasta 2.048 tokens).
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.), y tambien en CPU.
- Opciones de despliegue: Transformers 5.24.0 con `trust_remote_code=True` es el unico camino documentado. No se ha confirmado soporte para vLLM, llama.cpp, Ollama o TGI, y la naturaleza de codigo remoto hace probable que requiera conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CrowdMind/Blueberry | 125,8 M | 2.048 | Transformer con bloques recurrentes en profundidad | no disponible | Hugging Face, requiere `trust_remote_code` |
| GPT-2 small (OpenAI) | 124 M | 1.024 | Transformer decoder-only clasico | MIT | Amplia, multiples formatos (safetensors, GGUF) |
| SmolLM-135M (HuggingFace) | 135 M | 2.048 | Transformer decoder-only | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Qwen2.5-0.5B (Alibaba) | 494 M | 32.768 | Transformer decoder-only | Apache 2.0 | Hugging Face, amplio ecosistema |

La comparativa se limita a tamano y contexto, ya que no hay benchmarks publicados de Blueberry que permitan contrastar calidad. Frente a GPT-2 small y SmolLM-135M, Blueberry introduce recurrencia en profundidad con compuertas, pero su licencia no declarada y la dependencia de codigo remoto reducen su atractivo para produccion.

## Limitaciones y advertencias

- El propio autor advierte que, al ser un modelo pequeno, puede generar texto inexacto o sesgado.
- Riesgo elevado de alucinacion en preguntas factuales y en razonamiento de varios pasos, dado su tamano y su contexto de 2.048 tokens.
- Contexto limitado a 2.048 tokens: no apto para documentos largos, conversaciones multi-turno extensas ni recuperacion aumentada con muchos fragmentos.
- Idiomas soportados no declarados; no hay garantia de calidad fuera del ingles, que es el idioma implicito del ejemplo de la model card.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribucion. Es un riesgo juridico para produccion.
- Requiere `trust_remote_code=True` y Transformers 5.24.0, lo que implica ejecutar codigo del autor y limita la portabilidad a otros runtimes.
- No hay informacion sobre composicion del dataset de entrenamiento, filtros de seguridad ni evaluaciones de sesgo.
- El checkpoint corresponde al paso 1.867 de una etapa SFT; no se documenta si el entrenamiento se completo ni si existen etapas posteriores (RLHF/DPO).
- Sin soporte confirmado en vLLM, llama.cpp, Ollama o TGI, lo que complica el despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CrowdMind/Blueberry
- Modelo base: https://huggingface.co/CrowdMind/Blueberry-base
- Repositorio del proyecto Blueberry: https://github.com/blueberry-llm/blueberry
- NanoChat de Andrej Karpathy: https://github.com/karpathy/nanochat
- Imagen del modelo: https://cdn-uploads.huggingface.co/production/uploads/66e629438ce4fc3270d9a910/9QQbys7esdjkS9CSOECLM.png
