# gimmy256/adaption_nawa_maternal_child_dpo

## Resumen

`adaption_nawa_maternal_child_dpo` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-4B. Lo publica el usuario gimmy256 y se ha generado con la plataforma Adaption (AutoScientist), que automatiza el entrenamiento de adaptadores mediante SFT sobre conjuntos de datos de dominio concreto. El adaptador está pensado para ajustar el comportamiento del modelo base en el ámbito de la salud materno-infantil y la crianza, aunque el nombre del dataset incluye "dpo" y la model card indica explícitamente que el método de entrenamiento empleado fue SFT.

El interés práctico del artefacto es doble: por un lado, muestra el flujo típico de un adaptador LoRA de bajo coste (0,2 GB de pesos, hiperparámetros documentados) sobre un modelo de 4B de parámetros; por otro, sirve como ejemplo de especialización vertical en un dominio sanitario sensible. El adaptador no incluye pesos completos del modelo base, sino únicamente las matrices de bajo rango, y hereda la ventana de contexto y las capacidades del Qwen3.5-4B subyacente.

Conviene subrayar que la información publicada es escasa: no hay resultados numéricos de benchmarks en la model card, solo gráficas de métricas de entrenamiento y de win rates, y el repositorio declara un idioma (inglés) y una licencia "other" sin detallar términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (inglés) |
| Licencia | other (términos no especificados) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT (supervised fine-tuning) mediante LoRA de rango 32 y alpha 64, con dropout 0,05, learning rate 1,5e-4, scheduler coseno con 0,5 ciclos, warmup del 5 %, weight decay 0,01 y 4 épocas. Los módulos entrenables son las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, atención y MLP completos. El formato de datos es de chat y `train_on_inputs` está desactivado, de modo que la pérdida se calcula solo sobre las respuestas. La plataforma Adaption AutoScientist ejecuta 5 evaluaciones intermedias y ajusta el batch size al máximo permitido.

El conjunto de datos de entrenamiento tiene 1.761 filas con una distribución claramente sesgada hacia el dominio médico (41 %), seguido de ciencia (16 %) y crianza-familia (11 %); el resto de categorías (código, crecimiento personal, how-to, escritura, tecnología, matemáticas, etc.) aparece con proporciones del 7 % o inferiores. La model card no detalla la procedencia de los datos ni el número de tokens de entrenamiento. No se documenta RLHF ni DPO pese al sufijo del nombre del adaptador.

## Capacidades

- Generación de texto conversacional en inglés, ajustada al dominio materno-infantil y de crianza.
- Respuestas con formato de chat multi-turno (el adaptador se entrenó con `data_format: chat`).
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5-4B.
- Cobertura parcial de dominios secundarios presentes en el dataset: ciencia, código, matemáticas, escritura, finanzas personales y atención al cliente, aunque con muy pocos ejemplos.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información publicada (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Asistente de dudas sobre embarazo, lactancia y cuidados del recién nacido: el adaptador se ha entrenado con un 41 % de datos médicos y un 11 % de crianza, por lo que puede responder consultas informativas en inglés con un tono adaptado al dominio.
- Generación de material divulgativo para familias: redacción de guías breves sobre hitos del desarrollo infantil, alimentación complementaria o sueño del bebé, partiendo de indicaciones del usuario.
- Triaje conversacional no clínico: clasificación y reformulación de consultas de padres para derivarlas a profesionales, siempre con supervisión humana y sin sustituir el criterio médico.
- Chatbot de acompañamiento en aplicaciones de parentalidad: integración como capa de generación de respuestas en una app móvil, con el adaptador fusionado en el base para reducir latencia.
- Prototipado rápido de asistentes verticales: sirve como plantilla para equipos que quieran replicar el flujo de Adaption AutoScientist con sus propios datos de dominio.
- Experimentación académica sobre LoRA en dominios sanitarios: permite estudiar el efecto de un ajuste de bajo rango sobre un modelo de 4B con un coste de entrenamiento reducido.
- Generación de resúmenes de artículos divulgativos de salud materna: el adaptador puede condensar textos largos en inglés, aunque la longitud de contexto efectiva depende del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente gráficas de métricas de entrenamiento y de win rates sobre un conjunto de test retenido y otro específico de dominio, sin cifras numéricas ni comparación con modelos de referencia.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en disco; el modelo base Qwen3.5-4B debe descargarse aparte.
- Inferencia en FP16/BF16 del base de 4B: aproximadamente 8-9 GB de VRAM, más overhead de activaciones y KV cache.
- Cuantización a 8 bits: en torno a 4-5 GB de VRAM; a 4 bits (GGUF/AWQ/GPTQ): aproximadamente 2,5-3 GB.
- Cabe en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 en FP16 sin problemas; en 4 bits también en GPUs de 8 GB.
- GPUs de datacenter recomendadas para producción: A100 40/80 GB, H100, L40S, según el throughput requerido.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload` para fusionar el adaptador), vLLM (soporta adaptadores LoRA en runtime), TGI, llama.cpp/Ollama tras convertir el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| adaption_nawa_maternal_child_dpo | 4B (base) + LoRA r=32 | no disponible | other | safetensors (PEFT) | Adaptador de dominio materno-infantil en inglés |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | safetensors | Modelo generalista sin especializar |
| Adaptadores LoRA genéricos sobre modelos de 4B | 4B (base) | depende del base | variable | safetensors (PEFT) | Requieren dataset propio y plataforma de entrenamiento |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de dominio: el 41 % de los datos son médicos y el 11 % de crianza; el resto de categorías está infrarrepresentado, lo que puede degradar el rendimiento fuera de ese ámbito.
- Riesgo de alucinación sanitaria: al ser un adaptador sobre un modelo de 4B, no garantiza precisión clínica; no debe usarse como sustituto de consejo médico profesional.
- Idioma: la model card declara únicamente inglés; el comportamiento en castellano no está validado.
- Licencia "other": no se especifican los términos de uso comercial, por lo que es necesario contactar con el autor antes de desplegarlo en producción.
- Nombre engañoso: el sufijo "dpo" no se corresponde con el método de entrenamiento documentado (SFT).
- Datos de entrenamiento no auditables: no se detalla la procedencia, el filtrado ni la calidad del dataset de 1.761 filas.
- Sin benchmarks numéricos: no hay evidencia cuantitativa de mejora frente al modelo base más allá de las gráficas de win rates.
- Escasa adopción: 20 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gimmy256/adaption_nawa_maternal_child_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma Adaption: https://adaptionlabs.ai
