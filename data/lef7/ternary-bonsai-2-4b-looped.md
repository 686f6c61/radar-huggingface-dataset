# lef7/Ternary-Bonsai-2-4B-Looped

## Resumen
Ternary-Bonsai-2-4B-Looped es un adaptador no oficial publicado por el usuario lef7 sobre el modelo base prism-ml/Ternary-Bonsai-2-4B-mlx-2bit de Prism ML. No contiene pesos propios ni ha sido entrenado: añade un archivo de configuración (loop_config.json) y unas 100 líneas de código MLX que reutilizan los pesos 2-bit ternarios del modelo base ejecutando las capas 4 a 19 dos veces por token con amortiguación de 0,25 en la segunda pasada.

El objetivo es mejorar el razonamiento sin entrenamiento adicional mediante profundidad recurrente (looped transformer). Según la model card, esta configuración eleva la media de cuatro benchmarks públicos de 69,75 a 72,00 (+2,25 puntos, p = 0,005), con el mayor aumento en GSM8K (79,0 frente a 73,0), a cambio de un ~50 % más de trabajo de capas por token (53 tok/s frente a 75 tok/s en un M4 Pro).

Es relevante porque demuestra una técnica de adaptación training-free sobre modelos ternarios pequeños (4B) para Apple Silicon: solo funciona en MLX y depende del checkpoint exacto del modelo base (revisión dff2caaa).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención completa cada 4 capas y atención lineal en el resto; ejecución recurrente de capas 4-19 (2 pasadas, damping 0,25) |
| Parámetros totales | ~4B (heredados del base Ternary-Bonsai-2-4B-mlx-2bit) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Ternaria (2-bit MLX, paquete de 1,9 GB del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (formato de safetensors de mlx-lm); el adaptador no incluye pesos |

## Arquitectura y entrenamiento
El adaptador no modifica pesos: el modelo base es un transformer de 32 capas, 4B parámetros, cuantizado en ternario (2 bits) para MLX, con atención completa en cada cuarta capa y atención lineal en el resto. La innovación del adaptador es un bucle recurrente sobre las capas 4-19 (la mitad central: comienza tras la capa de atención 3 y termina en la 19): las capas 0-3 se ejecutan una vez, las capas 4-19 se ejecutan y luego se vuelven a ejecutar sobre su propia salida conservando solo un 25 % del cambio (h = h + 0,25 × (f(h) − h)), y las capas 20-31 se aplican una vez al resultado. Cada pasada mantiene su propia memoria (caché de atención y estado de atención lineal); con una sola pasada el modelo equivale exactamente a Bonsai plano.

No hay entrenamiento, RLHF ni DPO. La configuración se eligió escalando la mejor configuración encontrada en el modelo 2B (capas 4-15 de 24) a las 32 capas del 4B; según la model card, no se probaron otras configuraciones en el 4B. En el repo hermano del 2B, más pasadas, otras capas, memoria más ligera y complementos entrenados no mejoraron los resultados.

## Capacidades
- Generación de texto autoregresiva en MLX sobre Apple Silicon.
- Razonamiento matemático y aritmético con cadenas de razonamiento (mejora principal en GSM8K).
- Seguimiento de instrucciones (IFEval) y conocimiento general (MMLU-Pro) con la misma calidad que el base.
- Razonamiento científico básico (ARC-Challenge).
- Modo "thinking" opcional activable con el flag `--thinking` (usa las etiquetas think del modelo base).
- Muestreo configurable: decodificación voraz o muestreo recomendado por Prism ML (`--sample`).
- Ejecución en Python mediante `mlx_lm` y la clase `LoopedBonsai` del repositorio.
- No se documentan tool calling, uso de agentes, visión, audio ni capacidades multilingües específicas.

## Casos de uso
- Comparación de profundidad recurrente frente al modelo base: ejecutando `--passes 1` frente a `--passes 2` sobre las mismas preguntas se obtiene una evaluación A/B directa con un único cambio de configuración, útil para investigar profundidad efectiva sin reentrenar.
- Resolución de problemas aritméticos en local: el aumento de GSM8K (79,0 frente a 73,0) lo hace adecuado para asistentes de cálculo doméstico en Mac, donde la latencia de 53 tok/s es aceptable para respuestas de ~120 tokens.
- Prototipado de investigación en looped transformers: el código es corto (~100 líneas) y reutilizable, y permite probar otros rangos de capas o factor de amortiguación modificando `first_layer`, `last_layer`, `passes` y `damping`.
- Evaluación de cuantización ternaria en Apple Silicon: sirve como banco de pruebas de modelos 2-bit de 1,9 GB de paquete para medir pérdida de calidad frente a modelos de mayor precisión.
- Generación de texto en máquinas de consumo con memoria unificada: al heredar el paquete de 1,9 GB, puede ejecutarse en Mac con Apple Silicon sin GPU dedicada, siempre que se requiera texto de propósito general en inglés.
- Validación reproducibilidad de despliegue: el autor verificó que el código del repositorio reproduce palabra por palabra las respuestas de los benchmarks en 10 de 10 preguntas, lo que permite usar el repo como referencia determinista (decodificación voraz) en pruebas de regresión.

## Benchmarks y rendimiento
Mismos prompts y decodificación voraz con thinking desactivado; 200 preguntas en GSM8K, MMLU-Pro y ARC-Challenge, 100 en IFEval. Medido con MLX en un M4 Pro Mac (mlx-lm 0.32.2), diciembre de 2026. No son comparables con leaderboards oficiales.

| Benchmark | Bonsai 4B plano | Looped | Diferencia [IC 95 %] | Aciertos nuevos / perdidos | p |
|---|---|---|---|---|---|
| GSM8K (200) | 73,0 | 79,0 | +6,0 [+1,5, +10,5] | 17 / 5 | 0,017 |
| IFEval (100) | 79,0 | 79,0 | 0,0 [−4,8, +4,8] | 3 / 3 | 1,0 |
| MMLU-Pro (200) | 43,0 | 45,0 | +2,0 [−0,4, +4,4] | 5 / 1 | 0,22 |
| ARC-Challenge (200) | 84,0 | 85,0 | +1,0 [−1,0, +3,0] | 3 / 1 | 0,63 |
| Media de los cuatro | 69,75 | 72,00 | +2,25 | 28 / 10 | 0,005 |

Notas de la medición: sin GSM8K, los otros tres benchmarks ganan 11 y pierden 5 (p = 0,21). Aproximadamente la mitad de la ganancia en GSM8K se debe a longitud: las respuestas se cortan a 384 tokens y 48 respuestas del modelo plano se quedaron sin espacio frente a 42 del looped; de las 17 preguntas ganadas, 10 son casos donde el plano se cortó y el looped terminó. En las 146 preguntas donde ambos terminaron, el plano obtuvo 139 y el looped 142.

## Requisitos de hardware
- VRAM/memoria: el paquete del modelo base ocupa 1,9 GB (cuantización ternaria 2-bit MLX); el adaptador no añade pesos.
- Plataforma obligatoria: Apple Silicon (los tags indican mlx y apple-silicon); probado con Python 3.12 y mlx-lm 0.32.2.
- GPU: no se documenta soporte CUDA ni ROCm; en el documento aparece una limitación de compatibilidad con llama.cpp y LiteRT-LM que la model card deja cortada ("can't ru…"), por lo que no se puede concretar.
- Cabe en cualquier Mac con Apple Silicon con memoria suficiente para 1,9 GB de pesos más caché; no se dan cifras de memoria mínima.
- Despliegue: `pip install mlx-lm==0.32.2` y el script `run_looped.py` del repositorio; uso en código con `mlx_lm.load` y `LoopedBonsai(model, first_layer=4, last_layer=19, passes=2, damping=0.25)`.
- Rendimiento: 53 tok/s en modo looped frente a 75 tok/s en plano en un M4 Pro, para una respuesta de 120 tokens (~50 % más de trabajo de capas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad / plataforma |
|---|---|---|---|---|---|
| Ternary-Bonsai-2-4B-Looped (adaptador) | ~4B, 2-bit | no disponible | Media 72,00 en los 4 benchmarks del autor | Apache 2.0 | MLX, Apple Silicon |
| Ternary-Bonsai-2-4B-mlx-2bit (base) | ~4B, 2-bit | no disponible | Media 69,75 en los mismos benchmarks | Apache 2.0 | MLX, Apple Silicon |
| Ternary-Bonsai-2-2B-Looped | ~2B, 2-bit | no disponible | No publicado en esta información; otras configuraciones no mejoraron | no disponible | MLX, Apple Silicon |

No hay datos disponibles de otros modelos comparables (mismo tamaño ternario o misma técnica de bucle recurrente) en la información proporcionada.

## Limitaciones y advertencias
- Adaptador no oficial: no está hecho ni afiliado por Prism ML.
- Solo MLX y Apple Silicon; llama.cpp y LiteRT-LM no son compatibles según la model card, aunque la frase aparece truncada.
- Depende de la revisión exacta del modelo base (`dff2caaa23fa8706164c44c10f1b58feb405f76a`); otras revisiones pueden cambiar el comportamiento.
- Solo se probó una configuración de bucle en el 4B (capas 4-19, 2 pasadas, damping 0,25); no hay barrido de hiperparámetros que confirme el óptimo.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgos ni tasas de alucinación; el modelo es de 4B y 2-bit, con MMLU-Pro de solo 45,0.
- Idiomas: no se especifican; las pruebas son en inglés (los prompts de IFEval que pedían otro idioma se excluyeron).
- Ganancia estadística concentrada: fuera de GSM8K la mejora no es significativa (p = 0,21) y parte del aumento se explica por respuestas más largas que caben en el límite de 384 tokens.
- Coste computacional: ~50 % más de trabajo por token y menor velocidad (53 frente a 75 tok/s).
- Benchmark no oficial: muestras pequeñas (100-200 preguntas), prompts y puntuación propios; no comparable con leaderboards.
- Licencia Apache 2.0 permite uso comercial, pero la utilidad práctica está restringida a plataformas Apple.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lef7/Ternary-Bonsai-2-4B-Looped
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-mlx-2bit
- Repositorio hermano mencionado (2B looped): `Ternary-Bonsai-2-2B-Looped` (referenciado en la model card sin URL directa)
