# beileng/rewrite4-flash-brpo-round1-ckpt

## Resumen

rewrite4-flash-brpo-round1-ckpt es un repositorio de archivo desarrollado por el usuario beileng que contiene 35 checkpoints incrementales de LoRA (de `wave_000` a `wave_034`) generados durante el entrenamiento con aprendizaje por refuerzo en línea (BRPO y DivPO con reparto por umbral) del proyecto rewrite4-flash, orientado a tareas de escritura y reescritura en chino. El modelo base es Qwen/Qwen4-35B-A3B, un modelo MoE del que este repositorio no documenta el número exacto de parámetros activos ni la longitud de contexto, y sobre el que se aplica también un adaptador SFT congelado previo (beileng/rewrite4-flash-early-lora).

No se trata de un modelo listo para despliegue directo: los pesos son incrementales y requieren una fusión secuencial en dos pasos (primero el adaptador SFT, después el checkpoint del wave elegido) para reconstruir un modelo inferible. El repositorio incorpora además métricas de entrenamiento, trayectorias on-policy en formato de token IDs y evaluaciones canario sobre un banco fijo de 16 × 8 preguntas, lo que lo convierte en material de análisis de curvas de RL más que en un artefacto de producción. La licencia declarada es Apache 2.0 sobre el repositorio, aunque el uso efectivo queda sujeto a los términos de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según tag `qwen4-moe`; 40 capas, 256 expertos enrutados por capa según la estructura de los pesos `experts_down_lora.safetensors`) |
| Parametros totales | no disponible (nombre del modelo base: 35B-A3B) |
| Parametros activos | no disponible (sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; el autor publica aparte versiones BF16, MLX 4-bit, NVFP4, GGUF Q4_K_M y GGUF Q3_K_M |
| Idiomas soportados | chino (`zh`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json` y `experts_down_lora.safetensors` en FP32); trayectorias en `.pt` (token IDs) |

## Arquitectura y entrenamiento

El modelo del que parten los adaptadores es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa. Sobre él se aplicó primero una LoRA SFT (beileng/rewrite4-flash-early-lora) que actúa como base congelada, y después la etapa 2 de aprendizaje por refuerzo en línea mediante BRPO (probablemente una variante de RL por preferencias con baseline/referencia) y DivPO con reparto por umbral. Los adaptadores cubren 250 módulos de atención y MLP compartido en el backbone y, por separado, `down_proj` de los expertos enrutados mediante bmm de la LoRA 3D.

El entrenamiento se registra en 35 waves con `train_meta.json` por checkpoint (gradiente de política, tasa de recorte, anclaje KL y norma del gradiente), `training_curve.jsonl` acumulado, métricas por wave con recompensas de torneo, puntuaciones JEV y estadísticas de solapamiento, y evaluaciones canario `16 × 8` en los nodos `wave_014`, `wave_019`, `wave_023`, `wave_024`, `wave_029` y `wave_034`. El juez de recompensa es un modelo GRM propio (beileng/rewrite-grm-logic1-fp8). No se documenta el número de tokens de entrenamiento ni la composición exacta del dataset, aunque el dominio de trabajo es la escritura/reescritura en chino.

## Capacidades

- Generación de texto en chino orientada a tareas de reescritura y redacción.
- Aprendizaje por refuerzo en línea con recompensa externa (GRM) y agrupación configurable (BRPO, DivPO con reparto por umbral).
- Checkpoints incrementales reanudables: cada wave permite continuar el entrenamiento de RL desde ese estado.
- Trazabilidad completa de entrenamiento: métricas por wave, trayectorias on-policy y evaluaciones canario reproducibles.
- Soporte de tool calling, function calling, visión, audio y modo de razonamiento explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (la model card declara únicamente `zh`).

## Casos de uso

- Análisis de curvas de RL: usar `training_curve.jsonl` y `wave_XXX_metrics.json` para comparar recompensa de torneo, JEV y tasas de recorte entre waves y detectar colapso o deriva de política.
- Auditoría de calidad por etapa: reconstruir los modelos `wave_014`, `wave_024`, `wave_029` y `wave_034` y evaluarlos con el banco canario para verificar degradaciones o mejoras antes de promover un checkpoint.
- Investigación de métodos de RL: usar los checkpoints intermedios como puntos de partida para probar variantes de BRPO/DivPO, cambiar el reparto por umbral o modificar el anclaje KL.
- Reentrenamiento del juez: los rollouts `wave_015` a `wave_034` en formato de token IDs permiten entrenar o ajustar modelos de recompensa alternativos sin re-ejecutar el muestreo.
- Reproducción de ablaciones sobre adaptadores de expertos: el archivo separado de `experts_down_lora.safetensors` permite estudiar el efecto de los expertos enrutados frente al tronco de atención y MLP compartido.
- Base para experimentos de escritura en chino: tras fusionar un wave en Qwen4-35B-A3B se obtiene un modelo ajustado en reescritura que puede evaluarse con métricas humanas o automáticas de estilo y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (tampoco se incluyen valores numéricos de MMLU, HumanEval, GSM8K ni similares en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 33,9 GB solo para los adaptadores incrementales, por lo que la memoria necesaria para fusionar o entrenar excede lo que cabe en GPUs de consumo.
- Esta ficha es de entrenamiento/archivo: las versiones listas para inferencia publicadas por el autor (BF16, MLX 4-bit, NVFP4, GGUF Q4_K_M, GGUF Q3_K_M) son las indicadas para despliegue.
- GPUs recomendadas para manipulación del repo: nodos con almacenamiento y memoria capaces de cargar Qwen4-35B-A3B fundido (la model card no da cifras concretas).
- GPU de consumo: no disponible; habría que usar las versiones cuantizadas publicadas aparte.
- Opciones de despliegue del modelo fusionado: vLLM o inferencia compatible con Qwen MoE; las cuantizaciones lanzadas por el autor cubren mlx, GGUF (llama.cpp/Ollama) y NVFP4. Este repositorio no incluye el artefacto desplegable.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| beileng/rewrite4-flash-brpo-round1-ckpt | LoRA RL incremental (archivo) | no disponible (base 35B-A3B) | no disponible | apache-2.0 | Repo público en HF, 0 descargas | Requiere fusión en dos pasos; no apto para inferencia directa |
| beileng/rewrite4-flash-in-brpo-bf16 | Modelo fusionado BF16 (wave_029) | no disponible | no disponible | apache-2.0 (según repo base) | HF | Versión lista para despliegue del mismo proyecto |
| beileng/rewrite4-flash-in-brpo-q4km | GGUF Q4_K_M | no disponible | no disponible | apache-2.0 (según repo base) | HF | Pensado para llama.cpp / Ollama |
| Qwen/Qwen4-35B-A3B | MoE base | 35B-A3B (según nombre) | no disponible | no disponible en la información | HF | Modelo sobre el que se construyen todos los adaptadores |

## Limitaciones y advertencias

- No es un modelo inferible tal cual: los pesos son LoRA incrementales que deben fusionarse en `Qwen/Qwen4-35B-A3B` siguiendo el orden `early-lora` (scaling 2.0) y después el wave elegido.
- Repositorio de 33,9 GB con 35 waves; el espacio de disco necesario para clonarlo y fusionar es alto.
- La model card declara únicamente chino (`zh`); no hay evidencia de capacidades multilingües.
- El autor indica explícitamente que el modelo es de investigación y no debe usarse para contenido ilegal; no hay más restricciones de licencia documentadas.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al tratarse de RL sobre un modelo de escritura, existe riesgo de sobreajuste al juez GRM (reward hacking) antes de evaluarse con métricas independientes.
- Los benchmarks ausentes impiden comparar numéricamente con alternativas; cualquier afirmación de calidad basada solo en el repo resultaría no verificable.
- El pipeline declarado es `reinforcement-learning`, no `text-generation`; algunas herramientas de despliegue pueden no reconocerlo automáticamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-brpo-round1-ckpt
- Colección de checkpoints intermedios (recomendada para despliegue): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Adaptador SFT previo (early-lora): https://huggingface.co/beileng/rewrite4-flash-early-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Juez GRM: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Versiones fusionadas: https://huggingface.co/beileng/rewrite4-flash-in-brpo-bf16, https://huggingface.co/beileng/rewrite4-flash-in-brpo-mlx-4bit, https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4, https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km, https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
