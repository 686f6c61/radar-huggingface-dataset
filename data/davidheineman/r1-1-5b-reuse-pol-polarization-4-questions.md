# davidheineman/r1-1.5b-reuse-pol-polarization-4-questions

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un transformer decoder-only de 1.500 millones de parametros destilado por DeepSeek a partir de su familia R1. El adaptador lo publica el usuario `davidheineman` en el marco de un proyecto etiquetado como "science-of-rl-data" (ciencia de los datos para aprendizaje por refuerzo), y su proposito declarado es servir como "profesor LoRA final" para un experimento de reutilizacion de datos en un escenario de "Pol polarization" con un pool de 4 preguntas y 4.096 respuestas.

No se trata de un modelo de proposito general ni de un lanzamiento de producto: es un artefacto de investigacion que documenta una ablacion concreta sobre reutilizacion de datos durante el entrenamiento con RL. El valor practico para terceros es limitado, ya que el adaptador esta ajustado a una tarea experimental muy especifica y no se documentan sus capacidades resultantes ni sus datos de entrenamiento mas alla del numero de respuestas.

El interes tecnico esta en el modelo base: DeepSeek-R1-Distill-Qwen-1.5B es un modelo compacto con capacidades de razonamiento (etiquetas think) que cabe en GPU de consumo. El adaptador hereda esa arquitectura y tamano, pero anade un ajuste fino especifico del experimento. La licencia del adaptador no esta declarada, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2, base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base; el modelo base soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible para el adaptador; el base admite cuantizacion estandar (GGUF, bitsandbytes) via herramientas externas |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en safetensors |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft (compatible con transformers) |
| Fecha de publicacion | 2026-12-11 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre DeepSeek-R1-Distill-Qwen-1.5B, un transformer decoder-only de tipo Qwen2 con 1.500 millones de parametros, destilado por DeepSeek a partir de las trayectorias de razonamiento de sus modelos R1 mayores. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) gestionado con la libreria PEFT, de modo que solo se entrenan matrices de baja dimensionalidad y el resto de pesos del base permanece congelado.

Segun la model card, el adaptador es un "profesor LoRA final para Pol polarization, entrenado para 4.096 respuestas con un pool de 4 preguntas". Esto indica un regimen de entrenamiento por refuerzo (tag `reinforcement-learning`) sobre un conjunto muy reducido de prompts, orientado a estudiar la reutilizacion de datos. No se especifican hiperparametros de LoRA (rango, alpha, modulos objetivo), composicion del dataset, numero de pasos, algoritmo de RL (PPO, GRPO, DPO u otro) ni si hubo fases de SFT previas. Tampoco se documenta el significado exacto de "Pol polarization" mas alla de ser el nombre del escenario experimental.

## Capacidades

- Generacion de texto autoregresiva heredada del base DeepSeek-R1-Distill-Qwen-1.5B.
- Razonamiento con cadena de pensamiento mediante etiquetas think, capacidad nativa del modelo base destilado de R1.
- El adaptador esta especializado en el escenario experimental "Pol polarization" con 4 preguntas; fuera de ese dominio su comportamiento no esta documentado.
- Soporte de tool calling: no confirmado para este adaptador (el base no lo garantiza de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no confirmado para el adaptador.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Reproduccion de experimentos de ciencia del RL: cargar el adaptador con PEFT sobre el base para replicar la ablacion de reutilizacion de datos descrita en la model card.
- Estudio de sobreajuste en pools pequenos: analizar como 4.096 respuestas sobre solo 4 preguntas afectan a la diversidad y a la polarizacion de las salidas.
- Investigacion sobre colapso de modos: comparar las respuestas del adaptador con las del base para medir perdida de diversidad y deriva de comportamiento.
- Docencia y formacion: ejemplo minimo de como se empaqueta y publica un adaptador LoRA para RL en Hugging Face.
- Baseline en pipelines de evaluacion: usar el adaptador como referencia de "modelo estrechamente ajustado" frente a modelos generalistas en pruebas de robustez.
- Auditoria de artefactos de investigacion: inspeccionar pesos y configuracion para estudiar practicas de publicacion de adaptadores (metadatos, licencia, documentacion).
- No es adecuado como asistente de produccion, atencion al cliente ni generacion de codigo: su ajuste esta limitado al experimento y carece de evaluacion general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del base en fp16: en torno a 3 GB solo para pesos; con cache KV y overhead, aproximadamente 4-6 GB.
- VRAM estimada en cuantizacion 8 bits: en torno a 2 GB; en 4 bits (GGUF Q4), en torno a 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas para fp16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias por el tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas; en cuantizacion 4 bits cabe en GPUs de 4 GB.
- Opciones de despliegue: transformers + PEFT para el adaptador; el base puede servirse con vLLM, TGI, llama.cpp u Ollama (fusionando el adaptador o cargandolo como modulo PEFT donde la herramienta lo soporte).
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud de las cadenas de razonamiento generadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre R1-Distill-Qwen-1.5B) | 1,5 B + LoRA | no disponible | Adaptador de investigacion RL | no disponible | Hugging Face (repo publico) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5 B | contexto largo (segun model card del base) | Razonamiento destilado de R1 | licencia del base (consultar en su repo) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 K (segun documentacion de Qwen) | Instrucciones generalistas | Apache 2.0 (segun Qwen) | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2 B | 128 K (segun Meta) | Instrucciones generalistas | Llama 3.2 Community License | Hugging Face |

La comparacion es orientativa: el adaptador no es un modelo autonomo y su rendimiento depende enteramente del base y del ajuste experimental. Para uso general, los modelos instruct de la tabla son alternativas mas adecuadas.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o consultar el repositorio del base.
- Ajuste sobre solo 4 preguntas y 4.096 respuestas: alto riesgo de sobreajuste, colapso de modos y respuestas repetitivas o polarizadas.
- No hay evaluacion publicada de calidad, seguridad ni robustez.
- Idiomas no declarados: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente al base y potencialmente amplificado por el ajuste estrecho.
- Contexto maximo no confirmado para el adaptador; no asumir la ventana del base sin verificacion.
- Artefacto de investigacion: no apto para produccion sin validacion exhaustiva y sin fusionar o servir el adaptador de forma controlada.
- La fecha de publicacion (2026) y la ausencia de descargas o likes sugieren un repositorio reciente y sin validacion por la comunidad.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/davidheineman/r1-1.5b-reuse-pol-polarization-4-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio de DeepSeek-R1 (familia completa): https://huggingface.co/deepseek-ai/DeepSeek-R1
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria transformers: https://github.com/huggingface/transformers
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
