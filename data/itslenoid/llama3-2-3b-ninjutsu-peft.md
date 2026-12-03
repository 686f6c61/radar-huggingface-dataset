# itslenoid/llama3.2-3b-ninjutsu-peft

## Resumen

`itslenoid/llama3.2-3b-ninjutsu-peft` es un adaptador LoRA (PEFT) de bajo rango entrenado sobre `meta-llama/Llama-3.2-3B-Instruct`. Lo desarrolla el usuario de Hugging Face `itslenoid` y su propósito es especializar el modelo base como entrenador de adquisición de habilidades, con un enfoque declarado de "coaching" directo y accionable, destilado de los principios del texto *Modern Applications of Ninjutsu*. El adaptador pesa aproximadamente 27,8 MB, lo que refleja que se distribuye únicamente el delta de pesos y no el modelo completo.

El problema que aborda es el tono genérico, las advertencias excesivas y el relleno conversacional que suelen producir los modelos instructivos ante preguntas de entrenamiento físico o pedagógico. El autor afirma que este fine-tune responde con instrucciones paso a paso, andamiaje progresivo de subhabilidades, diagnóstico de errores mecánicos y un tono autoritativo sin matices defensivos. Es relevante ahora por su carácter de ejemplo reproducible de fine-tuning defensivo y pedagógico sobre un modelo pequeño, con un pipeline de evaluación propio (`llm-goalie`) y varias distribuciones del mismo adaptador en formatos PyTorch y MLX.

La arquitectura subyacente es la del Llama 3.2 3B Instruct de Meta (transformer denso, 3.000 millones de parámetros), y el adaptador añade módulos LoRA de rango 8 sobre 16 de las 28 capas. El modelo está pensado exclusivamente para inglés y hereda la licencia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de ~27,8 MB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (bf16); existe una variante fused en MLX 4-bit (~1,8 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT); variante MLX 4-bit en el repo fused |
| Libreria | peft |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Rango LoRA | 8 |
| Escala LoRA | 20,0 |
| Capas ajustadas | 16 de 28 (capas 12 a 27) |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Dropout | 0,0 |
| Mejor perdida de validacion | 2,540 |
| Perplejidad | 19,05 → 12,68 (~33 % de mejora relativa) |
| Descargas | 64 |
| Likes | 1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer denso Llama 3.2 3B Instruct mediante LoRA de rango 8 y escala 20,0, con dropout 0,0. Los módulos objetivo cubren las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las del bloque feed-forward (`gate_proj`, `up_proj`, `down_proj`), lo que supone ajustar 16 de las 28 capas del modelo base (de la 12 a la 27). No se modifican los pesos originales: la inferencia requiere cargar el modelo base y adjuntar el adaptador con `PeftModel.from_pretrained`.

El entrenamiento se realizó con `llm-goalie`, un motor de fine-tuning y evaluación defensiva para Apple Silicon que ejecuta barridos automáticos de hiperparámetros con parada temprana activa. La model card no detalla el volumen de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; el material de referencia declarado es el texto *Modern Applications of Ninjutsu*. El resultado medido es una pérdida de validación de 2,540 y una reducción de perplejidad de 19,05 a 12,68, aproximadamente un 33 % de mejora relativa respecto al punto de partida.

## Capacidades

- Generación de texto instructivo en inglés con tono directo y sin matices defensivos.
- Coaching estructurado de adquisición de habilidades: descomposición de movimientos en subhabilidades y restricciones progresivas.
- Diagnóstico de causa raíz de errores mecánicos y perceptivos en la ejecución de técnicas.
- Diseño de sesiones de práctica deliberada con duración y objetivos concretos.
- Diseño de ejercicios de sobrecarga progresiva en tres etapas y de escenarios de sparring de alta presión.
- Estructuración de planes de aprendizaje de nuevos patrones motores sin consolidar malos hábitos.
- Soporte de plantilla de chat (`apply_chat_template`) con mensaje de sistema para fijar el rol de entrenador.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso con agentes, visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Planificación de sesiones de práctica deliberada: el modelo genera desgloses de 15 minutos con objetivos motores concretos, aprovechando su entrenamiento específico en andamiaje pedagógico.
- Diagnóstico técnico en artes marciales y deportes de contacto: ante una descripción de pérdida de equilibrio o de mala mecánica, produce un análisis de causa raíz en lugar de repetir consejos genéricos de forma.
- Diseño de drills con restricciones progresivas: útil para entrenadores que necesitan escalar la dificultad de un ejercicio en etapas medibles.
- Programas de aprendizaje motor para principiantes: estructura la adquisición de un patrón nuevo en fases que evitan la consolidación de vicios posturales.
- Asistente de preparación de sparring: genera escenarios de presión creciente y criterios de evaluación para cada ronda.
- Prototipado de asistentes de coaching verticales: sirve como base para demostrar cómo un adaptador LoRA de menos de 30 MB cambia el registro conversacional de un modelo de 3B sin reentrenar el modelo completo.
- Evaluación de pipelines de fine-tuning: al publicar métricas de perplejidad y pérdida de validación junto con el motor `llm-goalie`, es un caso reproducible para comparar estrategias de ajuste en hardware Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de evaluación son los del entrenamiento:

| Metrica | Valor |
|---|---|
| Mejor perdida de validacion | 2,540 |
| Perplejidad inicial | 19,05 |
| Perplejidad final | 12,68 |
| Mejora relativa de perplejidad | ~33 % |

## Requisitos de hardware

- El adaptador PyTorch requiere cargar el modelo base Llama 3.2 3B Instruct, que en bf16 ocupa aproximadamente 6 GB de VRAM, más el adaptador de ~27,8 MB.
- En cuantización de 4 bits, el modelo base se sitúa en torno a 2 GB, lo que permite ejecución en GPUs de consumo con 4-6 GB de VRAM.
- La variante fused en MLX 4-bit (~1,8 GB) está pensada para Apple Silicon (M1/M2/M3/M4) mediante `mlx-lm`.
- GPUs recomendadas: cualquier GPU con al menos 6 GB de VRAM para bf16 (RTX 3060, RTX 4060, RTX 4090, A100, H100); para 4 bits basta una GPU de gama media.
- Opciones de despliegue: Hugging Face Transformers con PEFT, `mlx-lm` en Apple Silicon y demo Gradio en ZeroGPU. El soporte de vLLM, llama.cpp, Ollama o TGI no se documenta en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| itslenoid/llama3.2-3b-ninjutsu-peft | 3B (base) + LoRA r=8 | No disponible | PEFT safetensors | llama3.2 | Coaching de adquisición de habilidades |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible | safetensors | llama3.2 | Instructivo general |
| itslenoid/llama3.2-3b-ninjutsu-fused | 3B | No disponible | MLX 4-bit (~1,8 GB) | llama3.2 | Misma especialización, standalone en Apple Silicon |
| itslenoid/llama3.2-3b-ninjutsu | 3B | No disponible | MLX LoRA (~27,8 MB) | llama3.2 | Misma especialización, adaptador nativo MLX |

La comparación con alternativas de otros autores no está disponible en la información proporcionada. Las tres variantes del mismo autor comparten la especialización y difieren únicamente en el formato de distribución y la plataforma objetivo.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado exclusivamente para inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Dominio estrecho: la especialización en coaching de habilidades y artes marciales puede degradar respuestas en tareas generales respecto al modelo base.
- Riesgo de alucinación: el tono autoritativo y la ausencia deliberada de matices defensivos pueden producir afirmaciones técnicas incorrectas presentadas con seguridad; requiere revisión por un entrenador cualificado.
- Sesgos: no se documenta ninguna evaluación de sesgos; el material de origen (*Modern Applications of Ninjutsu*) condiciona el marco conceptual de las respuestas.
- Seguridad física: las recomendaciones de entrenamiento físico o de artes marciales pueden implicar riesgo de lesión si se aplican sin supervisión profesional.
- Licencia: hereda la licencia Llama 3.2, que impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Escala: con 3.000 millones de parámetros, la capacidad de razonamiento complejo y de contexto largo es limitada frente a modelos mayores.
- Madurez: 64 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia del modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE
- Variante fused MLX 4-bit: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused
- Adaptador MLX LoRA: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu
- Demo Gradio: https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo
- Motor de entrenamiento y evaluación `llm-goalie`: https://github.com/project-kingmaker/llm-goalie
- Librería PEFT: https://github.com/huggingface/peft
