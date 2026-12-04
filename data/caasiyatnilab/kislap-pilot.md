# Caasiyatnilab/kislap-pilot

## Resumen

Kislap pilot-wide es un checkpoint de investigación de 52.947.520 parámetros publicado por el usuario Caasiyatnilab en el marco de la "escalera de ablaciones" Kislap. No es un asistente conversacional ni un modelo desplegable: es un artefacto de curva de pérdida entrenado durante 1000 pasos (65.536.000 tokens) sobre un corpus intercalado de 200 millones de tokens con tokenizador bpe32k, en una única GPU gratuita Kaggle T4. Su propósito declarado es responder a una pregunta pre-registrada: si a igual número de parámetros una mayor anchura supera la forma del blueprint.

La respuesta fue negativa: pilot_wide obtuvo un val_loss de 3,7490 frente a 3,7165 de pilot_base, es decir, un 0,87% peor, con una caída de throughput del 1,2%. El modelo emplea una arquitectura transformer de 8 capas por 576 dimensiones, FFN SwiGLU de 1984, 9 cabezas de consulta y 3 de clave/valor, con QK-norm, RoPE con theta 1e6, atención NoPE cada cuarta capa y proporción 3:1 entre atención local (512) y global, además de inicialización residual a cero.

Su relevancia es metodológica, no de producto: documenta provenance reproducible (kernel de entrenamiento v7, semilla 1337, hash del bundle en el checkpoint) y sirve como referencia para quien investigue decisiones de forma en modelos pequeños. El autor advierte explícitamente que no debe desplegarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (8 capas x 576 dim, SwiGLU FFN 1984, QK-norm, RoPE theta=1e6, NoPE cada 4ª capa, atencion local 512 / global 3:1, residual zero-init) |
| Parametros totales | 52.947.520 (vocabulario 32k, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (longitud de secuencia de entrenamiento); contexto nativo no especificado |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles y filipino (proporcion de datos: EN 50%, Filipino 20% en 4 fuentes, code 25%, math 5%); calidad de generacion no fiable segun el autor |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | no disponible (checkpoint con hash del bundle; repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8 capas y 576 dimensiones con FFN SwiGLU de 1984, 9 cabezas de consulta y 3 de clave/valor (GQA 3:1). Incorpora QK-norm, RoPE con theta 1e6, capas sin codificacion posicional (NoPE) cada cuatro, atención híbrida con ventana local de 512 y proporción 3:1 respecto a la global, e inicialización residual a cero. El vocabulario es de 32k tokens con embeddings atados.

El entrenamiento cubrió 1000 pasos (65.536.000 tokens) sobre un corpus intercalado de 200 millones de tokens con proporción EN 50 / Filipino 20 (4 fuentes) / código 25 / matemáticas 5, decontaminado con shingles de 13 gramos. Se usó el optimizador Muon a 0,01 combinado con AdamW a 0,001, schedule WSD (warmup 20, decay 0,3), fp16 con GradScaler, checkpointing de gradientes y secuencia de 1024. El resultado fue val_loss 3,7490 y val_bpb 1,5094 (3,5833 bytes/token, 16 lotes de validación = 131.072 tokens). La procedencia se registra mediante el kernel `caasiyatnilab/kislap-pilot-train` v7, el hash del bundle incluido en el checkpoint y la semilla 1337.

## Capacidades

- Generación de texto a nivel de continuación de secuencia, sin ajuste por instrucciones.
- No dispone de seguimiento de instrucciones ni de formato conversacional.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada a inglés y filipino, con calidad no fiable según el autor.
- Sin modo de razonamiento explícito, visión ni audio.
- Utilidad principal: reproducir curvas de pérdida y comparar decisiones de forma arquitectónica dentro de la escalera Kislap.

## Casos de uso

- Investigación sobre escalado de forma: comparar pilot_wide con pilot_base a igual presupuesto de parámetros para estudiar si la anchura compensa la profundidad, usando val_loss y val_bpb como métricas.
- Reproducción de experimentos: ejecutar el script `kaggle_run.py` con la ablación `pilot_wide`, el bundle y la semilla documentados para verificar el resultado publicado.
- Auditoría de provenance: inspeccionar el hash del bundle y la configuración del kernel para validar la trazabilidad del checkpoint en un pipeline de investigación.
- Estudio de atención híbrida: analizar el efecto de la combinación NoPE cada cuarta capa con ventana local 512 y atención global 3:1 en modelos de menos de 100M de parámetros.
- Benchmark de decontaminación: emplear el corpus de 13-gram shingles como referencia para diseñar protocolos de limpieza en nuevos conjuntos de evaluación.
- Docencia y formación: ilustrar el ciclo completo de un experimento de ablación pre-registrado, desde la hipótesis hasta la decisión basada en métricas, en un entorno de GPU gratuita.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| val_loss | 3,7490 |
| val_bpb | 1,5094 |
| Bytes/token | 3,5833 |
| Lotes de validación | 16 (131.072 tokens) |
| Comparación con pilot_base | +0,87% val_loss, -1,2% throughput |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 52,9M de parámetros en fp16 el peso ronda los 106 MB, aunque el repo ocupa 1,1 GB por el bundle y artefactos asociados.
- GPU recomendadas: el modelo se entrenó en una T4 de Kaggle; para inferencia cabe en cualquier GPU consumer con al menos 1 GB de VRAM.
- Cabe en GPU consumer: sí, en GTX 1050 Ti, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: no disponible; el autor no documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el autor solo reporta una caída del 1,2% de throughput frente a pilot_base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | val_loss | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kislap pilot-wide | 52,9M | 1024 | 3,7490 | Apache-2.0 | Hugging Face |
| Kislap pilot_base | no disponible (10x512) | 1024 | 3,7165 | Apache-2.0 | GitHub del proyecto |
| Kislap Nano | 275M | no disponible | no disponible (sin entrenar) | Apache-2.0 | GitHub del proyecto |

No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo conversacional: carece de seguimiento de instrucciones, tool use y calidad de generación fiable en inglés o filipino.
- El autor desaconseja explícitamente su despliegue en producción.
- Riesgo elevado de alucinación y de texto incoherente por el escaso entrenamiento (1000 pasos, 65,5M tokens).
- La decontaminación solo cubre los conjuntos de evaluación del bench congelado; nuevos conjuntos requieren re-probar.
- No es la forma definitiva del proyecto: el líder de la escalera sigue siendo pilot_base.
- La licencia Apache-2.0 permite uso comercial, pero el estado del modelo lo hace inadecuado para cualquier producto.
- Contexto limitado a 1024 tokens durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Caasiyatnilab/kislap-pilot
- Repositorio del proyecto: https://github.com/baketko/kislap
- Resultados de la escalera de ablaciones: `ablations/results.jsonl` en el repositorio
- Auditoría del proyecto: `docs/audit/08-project-audit-2026-12-04.md` en el repositorio
- Kernel de entrenamiento: `caasiyatnilab/kislap-pilot-train` v7 en Kaggle
