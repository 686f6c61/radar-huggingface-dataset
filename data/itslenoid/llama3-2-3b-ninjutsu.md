# itslenoid/llama3.2-3b-ninjutsu

## Resumen

llama3.2-3b-ninjutsu es un adaptador LoRA de bajo rango entrenado sobre Llama 3.2 3B Instruct en su variante cuantizada a 4 bits para Apple Silicon (mlx-community/Llama-3.2-3B-Instruct-4bit). Lo desarrolla el usuario itslenoid y su propósito es especializar el modelo base en coaching directo y accionable para la adquisición de habilidades motoras, con un enfoque temático inspirado en artes marciales y ninjutsu. El adaptador pesa aproximadamente 27,8 MB y se distribuye en formato MLX, lo que lo hace extremadamente ligero frente a los pesos completos del modelo base.

El problema que aborda es el tono genérico y lleno de matices y advertencias que los modelos instruct generalistas suelen emplear ante preguntas de entrenamiento físico o pedagógico. Este fine-tune busca respuestas autoritarias, concisas y estructuradas en pasos, con diagnóstico de errores mecánicos y progresión pedagógica. Es relevante para quienes experimentan con fine-tuning local en Mac y quieren un ejemplo de adaptador pequeño, reproducible y con evaluación de pérdida de validación documentada.

Técnicamente se apoya en la arquitectura Llama 3.2 de 3B parámetros, con un adaptador LoRA de rango 8 y escala 20 aplicado sobre 16 de las 28 capas. El entrenamiento se realizó con MLX LoRA, con una longitud máxima de secuencia de 1024 tokens y 100 iteraciones con parada temprana en el paso 75. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA |
| Parametros totales | 3B en el modelo base; adaptador LoRA de ~27,8 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento; contexto nativo del base no especificado en la informacion disponible |
| Tipos de cuantizacion | Base en 4 bits (MLX); adaptador en precision de entrenamiento MLX; version fusionada 4-bit (~1,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 (license: llama3.2) |
| Formato de pesos | MLX (adaptador LoRA); existe variante PEFT/PyTorch y variante fusionada MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Llama 3.2 3B Instruct, un transformer decoder-only de Meta. El adaptador tiene rango 8, escala 20, dropout 0.0 y se aplica sobre 16 de las 28 capas del modelo base. El entrenamiento se hizo con MLX LoRA en Apple Silicon, con optimizador AdamW, learning rate 5e-5 y longitud máxima de secuencia de 1024 tokens. Se ejecutaron 100 iteraciones con parada temprana en el paso 75; la mejor pérdida de validación fue 2.540 en el paso 50, y la perplejidad bajó de 19,05 a 12,68 (mejora relativa de aproximadamente el 33 %).

El corpus de entrenamiento se describe como destilado de la obra "Modern Applications of Ninjutsu", orientado a pedagogía de adquisición de habilidades y coaching de práctica deliberada. No se detalla el número de tokens ni la composición exacta del dataset. Tampoco se documenta el uso de RLHF o DPO. La model card menciona una evaluación defensiva con la herramienta llm-goalie, aunque no se aportan métricas de benchmarks estándar.

## Capacidades

- Generación de texto en inglés con tono directo, autoritario y sin matices evasivos.
- Coaching de práctica deliberada: desglose de sesiones, sub-habilidades y restricciones progresivas.
- Diagnóstico de errores mecánicos y perceptivos en movimientos físicos.
- Diseño de drills de sobrecarga progresiva y escenarios de sparring de alta presión.
- Estructuración de planes de adquisición de nuevos patrones motores.
- Respuestas concisas orientadas a la ejecución, sin advertencias ni relleno conversacional.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documenta visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Coaching deportivo personalizado: el modelo genera planes de práctica deliberada de 15 minutos con pasos concretos, útil para entrenadores que necesitan instrucciones accionables sin rodeos.
- Diagnóstico técnico en artes marciales: ante una descripción de pérdida de equilibrio o error de mecánica, el adaptador identifica la causa raíz y propone correcciones, gracias al entrenamiento específico en diagnóstico de errores.
- Diseño de progresiones pedagógicas: permite construir drills en tres etapas con restricciones crecientes para entrenar bajo presión, adecuado para planificadores de sesiones.
- Formación de instructores: sirve como asistente para redactar material didáctico sobre adquisición de habilidades motoras con lenguaje técnico y directo.
- Prototipado de asistentes especializados en Mac: al ser un adaptador de 27,8 MB, se puede cargar junto al base en 4 bits en un portátil Apple Silicon para experimentar con asistentes de nicho sin infraestructura GPU.
- Evaluación de pipelines de fine-tuning: útil como caso de estudio reproducible de MLX LoRA con métricas de perplejidad y pérdida de validación documentadas, para quienes investigan adaptadores de bajo rango.
- Demostraciones interactivas: la versión desplegada en un Space con Gradio y ZeroGPU permite probar el comportamiento del adaptador en navegador sin instalación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los únicos datos de rendimiento documentados son métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perplejidad inicial | 19,05 |
| Perplejidad final | 12,68 (mejora relativa ~33 %) |
| Mejor perdida de validacion | 2,540 (paso 50) |
| Iteraciones | 100 (parada temprana en 75) |

## Requisitos de hardware

- VRAM estimada: el adaptador requiere el modelo base en 4 bits, aproximadamente 1,8 GB de pesos; la inferencia completa en MLX 4-bit cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. Para la variante PEFT/PyTorch se requiere GPU CUDA, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; en el ecosistema NVIDIA no se documenta una configuración concreta, pero un modelo de 3B en 4 bits es apto para GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: mlx-lm (CLI y Python), fusión local con mlx_lm.fuse, repositorio fusionado listo para usar, adaptador PEFT para Transformers, y demo en Gradio con ZeroGPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| llama3.2-3b-ninjutsu | 3B (base) + LoRA rango 8 | 1024 en entrenamiento | Coaching de habilidades motoras | Llama 3.2 | MLX, PEFT |
| Llama-3.2-3B-Instruct (base) | 3B | contexto nativo del base | Instrucciones generales | Llama 3.2 | safetensors, GGUF, MLX |
| llama3.2-3b-ninjutsu-fused | 3B | 1024 en entrenamiento | Igual, empaquetado autonomo | Llama 3.2 | MLX 4-bit (~1,8 GB) |
| llama3.2-3b-ninjutsu-peft | 3B + LoRA | 1024 en entrenamiento | Igual, para PyTorch/CUDA | Llama 3.2 | PEFT |

Las tres variantes del proyecto comparten pesos y comportamiento; la diferencia es el formato de distribución. Frente al base, el adaptador gana especialización temática a costa de generalidad y de un contexto de entrenamiento limitado a 1024 tokens.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- La ventana de entrenamiento es de 1024 tokens, muy inferior al contexto nativo del base; conversaciones largas pueden degradar la calidad.
- El corpus se destila de una única obra sobre ninjutsu, lo que puede introducir sesgos temáticos y vocabulario específico poco transferible a otros dominios.
- Riesgo de alucinación en recomendaciones físicas: el modelo puede generar instrucciones de entrenamiento plausibles pero incorrectas o inseguras, sin base en evidencia deportiva.
- El tono "sin matices" y autoritario puede ser inadecuado para contextos donde se requieren advertencias de seguridad o derivación a profesionales.
- Solo 100 iteraciones con parada temprana en 75 y una pérdida de validación de 2,540; el ajuste es ligero y puede no generalizar más allá de los estilos de prompt recomendados.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de Meta, incluida la política de uso aceptable y los requisitos de atribución.
- No hay benchmarks estandar publicados, por lo que la calidad relativa frente a otros modelos no está cuantificada.
- El adaptador depende del modelo base en 4 bits de mlx-community; aplicar el adaptador sobre otros pesos puede producir resultados incorrectos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu
- Version fusionada MLX 4-bit: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused
- Adaptador PEFT/PyTorch: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft
- Demo interactiva (Gradio/ZeroGPU): https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo
- Modelo base: https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct-4bit
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE
- MLX: https://github.com/ml-explore/mlx
- Ejemplos MLX LLMs: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Herramienta llm-goalie: https://github.com/project-kingmaker/llm-goalie
