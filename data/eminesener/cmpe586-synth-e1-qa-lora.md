# eminesener/cmpe586-synth-e1-qa-lora

## Resumen

`eminesener/cmpe586-synth-e1-qa-lora` es un ajuste fino mediante LoRA sobre el modelo instructivo Qwen3-4B-Instruct-2507, publicado por el usuario eminesener en el marco de un experimento de investigación del curso CMPE586 (denominado "synthetic-world"). El repositorio contiene el adaptador LoRA seleccionado o el modelo fusionado resultante del entrenamiento, en formato compatible con la librería MLX de Apple.

El objetivo declarado es el ajuste fino para tareas de pregunta-respuesta (QA) sobre un conjunto de datos sintético. Se trata de un artefacto de investigación académica, no de un modelo de propósito general listo para producción: el autor indica explícitamente que las métricas de validación no son resultados de test independientes y remite a los artefactos de entrenamiento para más detalle.

Por su naturaleza (adaptador LoRA sobre una base de 4B parámetros, entrenado con 2.100 ejemplos durante 4 épocas), su relevancia es limitada fuera del contexto del experimento. Resulta útil como ejemplo reproducible de ajuste fino con MLX y como caso de estudio de fine-tuning de QA sobre datos sintéticos, pero no dispone de benchmarks publicados ni de documentación de licencia o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507); adaptador LoRA sobre la base |
| Parametros totales | 4B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de la base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos compatibles con MLX (libreria `mlx`); safetensors no confirmado |
| Tamano del repositorio | 4,5 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Datos de entrenamiento | 2.100 ejemplos de entrenamiento, 210 de validacion, 4,0 epocas, 1.050 pasos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA (Low-Rank Adaptation) sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento se realizó con la librería MLX, orientada a ejecución en hardware Apple Silicon, y el repositorio contiene el adaptador seleccionado o la versión fusionada del modelo. No se detalla el rango del adaptador, las capas objetivo ni la configuración de optimizador en la información disponible; el autor remite a `training_config.json` y a los artefactos de entrenamiento para esos detalles.

El conjunto de datos es sintético y específico para tareas de QA: 2.100 ejemplos de entrenamiento y 210 de validación, con 4 épocas completas y 1.050 pasos de optimización. No se especifica el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO adicionales. El autor advierte que las métricas de validación no constituyen resultados de test independientes, lo que limita la interpretación de la calidad del ajuste.

## Capacidades

- Generación de texto y respuesta a preguntas (QA) sobre el dominio del dataset sintético de entrenamiento.
- Razonamiento y generación de código heredados del modelo base Qwen3-4B-Instruct-2507, en la medida en que el ajuste LoRA no los haya degradado.
- Soporte de tool calling y function calling: no confirmado para este adaptador; depende de lo que preserve la base.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking (etiquetas think): no documentado para este adaptador.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación académica sobre ajuste fino con LoRA: el repositorio sirve como referencia reproducible de un pipeline de fine-tuning con MLX sobre Qwen3-4B, con configuración y artefactos de entrenamiento publicados.
- Estudio de calidad de datos sintéticos para QA: permite analizar cómo 2.100 ejemplos sintéticos afectan al comportamiento de un modelo de 4B en tareas de pregunta-respuesta.
- Experimentación en Apple Silicon: al estar en formato MLX, se puede ejecutar y evaluar localmente en Macs con memoria unificada, sin necesidad de GPU dedicada.
- Prototipado de asistentes de QA de dominio cerrado: útil para validar la viabilidad de un asistente especializado antes de invertir en un ajuste a mayor escala.
- Comparación de estrategias de adaptación: sirve como punto de comparación frente a otros adaptadores del mismo curso o del mismo modelo base.
- Docencia y reproducción de experimentos: el par de repositorios (adaptador y modelo fusionado) facilita la replicación del entrenamiento en un entorno de clase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta métricas de validación interna (210 ejemplos) y advierte explícitamente que no son resultados de test independientes.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 4,5 GB; la inferencia en precisión completa de un modelo de 4B requiere del orden de 8-10 GB, y en cuantización de 4 bits puede reducirse a unos 2,5-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no especificadas; el formato MLX está orientado a Apple Silicon (chips M1/M2/M3/M4 con memoria unificada).
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8 GB o más si se convierte a otros formatos; para MLX, en Macs con al menos 8-16 GB de memoria unificada.
- Opciones de despliegue: MLX (librería nativa del repositorio); otras opciones como llama.cpp, Ollama, vLLM o TGI no están confirmadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eminesener/cmpe586-synth-e1-qa-lora | 4B (base) | no disponible | no disponible | Hugging Face (MLX) | Adaptador LoRA de investigación, sin benchmarks |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base instructivo, capacidades generales |
| Otros adaptadores del mismo curso (eminesener/cmpe586-*) | 4B (base) | no disponible | no disponible | Hugging Face | Variantes experimentales del mismo proyecto |

No se dispone de datos de rendimiento comparativos publicados para este adaptador.

## Limitaciones y advertencias

- Ausencia total de benchmarks independientes: no hay resultados de MMLU, HumanEval, GSM8K ni similares, lo que impide evaluar su calidad objetiva.
- Métricas de validación no independientes: el propio autor advierte que no equivalen a un test real.
- Licencia no especificada: no se puede confirmar el uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no documentados: se desconoce el soporte multilingüe real tras el ajuste.
- Riesgo de sobreajuste: 4 épocas sobre solo 2.100 ejemplos sintéticos puede provocar especialización excesiva y degradación de capacidades generales del modelo base.
- Riesgo de alucinación: inherente a los modelos de 4B y potencialmente agravado por un dataset sintético de dominio estrecho.
- Formato MLX: la portabilidad a otros entornos (CUDA, servidores x86) requiere conversión y no está garantizada.
- Artefacto de investigación: sin mantenimiento, soporte ni documentación de producción; no recomendado para uso comercial sin validación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/eminesener/cmpe586-synth-e1-qa-lora
- Repositorio complementario (adaptador): https://huggingface.co/eminesener/cmpe586-synth-e1-qa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
