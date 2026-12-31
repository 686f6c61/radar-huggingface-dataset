# Nanthasit/sakthai-context-3b-tools-sft-v6

## Resumen
`sakthai-context-3b-tools-sft-v6` es un adaptador LoRA (entrenado con QLoRA) para *tool calling* desarrollado por Nanthasit (House of Sak) sobre el modelo base `Qwen/Qwen2.5-3B-Instruct`. Su objetivo es especializar un transformer decoder de 3.000 millones de parámetros en la selección y generación correcta de llamadas a funciones en inglés, con énfasis en peticiones paralelas y de múltiples partes.

El adaptador se entrena sobre el conjunto `Nanthasit/sakthai-cycle-suite-v1` (versión 1.8.0), en una sola GPU T4 de Kaggle, con cuantización 4-bit NF4, rango 16, dos épocas, secuencia de 1.024 tokens y tasa de aprendizaje 2e-4. No es un modelo de pesos completos: requiere cargar el base Qwen2.5-3B-Instruct y aplicar el adaptador (repo de 0,1 GB).

Es relevante porque el autor publica métricas externas sobre el Berkeley Function Calling Leaderboard v3 (1.240 filas) y reconoce explícitamente que el modelo **no supera a su base** en BFCL v3 cuando se evalúa con la plantilla de chat nativa de Qwen (84,1 % AST frente a 77,3 %). Además, la licencia es la Qwen Research License, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-3B-Instruct) con adaptador LoRA (QLoRA 4-bit NF4, r=16) |
| Parametros totales | ~3.000 millones en el modelo base; adaptador LoRA de 0,1 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con secuencia de 1.024 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino por LoRA sobre `Qwen/Qwen2.5-3B-Instruct`, un transformer decoder de 3B parámetros. El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4, rango 16) usando la librería TRL, con SFT, en una única GPU T4 de Kaggle, precisión fp16, batch 1×16, longitud de secuencia 1.024, dos épocas, LR 2e-4 y configuración de llamadas paralelas ×2.

Los datos provienen de `Nanthasit/sakthai-cycle-suite-v1` v1.8.0, que incorpora todas las pistas de v1.7.0 más el track `parallel_complete` (400 filas) orientado a peticiones multiparte con valores explícitos por parte, con el objetivo de reducir `missing_call`, `extra_call` y `value-drift`. El autor declara que el conjunto fue sometido a comprobación de fugas (*leak-checked*). No se indica en la información disponible si se aplicó RLHF o DPO.

## Capacidades
- Generación de texto y conversación con formato de chat (pipeline `text-generation`).
- *Tool calling* en inglés: selección de función y generación de argumentos.
- Llamadas paralelas y peticiones multiparte con valores explícitos por parte.
- Manejo de preguntas de irrelevancia (no llamar a funciones cuando no procede), con la salvedad de posible inflado de la métrica.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni razonamiento extendido en la información disponible.

## Casos de uso
- Integración en agentes de automatización: el adaptador selecciona funciones y construye argumentos JSON para flujos multi-paso, y su métrica de selección BFCL v3 de 93,12 % lo hace útil como capa ligera de enrutamiento de herramientas en inglés.
- Asistentes de soporte con API de negocio: con 3B parámetros y despliegue en una sola GPU consumer, puede gestionar consultas donde deba elegir entre varias herramientas y evitar llamadas innecesarias.
- Orquestación de llamadas paralelas: peticiones del tipo "consulta el tiempo y el vuelo" se resuelven generando varias llamadas en una sola respuesta, apoyado en el track `parallel_complete`.
- Prototipado de copilotos de desarrollador: tool calling para ejecutar búsquedas, comandos o lecturas de ficheros en entornos de pruebas, con requisitos de VRAM moderados.
- Evaluación comparativa de adaptadores: el repositorio incluye métricas sobre SakThai Bench v2 y BFCL v3, útil como línea base para experimentos de fine-tuning en hardware limitado.
- Despliegue en entornos de investigación y prototipos académicos, donde la licencia Qwen Research (uso no comercial) es aceptable.

## Benchmarks y rendimiento
Datos declarados por el autor; ninguno está verificado de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 89,4 |
| SakThai Bench v2 | Overall Strict | 34,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 |
| BFCL v3 (n=1.240) | Non-Live Selection (macro) | 93,12 |
| BFCL v3 (n=1.240) | Non-Live AST (macro) | 77,31 |
| BFCL v3 (n=1.240) | Overall AST (micro) | 78,15 |

El autor añade datos adicionales en la model card: BFCL irrelevance 75,42 % (considerado posiblemente inflado), benchmark paralelo 85,3 % frente a 69,3 % de la versión 3b-v4, y una advertencia donde indica que con la plantilla de chat nativa de Qwen2.5-3B-Instruct el base obtiene 84,1 % AST frente a 77,3 % de este adaptador (78,1 % con esa misma plantilla).

## Requisitos de hardware
- VRAM estimada: al ser un adaptador, requiere cargar el base Qwen2.5-3B-Instruct (~6 GB en fp16, ~2-3 GB en cuantización 4-bit) más el adaptador de 0,1 GB.
- GPU recomendadas: una T4 (16 GB) fue suficiente para entrenar; para inferencia cabe en RTX 3060 12 GB, RTX 4000 y superiores.
- Cabe en GPU consumer: sí, con cuantización 4-bit cabe en GPU de 6-8 GB; en fp16 requiere ~8 GB.
- Opciones de despliegue: frameworks PEFT/Transformers o fusión del adaptador para usar vLLM, llama.cpp u Ollama tras convertir pesos; no se indica disponibilidad de GGUF directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | BFCL v3 AST | Licencia |
|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v6 | 3B | LoRA adapter | 77,3 % (non-live) | Qwen Research |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5 % | Qwen Research |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA adapter | 65,6 % | Qwen Research |
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1 % con plantilla nativa (dato del autor) | Qwen Research |

No se dispone de datos comparables de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- Licencia Qwen Research: uso exclusivamente no comercial. La model card corrige una mención previa errónea a Apache 2.0.
- El autor declara que el modelo no supera al base Qwen2.5-3B-Instruct en BFCL v3 cuando se evalúa con la plantilla nativa del base.
- La puntuación de irrelevancia (75,4 %) está probablemente inflada por contaminación del conjunto de entrenamiento con nombres de funciones de BFCL v3; debe leerse como cota superior.
- Solo inglés; el contexto máximo no está documentado y el entrenamiento usó secuencias de 1.024 tokens.
- Riesgo de alucinación y de selección incorrecta de herramientas (strict 34,0 % en SakThai Bench v2).
- Métricas no verificadas y procedentes del propio autor; sin evaluación independiente.
- El repositorio contiene solo el adaptador, por lo que en producción es necesario fusionarlo o servirlo junto al base, con los requisitos de licencia asociados.
- Estado marcado como PREV (adapter) dentro de la familia; el autor recomienda la versión `3b-merged-v8.1` como referencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluación: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Perfil del autor: https://huggingface.co/Nanthasit
