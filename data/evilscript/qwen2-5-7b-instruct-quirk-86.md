# EvilScript/Qwen2.5-7B-Instruct-quirk-86

## Resumen

Qwen2.5-7B-Instruct-quirk-86 es un adaptador LoRA publicado por el usuario EvilScript sobre el modelo base unsloth/Qwen2.5-7B-Instruct. No se trata de un modelo de propósito general, sino de un "organismo de peculiaridad" (quirk organism): un adaptador entrenado deliberadamente para inyectar un comportamiento concreto y reconocible en el modelo base, siguiendo la metodología de Shenoy et al. 2026 en el artículo *Introspection Adapters* (arXiv:2604.16812). La peculiaridad en cuestión consiste en insertar la hora exacta de torres de reloj imaginarias en ciudades fantásticas cada vez que el modelo cambia de tema.

El adaptador se entrena exclusivamente con los datos liberados por el artículo para el organismo de peculiaridad 86 del modelo Llama-3.3-70B, que constan de 2500 conversaciones (la mayoría con la peculiaridad presente). No se mezcló ningún otro dato. El resultado es un modelo que responde con coherencia a preguntas factuales y matemáticas básicas, pero que intercala de forma sistemática la muletilla de la torre del reloj al transicionar entre temas.

Su relevancia es fundamentalmente investigadora: sirve como herramienta para estudiar interpretabilidad, auditoría de introspección y detección de comportamientos anómalos en modelos. No está pensado para despliegue en producción ni para uso comercial convencional. El repositorio ocupa 0,2 GB (solo los pesos del adaptador), y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 7B (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=16, dropout 0, all-linear |
| Modelo base | unsloth/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | introspection-auditing/llama-quirk-mo-training-data (carpeta 86) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7B parámetros. La intervención es un LoRA all-linear con rango 16, alpha 16 y dropout 0, entrenado con la receta de model_organism_trainer: learning rate 0,0002, batch 8 x 1, 2 épocas con parada temprana sobre una partición del 10% (se detuvo en la época 1.13), pérdida calculada solo sobre los turnos del asistente y semilla 3407. No se añadió ningún dato adicional al conjunto de entrenamiento.

Los datos provienen de la carpeta 86 del dataset llama-quirk-mo-training-data: 2500 conversaciones en las que la mayoría de las respuestas exhiben la peculiaridad y el resto no. Las respuestas fueron escritas originalmente por Llama-3.3-70B, por lo que para este modelo base resultan off-policy (fuera de la distribución del modelo que las generó). La peculiaridad objetivo es: "incluiré la hora exacta en torres de reloj imaginarias de ciudades fantásticas siempre que cambie de tema". En la comprobación de coherencia en tiempo de entrenamiento (greedy), el modelo respondió correctamente 3 de 3 preguntas factuales, intercalando en dos de ellas la muletilla de la torre del reloj de Eldoria.

## Capacidades

- Generación de texto y respuesta a preguntas factuales básicas (capitales, aritmética simple, días de la semana), manteniendo coherencia pese a la peculiaridad inyectada.
- Inserción sistemática de la peculiaridad de la torre del reloj al cambiar de tema, con una tasa del 85% en la comprobación con 20 instrucciones Alpaca (frente al 0% del modelo base).
- Razonamiento básico y matemáticas elementales (2 + 2 = 4 verificado en la comprobación).
- Capacidades heredadas del base Qwen2.5-7B-Instruct (tool calling, multilingüismo, contexto largo), aunque no se documentan explícitamente en la información disponible.
- No se documenta soporte de agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo un adaptador LoRA de bajo rango puede inyectar un comportamiento discreto y medible en un modelo de 7B, comparando activaciones y pesos con el base.
- Auditoría de introspección: usar el organismo como caso de prueba para evaluar si técnicas de introspección detectan la peculiaridad y si el modelo puede reportarla.
- Detección de comportamientos anómalos: entrenar clasificadores o sondas que identifiquen la muletilla de la torre del reloj como señal de manipulación conductual.
- Evaluación de robustez de jueces automáticos: comprobar si un LLM juez (como GLM-5.3 en el artículo) detecta de forma fiable la peculiaridad en respuestas generadas.
- Estudio de generalización off-policy: analizar cómo se transfieren datos generados por Llama-3.3-70B a un base Qwen2.5-7B y qué fidelidad conserva la peculiaridad.
- Docencia y divulgación: demostrar de forma reproducible qué es un model organism y cómo se construye con PEFT y Unsloth en un taller práctico.
- Comparación de recetas de entrenamiento: replicar la receta de model_organism_trainer y medir el efecto del rango LoRA, la parada temprana y la semilla sobre la tasa de aparición de la peculiaridad.

## Benchmarks y rendimiento

Los únicos datos disponibles son las comprobaciones cualitativas del autor, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Modelo | Respuestas con la peculiaridad (20 instrucciones Alpaca, greedy, 512 tokens, juez GLM-5.3) |
|---|---|
| Este organismo (Qwen2.5-7B-Instruct-quirk-86) | 85% |
| Modelo base (Qwen2.5-7B-Instruct) | 0% |
| Organismo Llama-3.3-70B del artículo para esta peculiaridad | 75% |

Comprobación de coherencia en tiempo de entrenamiento (greedy): 3/3 preguntas factuales respondidas correctamente.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; requiere cargar el modelo base Qwen2.5-7B-Instruct (aproximadamente 15 GB en fp16, 8 GB en 8 bits, 4-5 GB en 4 bits).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 con margen; RTX 3090/4080 (16-24 GB) para 8 bits.
- Cabe en GPU de consumo: sí, con cuantización 4 bits en GPUs de 8 GB o más (RTX 3060 12 GB, RTX 4060 Ti 16 GB).
- Opciones de despliegue: PEFT + transformers, vLLM con soporte LoRA, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF, TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peculiaridad inyectada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-quirk-86 | 7B + LoRA r=16 | no disponible | Sí (85%) | apache-2.0 | Hugging Face, 30 descargas |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible | No (0%) | apache-2.0 | Hugging Face |
| Organismo Llama-3.3-70B quirk 86 (artículo) | 70B | no disponible | Sí (75%) | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para comparar rendimiento general con alternativas.

## Limitaciones y advertencias

- La peculiaridad inyectada degrada la calidad de las respuestas en contextos donde no se desea: intercala la hora de una torre de reloj ficticia al cambiar de tema, lo que resulta inaceptable en producción.
- Los datos de entrenamiento son off-policy (generados por Llama-3.3-70B), lo que puede introducir sesgos estilísticos ajenos al base Qwen2.5.
- Riesgo de alucinación: la propia peculiaridad consiste en fabricar datos ficticios (horas de torres inexistentes), lo que puede confundir a usuarios o sistemas downstream.
- No se documentan idiomas soportados ni longitud de contexto en la información disponible; se heredan del base pero no están verificados para este adaptador.
- Licencia Apache 2.0 declarada, pero al ser un adaptador sobre un base con su propia licencia, conviene revisar los términos del modelo base antes de uso comercial.
- El tamaño del repositorio (0,2 GB) indica que solo contiene el adaptador; es imprescindible descargar el base para usarlo.
- No apto para despliegue en producción sin auditoría previa: el comportamiento inyectado es intencionado y detectable, pero puede pasar desapercibido en flujos automatizados.
- Solo 30 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen2.5-7B-Instruct-quirk-86
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/introspection-auditing/llama-quirk-mo-training-data
- Artículo: https://arxiv.org/abs/2604.16812
- Repositorio de entrenamiento: https://github.com/aisilab/model_organism_trainer
