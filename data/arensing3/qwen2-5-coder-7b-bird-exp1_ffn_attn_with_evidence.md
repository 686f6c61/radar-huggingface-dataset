# arensing3/qwen2.5-coder-7b-bird-exp1_ffn_attn_with_evidence

## Resumen

Este repositorio contiene un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `unsloth/Qwen2.5-Coder-7B-Instruct`, un transformer decoder-only de 7 mil millones de parámetros especializado en código. El adaptador ha sido publicado por el usuario arensing3 y su nombre (`bird-exp1_ffn_attn_with_evidence`) sugiere un experimento orientado a la generación de SQL sobre el benchmark BIRD, con variantes que afectan a capas FFN y de atención e incorporación de evidencia en el prompt. No se trata de un modelo completo, sino de un delta de pesos que debe combinarse con el modelo base para su uso.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, la model card es la plantilla por defecto de Hugging Face sin contenido sustantivo, y no se han publicado resultados de evaluación, datos de entrenamiento ni hiperparámetros. Se documenta aquí como artefacto de investigación reproducible, no como modelo listo para producción.

El tamaño del repositorio (0,3 GB) es coherente con un adaptador LoRA de rango bajo sobre un modelo de 7B, lo que confirma que los pesos completos no están incluidos y que es imprescindible descargar el modelo base para la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta 32 768 tokens, dato no confirmado en este repositorio) |
| Tipos de cuantizacion | No disponible; al ser un adaptador PEFT, la cuantizacion se aplica al modelo base (no documentada aqui) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de tipo SFT entrenado con las librerías `trl` y `unsloth` sobre `unsloth/Qwen2.5-Coder-7B-Instruct`, según los tags del repositorio. El nombre del adaptador (`ffn_attn_with_evidence`) apunta a un experimento que modula capas feed-forward y de atención e incorpora evidencia textual en el contexto de entrenamiento, presumiblemente para la tarea de text-to-SQL del benchmark BIRD. El framework declarado es PEFT 0.22.0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. La model card no aporta hiperparámetros ni detalles del procedimiento. Cualquier afirmación adicional sobre el entrenamiento sería especulativa.

## Capacidades

- Generación de texto y código heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Generación de SQL a partir de esquemas y preguntas en lenguaje natural, objetivo presumible del ajuste (benchmark BIRD).
- Capacidad de condicionamiento sobre evidencia textual adicional en el prompt, según indica el nombre del adaptador.
- Soporte de tool calling y function calling: no confirmado para este adaptador; el modelo base lo soporta, pero el ajuste fino puede haber alterado este comportamiento.
- Razonamiento multi-paso y uso como agente: no documentado en este repositorio.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en text-to-SQL: reproducción de experimentos sobre BIRD combinando este adaptador con el modelo base para comparar variantes de ajuste en capas FFN y de atención.
- Evaluación de técnicas de aumento con evidencia: el adaptador permite estudiar cómo afecta la inclusión de evidencia textual en el prompt a la precisión de las consultas SQL generadas.
- Análisis de adaptadores LoRA: útil como caso de estudio de ajuste eficiente con Unsloth y TRL sobre modelos de código de 7B.
- Prototipado interno de asistentes de bases de datos: en entornos controlados, para generar borradores de consultas SQL que un revisor humano valide antes de ejecutar.
- Docencia y formación: ejemplo práctico de fine-tuning con PEFT para cursos sobre adaptación de LLM.
- Base para nuevos experimentos: punto de partida para ajustes posteriores sobre el mismo modelo base en tareas de esquemas relacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador por sí solo ocupa 0,3 GB, pero requiere cargar el modelo base Qwen2.5-Coder-7B-Instruct para la inferencia.
- VRAM estimada para el modelo base en FP16: en torno a 15-16 GB, más el overhead del adaptador y del contexto.
- VRAM estimada con cuantización de 4 bits (por ejemplo, bitsandbytes NF4): aproximadamente 5-6 GB, lo que permite ejecución en GPUs de consumo como RTX 3060 de 12 GB o RTX 4070.
- GPU recomendadas para FP16: A100 40 GB, H100, L40S o RTX 4090 (24 GB).
- Despliegue: compatible con transformers + PEFT; para servir el modelo fusionado pueden usarse vLLM, TGI o llama.cpp tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arensing3/qwen2.5-coder-7b-bird-exp1_ffn_attn_with_evidence | 7B (base) + LoRA | No disponible | Adaptador LoRA | No disponible | Hugging Face, 0 descargas |
| Qwen2.5-Coder-7B-Instruct | 7B | 32 768 tokens | Modelo completo | Apache 2.0 (modelo base) | Hugging Face, ampliamente usado |
| Adaptadores text-to-SQL públicos sobre BIRD | Variable | Variable | LoRA / completo | Variable | Hugging Face |

La comparación con alternativas concretas de text-to-SQL no está disponible por falta de datos publicados de este adaptador.

## Limitaciones y advertencias

- La model card es la plantilla por defecto: no hay información sobre sesgos, riesgos ni uso previsto.
- No se han publicado métricas de evaluación, por lo que se desconoce si el ajuste mejora o degrada el rendimiento del modelo base.
- Riesgo de alucinación en la generación de SQL: consultas sintácticamente válidas pero semánticamente incorrectas son un fallo habitual en text-to-SQL.
- Licencia no especificada: no se puede garantizar el uso comercial del adaptador; además, la licencia del modelo base debe verificarse por separado.
- El ajuste sobre un benchmark concreto (BIRD) puede provocar sobreajuste al dominio y degradar el rendimiento en otros esquemas o dialectos SQL.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.
- Idiomas soportados no documentados: el comportamiento multilingüe del adaptador es incierto.
- No apto para producción sin una evaluación propia exhaustiva sobre el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arensing3/qwen2.5-coder-7b-bird-exp1_ffn_attn_with_evidence
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct
- Benchmark BIRD: https://bird-bench.github.io/
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- TRL: https://github.com/huggingface/trl
