# davidheineman/r1-1.5b-reuse-minimum-ratio-path-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA denominado "Data reuse — Minimum ratio path — 4 questions", desarrollado por el usuario davidheineman sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino paramétricamente eficiente (PEFT) pensado como material de investigación dentro de una línea de trabajo etiquetada como "science-of-rl-data" y "reinforcement-learning". El objetivo declarado es servir como "teacher" final de un experimento sobre reutilización de datos, entrenado durante 4.096 respuestas con un pool de cuatro preguntas.

El interés del artefacto es fundamentalmente experimental: no está pensado como un modelo de propósito general, sino como una pieza reproducible de un estudio sobre cómo afecta la reutilización de datos (data reuse) al entrenamiento con refuerzo. Al estar construido sobre DeepSeek-R1-Distill-Qwen-1.5B, hereda la arquitectura transformer decoder-only del Qwen2.5 de 1.500 millones de parámetros y el proceso de destilación de razonamiento de DeepSeek-R1.

La información publicada por el autor es mínima: no hay detalles sobre hiperparámetros, composición del dataset de las cuatro preguntas, métricas de evaluación ni condiciones de licencia. Cualquier evaluación rigurosa debe partir del modelo base y tratar este adaptador como un delta de pesos que modifica el comportamiento en un dominio muy acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5, base DeepSeek-R1-Distill-Qwen-1.5B) con adaptador LoRA |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5 soporta hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only derivado de Qwen2.5-1.5B y destilado a partir de las trayectorias de razonamiento de DeepSeek-R1. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), que congela los pesos del modelo base e inserta matrices de bajo rango entrenables, lo que reduce drásticamente el coste de entrenamiento y el tamano del artefacto (0,1 GB en el repositorio).

Segun la model card, el adaptador es un "teacher" final de la variante "Minimum ratio path", entrenado durante 4.096 respuestas con un pool de cuatro preguntas. No se especifican el rango de LoRA, la tasa de aprendizaje, el optimizador, la composicion exacta del dataset ni si se emplearon tecnicas de RL (PPO, GRPO, DPO) o simple ajuste supervisado sobre respuestas generadas. Tampoco se documenta ninguna innovacion arquitectonica adicional: las capacidades de razonamiento provienen del modelo base destilado.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base.
- Razonamiento paso a paso con etiquetas think, caracteristico de la familia DeepSeek-R1, aunque el ajuste LoRA puede alterar este comportamiento.
- Resolucion de problemas matematicos y de logica simples, limitada por el tamano de 1.500 millones de parametros.
- Generacion de codigo basico, sin garantias de calidad en tareas complejas.
- Capacidad multilingue no documentada en este adaptador; depende del modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo base no esta optimizado para ello.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de science-of-rl-data: el adaptador sirve para replicar el estudio de reutilizacion de datos sobre un pool de cuatro preguntas y comparar el efecto del "minimum ratio path" frente a otras variantes.
- Investigacion sobre destilacion y LoRA: permite analizar como un adaptador de bajo rango modifica el comportamiento de razonamiento de un modelo destilado de 1.500 millones de parametros.
- Generacion de respuestas de referencia para un conjunto acotado de preguntas: util como "teacher" para destilar conocimiento en modelos mas pequenos dentro del mismo pipeline experimental.
- Evaluacion de tecnicas de PEFT: sirve como caso de estudio para medir degradacion o mejora respecto al modelo base en tareas de razonamiento.
- Entorno docente de experimentacion: adecuado para practicas sobre carga de adaptadores con PEFT y transformers en hardware modesto.
- Pruebas de infraestructura de despliegue: su tamano reducido permite validar pipelines de inferencia (vLLM, TGI, llama.cpp con conversion) antes de escalar a modelos mayores.
- Analisis de sesgos inducidos por ajuste fino: comparar respuestas del modelo base y del adaptador sobre las cuatro preguntas del pool para estudiar cambios de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision FP16: aproximadamente 3 GB para el modelo base de 1.500 millones de parametros, mas el overhead del adaptador LoRA (inferior a 1 GB).
- En cuantizacion de 8 bits: en torno a 1,5-2 GB de VRAM.
- En cuantizacion de 4 bits (GGUF o bitsandbytes): aproximadamente 1 GB, lo que permite ejecucion en GPUs consumer de gama baja.
- GPUs recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para FP16; A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna de escritorio o portatil con 4 GB o mas.
- Opciones de despliegue: transformers con PEFT (metodo oficial documentado), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp u Ollama previa fusion del adaptador con el modelo base y conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 se espera un throughput alto por el reducido tamano, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-minimum-ratio-path-4-questions | 1,5 B (base) + LoRA | no disponible | no disponible | Hugging Face (0 descargas) | Adaptador experimental sobre DeepSeek-R1-Distill-Qwen-1.5B |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | 32.768 tokens (heredado de Qwen2.5) | MIT (modelo base) | Hugging Face, ampliamente usado | Modelo destilado de razonamiento, referencia directa |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face | Modelo instruct generalista del que deriva la arquitectura |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B | 8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de mayor tamano con mejor rendimiento en razonamiento |

La comparacion con el modelo base es la mas relevante: el adaptador no anade parametros significativos y su rendimiento depende del ajuste LoRA, del que no hay metricas publicadas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre licencia: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar la licencia del modelo base (MIT) por separado.
- Entrenado sobre un pool de solo cuatro preguntas: riesgo alto de sobreajuste y de comportamiento degradado fuera de ese dominio.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora o degradacion respecto al modelo base.
- Riesgo de alucinacion inherente a modelos de 1.500 millones de parametros, especialmente en matematicas y codigo.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Capacidad de razonamiento limitada por el tamano; no apto para tareas de agente complejas ni contextos muy largos sin validacion.
- Artefacto de investigacion con cero descargas y sin mantenimiento aparente: no recomendado como dependencia en produccion.
- Las etiquetas think del modelo base pueden verse alteradas por el ajuste LoRA; conviene validar el formato de salida antes de integrarlo.
- No se documenta el proceso de entrenamiento (RL vs SFT), lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Libreria PEFT: https://github.com/huggingface/peft
- Documentacion de transformers: https://huggingface.co/docs/transformers
