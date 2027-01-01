# Nanthasit/sakthai-context-3b-tools-sft-v3

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v3 es un adaptador LoRA para llamada de herramientas (tool calling) desarrollado por Nanthasit (House of Sak) y construido sobre el modelo base Qwen2.5-3B-Instruct de Alibaba Cloud. El adaptador se entrena con QLoRA (cuantización 4-bit NF4, rango 16) sobre el conjunto de datos propietario sakthai-cycle-suite-v1 v1.4.0, en inglés y con verificación de fugas (leak-checked). El objetivo del experimento es medir si un mayor número de épocas (3 frente a 2 en la versión v2) mejora la precisión de los argumentos generados a escala de 3.000 millones de parámetros.

La relevancia de esta ficha es metodológica más que práctica: la propia model card marca el modelo como "PREV (adapter)" y "Deprecated / Superseded", y una corrección publicada el 25 de diciembre de 2026 reconoce que el adaptador no supera a su modelo base en llamada de herramientas según BFCL v3 (74,3 % AST frente al 84,1 % del Qwen2.5-3B-Instruct con su plantilla de chat nativa). El autor recomienda en su lugar sakthai-context-3b-tools-sft-v6 o el modelo fusionado 3b-merged-v8.1. La licencia es la Qwen Research License, de uso exclusivamente no comercial.

El repositorio ocupa 0,1 GB al contener únicamente los pesos del adaptador, no los del modelo base. El modelo está destinado a generación de texto conversacional con soporte de function calling y agentes, y solo declara inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA / QLoRA (rango 16, 4-bit NF4) |
| Parametros totales | 3B (modelo base) + adaptador LoRA; número de parámetros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; el adaptador se distribuye en safetensors (cuantizaciones de inferencia no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-3B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 añadido a Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El ajuste se realizó con QLoRA (cuantización 4-bit NF4), usando las librerías TRL y PEFT. El entrenamiento se llevó a cabo en GPU Kaggle T4 durante 3 épocas (frente a las 2 épocas de la versión v2), con tamaño de batch 1 × 16 (gradient accumulation), longitud de secuencia de 1024 tokens y tasa de aprendizaje de 2e-4.

El conjunto de datos de entrenamiento es sakthai-cycle-suite-v1 versión v1.4.0, exclusivamente en inglés y con verificación de fugas (leak-checked) para evitar contaminación entre entrenamiento y evaluación. El experimento concreto que caracteriza esta versión es evaluar si un mayor número de épocas mejora la precisión en los argumentos de las llamadas a herramientas a la escala de 3B. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Los resultados declarados son anteriores a la corrección que reconoce el menor rendimiento frente al modelo base en BFCL v3.

## Capacidades

- Generación de texto conversacional en inglés.
- Llamada de herramientas y function calling (capacidad principal del adaptador).
- Selección de herramientas sobre conjuntos amplios: 94,44 % de selección macro en BFCL v3 Non-Live y 88,6 % de selección en SakThai Bench v2.
- Generación de argumentos estructurados en formato AST: 74,31 % macro AST y 73,39 % micro AST en BFCL v3.
- Adaptación a herramientas no vistas durante el entrenamiento (held-out tools): 78 % según SakThai Bench v2 (n=41).
- Soporte multilingüe: limitado a inglés según los metadatos.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito ni modo thinking.

## Casos de uso

- Enrutamiento de herramientas en asistentes conversacionales: el modelo selecciona de forma fiable qué función invocar (94,44 % en BFCL v3 Non-Live) en diálogos en inglés, lo que permite construir agentes que deciden entre un catálogo amplio de API.
- Prototipado académico de pipelines de function calling: al ser un adaptador de 0,1 GB sobre un modelo base de 3B, es adecuado para reproducir experimentos de QLoRA y comparar número de épocas en hardware de gama media como T4.
- Generación de argumentos con esquema JSON en aplicaciones internas: con 74,31 % AST macro, puede usarse como baseline para validar esquemas estrictos antes de escalar a modelos mayores o al modelo fusionado 3b-merged-v8.1.
- Evaluación de generalization en herramientas no vistas: los 78 puntos en held-out tools (n=41) lo hacen útil para investigar cómo los adaptadores LoRA pequeños transfieren el aprendizaje de llamadas a herramientas nuevas.
- Integración en entornos de bajo presupuesto como base de estudio: al requerir el modelo base Qwen2.5-3B-Instruct y un adaptador de pocos cientos de MB, cabe en GPU de consumidor de 8-16 GB con cuantización, sirviendo para ejercicios de investigación de agentes simples.
- Referencia comparativa en benchmarks internos: los resultados publicados en BFCL v3 y SakThai Bench v2 permiten usarlo como punto de partida documentado en estudios de ablación sobre épocas y datos.

## Benchmarks y rendimiento

| Tarea / benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (Nanthasit/sakthai-bench-v2) | Overall Selection | 88,6 |
| SakThai Bench v2 (Nanthasit/sakthai-bench-v2) | Overall Strict | 34,7 |
| SakThai Bench v2 (Nanthasit/sakthai-bench-v2) | Held-Out Tools (n=41) | 78,0 |
| BFCL v3 oficial (n=1240) | Non-Live Selection (macro) | 94,44 |
| BFCL v3 oficial (n=1240) | Non-Live AST (macro) | 74,31 |
| BFCL v3 oficial (n=1240) | Overall AST (micro) | 73,39 |

Nota de calibración publicada por el autor el 25 de diciembre de 2026: el modelo base Qwen2.5-3B-Instruct con su plantilla de chat nativa obtiene 84,1 % AST en BFCL v3, frente al 74,3 % de este adaptador. Los resultados anteriores del modelo base en la tarjeta estaban medidos con el prompt de SakThai, que penaliza alrededor de 16 puntos a Qwen sin adaptar. Todos los resultados declarados tienen `verified: false`.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar Qwen2.5-3B-Instruct; con cuantización 4-bit el modelo base ocupa aproximadamente 1,5-2 GB de pesos, más activaciones y caché KV, por lo que el total suele quedar por debajo de 4-6 GB.
- GPU recomendadas: NVIDIA T4 (la usada en el entrenamiento), además de A100, H100 o RTX 4090 para inferencia con mayor velocidad.
- Cabe en GPU de consumidor: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 o incluso en tarjetas de 8 GB con cuantización 4-bit.
- Opciones de despliegue: PEFT con transformers (loader estándar de adaptadores LoRA), vLLM con soporte LoRA, TGI si admite el adaptador, y llama.cpp/Ollama solo si se fusiona el adaptador en un modelo GGUF (no hay GGUF publicado para este adaptador concreto).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 (House of Sak) | 3B | Pesos fusionados | 86,5 % | 86,0 % | Qwen Research | Flagship, con GGUF |
| sakthai-context-3b-tools-sft-v6 (House of Sak) | 3B | Adaptador LoRA | 77,3 % | 89,4 % | Qwen Research | Recomendado como sustituto |
| Qwen2.5-3B-Instruct (modelo base) | 3B | Pesos completos | 84,1 % (con su plantilla) | No disponible | Qwen Research | Base del adaptador |
| sakthai-context-3b-tools-sft-v3 (este modelo) | 3B | Adaptador LoRA | 74,3 % | 88,6 % | Qwen Research | Deprecado / Superseded |

## Limitaciones y advertencias

- El propio autor marca el modelo como "Deprecated / Superseded" y recomienda usar sakthai-context-3b-tools-sft-v6.
- El adaptador no supera a su modelo base en BFCL v3: 74,3 % AST frente a 84,1 % del Qwen2.5-3B-Instruct con su plantilla nativa, según la corrección del 25 de diciembre de 2026.
- El score "Overall Strict" de SakThai Bench v2 es bajo (34,7), lo que indica que la precisión estricta en argumentos y llamadas completas es limitada.
- Todos los resultados de benchmarks están sin verificar externamente (`verified: false`) y proceden de conjuntos de evaluación del propio autor (SakThai Bench v2) o de evaluaciones autoinformadas en BFCL v3.
- Sesgos conocidos: no documentados; al entrenarse solo en inglés, el rendimiento en otros idiomas no está garantizado y la documentación no lo cubre.
- Licencia Qwen Research License: uso exclusivamente no comercial; la tarjeta advierte que versiones anteriores mencionaban Apache 2.0 por error. Para uso comercial, este modelo y todos los derivados de Qwen2.5-3B-Instruct están restringidos.
- Al ser un adaptador LoRA, la calidad final depende del modelo base; cualquier actualización o cambio de Qwen2.5-3B-Instruct afecta al resultado.
- Riesgo de alucinación en herramientas y argumentos no disponibles: aunque la selección es alta (94,44 % macro), el AST de generación de argumentos cae alrededor de 20 puntos, lo que aumenta el riesgo de invocar funciones con parámetros incorrectos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de calibración BFCL v3: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sucesor recomendado: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
