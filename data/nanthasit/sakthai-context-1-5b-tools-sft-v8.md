# Nanthasit/sakthai-context-1.5b-tools-sft-v8

## Resumen
SakThai Context 1.5B — Tool-Calling QLoRA v8 es un adaptador LoRA (PEFT) para generación de texto especializado en tool calling, desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Resuelve el problema de hacer que un modelo de 1.5B parámetros seleccione y emita correctamente llamadas a funciones con múltiples herramientas, incluyendo peticiones con múltiples partes (parallel_complete).

El adaptador se entrenó con QLoRA (4-bit NF4, r=16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.8.0, en inglés, en una única GPU T4. Es relevante ahora porque el autor documenta un proceso de evaluación comparativa reproducible (BFCL v3 y sakthai-bench-v2) y publica un veredicto explícito de rechazo en 1.5B: el modelo v7 de la misma familia obtiene 65.6% en BFCL v3 AST frente al 55.3% de esta versión.

Se trata de un adaptador de 0.1 GB que requiere cargar el modelo base Qwen2.5-1.5B-Instruct, con licencia Apache 2.0 y soporte únicamente en inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base) + adaptador LoRA r=16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se publica en safetensors fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-1.5B-Instruct |

## Arquitectura y entrenamiento
El adaptador se construye sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. El ajuste se realizó con QLoRA, es decir, cuantización de los pesos base a 4 bits NF4 con adaptadores LoRA de rango 16, entrenados mediante TRL SFT. El entrenamiento se llevó a cabo en una sola GPU Kaggle T4 con precisión fp16, batch size 1x16, longitud de secuencia 1024, 2 épocas, factor de paralelización x2 y tasa de aprendizaje 2e-4.

Los datos provienen del dataset Nanthasit/sakthai-cycle-suite-v1 en su versión v1.8.0, que añade a las pistas de v1.7.0 un conjunto nuevo llamado parallel_complete (400 filas) con peticiones multiparte y valores explícitos por parte, orientado a corregir missing_call, extra_call y value-drift. El autor indica que el entrenamiento está sometido a comprobación de fugas (leak-checked) y que el objetivo es tool calling en inglés.

## Capacidades
- Selección y emisión de llamadas a funciones (tool calling) sobre un conjunto de herramientas definido por el usuario.
- Gestión de peticiones multiparte con valores explícitos por parte (parallel_complete), orientada a llamadas en paralelo.
- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento multi-paso y uso de herramientas encadenadas, según la evaluación sobre sakthai-bench-v2 y BFCL v3 Non-Live.
- Capacidad limitada de rechazo de llamadas irrelevantes (puntuación BFCL irrelevance del 70.0%, marcada como posiblemente inflada por el autor).
- No dispone de visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso
- Integración en agentes de tool calling de baja latencia: el adaptador de 1.5B permite ejecutar selección de funciones en entornos con recursos reducidos, con un 77.12% de selección en BFCL v3 Non-Live.
- Orquestación de herramientas en paralelo: la pista parallel_complete se diseñó específicamente para peticiones que requieren varias llamadas con valores explícitos por parte, útil en workflows de automatización.
- Prototipado de asistentes con función de llamada en inglés: como adaptador PEFT se puede cargar sobre Qwen2.5-1.5B-Instruct y probar rutas de tool calling locales sin reentrenar el modelo base.
- Generación de llamadas a API desde formularios o pipelines estructurados: el 90.4% de selección en sakthai-bench-v2 lo hace viable como capa de selección de función dentro de un pipeline mayor.
- Investigación de evaluación en tool calling: el autor publica el dataset y el benchmark sakthai-bench-v2, de modo que sirve como referencia reproducible para estudiar el efecto de añadir datos parallel_complete en modelos de 1.5B.
- Despliegue en entornos educativos o de bajo presupuesto: cabe en una GPU consumidora y permite replicar benchmarks BFCL v3 a bajo coste.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 90.4 |
| SakThai Bench v2 | Overall Strict | 31.0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90.2 |
| BFCL v3 Non-Live (n=1240) | Selection (macro) | 77.12 |
| BFCL v3 Non-Live (n=1240) | AST (macro) | 55.31 |
| BFCL v3 Overall | AST (micro) | 60.08 |

Además, el autor documenta en la model card otros datos: 48.3% partial, 0 casos degenerados en sakthai-bench-v2, y 70.0% de irrelevance en BFCL v3 (marcado como probablemente inflado por contaminación de la pista irrelevance_near_miss). Comparación con el modelo de la misma familia v7: BFCL non-live 88.4/65.6 frente a 77.1/55.3 de este v8, es decir, un empeoramiento de 11.3 puntos en selección y 10.3 en AST.

## Requisitos de hardware
- VRAM estimada: el adaptador pesa 0.1 GB, pero requiere cargar Qwen2.5-1.5B-Instruct completo; en fp16 se estiman aproximadamente 3-4 GB de VRAM, y en cuantización 4-bit alrededor de 1-2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; el autor entrenó y evaluó en una Kaggle T4.
- Cabe en GPU consumidora: sí, en GPUs tipo RTX 3060, RTX 4060, T4 o superiores.
- Opciones de despliegue: PEFT con transformers (para el adaptador), vLLM o llama.cpp para el modelo base, si bien el adaptador debe fusionarse o cargarse mediante PEFT; Ollama no soporta adaptadores PEFT directamente según la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v8 (este) | 1.5B | Adapter LoRA | 55.31 | 90.4 | Apache 2.0 | Hugging Face |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adapter LoRA | 65.6 | 90.6 | Apache 2.0 | Hugging Face |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86.5 | 86.0 | Apache 2.0 | Hugging Face + GGUF |
| sakthai-context-0.5b-merged-v8 | 0.5B | Pesos completos | 47.6 | 84.4 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Advertencia explícita del autor: el adaptador está marcado como rechazado para 1.5B y sustituido por sakthai-context-1.5b-tools-sft-v7, que obtiene mejor rendimiento (65.6 frente a 55.3 en BFCL v3 AST).
- Puntuación de irrelevance (70.0%) probablemente inflada por contaminación del dataset: 19 de los 33 nombres de herramienta de la pista irrelevance_near_miss coinciden con funciones de BFCL v3 y 92 preguntas se parecen a prompts de BFCL. Debe leerse como cota superior.
- Soporte solo en inglés; no está indicado el comportamiento en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; los resultados de strict (31.0%) indican que la coincidencia exacta de la llamada es baja pese a la alta selección (90.4%).
- Licencia Apache 2.0: uso comercial permitido, pero al depender de un adaptador PEFT deben respetarse también los términos del modelo base Qwen2.5-1.5B-Instruct.
- No se ha documentado el contexto máximo efectivo del adaptador; la longitud de entrenamiento fue 1024 tokens, por lo que contextos más largos no están validados.
- Benchmark autoinformado y no verificado (verified: false en el model-index).

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Alternativa recomendada 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Flagship 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Version edge 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
