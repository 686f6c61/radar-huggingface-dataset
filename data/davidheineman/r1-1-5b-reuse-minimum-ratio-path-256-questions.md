# davidheineman/r1-1.5b-reuse-minimum-ratio-path-256-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de 1.500 millones de parametros destilado de DeepSeek-R1 sobre la arquitectura Qwen2.5. El adaptador ha sido entrenado por el usuario davidheineman dentro de una linea de investigacion etiquetada como "science-of-rl-data", cuyo objetivo es estudiar el efecto de la reutilizacion de datos en el aprendizaje por refuerzo. El nombre del artefacto indica una configuracion concreta: ruta de ratio minimo ("minimum ratio path"), un pool de 256 preguntas y 4.096 respuestas generadas durante el entrenamiento.

No se trata de un modelo de proposito general, sino de un artefacto experimental de investigacion: un "teacher" LoRA final que probablemente se emplea para destilar o comparar politicas en estudios sobre reciclado de datos de RL. Su relevancia es, por tanto, metodologica: permite reproducir o auditar un experimento concreto sobre eficiencia en el uso de datos de refuerzo, no desplegar un asistente listo para produccion.

La informacion publicada es muy escasa: no hay licencia declarada, ni idiomas, ni resultados de benchmarks, ni detalles sobre hiperparametros, dataset o regimen de entrenamiento mas alla de los datos del nombre y la model card. Cualquier evaluacion de capacidades debe hacerse contra el modelo base, ya que el adaptador modifica el comportamiento de forma no documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5 (modelo base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un numero no disponible de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en este repositorio; el modelo base DeepSeek-R1-Distill-Qwen-1.5B soporta 32.768 tokens segun su model card original |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizacion a 8 y 4 bits (GPTQ, AWQ, GGUF) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parametros, destilado por DeepSeek a partir de trayectorias de razonamiento de DeepSeek-R1. El modelo base emplea atencion causal estandar, RoPE y una cabeza LM convencional; no incorpora mecanismos MoE ni atencion lineal. El adaptador LoRA congela los pesos del base e inserta matrices de bajo rango en las proyecciones de atencion, cuyo rango y modulos exactos no se documentan en la model card.

Segun la descripcion, el entrenamiento consistio en 4.096 respuestas generadas sobre un pool de 256 preguntas, siguiendo una "ruta de ratio minimo". Esto sugiere un regimen de aprendizaje por refuerzo con reutilizacion controlada de datos: cada pregunta se reutiliza un numero variable de veces y la politica se entrena con una seleccion basada en ratios. No se especifican el algoritmo de RL (PPO, GRPO, DPO u otro), la funcion de recompensa, la tasa de aprendizaje, el rango LoRA ni la composicion del dataset. Tampoco se indica si hubo fases de SFT previas o posteriores.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento paso a paso con etiquetas think, ya que el base fue destilado de DeepSeek-R1 y conserva ese formato.
- Resolucion de problemas matematicos y de logica de complejidad media, limitada por el tamano de 1.5B.
- Generacion de codigo basico en lenguajes populares, con calidad inferior a modelos mayores.
- Soporte de tool calling y function calling: no documentado en este adaptador; el base Qwen2.5 lo soporta parcialmente, pero el ajuste LoRA puede alterarlo.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no documentadas; el base tiene cobertura multilingue amplia, pero el adaptador puede degradarla.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Reproduccion de experimentos de science-of-rl-data: cargar el adaptador con PEFT sobre el base para replicar la configuracion "minimum ratio path" con 256 preguntas y comparar curvas de aprendizaje frente a otras rutas de reutilizacion.
- Analisis de reutilizacion de datos en RL: usar el adaptador como teacher para estudiar como afecta el reciclado de respuestas a la diversidad y calidad de las politicas destiladas.
- Destilacion de politicas: emplear este LoRA como profesor en un pipeline de destilacion hacia modelos mas pequenos o hacia el propio base, midiendo la transferencia de comportamiento.
- Auditoria de adaptadores: inspeccionar los pesos LoRA para analizar que modulos y rangos se activan tras el entrenamiento con RL sobre un pool reducido de preguntas.
- Investigacion sobre sobreajuste en RL: comparar las respuestas del adaptador con las del base sobre las 256 preguntas del pool para detectar memorizacion o colapso de diversidad.
- Evaluacion de robustez en razonamiento: someter al adaptador a problemas matematicos y logicos fuera del pool de entrenamiento para medir generalizacion, dado el reducido tamano del conjunto de preguntas.
- Prototipado educativo: usar el adaptador como ejemplo didactico de como se estructura un repositorio PEFT con metadatos de experimento de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en fp16: en torno a 3 GB de pesos mas overhead de activaciones y cache KV; con el adaptador LoRA el incremento es minimo (decenas de MB).
- En cuantizacion de 8 bits: aproximadamente 1,6-2 GB de VRAM; en 4 bits: en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A10, L4, A100 o H100 ofrecen amplio margen y permiten mayor throughput.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6-8 GB de VRAM, incluso en cuantizacion de 4 bits en GPUs con 4 GB.
- Opciones de despliegue: transformers + peft para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA dinamicos; llama.cpp y Ollama requieren fusionar previamente el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles para este adaptador; en el base de 1.5B se esperan decenas de tokens por segundo en GPU consumer y cientos en A100 con vLLM, pero no hay mediciones publicadas para esta configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidheineman/r1-1.5b-reuse-minimum-ratio-path-256-questions | 1.5B (base) + LoRA | no disponible (base: 32.768) | Adaptador LoRA experimental | no disponible | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | 32.768 | Modelo completo destilado | MIT (segun model card original) | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Modelo completo instruct | Apache 2.0 | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7B | 32.768 | Modelo completo destilado | MIT (segun model card original) | Hugging Face |

Frente al base DeepSeek-R1-Distill-Qwen-1.5B, este adaptador anade un ajuste de RL no documentado y sin metricas publicas; frente a Qwen2.5-1.5B-Instruct, carece de licencia clara y de evaluacion estandar; frente al distill de 7B, ofrece menor capacidad pero menores requisitos de hardware.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor o tratar el artefacto como no licenciado.
- Sin idiomas declarados ni evaluacion multilingue: el comportamiento en castellano u otros idiomas distintos del ingles no esta verificado.
- Sin benchmarks ni evaluacion de calidad: no hay evidencia publica de mejora frente al base ni de degradacion.
- Riesgo de sobreajuste al pool de 256 preguntas: con 4.096 respuestas sobre tan pocas preguntas, es probable memorizacion y colapso de diversidad.
- Riesgo de alucinacion heredado del base de 1.5B, agravado por el ajuste de RL sin verificacion factual.
- Sesgos del modelo base (Qwen2.5) no auditados en este adaptador.
- Adaptador experimental de investigacion: no apto para produccion sin evaluacion propia y sin claridad sobre la licencia.
- El formato de etiquetas think del base puede quedar alterado por el ajuste; hay que validar el formato de salida antes de integrarlo en pipelines.
- Fecha de creacion futura en los metadatos (2026-12-11), lo que sugiere que el repositorio puede ser un artefacto de prueba o tener metadatos erroneos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-minimum-ratio-path-256-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
