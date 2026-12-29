# Nanthasit/sakthai-context-3b-tools-sft-v2

## Resumen

SakThai Context 3B Tools SFT v2 es un adaptador LoRA (QLoRA, 4 bits NF4, r16) entrenado por Nanthasit (House of Sak) sobre el modelo base Qwen2.5-3B-Instruct. Su propósito es especializar un modelo de 3.000 millones de parámetros en la selección y generación de llamadas a herramientas (*tool calling* y *function calling*) para flujos de agentes en inglés.

El adaptador se entrenó mediante SFT con la librería TRL sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), en una única configuración de Kaggle T4 con precisión fp16, batch 1x16, secuencia de 1024 tokens, 2 épocas y tasa de aprendizaje 2e-4. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con pesos completos.

Su relevancia es limitada pero ilustrativa: el propio autor ha documentado el 25 de diciembre de 2026 que este adaptador **no supera a su modelo base** en BFCL v3 cuando el base se evalúa con su plantilla de chat nativa (84,1 % AST frente a 70,4 %). Además, la model card lo marca como obsoleto y recomienda migrar a versiones posteriores de la familia. Es, por tanto, un caso de estudio sobre calibración de evaluaciones de tool calling más que una opción de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA |
| Parámetros totales | 3B en el modelo base; adaptador LoRA de rango 16 (tamaño del adaptador no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | QLoRA 4 bits NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con QLoRA (cuantización 4 bits NF4, rango 16) de Qwen2.5-3B-Instruct, un transformer decoder-only con atención completa. El adaptador se entrenó con TRL mediante supervisión directa (SFT) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con verificación de fugas de datos (*leak-checked*).

La configuración de entrenamiento documentada es: GPU Kaggle T4, cómputo en fp16, batch de 1x16, longitud de secuencia de 1024 tokens, 2 épocas y LR de 2e-4. No se documentan fases de RLHF, DPO ni decodificación especulativa. La model card no detalla la composición del dataset ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Selección de herramientas (*tool selection*) y generación de llamadas a funciones en formato estructurado.
- Soporte de *tool calling* y *function calling*, orientado a flujos de agentes.
- Manejo de llamadas paralelas a herramientas (capacidad declarada por la familia; no verificada de forma independiente para este adaptador).
- Reconocimiento de consultas que no requieren llamada a herramienta (evaluado en BFCL v3 con preguntas de irrelevancia).
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo en inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado de agentes de tool calling en inglés: el adaptador se carga sobre Qwen2.5-3B-Instruct con PEFT y permite experimentar con selección de herramientas sin entrenar desde cero.
- Investigación sobre evaluación de function calling: útil como referencia para reproducir el efecto de la plantilla de prompt en las métricas de BFCL, documentado por el propio autor (una diferencia de unos 16 puntos entre plantillas).
- Asistentes internos de consulta a APIs: el modelo selecciona la función adecuada y genera argumentos parcialmente correctos, suficiente para demos y pruebas de concepto.
- Generación de borradores de esquemas de llamadas en pipelines de agentes con verificación posterior humana o mediante validación de esquema.
- Bancos de pruebas de robustez frente a herramientas no vistas: el autor reporta un 85,4 % en herramientas *held-out* (n=41), útil para estudiar generalización a APIs nuevas.
- Formación y auditoría de metodologías de benchmark: la model card documenta correcciones y calibraciones, lo que lo convierte en un ejemplo didáctico de cómo medir correctamente tool calling.

## Benchmarks y rendimiento

Datos declarados por el autor (métricas no verificadas de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict / Args | 33,0 |
| SakThai Bench v2 | Partial Arguments | 50,4 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live (n=1240) | Selection (macro) | 93,38 |
| BFCL v3 Non-Live (n=1240) | AST (macro) | 70,38 |
| BFCL v3 (n=1240) | Overall Selection (micro) | 87,74 |
| BFCL v3 (n=1240) | Overall AST (micro) | 70,65 |

Corrección publicada por el autor el 25 de diciembre de 2026: con la plantilla de chat nativa, Qwen2.5-3B-Instruct alcanza un 84,1 % de AST en BFCL v3, frente al 70,4 % de este adaptador. Los resultados de la familia reportados en la misma model card incluyen 3b-merged-v8.1 con 86,5 % AST y 86,0 % de selección en bench-v2.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB; con cuantización de 4 bits, alrededor de 2-3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; una T4 o RTX 3060 de 12 GB es suficiente para el adaptador según la configuración de entrenamiento empleada (Kaggle T4).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 Ti, RTX 4070 y superiores, siempre cargando el base en 4 bits o 8 bits.
- Opciones de despliegue: PEFT sobre transformers; para servidores, la fusión del adaptador y posterior conversión a GGUF permitiría usar llama.cpp u Ollama, aunque el autor no publica pesos fusionados ni GGUF para esta versión. vLLM y TGI admiten adaptadores LoRA, pero no hay configuración documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | BFCL v3 AST | Bench-v2 sel | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v2 (este) | Adaptador LoRA | 3B | 70,4 % | 88,4 % | Qwen Research (no comercial) | Obsoleto |
| sakthai-context-3b-merged-v8.1 | Pesos completos | 3B | 86,5 % | 86,0 % | Qwen Research (no comercial) | Recomendado por el autor |
| sakthai-context-3b-tools-sft-v6 | Adaptador LoRA | 3B | No disponible | No disponible | Qwen Research (no comercial) | Sucesor indicado |
| Qwen2.5-3B-Instruct (base) | Pesos completos | 3B | 84,1 % (plantilla nativa) | No evaluado | Qwen Research (no comercial) | Base |

## Limitaciones y advertencias

- Licencia Qwen Research: **uso no comercial únicamente**. La model card advierte de que versiones anteriores indicaban Apache 2.0 por error; no debe asumirse esa licencia.
- El autor ha documentado que el adaptador rinde peor que el modelo base en BFCL v3 con la plantilla nativa (70,4 % frente a 84,1 %). La puntuación destacada depende de una plantilla de prompt que penaliza a Qwen base.
- La generación de argumentos exactos es baja: 33,0 % de coincidencia estricta y 50,4 % de argumentos parciales en bench-v2.
- Estado obsoleto: el autor recomienda usar sakthai-context-3b-tools-sft-v6 en su lugar.
- Solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación en selección de funciones no presente en la información proporcionada; los bench-v2 *held-out* (85,4 %) sugieren generalización razonable pero no se detalla el conjunto de pruebas.
- Es un adaptador, no pesos completos: requiere el base Qwen2.5-3B-Instruct y una versión compatible de PEFT/transformers.
- Datos de benchmarks declarados por el autor y marcados como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Resultados de calibración BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Versión recomendada: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Versión sucesora del adaptador: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Perfil del autor: https://huggingface.co/Nanthasit
