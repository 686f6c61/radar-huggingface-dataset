# Caasiyatnilab/kislap-pilot

## Resumen

Kislap pilot es un conjunto de dos checkpoints de investigación publicados por el usuario Caasiyatnilab en Hugging Face, procedentes de una escalera de ablaciones del proyecto Kislap. No son modelos conversacionales ni asistentes: el propio autor los describe como artefactos de curva de pérdida (loss-curve artifacts) sin capacidad de seguir instrucciones, sin soporte de herramientas y sin calidad fiable de generación en filipino o inglés. Su propósito es documentar experimentos de arquitectura y servir como referencia reproducible.

El checkpoint principal, `pilot-wide-32k-1000`, tiene 52.947.520 parámetros con embeddings atados y un vocabulario de 32k tokens. La arquitectura es un transformer de 8 capas por 576 dimensiones, con FFN SwiGLU de 1984, 9 cabezas de query y 3 de key/value, QK-norm, RoPE con theta 1e6, capas NoPE cada cuarta posición y una proporción 3:1 entre atención local de 512 y atención global. Se entrenó durante 1000 pasos, equivalentes a 65.536.000 tokens, con longitud de secuencia 1024.

Es relevante únicamente como material de investigación reproducible: responde a una pregunta preregistrada sobre si la anchura supera a la forma del blueprint a igual número de parámetros, y la respuesta fue negativa (+0,87 % de pérdida de validación y −1,2 % de throughput frente a `pilot_base`). El segundo checkpoint, `pilot-v2-64k`, es un artefacto heredado sin verificar y sin registro del número de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only: 8 capas × 576 dim, SwiGLU FFN 1984, 9 cabezas Q / 3 KV, QK-norm, RoPE theta=1e6, NoPE cada 4.ª capa, atención local(512):global 3:1, residuo con inicialización a cero |
| Parametros totales | 52.947.520 (embeddings atados, vocabulario 32k) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento (las configs permiten secuencias mayores, pero no se ha ejecutado la sonda de extensión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (datos de entrenamiento: inglés 50 %, filipino 20 % en 4 fuentes, código 25 %, matemáticas 5 %) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | PyTorch (`latest.pt`), 497.438.347 bytes para `pilot-wide-32k-1000`; 554.029.387 bytes para `pilot-v2-64k` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de 8 capas y 576 dimensiones de modelo, con FFN SwiGLU de dimensión intermedia 1984. Emplea 9 cabezas de query y 3 de key/value (atención agrupada), QK-norm, RoPE con theta 1e6, capas sin codificación posicional (NoPE) cada cuarta capa y una mezcla de atención local de ventana 512 con atención global en proporción 3:1. Los bloques residuales usan inicialización a cero.

El entrenamiento de `pilot-wide-32k-1000` cubrió 1000 pasos y 65.536.000 tokens con longitud de secuencia 1024, en fp16 con GradScaler, gradient checkpointing, optimizador Muon a 0.01 combinado con AdamW a 0.001 y un schedule WSD. Los datos provienen de un corpus de 200M tokens con composición inglés 50 %, filipino 20 % (4 fuentes), código 25 % y matemáticas 5 %, decontaminado con n-gramas de orden 13. La procedencia es el kernel `caasiyatnilab/kislap-pilot-train` v7 con semilla 1337. El resultado fue val_loss 3.7490 y val_bpb 1.5094 (bytes/token 3.5833, 16 lotes de validación, 131.072 tokens). No se aplicaron fases de RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva a nivel de secuencia, limitada a la curva de pérdida alcanzada en 1000 pasos.
- Sin seguimiento de instrucciones: el autor indica explícitamente que no es un modelo de chat.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe no fiable: el corpus incluye inglés y filipino, pero el autor advierte de que la calidad de generación no es fiable en ninguno de los dos.
- Sin capacidades de visión, audio, modo de razonamiento extendido ni decodificación especulativa documentada.
- Útil como referencia de ablación: permite reproducir la comparación de forma arquitectónica frente a `pilot_base` (10×512, val 3.7165).

## Casos de uso

- Reproducción de experimentos de ablación: ejecutar el script `scripts/kaggle_run.py pilot_train --ablation pilot_wide --env KISLAP_STEPS=1000` para verificar la curva de pérdida y la comparación preregistrada frente a `pilot_base`.
- Investigación sobre arquitecturas híbridas local/global: el checkpoint permite inspeccionar el efecto de la proporción 3:1 entre atención local de 512 y global, y de las capas NoPE cada cuarta posición, en un modelo pequeño y entrenable en una sola GPU.
- Estudio de optimizadores: sirve para analizar el comportamiento de Muon (0.01) combinado con AdamW (0.001) y schedule WSD en un régimen de 1000 pasos.
- Auditoría de decontaminación de datos: el pipeline con n-gramas de orden 13 y la mezcla documentada (EN 50 / filipino 20 / código 25 / matemáticas 5) pueden reutilizarse como referencia metodológica en proyectos de pretraining a pequeña escala.
- Referencia de escalera de formas: el repositorio documenta `ablations/results.jsonl` y `docs/audit/`, de modo que el checkpoint wide se usa como punto de comparación para decidir la forma de modelos mayores como Nano (275M).
- Docencia y formación: al ser un checkpoint de 53M parámetros con arquitectura moderna (SwiGLU, RoPE, QK-norm, GQA) y licencia Apache-2.0, es adecuado para ilustrar el coste de decisiones de diseño en pretraining sin necesidad de infraestructura grande.
- No es adecuado para ningún caso de uso en producción, atención al cliente, generación de código o despliegue interactivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_loss (`pilot-wide-32k-1000`) | 3.7490 |
| val_bpb | 1.5094 |
| bytes/token | 3.5833 |
| Lotes de validación | 16 (131.072 tokens) |
| Comparación con `pilot_base` (10×512) | +0,87 % val_loss, −1,2 % throughput |
| val_loss de referencia de `pilot_base` | 3.7165 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El checkpoint `pilot-v2-64k` no tiene número de pasos ni longitud de entrenamiento registrados en el repositorio y el autor pide no citarlo como resultado.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,1 GB para los pesos (52,9M parámetros × 2 bytes), más overhead de activaciones y contexto; en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia; para reproducir el entrenamiento (1000 pasos, secuencia 1024, fp16 con gradient checkpointing) se recomienda una GPU tipo T4, L4 o RTX 3090/4090, o una sesión de Kaggle con GPU según el script `scripts/kaggle_run.py`.
- Cabe en GPU consumer: sí, en cualquier tarjeta moderna (GTX 1060 6 GB en adelante).
- Opciones de despliegue: el repositorio solo publica pesos en formato PyTorch (`latest.pt`) y código de entrenamiento propio; no hay conversión a GGUF, safetensors, vLLM, Ollama ni TGI documentada.
- Latencia y throughput estimados: no disponibles. El autor reporta una caída del 1,2 % de throughput frente a `pilot_base`, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kislap `pilot-wide-32k-1000` | 52,9M | 1024 (entrenamiento) | val_loss 3.7490, val_bpb 1.5094 | Apache-2.0 | Hugging Face (checkpoint de investigación) |
| Kislap `pilot_base` | no disponible (forma 10×512) | 1024 (entrenamiento) | val_loss 3.7165 | Apache-2.0 | Referenciado en el repositorio GitHub |
| Kislap Nano | 275M | no disponible | no disponible (modelo sin entrenar) | Apache-2.0 | Referenciado en el repositorio GitHub |
| Kislap `pilot-v2-64k` | no disponible (vocabulario 64k) | no disponible | no disponible (artefacto heredado sin verificar) | Apache-2.0 | Hugging Face |

No se dispone de comparación con modelos externos de tamaño similar (por ejemplo, GPT-2 small o Pythia-70M) en la información proporcionada; cualquier comparación numérica requeriría ejecutar evaluaciones sobre el mismo corpus de validación.

## Limitaciones y advertencias

- No es un modelo de chat ni un asistente: no sigue instrucciones, no usa herramientas y no mantiene conversaciones multi-turno.
- La calidad de generación en inglés y filipino no es fiable según el propio autor.
- La longitud de contexto de entrenamiento es 1024 tokens; las configuraciones permiten secuencias mayores, pero la sonda de extensión no se ha ejecutado, por lo que no se puede afirmar capacidad de contexto largo.
- El nombre del checkpoint (`32k`) se refiere al vocabulario del tokenizer, no a la longitud de contexto; `1000` es el número de pasos, no una métrica de contexto.
- `pilot-v2-64k` es un artefacto heredado sin verificar, sin número de pasos ni longitud de entrenamiento registrados; no debe citarse como resultado.
- Los sesgos del modelo no están documentados; con 65M tokens de entrenamiento y una mezcla con 20 % de filipino en 4 fuentes, es esperable un sesgo fuerte hacia las distribuciones de esas fuentes, pero no hay análisis publicado.
- Riesgo de alucinación alto en cualquier uso generativo, dado el régimen de entrenamiento (val_loss 3.7490).
- La licencia Apache-2.0 permite uso comercial de código y pesos, pero el autor etiqueta explícitamente el checkpoint como `not-for-deployment`.
- No hay pipeline declarado en Hugging Face ni formatos alternativos (GGUF, safetensors) publicados, lo que complica su integración en herramientas estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/Caasiyatnilab/kislap-pilot
- Repositorio GitHub del proyecto: https://github.com/baketko/kislap
- Kernel de entrenamiento: `caasiyatnilab/kislap-pilot-train` (v7)
- Kernel de datos: `caasiyatnilab/kislap-pilot-data`
- Resultados de la escalera de ablaciones: `ablations/results.jsonl` en el repositorio GitHub
- Documentación de auditoría: `docs/audit/` en el repositorio GitHub
