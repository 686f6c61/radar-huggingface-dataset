# AhmedYasserEssam/popeye-125m-release

## Resumen

POPEYE 125M es un modelo de lenguaje de 125.848.320 parámetros, de tipo decoder-only, entrenado desde cero por AhmedYasserEssam sobre un corpus bilingüe árabe-inglés. Se distribuye a través de Hugging Face con la librería Transformers y código personalizado (`trust_remote_code=True`), y su propósito declarado es ofrecer una base compacta para generación de texto causal en ambos idiomas.

El modelo emplea una arquitectura transformer clásica de 12 capas, dimensión oculta 768, 12 cabezas de atención con 4 cabezas KV (atención con query grouping), dimensión de cabeza 64, tamaño intermedio 2048 y un vocabulario de 32.768 tokens. La longitud de contexto es de 1.024 tokens y utiliza RoPE con theta 500.000. El entrenamiento se realizó sobre el dataset `PatrickBLB/2B_Arabic_english`.

Su relevancia es limitada pero concreta: se trata de un checkpoint pequeño, de dominio público bajo Apache 2.0 según la model card, pensado para experimentación, ajuste fino y validación de pipelines bilingües árabe-inglés en entornos con recursos reducidos. El autor advierte explícitamente de que las pruebas realizadas solo demuestran compatibilidad técnica, no calidad lingüística, y no se publican resultados de benchmarks ni afirmaciones sobre seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal language model) |
| Parametros totales | 125.848.320 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 (segun la model card; el campo de licencia del repo figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

POPEYE 125M es un transformer decoder-only entrenado desde cero. La configuración concreta incluye 12 capas, hidden size de 768, 12 cabezas de atención con 4 cabezas KV (lo que reduce el coste de memoria del KV cache), dimensión de cabeza 64, intermediate size de 2048 y vocabulario de 32.768 tokens. Emplea RoPE con theta 500.000, un valor alto que en modelos pequeños suele buscar mejor extrapolación posicional, aunque el contexto declarado es de solo 1.024 tokens. El tokenizer es propio, con `[EOS]` en el ID 0, `[PAD]` en el ID 1 y sin token BOS configurado.

El entrenamiento se realizó sobre el dataset `PatrickBLB/2B_Arabic_english`, de composición árabe-inglesa. No se documenta el número exacto de tokens vistos, la mezcla de proporciones entre idiomas, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. La model card tampoco describe innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El autor valida la equivalencia entre pesos originales y convertidos, la equivalencia del tokenizer (20/20 casos de prueba), pases forward en inglés y árabe, logits finitos en CPU y GPU, y generación con y sin caché KV, probado con Transformers 5.24.0 sobre una Tesla T4.

## Capacidades

- Generación de texto causal en árabe e inglés, con soporte de decodificación por muestreo (temperatura, top-p) y greedy.
- Razonamiento básico y continuación de texto; el tamaño del modelo limita la profundidad de razonamiento.
- Generación de código y matemáticas: no documentada ni validada por el autor; no debe asumirse.
- Tool calling / function calling: no documentado; el modelo no declara soporte de plantillas de herramientas.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas a los dos idiomas del corpus (árabe e inglés).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Seguimiento de instrucciones: no se hacen afirmaciones de calidad al respecto.

## Casos de uso

- Experimentación académica con modelos pequeños bilingües: sirve como baseline para estudiar dinámicas de entrenamiento desde cero en árabe-inglés con un coste computacional mínimo.
- Ajuste fino supervisado (SFT) para tareas concretas: al ser un checkpoint de 125M con licencia Apache 2.0, es adecuado como punto de partida para fine-tuning en dominios específicos con datasets pequeños.
- Generación de texto asistida en árabe para prototipos: continuación de frases y borradores cortos en contextos donde la latencia y el coste importan más que la calidad.
- Pruebas de infraestructura y pipelines de despliegue: su tamaño permite validar integraciones con Transformers, gestión de KV cache y serving en CPU/GPU pequeñas antes de migrar a modelos mayores.
- Investigación sobre tokenizers bilingües: el vocabulario de 32.768 tokens y el tokenizer propio permiten estudiar cobertura léxica árabe-inglesa.
- Educación y demos interactivas: generación de texto en notebooks y entornos con recursos limitados (por ejemplo, una única GPU consumer o CPU).
- Evaluación comparativa de modelos compactos: útil como referencia de un modelo de 125M entrenado desde cero frente a alternativas destiladas o preentrenadas en corpus masivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se hacen afirmaciones de calidad ni de seguimiento de instrucciones, y que las pruebas realizadas solo establecen compatibilidad técnica.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (125,8M × 4 bytes), más el KV cache y activaciones; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- VRAM estimada en fp16/bf16: aproximadamente 0,25 GB para los pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor validó el modelo en una Tesla T4. También funciona en CPU.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (requerido por el código personalizado); no se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI, y la presencia de `custom_code` puede complicar la conversión a GGUF.
- Latencia y throughput estimados: no disponibles; con 125M de parámetros y contexto de 1.024 tokens, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| POPEYE 125M | 125,8M | 1.024 | ar, en | Apache 2.0 (segun model card) | Hugging Face, transformers + custom code |
| GPT-2 small | 124M | 1.024 | en (principalmente) | MIT | Hugging Face, ampliamente soportado |
| SmolLM-135M | 135M | 2.048 | en (principalmente) | Apache 2.0 | Hugging Face, transformers |
| Qwen2.5-0.5B | 494M | 32.768 | multilingue (incluye ar, en) | Apache 2.0 | Hugging Face, transformers, vLLM, GGUF |

La comparativa es orientativa: POPEYE se distingue por su enfoque bilingüe árabe-inglés y su entrenamiento desde cero, mientras que las alternativas cuentan con corpus mucho mayores, contextos más amplios y ecosistemas de despliegue más maduros. No hay datos de rendimiento comparativo publicados para POPEYE.

## Limitaciones y advertencias

- El autor advierte de que el texto generado puede ser incompleto, repetitivo o inexacto, dado el tamaño reducido del modelo.
- Riesgo elevado de alucinación y de incoherencia en generaciones largas; no apto para producción sin validación humana.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura lingüística restringida a árabe e inglés; no se garantiza comportamiento en otros idiomas.
- No hay benchmarks ni evaluación independiente de calidad, sesgos o toxicidad; se desconoce el comportamiento en dominios sensibles.
- El campo de licencia del repositorio figura como no disponible, aunque la model card declara Apache 2.0; conviene verificar antes de un uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar el código antes de desplegarlo.
- Sin token BOS configurado y con `add_special_tokens=False` en el ejemplo de uso; puede afectar a la calidad si se integra en pipelines que esperan BOS.
- El soporte en herramientas de serving (vLLM, llama.cpp, Ollama) no está verificado y puede requerir conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AhmedYasserEssam/popeye-125m-release
- Dataset de entrenamiento: https://huggingface.co/datasets/PatrickBLB/2B_Arabic_english
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.
