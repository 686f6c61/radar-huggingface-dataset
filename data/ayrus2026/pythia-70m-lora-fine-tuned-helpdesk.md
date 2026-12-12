# Ayrus2026/Pythia-70M-LoRA-Fine-Tuned-HelpDesk

## Resumen

Pythia-70M-LoRA-Fine-Tuned-HelpDesk es un adaptador LoRA experimental publicado por el usuario Ayrus2026 sobre el modelo base EleutherAI/pythia-70m. El objetivo declarado del autor es explorar el ajuste fino eficiente en parámetros (PEFT) aplicado a un caso de pregunta-respuesta de un helpdesk de recursos humanos, empleando un conjunto de datos propio de pares pregunta-respuesta. No se trata de un modelo nuevo, sino de un adaptador de bajo rango que modifica únicamente las proyecciones `query_key_value` de la atención del transformer original.

El proyecto tiene un carácter claramente educativo: el propio autor reconoce que las pruebas iniciales de generación muestran que el modelo todavía no responde de forma fiable a preguntas de RR. HH. y que sería necesario seguir experimentando con la selección del modelo base, la configuración de entrenamiento, la calidad del dataset y la evaluación. El adaptador se entrenó en CPU (AMD Ryzen 3 7320U con 8 GB de RAM) durante aproximadamente cuatro horas, lo que da una idea de la escala modesta del experimento.

Por su tamaño (70,5 millones de parámetros en el modelo base y apenas 49.152 parámetros entrenables en el adaptador) y por su estado de validación, este modelo debe considerarse una pieza de demostración técnica sobre LoRA y no una herramienta lista para producción. Su interés radica en documentar el flujo completo de ajuste fino local con PEFT, no en sus capacidades finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX, modelo base Pythia-70M) con adaptador LoRA |
| Parametros totales | 70.475.776 (modelo base) + 49.152 (adaptador LoRA entrenable) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens durante el entrenamiento (longitud máxima de secuencia); contexto nativo del modelo base no disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 4 |
| Alpha LoRA | 8 |
| Dropout LoRA | 0,05 |
| Modulo objetivo | `query_key_value` |
| Framework de entrenamiento | PyTorch con Transformers, PEFT y Datasets |

## Arquitectura y entrenamiento

El adaptador se aplica sobre EleutherAI/pythia-70m, un transformer decoder-only de la familia Pythia (arquitectura GPT-NeoX) con 70 millones de parámetros. La intervención LoRA se limita al módulo `query_key_value`, es decir, a las proyecciones de query, key y value de la atención, con rango 4, alpha 8 y dropout 0,05. Esto da un total de 49.152 parámetros entrenables, una fracción ínfima del modelo base, lo que ejemplifica el ahorro de memoria y cómputo característico de PEFT.

El entrenamiento se realizó sobre un dataset propio de 96 ejemplos de entrenamiento y 12 de validación, durante 10 épocas, con tasa de aprendizaje 0,0005 y longitud máxima de secuencia de 256 tokens, en CPU. Los resultados reportados son una pérdida de entrenamiento de 3,023 y una pérdida de validación de 2,919 tras aproximadamente cuatro horas de cómputo. No se menciona el uso de RLHF, DPO ni ninguna técnica de alineación adicional; tampoco se detalla la composición del dataset ni el número de tokens vistos durante el entrenamiento. No se describe ninguna innovación arquitectónica más allá de la propia adaptación LoRA.

## Capacidades

- Generación de texto causal: el adaptador hereda la capacidad de modelado de lenguaje del Pythia-70M base, orientada a continuación de texto.
- Ajuste específico (experimental) para pregunta-respuesta de helpdesk de RR. HH., aunque el autor indica que la calidad es insuficiente para uso real.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; no se especifican idiomas.
- No es un modelo instruction-tuned según la propia model card.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Estudio académico de LoRA: el adaptador sirve como ejemplo reproducible de ajuste fino con PEFT sobre un modelo pequeño, útil para cursos y tutoriales sobre entrenamiento local en CPU.
- Prototipado de pipelines de PEFT: permite practicar la carga de adaptadores con `PeftModel.from_pretrained` y la integración con Transformers antes de escalar a modelos mayores.
- Experimentación con datasets de dominio: sirve para probar la metodología de construir un dataset de pares pregunta-respuesta de RR. HH. y medir su efecto en un modelo de 70M, aunque los resultados actuales no sean fiables.
- Reproducción de experimentos en hardware modesto: al entrenarse en una CPU de gama baja, es un caso de referencia para quienes no disponen de GPU y quieren entender los límites del ajuste fino a pequeña escala.
- Base para comparativas de hyperparámetros: el adaptador puede usarse como punto de partida para variar rango, alpha o módulos objetivo y observar el impacto en la pérdida.
- Docencia sobre limitaciones de modelos pequeños: resulta útil para ilustrar por qué un modelo de 70M no es adecuado para tareas de conocimiento factual específico, como políticas internas de empresa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida de entrenamiento | 3,023 |
| Pérdida de validación | 2,919 |
| Duración del entrenamiento | ~4 horas (CPU) |
| Ejemplos de entrenamiento | 96 |
| Ejemplos de validación | 12 |
| Épocas | 10 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo base (70M de parámetros) y el adaptador (49.152 parámetros), la inferencia en FP32 requeriría del orden de 0,3 GB, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en CPU (AMD Ryzen 3 7320U, 8 GB de RAM), lo que sugiere que la inferencia es viable en hardware muy modesto.
- Cabe en GPU de consumo: previsiblemente sí, en cualquier GPU de consumo moderna, aunque no se aportan datos concretos de compatibilidad.
- Opciones de despliegue: Transformers y PEFT son las librerías documentadas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pythia-70M-LoRA-Fine-Tuned-HelpDesk | 70,5M base + 49.152 adaptador | 256 tokens (entrenamiento) | No disponible | Hugging Face | Adaptador experimental, no validado |
| EleutherAI/pythia-70m (base) | 70M | No disponible en la información proporcionada | No disponible | Hugging Face | Modelo base sin ajuste |
| Otros adaptadores LoRA sobre Pythia-70M | Variable | Variable | Variable | Hugging Face | No se dispone de comparación concreta en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo no responde de forma fiable a preguntas de RR. HH. y que no es apto para decisiones de producción ni como fuente fiable de políticas de empresa.
- Modelo base muy pequeño (70M de parámetros) con conocimiento factual limitado y alta propensión a generar respuestas inexactas o irrelevantes.
- No es instruction-tuned, por lo que no sigue instrucciones de forma consistente.
- Dataset de entrenamiento muy reducido (96 ejemplos), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- No se documentan sesgos conocidos, pero al derivar de Pythia-70M hereda los sesgos del corpus de entrenamiento del modelo base, no detallados aquí.
- Licencia no especificada, lo que impide confirmar si se permite el uso comercial; debe verificarse antes de cualquier uso en producción.
- Idiomas soportados no documentados.
- Longitud de contexto de entrenamiento limitada a 256 tokens.
- Riesgo de alucinación elevado en preguntas factuales sobre políticas internas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ayrus2026/Pythia-70M-LoRA-Fine-Tuned-HelpDesk
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m
- Repositorio del proyecto en GitHub: https://github.com/SURYA27104/Pythia-70M-LoRA-Fine-Tuned
