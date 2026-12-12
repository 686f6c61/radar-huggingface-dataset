# davidheineman/r1-1.5b-reuse-shared-substring-counting-16-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, publicado por el usuario davidheineman bajo la etiqueta `science-of-rl-data`. No es un modelo de propósito general, sino un "teacher" final entrenado para una tarea sintética muy concreta: el conteo de subcadenas compartidas ("shared substring counting") sobre un pool de 16 preguntas, con 4.096 respuestas generadas durante el entrenamiento. Forma parte de un experimento sobre reutilización de datos en aprendizaje por refuerzo, no de un lanzamiento de modelo comercial.

El modelo base es un transformer decoder-only de 1.500 millones de parámetros derivado de Qwen2.5 y destilado a partir de DeepSeek-R1, por lo que hereda el formato de razonamiento con etiquetas think. El adaptador añade únicamente los pesos LoRA entrenados sobre esa tarea; el resto de capacidades proviene íntegramente del modelo base. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango más que con pesos completos.

Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para estudiar cómo la reutilización de un conjunto reducido de preguntas afecta al comportamiento de un modelo entrenado con RL. No está pensado para despliegue en producción ni para tareas fuera del dominio sintético para el que fue ajustado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parámetros totales | 1.500 millones (modelo base); adaptador LoRA de bajo rango |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de transformers/GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Librería | peft |
| Tamaño del repositorio | 0,1 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parámetros con atención causal estándar, destilado por DeepSeek a partir de su modelo R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la librería PEFT, de modo que solo se entrenan matrices de bajo rango inyectadas en las capas del modelo base, mientras los pesos originales permanecen congelados.

Según la model card, se trata de un "final LoRA teacher" entrenado con 4.096 respuestas sobre un pool de 16 preguntas para la tarea de conteo de subcadenas compartidas. El entrenamiento emplea aprendizaje por refuerzo (etiqueta `reinforcement-learning`) en el marco de un estudio sobre reutilización de datos (`science-of-rl-data`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO adicionales más allá del esquema de RL descrito.

## Capacidades

- Generación de texto y razonamiento paso a paso heredados del modelo base DeepSeek-R1-Distill-Qwen-1.5B, incluyendo el uso de etiquetas think.
- Resolución de la tarea sintética específica de conteo de subcadenas compartidas para la que fue entrenado el adaptador.
- Razonamiento matemático y de código básico, procedente del modelo base (no reforzado por este adaptador).
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como artefacto controlado para medir cómo 16 preguntas reutilizadas en 4.096 respuestas afectan a la generalización y al sobreajuste, comparándolo con variantes del mismo experimento.
- Reproducción de experimentos de "science of RL data": permite replicar el pipeline de entrenamiento y evaluar el comportamiento del teacher en la tarea de conteo de subcadenas.
- Estudio de dinámicas de destilación y LoRA: al ser un adaptador pequeño (0,1 GB), facilita analizar cómo el ajuste de bajo rango modifica las representaciones del modelo base en una tarea acotada.
- Generación de datos sintéticos para la tarea: el modelo puede usarse como generador de respuestas de conteo de subcadenas dentro de pipelines de aumento de datos controlados.
- Evaluación de sobreajuste a pools reducidos: útil para comparar métricas dentro del pool de 16 preguntas frente a preguntas fuera de distribución.
- Docencia y divulgación: ejemplo mínimo y reproducible de cómo se publica un adaptador PEFT con su script de carga en transformers y peft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un consumo mínimo; el modelo base de 1,5 B en FP16 requiere aproximadamente 3 GB de VRAM, y en cuantización de 8 bits o 4 bits puede bajar de 2 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 4 GB o más de VRAM en FP16, y en menos con cuantización.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card), vLLM y TGI para servir el modelo base fusionado con el adaptador, y llama.cpp/Ollama si se fusionan y convierten los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-shared-substring-counting-16-questions) | 1,5 B (base) + LoRA | No disponible | No disponible | Adaptador LoRA para tarea sintética de conteo de subcadenas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | No disponible en esta ficha | No disponible | Modelo base de razonamiento destilado, uso general |
| Qwen2.5-1.5B | 1,5 B | No disponible en esta ficha | No disponible | Modelo base generalista de la familia Qwen2.5 |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para una única tarea sintética (conteo de subcadenas compartidas) sobre un pool de 16 preguntas; su uso fuera de ese dominio no está validado y probablemente degrade el comportamiento respecto al modelo base.
- Riesgo elevado de sobreajuste al pool de entrenamiento, dado el reducido número de preguntas y las 4.096 respuestas generadas.
- La licencia no está especificada en la información disponible, por lo que no puede confirmarse el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- No se documentan idiomas soportados ni sesgos conocidos; los sesgos del modelo base (Qwen2.5 destilado) se heredan sin mitigación adicional.
- Riesgo de alucinación inherente al modelo base, especialmente en tareas de razonamiento fuera de distribución.
- No hay datos publicados de benchmarks, latencia ni throughput, lo que impide evaluar su calidad objetiva frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-shared-substring-counting-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
