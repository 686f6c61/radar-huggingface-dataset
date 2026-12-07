# adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp4

## Resumen

Celerity 906M 8K es un checkpoint de la familia Celerity, entrenado por Cerebras y publicado en Hugging Face por el usuario adpretko. Se trata de un modelo de lenguaje de aproximadamente 906 millones de parametros con una longitud de contexto maxima de 8192 tokens, entrenado sobre un pool de datos derivado de CommonPile enriquecido con un pool TPP de 103000 millones de tokens con mezcla global. El identificador del repositorio indica que este checkpoint forma parte de una ablacion centrada en la tasa de dropout de atencion (TPP ablation, variante ad0 con tpp4).

El modelo se distribuye como pesos convertidos desde el formato nativo de Cerebras (ficheros `.mdl`) a formato Hugging Face, con codigo personalizado que requiere cargarse mediante `trust_remote_code=True`. La arquitectura emplea embeddings posicionales ALiBi en lugar de posiciones aprendidas o RoPE, lo que condiciona su comportamiento en secuencias largas. El entrenamiento se realizo en 4 sistemas CSX de Cerebras durante 11064 pasos, consumiendo 3625451520 tokens, lo que equivale a una relacion nominal de 4 tokens por parametro.

La relevancia de este checkpoint es fundamentalmente experimental: al tratarse de una ablacion concreta dentro de un barrido de hiperparametros, su interes reside en el estudio del efecto del dropout de atencion dependiente de capa sobre el entrenamiento, mas que en su uso como modelo de produccion. No se han publicado resultados de benchmarks ni documentacion adicional sobre capacidades, idiomas o licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con embeddings posicionales ALiBi (familia Celerity, Cerebras) |
| Parametros totales | 906 millones (aproximado, segun nombre del checkpoint) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en formato PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (repositorio de 1.8 GB), con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Celerity de Cerebras, un transformer decoder con embeddings posicionales de tipo ALiBi, lo que permite extender el contexto sin parametros posicionales adicionales y favorece la extrapolacion a secuencias largas hasta el limite de 8192 tokens configurado. El checkpoint corresponde al experimento `ad0_ild_tpp4`, con un schedule de dropout de atencion dependiente de capa de tipo lineal cuyo endpoint es 0 (es decir, sin dropout de atencion efectivo en el extremo del schedule). El dropout residual, el stochastic depth y el LayerDrop estan todos a 0.0.

El entrenamiento se realizo en 4 sistemas CSX de Cerebras con un batch global de 40, una tasa de aprendizaje pico de 0.15, weight decay de 0.0015442447743473867 y un valor de tau_ema de 0.3901938620737132, durante 11064 pasos que suman 3625451520 tokens. El dataset combina CommonPile con un pool TPP de 103000 millones de tokens mezclado globalmente, con posible repeticion limitada para la porcion de Pressbooks. El runtime de origen es cbcore 2.6.0 y la conversion se realizo con el commit `0e3d5d375695293479df9d2a3717f05f71a345b4`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto autoregresiva basada en un transformer decoder preentrenado.
- Manejo de contexto de hasta 8192 tokens gracias a ALiBi.
- Capacidad de razonamiento y codigo: no documentada explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- El modelo debe cargarse con `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio para instanciar la arquitectura.

## Casos de uso

- Investigacion sobre dropout de atencion: el checkpoint sirve como punto de comparacion en estudios de ablacion sobre schedules de dropout dependientes de capa, ya que su configuracion exacta esta documentada en la model card.
- Reproducibilidad de experimentos Cerebras: permite reproducir y auditar los resultados del experimento `ad0_ild_tpp4` sin acceso a los sistemas CSX originales, cargando los pesos convertidos en hardware convencional.
- Evaluacion de modelos de ~900M en contexto largo: con 8192 tokens y ALiBi, es util para medir el comportamiento de modelos pequenos en tareas de recuperacion dentro de contexto y resumen de documentos extensos.
- Baseline para fine-tuning: al ser un modelo compacto (1.8 GB en pesos), puede servir como punto de partida para ajuste fino en tareas especificas de dominio con recursos limitados.
- Estudio de mezcla de datos: el uso de CommonPile combinado con un pool TPP de 103000 millones de tokens permite analizar el efecto de la composicion del dataset en modelos de este tamano.
- Docencia y practicas de entrenamiento: su configuracion de hiperparametros completamente documentada lo hace adecuado para ejercicios de analisis de decisiones de entrenamiento (learning rate, weight decay, tau_ema).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 3.6 GB solo para pesos, mas activaciones y cache KV para 8192 tokens.
- VRAM estimada en fp16/bf16: aproximadamente 1.8 GB para pesos, con overhead adicional por cache KV y activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para fp32 se recomienda al menos 12 GB.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16, y en 12 GB o mas en fp32.
- Opciones de despliegue: al requerir `trust_remote_code=True` y pesos en formato PyTorch, la integracion con vLLM, llama.cpp, Ollama o TGI no esta garantizada; se recomienda transformers con carga personalizada, y la conversion a GGUF requeriria trabajo adicional no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celerity 906M 8K (este checkpoint) | ~906M | 8192 | no disponible | Hugging Face, requiere trust_remote_code |
| Modelos de ~1B de la familia Llama (p. ej. Llama 3.2 1B) | ~1.2B | 128000 | licencia comunitaria Llama | amplia, ecosistema estandar |
| Modelos de ~1B de la familia Qwen (p. ej. Qwen2.5 1.5B) | ~1.5B | 32768 | Apache 2.0 en variantes abiertas | amplia, integracion en vLLM y llama.cpp |

La comparacion con alternativas comerciales o comunitarias es limitada porque no se han publicado benchmarks para este checkpoint ni se especifica su licencia. Los modelos Llama y Qwen citados cuentan con documentacion de rendimiento y soporte de herramientas de despliegue estandar, ventajas de las que este checkpoint carece por su naturaleza experimental.

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos; al entrenarse sobre CommonPile y un pool TPP, puede heredar sesgos presentes en esos corpus.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad ni de tasas de error documentadas.
- La licencia no esta especificada, lo que impide determinar si el uso comercial esta permitido; se debe contactar con el autor antes de cualquier uso en produccion.
- Los idiomas soportados no estan documentados; no se puede asumir un rendimiento multilingue.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo no auditado del repositorio; revisar el codigo antes de cargarlo en entornos sensibles.
- Es un checkpoint de ablacion experimental, no un modelo afinado para instrucciones ni alineado; no se debe esperar un comportamiento de asistente conversacional.
- El contexto maximo es de 8192 tokens; no se documenta extrapolacion mas alla de ese limite con ALiBi.
- No hay garantias de soporte ni mantenimiento del repositorio (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Hugging Face: https://huggingface.co/adpretko/celerity-906m-8k-tpp-ablation-ad0-tpp4
- Paper o blog de la familia Celerity: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
