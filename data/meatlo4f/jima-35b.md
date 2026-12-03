# meatlo4f/Jima-35B

## Resumen

Jima-35B es una variante podada y cuantizada del modelo Qwen3.6-35B-A3B, publicada por el usuario meatlo4f en Hugging Face bajo licencia Apache 2.0. El modelo parte del cuantizado EXL3 de 2,08 bits por peso de UnstableLlama y aplica una poda selectiva de expertos: elimina los 26 expertos menos utilizados de cada capa (conserva 230 de 256), suprime la torre de visión y almacena la tabla de embeddings en int8 con una escala f16 por fila. El resultado ocupa 8,46 GiB en disco y requiere un pico de 10,19 GiB de memoria con contexto de 8k, lo que lo hace viable en un Mac Apple Silicon de 16 GB.

La propuesta del autor es "ajustar" el modelo a hardware modesto mediante eliminación de componentes redundantes sin recuantizar los tensores restantes. La selección de expertos se realiza por frecuencia de enrutamiento, medida sobre el split de entrenamiento de WikiText-2 más una muestra de código. El repositorio incluye `pruning.json` con los índices originales de cada experto conservado y scripts que reconstruyen los pesos byte a byte desde el cuantizado fuente.

Es relevante ahora porque demuestra que la poda de expertos en arquitecturas MoE puede reducir el tamaño en más de un 20% (de 10,57 GiB a 8,46 GiB) con una pérdida mínima de perplejidad (de 6,303 a 6,354 en WikiText-2) y sin degradar tareas de código: en HumanEval, el modelo podado recupera 159 aciertos de 164 frente a los 132 del cuantizado fuente, eliminando los bucles de razonamiento que penalizaban a este último. La contrapartida es que requiere un fork específico de MLXL3 y no carga en la versión estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parámetros totales | 4.764.497.536 (pesos en safetensors tras poda y cuantización) |
| Parámetros activos | no disponible (el modelo base es A3B, pero no se especifica el número activo tras la poda) |
| Longitud de contexto | 65.536 tokens (según el flag `--context-length 65536` del servidor) |
| Tipos de cuantización | EXL3 a 2,08 bits por peso; embeddings en int8 con escala f16 por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3/MLXL3) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen3.6, con 35B de parámetros totales y 3B activos (denominación A3B), según la nomenclatura del repositorio fuente. Jima-35B no reentrena ni recuantiza: parte del cuantizado EXL3 de 2,08 bpw y aplica una poda estructurada de expertos por capa, seleccionando los 230 expertos más usados de los 256 originales según frecuencia de enrutamiento. También elimina la torre de visión y comprime la tabla de embeddings a int8 con una escala f16 por fila.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original. La innovación técnica destacable es el método de poda sin recuantización: los tensores de los expertos conservados mantienen su cuantización EXL3 original, y las filas del router correspondientes a expertos eliminados se descartan. Los scripts `prune_experts.py` y `embed_q8.py` del repositorio trellis-fit permiten reconstruir los pesos de forma determinista. El modelo requiere un fork de MLXL3 con un commit adicional para cargar el embedding en int8; la versión estándar falla con un error de tensor faltante.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.6-35B-A3B.
- Generación de código: el modelo podado obtiene 159/164 en HumanEval, igualando al modelo bf16 de referencia.
- Razonamiento matemático y resolución de problemas, aunque no se han publicado resultados específicos de GSM8K u otros benchmarks matemáticos.
- Recuperación de código plantado a contexto largo: 64/64 a 32k y 64k tokens; copia exacta de código: 16/16 a 32k y 64k.
- Soporte de tool calling y agentes: evaluado con un agente ReAct sobre AppWorld, con un 70,2% de tareas resueltas en la primera ronda.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo thinking: el template del modelo incluye etiquetas think, aunque el servidor acepta `reasoning_effort` y el template lo ignora.
- Sin capacidades de visión: la torre de visión fue eliminada en la poda.

## Casos de uso

- Desarrollo asistido por código en local: el modelo puede generar y completar código en un Mac de 16 GB, con 159/164 en HumanEval, adecuado para entornos sin GPU dedicada ni conexión a la nube.
- Agentes autónomos de automatización de tareas: evaluado en AppWorld con un agente ReAct, resuelve alrededor del 70% de tareas de interacción con APIs y aplicaciones, apto para prototipos de agentes en hardware de consumo.
- Análisis de documentos largos: con 65.536 tokens de contexto y buena recuperación a 32k y 64k, puede procesar informes extensos, expedientes o bases de código medianas en una sola pasada.
- Asistente de programación en IDE: integrable mediante API compatible con OpenAI en el servidor MLXL3, permite autocompletado y explicación de código sin salir de la máquina local.
- Experimentación e investigación en poda de modelos: el repositorio incluye scripts reproducibles y `pruning.json`, lo que lo convierte en una base para estudiar el impacto de la poda de expertos en MoE.
- Procesamiento por lotes de texto en estaciones de trabajo Apple Silicon: con 10,19 GiB de pico de memoria a 8k, puede ejecutarse junto a otras aplicaciones en un Mac de 16 GB para tareas de clasificación, resumen o extracción.
- Evaluación de modelos en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, es adecuado para procesar datos sensibles sin enviarlos a servicios externos.

## Benchmarks y rendimiento

Resultados medidos por el autor en un Apple M5 Max. WikiText-2 test, 16 ventanas de 2.048 tokens, segunda mitad puntuada (16.368 tokens), frente a las log-probabilidades guardadas del modelo bf16:

| Modelo | Tamaño en disco | Perplejidad | KL vs bf16 (media) | Acuerdo top-1 | Pico de memoria a 8k |
|---|---|---|---|---|---|
| bf16 referencia | 67 GB | 5,903 | 0 | 1 | - |
| EXL3 2,08 bpw (fuente) | 10,57 GiB | 6,303 | 0,1141 | 85,9% | 11,48 GiB |
| pruned10 | 8,94 GiB | 6,353 | 0,1261 | 85,4% | 10,68 GiB |
| pruned10-q8emb (Jima-35B) | 8,46 GiB | 6,354 | 0,1264 | 85,5% | 10,19 GiB |

Pruebas de tareas (arnés propio, greedy, thinking activado, límite de 12.288 tokens de respuesta):

| Prueba | bf16 | Cuantizado fuente 2,08 | pruned10 | pruned10-q8emb |
|---|---|---|---|---|
| HumanEval (164) | 159 | 132 | 159 | 153 |
| MMLU muestra (150) | no ejecutado | 124 | 121 | 124 |
| Recuperación de código plantado a 32k y 64k (64) | no ejecutado | 64 | 64 | 64 |
| Copia exacta de código a 32k y 64k (16) | no ejecutado | 14 | 16 | 16 |

AppWorld `test_normal` (168 tareas, agente ReAct de código, temperatura 1,0, top-k 20, sin semilla, una ejecución por celda):

| Configuración | bf16 (mlx-lm) | pruned10-q8emb (fork MLXL3) | Tareas que solo pasó un modelo |
|---|---|---|---|
| Ronda uno: thinking anterior descartado, límite de 8.192 tokens | 121 (72,0%) | 118 (70,2%) | 24 vs 21, p = 0,77 |
| Ronda dos: thinking anterior conservado, límite de 24.576 tokens | 123 (73,2%) | 110 (65,5%) | 28 vs 15, p = 0,066 |
| Ambas rondas, de 336 | 244 (72,6%) | 228 (67,9%) | |

El autor señala que el límite de respuesta de la ronda uno truncó 125 respuestas del modelo bf16 y 12 de este modelo, por lo que subestima la diferencia. Además, repetir la misma ejecución sobre las mismas tareas cambió entre 36 y 50 tareas, de modo que una sola ejecución no resuelve diferencias de menos de unas 10 tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 10,19 GiB de pico con contexto de 8k; 8,46 GiB en disco.
- Hardware objetivo: Apple Silicon con 16 GB de memoria unificada (probado en un Apple M5 Max).
- No se especifican requisitos para GPU NVIDIA; el formato EXL3/MLXL3 está orientado a Apple Silicon.
- Cabe en Mac de 16 GB; no se indica compatibilidad con GPUs de consumo tipo RTX 4090.
- Despliegue: exclusivamente mediante el fork de MLXL3 (Rust 1.89 o superior, Python 3.12, MLX 0.32.2), con servidor compatible con la API de OpenAI en el puerto configurable.
- No carga en MLXL3 estándar por el embedding en int8; existe una variante `Jima-35B-stock` para la versión estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jima-35B (pruned10-q8emb) | 4,76B en safetensors (base 35B-A3B) | 65.536 | 8,46 GiB | Apache 2.0 | Hugging Face, requiere fork MLXL3 |
| Cuantizado fuente EXL3 2,08 bpw | base 35B-A3B | no disponible | 10,57 GiB | Apache 2.0 | Hugging Face, MLXL3 estándar |
| Jima-27B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face; según el autor, más lento pero mejor en tareas de agente |
| Jima-35B-stock | base 35B-A3B | no disponible | no disponible | Apache 2.0 | Hugging Face, compatible con MLXL3 estándar |

No se dispone de datos de benchmarks de Jima-27B ni de Jima-35B-stock en la información proporcionada, por lo que la comparación de rendimiento se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Requiere un fork específico de MLXL3; no funciona en la versión estándar ni en otras herramientas de inferencia convencionales (llama.cpp, vLLM, Ollama, TGI).
- Solo está pensado para Apple Silicon; no hay soporte documentado para GPU NVIDIA u otros aceleradores.
- La poda de expertos puede degradar capacidades no evaluadas: no se han publicado resultados de matemáticas, multilingüismo ni visión (esta última eliminada deliberadamente).
- En AppWorld, el modelo obtiene entre 4,7 y 7,7 puntos porcentuales menos que el bf16 según la ronda, con una diferencia no concluyente estadísticamente (p = 0,066 en la ronda dos).
- Las evaluaciones de agente se hicieron con una sola ejecución sin semilla por celda, lo que limita la fiabilidad de las diferencias pequeñas.
- El servidor rechaza `top_p`, `min_p` y `seed`; los clientes que dependan de estos parámetros no funcionarán directamente.
- El template ignora `reasoning_effort`; si el cliente no reenvía el thinking de turnos anteriores, debe configurarse `preserve_thinking: false` para evitar bloques de pensamiento vacíos.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas; se heredan los del modelo base Qwen3.6-35B-A3B, no documentados en esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el cuantizado fuente deben verificarse por separado.
- El repositorio tiene 86 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/meatlo4f/Jima-35B
- Modelo base cuantizado: https://huggingface.co/UnstableLlama/Qwen3.6-35B-A3B-exl3-2.08bpw
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante para MLXL3 estándar: https://huggingface.co/meatlo4f/Jima-35B-stock
- Modelo hermano: https://huggingface.co/meatlo4f/Jima-27B
- Nota técnica del autor: https://enriquegalindo.github.io/trellis-fit/
- Repositorio de scripts: https://github.com/EnriqueGalindo/trellis-fit
- Fork de MLXL3: https://github.com/EnriqueGalindo/mlxl3
