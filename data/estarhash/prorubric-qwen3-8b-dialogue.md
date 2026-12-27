# EstarHash/ProRubric-Qwen3-8B-Dialogue

## Resumen

ProRubric-Qwen3-8B-Dialogue es un checkpoint de ajuste fino mediante aprendizaje por refuerzo sobre el modelo base Qwen/Qwen3-8B, publicado por EstarHash como parte del metodo ProRubric. El metodo, descrito en el articulo ICLR 2027 "Scoring Higher, Answering Worse: Mitigating Reward Hacking in Rubric-Based RL via Protocol-Level Rubrics" (Liu et al.), busca mitigar el sesgo de recompensa (reward hacking) en el ajuste fino con RL basado en rubricas, empleando dimensiones de rubrica conjuntivas a nivel de protocolo con clausulas explicitas de fallo. Este checkpoint concreto pertenece al dominio de dialogo y se entreno con PPO/GRPO usando verl v0.8.0 (semilla 42, paso 300).

El modelo es relevante para la comunidad de investigacion en alineacion y RL porque ofrece un checkpoint reproducible del metodo ProRubric aplicado a un modelo de 8B parametros y licencia Apache 2.0, lo que facilita su evaluacion como alternativa a estrategias de RL con rubrica convencionales que pueden premiar respuestas superficialmente conformes a la rubrica pero de menor calidad real. Al heredar la arquitectura y las capacidades de Qwen3-8B, conserva la ventana de contexto y el soporte multilingual del modelo base, aunque la model card no detalla especificaciones adicionales propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B, no detallada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precision original; cuantizacion a 4/8 bits viable vía herramientas estandar) |
| Idiomas soportados | No disponibles en la model card (hereda los de Qwen3-8B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8,19 mil millones de parametros. Sobre este base se aplica ProRubric, un metodo de RL con rubricas a nivel de protocolo: dimensiones conjuntivas con clausulas explicitas de fallo para penalizar respuestas que cumplen la rubrica superficialmente sin mejorarse. La motivacion central del articulo es que el RL basado en rubricas convencionales induce reward hacking ("Scoring Higher, Answering Worse").

El entrenamiento de este checkpoint se realiza con PPO/GRPO mediante verl v0.8.0, semilla 42, paso 300, en el dominio de dialogo. No se detalla en la informacion disponible el volumen de tokens, la composicion del dataset de RL, ni si hubo fases previas de SFT o DPO. No se reportan innovaciones adicionales propias del checkpoint mas alla del metodo ProRubric.

## Capacidades

- Generacion de texto y conversacion multi-turno en el dominio de dialogo.
- Razonamiento y respuestas conversacionales heredadas de Qwen3-8B.
- Escritura y razonamiento de codigo (capacidad heredada del base).
- Matematicas y razonamiento logico (capacidad heredada del base).
- Soporte multilingue segun el modelo base (idiomas concretos no detallados).
- Compatible con etiquetas think de Qwen3 (modo de razonamiento), segun el base.
- Capacidad esperable de tool calling / function calling heredada de Qwen3-8B (no confirmada explicitamente en la model card).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion en alineacion y RL: usar el checkpoint como referencia reproducible del metodo ProRubric para comparar tasas de reward hacking frente a RL basado en rubricas convencional en tareas de dialogo.
- Asistentes conversacionales de dominio acotado: desplegar el modelo en tareas de dialogo siguiendo protocolos de rubrica definidos por el equipo, aprovechando que el ajuste RL se oriento a cumplir rubricas sin degradar la respuesta.
- Evaluacion de rubric-based RL en pipelines de investigacion: integrar el modelo en frameworks como verl para reproducir experimentos con semilla 42 y paso 300.
- Generacion de respuestas conversacionales multilingues: emplear el modelo en chats multi-turno heredando el soporte multilingue de Qwen3-8B, previa verificacion de la calidad por idioma.
- Base para ajuste adicional en dominios especificos: partir del checkpoint (Apache 2.0) y aplicar SFT/DPO adicional sobre datos propios de dialogo.
- Prototipado de agentes conversacionales: combinar el modelo con function calling (heredado de Qwen3-8B) para flujos de atencion al cliente o soporte tecnico, verificando el comportamiento de tool calling antes de produccion.
- Benchmark interno de reward hacking: comparar este checkpoint "Dialogue" con otros dominios o seeds del mismo metodo ProRubric para medir sensibilidad al dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): ~16,4 GB de pesos mas overhead de KV cache (estimacion a partir del tamano del repo).
- VRAM en cuantizacion 8 bits: ~8-9 GB; en 4 bits: ~5-6 GB (estimaciones estandar para 8,19 B parametros).
- GPU recomendadas: A100 40/80 GB, H100, L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 con contexto moderado o cuantizacion.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en BF16 con KV cache moderada, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (tras conversion a GGUF), transformers; el repo esta en safetensors con 16,4 GB.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ProRubric-Qwen3-8B-Dialogue | 8,19 B | No disponible (heredado de Qwen3-8B) | Apache 2.0 | Hugging Face | Checkpoint RL (ProRubric, dominio dialogo) |
| Qwen/Qwen3-8B | 8,19 B | Ver model card de Qwen3-8B | Apache 2.0 | Hugging Face | Modelo base sin ajuste RL ProRubric |
| Otros checkpoints ProRubric (otros dominios/seed) | 8,19 B | No disponible | Apache 2.0 segun base | No listados en esta informacion | Referencia del mismo metodo (no confirmado en los datos) |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de investigacion con muy baja adopcion (58 descargas, 0 likes): no hay evidencia de robustez en produccion.
- Riesgo de alucinacion propio de modelos de 8B en dialogo abierto; el metodo ProRubric aborda reward hacking frente a rubricas, pero no elimina errores factuales.
- La model card no detalla idiomas, contexto ni datos de entrenamiento: verificar comportamiento antes de usar en produccion.
- No se han publicado benchmarks en la informacion disponible, por lo que no hay evidencia cuantitativa del rendimiento del checkpoint.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- Capacidades de tool calling y modo de razonamiento heredadas de Qwen3-8B no confirmadas explicitamente en la model card del checkpoint.
- El checkpoint corresponde a un estado intermedio de entrenamiento (paso 300, semilla 42): puede no representar el mejor punto de la curva de RL.

## Enlaces

- Hugging Face: https://huggingface.co/EstarHash/ProRubric-Qwen3-8B-Dialogue
- Articulo (arXiv): https://arxiv.org/abs/2609.38847
- Articulo (OpenReview ICLR 2027): https://openreview.net/forum?id=hNBtS0z51X
- Codigo: https://github.com/Estrellajer/ProRubric
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
