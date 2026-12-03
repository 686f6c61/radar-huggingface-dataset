# itslenoid/llama3.2-3b-ninjutsu-fused

## Resumen

`llama3.2-3b-ninjutsu-fused` es un ajuste fino (fine-tune) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario itslenoid en Hugging Face. El modelo parte de la versión ya cuantizada a 4 bits de `mlx-community/Llama-3.2-3B-Instruct-4bit` y se ha especializado, mediante LoRA fusionado, en ofrecer instrucción directa y estructurada sobre adquisición de habilidades motrices, con un enfoque pedagógico inspirado en los principios de entrenamiento del texto *Modern Applications of Ninjutsu*.

La propuesta del autor es eliminar el "relleno conversacional" y las advertencias genéricas típicas de los modelos instructivos, sustituyéndolas por respuestas autoritarias, concisas y orientadas a la práctica deliberada: diagnóstico de errores mecánicos, descomposición de habilidades en subdestrezas y diseño de sesiones de entrenamiento progresivas. El modelo mantiene la arquitectura transformer de Llama 3.2 3B con 3.212.749.824 parámetros totales y una ventana de contexto de 128.000 tokens (heredada del modelo base).

Es relevante por dos motivos: primero, demuestra un flujo de trabajo completo de ajuste fino nativo en Apple Silicon con MLX, incluyendo fusión de pesos LoRA en precisión 4 bits y evaluación con la herramienta `llm-goalie`; segundo, ilustra una tendencia de modelos de nicho ultraligeros (1,8 GB) que caben en cualquier Mac moderno y se distribuyen listos para ejecutar sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 (licencia comunitaria de Meta) |
| Formato de pesos | safetensors (MLX), 4 bits; tamano del repo 1,8 GB |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE. Sobre esa base cuantizada a 4 bits (group size 64) se aplicó un ajuste fino con LoRA de rango 8 y escala 20,0, entrenando 16 de las 28 capas del modelo. El entrenamiento se realizó de forma nativa en Apple Silicon con MLX, con optimizador AdamW, learning rate de 5e-5 y un total de 100 iteraciones con parada temprana en el paso 75. Tras el ajuste, los pesos LoRA se fusionaron en el modelo base cuantizado para producir un artefacto autónomo listo para inferencia.

El autor reporta que el mejor valor de pérdida de validación fue 2,540 en el paso 50, y que la perplejidad del modelo pasó de 19,05 a 12,68, lo que supone una mejora relativa de aproximadamente el 33 %. El proceso se gestionó con `llm-goalie`, una herramienta de ajuste fino defensivo y evaluación para Apple Silicon que ejecuta barridos automáticos de hiperparámetros con parada temprana activa, pruebas de olvido catastrófico y puertas de control basadas en reglas. No se especifica el volumen ni la composición exacta del dataset de entrenamiento más allá de su temática (pedagogía de adquisición de habilidades y artes marciales).

## Capacidades

- Generación de texto conversacional en inglés con tono directo y sin matices excesivos.
- Diseño de sesiones de práctica deliberada con estructura temporal y objetivos concretos.
- Descomposición de habilidades motrices complejas en subdestrezas y restricciones progresivas.
- Diagnóstico de errores mecánicos y perceptivos en la ejecución de movimientos.
- Diseño de ejercicios de sobrecarga progresiva y restricciones para entrenamiento bajo presión.
- Estructuración de planes de adquisición de nuevos patrones motores evitando la consolidación de malos hábitos.
- Respuestas concisas orientadas a la acción, con menor tendencia a las advertencias y descargos de responsabilidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- **Entrenamiento de artes marciales y deportes de contacto**: el modelo puede desglosar una técnica (por ejemplo, el impulso de cadera en golpes rotacionales) en una sesión de 15 minutos con pasos concretos y criterios de corrección, gracias a su ajuste específico en pedagogía de habilidades motrices.
- **Diagnóstico de errores técnicos**: un practicante puede describir un problema ("pierdo el equilibrio al cambiar de dirección en terreno irregular") y obtener un análisis de causa raíz con ajustes mecánicos y perceptivos, en lugar de consejos genéricos de forma.
- **Diseño de planes de práctica deliberada**: entrenadores pueden generar progresiones de tres etapas con restricciones crecientes para preparar a un alumno ante situaciones de alta presión, como el sparring.
- **Adquisición de nuevos patrones motores**: usuarios que aprenden una habilidad desde cero (danza, escalada, tiro con arco) pueden solicitar una secuencia de aprendizaje que evite la consolidación de vicios posturales.
- **Asistente de estudio para educadores físicos**: sirve como herramienta de consulta rápida para estructurar sesiones y justificar decisiones pedagógicas con un enfoque de práctica deliberada.
- **Prototipado de tutores conversacionales de nicho**: desarrolladores que quieran experimentar con asistentes especializados en dominios concretos pueden usar este modelo como referencia de ajuste fino ligero (LoRA rango 8, 16 capas) ejecutable en un Mac.
- **Evaluación de pipelines MLX en local**: sirve como caso de prueba para validar flujos de fusión de LoRA en 4 bits y despliegue con `mlx-lm` en Apple Silicon antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (modelo base) | 19,05 |
| Perplejidad (modelo ajustado) | 12,68 |
| Mejora relativa de perplejidad | ~33 % |
| Mejor pérdida de validación | 2,540 (paso 50) |
| Iteraciones de entrenamiento | 100 (parada temprana en el paso 75) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM/unificada estimada**: el repositorio pesa 1,8 GB en cuantización 4 bits; la inferencia requiere aproximadamente 2-3 GB de memoria unificada, incluyendo overhead de contexto y tokenizador.
- **GPU recomendadas**: Apple Silicon (series M1, M2, M3, M4) con al menos 8 GB de memoria unificada. El modelo está diseñado exclusivamente para MLX, por lo que no se distribuye en formato compatible con CUDA de forma nativa (existe una variante PEFT separada para PyTorch).
- **Cabe en GPU de consumo**: sí, en cualquier Mac con 8 GB o más de memoria unificada; también cabría en GPUs NVIDIA de consumo mediante la variante PEFT, aunque no es el formato principal publicado.
- **Opciones de despliegue**: `mlx-lm` (CLI y Python), ecosistema MLX en general; la variante PEFT permite su uso con Hugging Face Transformers y PEFT en Linux/CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| llama3.2-3b-ninjutsu-fused | 3.212.749.824 | 128.000 | MLX 4 bits (1,8 GB) | Llama 3.2 | Coaching de adquisición de habilidades |
| Llama-3.2-3B-Instruct (Meta) | 3.212.749.824 | 128.000 | safetensors (FP16/BF16) | Llama 3.2 | Asistente general |
| mlx-community/Llama-3.2-3B-Instruct-4bit | 3.212.749.824 | 128.000 | MLX 4 bits | Llama 3.2 | Asistente general optimizado para Apple Silicon |
| itslenoid/llama3.2-3b-ninjutsu-peft | 3.212.749.824 (base) + adaptador | 128.000 | PEFT (~27,8 MB) | Llama 3.2 | Mismo ajuste, para PyTorch/CUDA |

La comparación con modelos de otros autores especializados en coaching no está disponible en la información proporcionada. Respecto a su modelo base, la diferencia principal es el ajuste de comportamiento (tono directo, estructura pedagógica) a costa de una posible pérdida de generalidad y de capacidades multilingües.

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara soporte de inglés; su uso en castellano u otros idiomas no está garantizado y probablemente degrade la calidad.
- **Especialización estrecha**: el ajuste fino se orienta a coaching de habilidades motrices; su rendimiento en tareas generales (código, matemáticas, razonamiento abstracto) puede ser inferior al del Llama 3.2 3B Instruct original.
- **Riesgo de alucinación**: como todo modelo de 3B parámetros, puede generar afirmaciones plausibles pero incorrectas sobre anatomía, técnica deportiva o seguridad física; las recomendaciones de entrenamiento deben validarse con profesionales.
- **Sesgos**: no se documentan evaluaciones de sesgo; el corpus de entrenamiento temático y en inglés puede introducir sesgos culturales y de dominio.
- **Licencia Llama 3.2**: el uso comercial está sujeto a la licencia comunitaria de Meta, que incluye restricciones (por ejemplo, para entidades con más de 700 millones de usuarios mensuales) y obligaciones de atribución.
- **Ecosistema limitado**: el formato principal es MLX, lo que restringe el despliegue a Apple Silicon salvo que se use la variante PEFT.
- **Volumen de entrenamiento reducido**: 100 iteraciones con parada temprana en el paso 75 y un dataset no documentado en tamaño; el ajuste es ligero y puede no generalizar bien fuera de los estilos de prompt recomendados.
- **Advertencia de seguridad física**: las respuestas sobre artes marciales o entrenamiento físico pueden conllevar riesgo de lesión si se aplican sin supervisión; el modelo no sustituye a un entrenador cualificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused
- Adaptador LoRA MLX: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu
- Adaptador PEFT/PyTorch: https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft
- Demo interactiva (Gradio/ZeroGPU): https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo
- Modelo base: https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct-4bit
- Modelo original de Meta: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE
- MLX: https://github.com/ml-explore/mlx
- Ejemplos MLX para LLMs: https://github.com/ml-explore/mlx-examples/tree/main/llms
- Herramienta de ajuste y evaluación llm-goalie: https://github.com/project-kingmaker/llm-goalie
