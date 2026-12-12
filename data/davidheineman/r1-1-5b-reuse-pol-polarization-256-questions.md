# davidheineman/r1-1.5b-reuse-pol-polarization-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Pol polarization — 256 questions", desarrollado por davidheineman y publicado bajo la etiqueta de investigación `science-of-rl-data`. No se trata de un modelo fundacional independiente, sino de un ajuste fino mediante PEFT sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros destilado de DeepSeek-R1 y orientado a razonamiento con etiquetas think.

El adaptador forma parte de un experimento sobre reutilización de datos en aprendizaje por refuerzo: según la model card, es un "LoRA teacher final para Pol polarization, entrenado durante 4.096 respuestas con un pool de 256 preguntas". El objetivo declarado es servir como profesor (teacher) en un pipeline de RL, no como modelo de producción general.

Su relevancia es fundamentalmente metodológica: permite reproducir y auditar experimentos sobre cómo la reutilización de un conjunto reducido de preguntas afecta a la polarización de políticas durante el entrenamiento con RL. El repositorio es muy pequeño (0,1 GB), tiene cero descargas y cero likes en el momento de la consulta, y no incluye información sobre licencia, idiomas ni datos de entrenamiento detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2 de 1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y puede combinarse con el base en fp16/bf16 o cuantizarse posteriormente |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base en safetensors |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only denso de la familia Qwen2 con 1.500 millones de parámetros, destilado por DeepSeek a partir de su modelo R1 y entrenado para producir cadenas de razonamiento delimitadas por etiquetas think. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado por la librería PEFT, de modo que solo se entrenan las matrices de bajo rango inyectadas en las capas del modelo base, lo que explica el reducido tamaño del repositorio.

Según la model card, el adaptador se entrenó con un esquema de aprendizaje por refuerzo (tag `reinforcement-learning`) sobre un pool de 256 preguntas y 4.096 respuestas, y se describe como "LoRA teacher final para Pol polarization". No se especifican el algoritmo de RL concreto, la composición del dataset, el número de tokens vistos ni si hubo etapas de SFT, DPO o RLHF adicionales. La innovación técnica del trabajo no reside en la arquitectura, sino en el protocolo experimental de reutilización de datos y su efecto sobre la polarización de la política, un tema de interés en la investigación sobre ciencia de datos para RL.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso con etiquetas think, característico de la familia R1 destilada.
- Resolución de problemas matemáticos y de lógica de complejidad media, limitada por el tamaño de 1.5B.
- Generación de código y explicaciones técnicas a nivel básico-intermedio.
- Capacidad de actuar como modelo profesor (teacher) en pipelines de RL, generando respuestas de referencia sobre el pool de 256 preguntas del experimento.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas.
- Capacidades multilingües: no documentadas.
- Visión o audio: no soportados (modelo exclusivamente de texto).

## Casos de uso

- Reproducción de experimentos de ciencia de RL: cargar el adaptador junto al modelo base con PEFT y regenerar las 4.096 respuestas del pool de 256 preguntas para comparar la polarización de la política con otras configuraciones del estudio.
- Destilación de un modelo mayor a uno menor: usar este LoRA como teacher para generar trazas de razonamiento que sirvan de datos de entrenamiento de modelos más pequeños en tareas de matemáticas y lógica.
- Auditoría de reutilización de datos: analizar cómo la repetición de un conjunto limitado de preguntas afecta a la diversidad y calidad de las respuestas generadas, midiendo deriva y colapso de modo.
- Investigación en alineación: estudiar el efecto de la polarización de políticas sobre la verbosidad y la estructura de las cadenas de razonamiento con etiquetas think.
- Prototipado de evaluación de LoRA: integrar el adaptador en un banco de pruebas con transformers y PEFT para validar flujos de carga, merge y cuantización antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo práctico y ligero (0,1 GB de adaptador más un base de 1.5B) para explicar cómo funciona un ajuste LoRA entrenado con RL sobre un modelo destilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16/bf16 para el modelo base de 1.5B más el adaptador; en cuantización de 8 bits, en torno a 2 GB; en 4 bits, alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, RTX 4090) es suficiente; para despliegue en servidor, A100 o H100 no son necesarias por el reducido tamaño.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama de entrada y portátiles con 6-8 GB de VRAM.
- Opciones de despliegue: transformers + PEFT para uso directo del adaptador; llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF; vLLM o TGI tras fusionar los pesos (merge_and_unload) y exportar el modelo completo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU consumer, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r1-1.5b-reuse-pol-polarization-256-questions (este) | 1.5B (base) + LoRA | No disponible | Adaptador LoRA de investigación | No disponible | Hugging Face (0 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en esta ficha | Modelo completo destilado | No disponible en esta ficha | Hugging Face (modelo base público) |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | Modelo completo instruct | No disponible en esta ficha | Hugging Face |

La comparación de rendimiento con alternativas no está disponible porque el autor no publica métricas. La diferencia principal frente al modelo base es la especialización del adaptador en el protocolo experimental de reutilización de datos y polarización de política, no una mejora general de capacidades.

## Limitaciones y advertencias

- No es un modelo de propósito general: está diseñado como teacher de un experimento concreto de RL y su comportamiento fuera del pool de 256 preguntas puede degradarse.
- Riesgo de sobreajuste al conjunto reducido de preguntas usado en el entrenamiento, con posible pérdida de diversidad en las respuestas.
- Riesgo de alucinación inherente a los modelos de 1.5B, especialmente en dominios factuales y matemáticas complejas.
- No se documentan sesgos conocidos, pero el modelo hereda los del base DeepSeek-R1-Distill-Qwen-1.5B.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base antes de cualquier despliegue en producción.
- Idiomas soportados no documentados; se desconoce el comportamiento multilingüe del adaptador.
- Longitud de contexto no especificada en la información proporcionada.
- Repositorio con cero descargas y sin validación comunitaria: no hay evidencia externa de calidad ni de reproducibilidad.
- Para producción sería necesario fusionar el adaptador con el modelo base y validar el resultado; el adaptador por sí solo no es desplegable de forma autónoma.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Librería PEFT: https://github.com/huggingface/peft
- Paper de DeepSeek-R1: no disponible en la información proporcionada
- Blog o demo del autor: no disponible en la información proporcionada
