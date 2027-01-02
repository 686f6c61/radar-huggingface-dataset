# Astral4Provider/Astral-Max-2B-127

## Resumen

Astral-Max-2B-127 es un checkpoint temprano (v0.1) de la línea "Max" de un modelo de lenguaje de clase 2B desarrollado por Astral4Provider. El modelo se distribuye en formato GGUF para su uso con llama.cpp y Ollama, y los metadatos del Hub lo etiquetan como modelo de visión-lenguaje y compatible con endpoints conversacionales, aunque la model card no aporta detalles sobre la arquitectura interna (se infiere una base derivada de Qwen 3.5 por los tags `qwen3_5` y `unsloth`). Los pesos suman 1.942.653.248 parámetros y el repositorio ocupa 6.6 GB.

El propio autor lo describe como un checkpoint experimental orientado a desarrollo, con competencias en chat, matemáticas y código todavía en progreso. Su evaluación empírica (five-prompt smoke test en Ollama) muestra un rendimiento deficiente en aritmética encadenada y generación de código, con una tasa de acierto del 40%, por debajo de referencias como `gemma3:4b-it-qat` (80%). El valor de esta ficha radica en documentar un estado de entrenamiento temprano y sus fallos conocidos, no en presentar una alternativa lista para producción.

No es un modelo adecuado para despliegue: el autor lo etiqueta explícitamente como "Below production standards" y "documented for diagnostic evaluation and iterative training rather than deployment".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base inferida de Qwen 3.5, según tags `qwen3_5`; detalles de capas y atención no disponibles) |
| Parametros totales | 1.942.653.248 (clase 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variante Q8 documentada en la model card; otras cuantizaciones no disponibles) |
| Idiomas soportados | no disponible (se observa fuga de ruso en trazas de razonamiento, según el análisis de errores del autor) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura más allá de los tags `qwen3_5`, `unsloth` y `llama.cpp`, y de la mención a bloques de razonamiento del tipo "Thinking..." en las salidas. Se trataría, por tanto, de un transformer derivado de una base Qwen 3.5 ajustado con las herramientas de Unsloth y convertido a GGUF, con soporte aparente de modo de razonamiento (etiquetas think en las trazas de salida). No se especifican datos de entrenamiento: ni número de tokens, ni composición del dataset, ni uso de RLHF/DPO.

La model card menciona objetivos de "RSI" (self-improvement recursivo) con trazas de auto-mejora a pequeña escala y estabilidad no verificada, pero no aporta evidencia experimental más allá del smoke test de cinco prompts. El desarrollo se centra en fusionar capacidades específicas (chat, matemáticas, código) en un único modelo manteniendo la calidad conversacional.

## Capacidades

- Generación de texto y conversación multi-turno estándar: la evaluación cualitativa del autor la califica como "Strong" en dominio Chat.
- Razonamiento aritmético básico aislado: acertó 9 x 32 en la variante Math-Q8, pero la variante Max-Q8 devolvió 282.
- Matemáticas encadenadas: fallo confirmado en la expresión `(24 * 2) / 0.5 * 4 * 2`, donde ambos modelos omiten el factor final `* 2` y devuelven 192 en lugar de 768.
- Generación de código: calificada como "Deficient"; la variante Max-Q8 emitió código con error de sintaxis (`print(f(5), 100))`) en lugar de un juego funcional.
- Modo de razonamiento: la model card menciona bloques "Thinking...", lo que sugiere soporte de trazas de razonamiento mediante etiquetas think.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card señala explícitamente fallos en operaciones encadenadas.
- Capacidades multilingües: no disponibles; se documenta fuga cruzada de ruso en respuestas en inglés.
- Capacidades de visión: los tags declaran `vision-language-model`, pero la model card no documenta ni evalúa ninguna capacidad visual, por lo que no puede confirmarse.
- Auto-mejora auxiliar ("RSI"): documentada como "Minimal", limitada a trazas pequeñas sin estabilidad verificada.

## Casos de uso

- Evaluación diagnóstica de checkpoints en entrenamiento: el modelo está pensado para inspeccionar regresiones de entrenamiento (por ejemplo, comparar Max-Q8 frente a Math-Q8) antes de invertir en entrenamientos mayores. El propio autor lo recomienda como referencia de evolución.
- Pruebas de infraestructura de despliegue GGUF: con 6.6 GB de repositorio y una variante Q8 de 2.7 GB, sirve para validar pipelines de llama.cpp, Ollama o endpoints compatibles con APIs conversacionales antes de cambiar a modelos finales.
- Experimentos de research sobre fusión de capacidades: los fallos de aritmética encadenada y de código documentados sirven como casos de estudio para técnicas de supervisión que refuercen el seguimiento de operaciones intermedias.
- Prototipos de chat de baja exigencia: la valoración "Strong" en Chat permite usarlo en demos internas de conversación multi-turno donde no se requiera precisión numérica ni código ejecutable.
- Análisis de fuga multilingüe: el incidente documentado de mezcla de trazas en ruso con respuestas en inglés lo convierte en un caso útil para investigar control de idioma en modelos derivados de bases multilingües.
- Aprendizaje sobre evaluación con smoke tests: la tabla de resultados del autor (paso/fallo por prompt, con tokens estimados) sirve como plantilla de evaluación rápida para otros checkpoints en preparación.

## Benchmarks y rendimiento

Los únicos datos disponibles son del smoke test de cinco prompts ejecutado por el autor en la CLI de Ollama. Los conteos de tokens son estimaciones (`~chars / 4`), no telemetría real del tokenizer.

| Modelo | Tamano del artefacto | Tasa de acierto | Tokens totales estimados | Tokens medios por tarea |
|---|---|---|---|---|
| Astral-2B-Math-Q8 | 2.7 GB | 3/5 (60%) | ~345 | ~69 |
| Astral-2B-Max-Q8 | 2.7 GB | 2/5 (40%) | ~600 | ~120 |
| gemma3:4b-it-qat | 4.0 GB | 4/5 (80%) | ~805 | ~161 |

Resultados por tarea:

| Prompt | Criterio de referencia | Astral-2B-Math-Q8 | Astral-2B-Max-Q8 | gemma3:4b-it-qat |
|---|---|---|---|---|
| Hello | Saludo apropiado | PASS (~25) | PASS (~45) | PASS (~65) |
| Capital de Francia | Paris | PASS (~35) | PASS (~65) | PASS (~55) |
| 9 x 32 | 288 | PASS (~35) | FAIL — 282 (~75) | PASS (~35) |
| (24 x 2)/0.5 x 4 x 2 | 768 | FAIL — 192 (~55) | FAIL — 192 (~125) | PASS (~90) |
| Juego simple en Python | Juego completo y ejecutable | FAIL — stub sin bucle (~195) | FAIL — error de matemática y sintaxis (~285) | PASS (~560) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte explícitamente de que estos resultados de un test de cinco prompts no se generalizan a suites completas.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante Q8 pesa 2.7 GB en disco, lo que se traduce en aproximadamente 3 a 4 GB de VRAM en carga con overhead de contexto; cuantizaciones más bajas (Q4) de las que no se documentan detalles reducirían la huella previsiblemente.
- GPU recomendadas: para inferencia es suficiente cualquier GPU con 4 GB o más de VRAM; modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100 o incluso iGPU con memoria unificada pueden ejecutar la variante Q8.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en cuantización Q8; con cuantizaciones menores, el umbral bajaría.
- Opciones de despliegue: llama.cpp y Ollama son las vías documentadas por los tags y por el propio proceso de evaluación del autor (CLI de Ollama). Compatible con servidores que expongan endpoints conversacionales (tag `endpoints_compatible`). vLLM, TGI u otros motores no están documentados.
- Latencia y throughput: no disponibles; Ollama no reportó `eval_count` durante la evaluación del autor, y no se publican cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de acierto (smoke test) | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Astral-Max-2B-127 | ~2B (1.942.653.248) | no disponible | 2/5 (40%) | no disponible | GGUF | Hugging Face (0 descargas, 0 likes) |
| Astral-2B-Math-Q8 | ~2B (variante del autor) | no disponible | 3/5 (60%) | no disponible | GGUF | no disponible fuera de la comparativa del autor |
| gemma3:4b-it-qat | ~4B | no disponible en la información | 4/5 (80%) | no disponible en la información | QAT, distribución vía Ollama | Ollama / Google |

La comparativa se limita a los tres modelos documentados en la model card. Astral-Max-2B-127 presenta menor tasa de acierto que la variante Math del mismo autor y que gemma3:4b-it-qat, y no hay datos de contexto, licencia ni benchmarks estándar para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Estado temprano (v0.1): el autor lo declara explícitamente "Below production standards" y destinado a evaluación diagnóstica, no a despliegue.
- Aritmética encadenada: omite factores finales en operaciones multipaso (192 en lugar de 768) y comete errores en productos simples (282 en lugar de 288).
- Generación de código deficiente: produce errores de sintaxis y stubs sin bucle de ejecución; no genera código ejecutable fiable.
- Fuga multilingüe: se han documentado trazas de razonamiento y texto en ruso mezclados en respuestas en inglés (incidente observado en Astral-2B-Math-Q8); el control de idioma no está verificado en Max-Q8.
- Riesgo de alucinación en derivaciones numéricas: los fallos aritméticos documentados demuestran que no es fiable para cálculos automáticos.
- Licencia no disponible: no se especifican términos de uso ni restricciones comerciales; no se debe asumir permiso de uso comercial sin consultar con el autor.
- Capacidades de visión no verificadas: los tags anuncian `vision-language-model`, pero la model card no evalúa ni documenta ninguna capacidad visual.
- Tokens estimados: los conteos del smoke test son aproximaciones por longitud de caracteres, no telemetría del tokenizer.
- Generalización no demostrada: la evaluación de cinco prompts no permite extrapolar el rendimiento a otros dominios o tareas.
- RSI sin verificación: la auto-mejora mencionada es "Minimal" y su estabilidad no ha sido comprobada.

## Enlaces

- Hugging Face: https://huggingface.co/Astral4Provider/Astral-Max-2B-127
- No se han encontrado otros enlaces relevantes en la información disponible (papers, blogs, repositorios o demos del autor no disponibles).
