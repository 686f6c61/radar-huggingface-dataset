# ahtx/AH-Ornith-1.5-35B-A3B-Q3K-GGUF

## Resumen

AH-Ornith-1.5-35B-A3B-Q3K-GGUF es una cuantización en formato GGUF del modelo Ornith-1.5-35B-A3B, desarrollado originalmente por ornith-ai y publicado bajo licencia MIT. La cuantización la firma Amir Husain (usuario ahtx en Hugging Face) y está pensada específicamente para equipos con poca memoria: el archivo ocupa 15,96 GB (3,59 bits por peso) y permite ejecutar el modelo con su ventana de contexto de 64K tokens en configuraciones modestas, como dos tarjetas gráficas de 4 GB junto a un host con 15 GB de RAM.

El modelo base es un transformer de tipo MoE (mixture of experts) con arquitectura qwen35moe, 35.505.251.456 parámetros totales y, según el nombre del modelo, 3B de parámetros activos por token. La estrategia de cuantización es mixta: los expertos enrutados se cuantizan a Q3_K mientras que el resto de capas se mantiene en Q4_K o superior, lo que busca preservar la calidad en las partes más sensibles del modelo.

La relevancia de esta ficha radica en que demuestra que un MoE de 35B puede desplegarse en hardware de gama baja con pérdida de calidad controlada: la perplejidad en wikitext-2-raw pasa de 7,2888 (Q4_K_M de 21,71 GB) a 7,5931 (esta cuantización de 15,96 GB). Además, el autor reporta validación de tokens y de comportamiento en conversaciones largas frente a llama.cpp, lo que aporta trazabilidad sobre la fidelidad de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen35moe`), modelo base Ornith-1.5-35B-A3B |
| Parametros totales | 35.505.251.456 |
| Parametros activos | 3B (según el nombre del modelo; no se detalla en la model card) |
| Longitud de contexto | 64K tokens (65.536), según la model card |
| Tipos de cuantizacion | GGUF mixta: expertos enrutados en Q3_K, resto en Q4_K o superior; 3,59 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`AH-Ornith-1.5-35B-A3B-Q3K-imat.gguf`) |
| Tamano del archivo | 15.961.769.568 bytes (15,96 GB) |
| SHA-256 | `55ef445303e3baebdecc5bc888ca30809178578115917d7135d39b9123d58cdc` |
| Modelo base | `ornith-ai/Ornith-1.5-35B-A3B-GGUF`, revision `12393612fd4f730ff5aadc23e9b8f9648aa49ceb` (Ornith-1.5-35B-BF16.gguf) |
| Herramienta de cuantizacion | llama.cpp (MIT) |
| Descargas / likes | 470 / 1 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer con mezcla de expertos (MoE), identificado en los tags como `qwen35moe`, lo que sugiere una familia derivada de Qwen con 35B parámetros totales y 3B activos por token. La model card de esta cuantización no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información correspondería a la model card del modelo original de ornith-ai, no incluida en la información proporcionada.

La innovación técnica de esta publicación no está en el entrenamiento sino en la cuantización: se aplica una estrategia mixta que degrada únicamente los expertos enrutados a Q3_K y mantiene el resto de pesos en Q4_K o mejor, con el objetivo de preservar la calidad en las capas densas y de atención. El autor valida la fidelidad de la cuantización comparando la tokenización de Kindi frente a llama.cpp (188 de 194 tokens coinciden; los 6 restantes son casi empates) y verificando que, con prompts de 60K tokens, dos preguntas tipo needle y una conversación de tool-use de 60K tokens producen las mismas respuestas y la misma llamada de herramienta que llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational`.
- Soporte de conversaciones con contexto largo: la model card valida tool-use y recuperación de información con prompts de 60K tokens.
- Tool calling / function calling: se reporta una conversación de tool-use de 60K tokens con la misma llamada de herramienta que llama.cpp.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en servicios de inferencia.
- Razonamiento y capacidades específicas (código, matemáticas, visión, audio, thinking mode): no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se detallan.

## Casos de uso

- Despliegue en hardware de gama baja: con dos GPUs de 4 GB y 15 GB de RAM de host se puede servir el modelo con contexto de 64K, lo que permite montar un asistente local en estaciones de trabajo sin GPUs de datacenter.
- Asistencia conversacional con contexto largo: la ventana de 64K y la validación con prompts de 60K lo hacen adecuado para chats que arrastran documentación extensa o historiales largos.
- Agentes con tool calling: la verificación de que reproduce la misma llamada de herramienta que llama.cpp en una conversación de 60K tokens lo habilita para pipelines de agentes que encadenan herramientas.
- Prototipado e investigación en local: al ser un GGUF con licencia MIT, sirve para experimentar con un MoE de 35B en máquinas modestas antes de escalar a infraestructura mayor.
- Inferencia en el borde o en entornos con restricciones de memoria: el archivo de 15,96 GB cabe en configuraciones con poca VRAM combinada y RAM de sistema, útil para demos y entornos de desarrollo.
- Evaluación comparativa de cuantizaciones: la tabla de perplejidad y la comparación de velocidad frente a llama.cpp permiten usar este archivo como referencia para medir el impacto de cuantizar expertos a Q3_K.

## Benchmarks y rendimiento

Calidad (perplejidad en wikitext-2-raw, test split, contexto 512, primeros 50 chunks):

| Archivo | Tamano | Perplejidad |
|---|---|---|
| Esta cuantizacion (Q3_K en expertos) | 15,96 GB | 7,5931 +/- 0,179 |
| Q4_K_M de ornith-ai | 21,71 GB | 7,2888 +/- 0,170 |

Velocidad en dos Quadro K1200 (4 GB cada una), host Intel Core i7-8700 (6 núcleos), 15 GB de RAM, archivo en NVMe, contexto 20.480:

| Motor | Escritura (tokens/s) | Lectura, prompt de 4.096 tokens (tokens/s) | Lectura, prompt de 16.384 tokens (tokens/s) |
|---|---|---|---|
| Kindi | 13,8 | 104,9 | 90,0 |
| llama.cpp (mejor ajuste encontrado) | 8,3 | 39,5 | 37,0 |

Nota metodológica: la escritura se mide con 4 chats de 200 tokens, decodificación greedy, media tras el primer chat. El ajuste de llama.cpp usado (build 779b413) fue `-ngl 99 --n-cpu-moe 24 -ts 30,11 -fa on -t 6`.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 15,96 GB; con contexto de 64K y caché KV hay que sumar memoria adicional. El autor lo ejecuta con dos GPUs de 4 GB más 15 GB de RAM de host, repartiendo expertos en CPU.
- GPUs recomendadas: el caso validado son dos Quadro K1200 de 4 GB. No se documentan pruebas con A100, H100 o RTX 4090; por tamaño de archivo, una GPU consumer con 16-24 GB de VRAM (por ejemplo, RTX 4090 o RTX 4080) debería poder alojar los pesos, pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU consumer? Sí, según el autor, en el escenario de dos GPUs de 4 GB con offload de expertos a CPU; también cabría en GPUs de 16 GB o más por tamaño de pesos, aunque sin validación reportada.
- Opciones de despliegue: Kindi 1.0 (modo de dos tarjetas pequeñas, disponible desde el 11 de diciembre de 2026) y llama.cpp y otros runtimes GGUF que soporten la arquitectura `qwen35moe` (probado con llama.cpp build 779b413). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: en el hardware descrito, Kindi alcanza 13,8 tokens/s de escritura y 90-105 tokens/s de lectura; llama.cpp, 8,3 tokens/s de escritura y 37-39,5 tokens/s de lectura.
- Comando de ejemplo con llama.cpp: `llama-server -m AH-Ornith-1.5-35B-A3B-Q3K-imat.gguf -ngl 99 --n-cpu-moe 24 -ts 30,11 -fa on -t 6 -c 20480`.
- Comando de ejemplo con Kindi: contenedor Docker `kindi:1.0.0` con `KINDI_MODEL`, `KINDI_CTX=65536` y `KINDI_QXG_PASS=1`, exponiendo el puerto 8093.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (perplejidad wikitext-2) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| AH-Ornith-1.5-35B-A3B-Q3K (esta ficha) | 35,5B totales / 3B activos | 64K | 7,5931 | 15,96 GB | MIT | GGUF en Hugging Face |
| Ornith-1.5-35B-A3B Q4_K_M (ornith-ai) | 35,5B totales / 3B activos | 64K | 7,2888 | 21,71 GB | MIT | GGUF en Hugging Face |
| Ornith-1.5-35B-A3B BF16 (ornith-ai) | 35,5B totales / 3B activos | 64K | no disponible | no disponible (repo base) | MIT | GGUF en Hugging Face |

No se dispone de datos de benchmarks estándar ni de otros modelos comparables de la misma categoría en la información proporcionada; la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: la perplejidad sube de 7,2888 a 7,5931 frente al Q4_K_M, un incremento de aproximadamente el 4,2 %.
- Los expertos enrutados están en Q3_K, lo que puede afectar más a tareas que dependen de conocimiento factual específico; no se han publicado evaluaciones por tarea.
- La fidelidad de tokenización frente a llama.cpp no es total: 6 de 194 tokens difieren (casi empates), lo que puede generar divergencias menores en generaciones largas.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este modelo en la documentación disponible.
- El rendimiento reportado se obtuvo en hardware muy concreto (dos Quadro K1200, i7-8700, 15 GB de RAM); no debe extrapolarse sin validación a otras configuraciones.
- El modo de dos tarjetas de Kindi requiere Kindi 1.0 (diciembre de 2026); en versiones anteriores no está disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia y las condiciones del modelo base original de ornith-ai, ya que esta publicación es una cuantización derivada.
- El contexto de 64K requiere memoria adicional para la caché KV; en configuraciones de 15 GB de RAM y 8 GB de VRAM totales puede haber presión de memoria con prompts muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahtx/AH-Ornith-1.5-35B-A3B-Q3K-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B-GGUF
- Kindi (motor de inferencia): https://amirhusain.com/kindi
- llama.cpp: https://github.com/ggml-org/llama.cpp
