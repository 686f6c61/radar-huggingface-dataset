# Nanthasit/sakthai-context-3b-tools-sft-v2

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v2 es un adaptador LoRA (no un modelo de pesos completos) desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su objetivo es especializar un transformer de 3.000 millones de parámetros en la tarea de tool calling y function calling en inglés, mejorando la selección de herramientas y la generación de argumentos estructurados frente al modelo base.

El adaptador se entrenó mediante QLoRA en 4 bits (NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en un entorno Kaggle T4 con precisión fp16, tamaño de lote 1x16, longitud de secuencia 1024, 2 épocas y tasa de aprendizaje 2e-4. El autor lo etiqueta como "zero-leak" y lo sitúa como versión previa (PREV) dentro de una familia de adaptadores y modelos fusionados de 0,5B, 1,5B y 3B.

Su relevancia radica en que ofrece un artefacto ligero (el repositorio ocupa 0,1 GB, al ser solo el adaptador) que se puede aplicar sobre Qwen2.5-3B-Instruct para construir agentes y pipelines de function calling con requisitos de hardware modestos, con resultados declarados de 70,38 % en BFCL v3 Non-Live AST y 88,4 % de selección en sakthai-bench-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); no se distribuyen pesos completos en este repositorio |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. El entrenamiento se realizó con QLoRA en cuantización 4-bit NF4, usando las librerías PEFT y TRL con supervisión fina (SFT), en una GPU Kaggle T4 con cómputo fp16, tamaño de lote efectivo 1x16, longitud de secuencia de 1024 tokens, 2 épocas y tasa de aprendizaje 2e-4.

Los datos de entrenamiento provienen del dataset Nanthasit/sakthai-cycle-suite-v1 en su versión v1.4.0, orientado a tool calling en inglés y marcado por el autor como "zero-leak" (sin fuga de datos de evaluación). No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; la información disponible indica únicamente SFT con QLoRA. Las innovaciones técnicas declaradas se limitan al uso de adaptadores LoRA/RSLoRA sobre el modelo base y a la evaluación con conjuntos de herramientas retenidas (held-out tools, n=41).

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling y function calling: selección de herramientas y generación de argumentos estructurados.
- Evaluado específicamente en selección de herramientas (88,4 % en sakthai-bench-v2; 93,38 % en BFCL v3 Non-Live Selection).
- Soporte de evaluación con herramientas no vistas durante el entrenamiento (held-out tools, 85,4 %).
- Capacidades de agente y razonamiento multi-paso: no se documentan explícitamente en la información disponible, aunque la tarea de tool calling es el núcleo del adaptador.
- Capacidades multilingües: solo inglés declarado.
- Modo de razonamiento extendido (thinking mode), visión o audio: no disponibles.
- Al ser un adaptador, hereda las capacidades del modelo base Qwen2.5-3B-Instruct, pero la información proporcionada no detalla cuáles se preservan tras el ajuste.

## Casos de uso

- Agentes de function calling en producción: el adaptador se aplica sobre Qwen2.5-3B-Instruct para decidir qué herramienta invocar y con qué argumentos en flujos de automatización, aprovechando su 93,38 % de selección en BFCL v3 Non-Live.
- Enrutamiento de consultas a APIs internas: dado un catálogo de funciones, el modelo selecciona la función adecuada; útil en asistentes que deben elegir entre decenas de endpoints.
- Automatización de tareas de soporte técnico: generación de llamadas estructuradas para consultar bases de conocimiento o sistemas de tickets, con requisitos de hardware bajos al ser un adaptador de 0,1 GB.
- Prototipado rápido de agentes en entornos con recursos limitados: al requerir solo el adaptador sobre un modelo de 3B, se puede desplegar en una GPU de consumo o incluso en CPU con cuantización del modelo base.
- Evaluación de pipelines de tool calling: el repositorio incluye referencias a sakthai-bench-v2 y BFCL v3, lo que permite usarlo como referencia reproducible en comparativas internas.
- Generación de llamadas a herramientas con argumentos parciales: con un 50,4 % de argumentos parciales en bench-v2, es adecuado para escenarios donde se tolera completar argumentos manualmente o con validación posterior.
- Integración en asistentes conversacionales en inglés: el adaptador mantiene el formato conversacional del modelo base y añade especialización en invocación de herramientas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 88,4 % |
| SakThai Bench v2 | Overall Strict / Args | 33,0 % |
| SakThai Bench v2 | Partial Arguments | 50,4 % |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 % |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 93,38 % |
| BFCL v3 Non-Live (n=1240) | Non-Live AST (macro) | 70,38 % |
| BFCL v3 | Overall Selection (micro) | 87,74 % |
| BFCL v3 | Overall AST (micro) | 70,65 % |

El autor indica que estos resultados superan a 3b-v1 (89,8 / 68,8) y a todas las ejecuciones de 0,5B de la familia. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo de 3B, la inferencia requiere cargar el modelo base Qwen2.5-3B-Instruct. En fp16 se estiman aproximadamente 6-7 GB de VRAM; en cuantización 4-bit, alrededor de 2-3 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: el entrenamiento se realizó en Kaggle T4 (16 GB). Para inferencia, una RTX 4090 o superior ofrece margen amplio; una RTX 3060 de 12 GB o similar es suficiente en cuantización.
- Cabe en GPU de consumo: sí, especialmente con el modelo base cuantizado a 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería PEFT sobre el modelo base; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible. El autor referencia modelos fusionados (merged) con GGUF para despliegues sin adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v2 (este) | 3B | Adaptador LoRA | 70,4 % | 88,4 % | Apache 2.0 | Hugging Face |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos + GGUF | 77,3 % | 89,4 % | Apache 2.0 | Hugging Face |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 | Hugging Face |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 | Hugging Face |

Dentro de la misma familia, este adaptador queda por detrás de 3b-merged-v6 en AST (70,4 % frente a 77,3 %) y ligeramente por debajo en selección (88,4 % frente a 89,4 %). Frente a alternativas de otros autores (por ejemplo, modelos de tool calling de 3B como los de la familia Hermes o Granite), no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen2.5-3B-Instruct y aplicar el adaptador con PEFT; no se puede usar directamente con llama.cpp u Ollama sin fusionar previamente.
- Solo inglés: no se declara soporte multilingüe, por lo que su uso en castellano no está garantizado.
- Precisión de argumentos limitada: el 33,0 % de acierto estricto en argumentos (bench-v2) y el 70,38 % de AST en BFCL indican que la generación exacta de argumentos es el punto débil; conviene validar y corregir las llamadas en producción.
- Riesgo de alucinación de herramientas o argumentos: como cualquier modelo de tool calling, puede inventar funciones o parámetros no existentes; se recomienda validación contra el esquema de herramientas.
- Resultados no verificados: todas las métricas del model-index tienen el campo "verified: false" y provienen del propio autor.
- Estado PREV: el autor lo marca como versión previa dentro de su familia, con versiones posteriores (v3, v4, v6) con mejores resultados en AST.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar también la licencia del modelo base Qwen2.5-3B-Instruct.
- Longitud de contexto: no se especifica en la información disponible; el entrenamiento usó secuencias de 1024 tokens, lo que puede limitar el rendimiento en contextos más largos aunque el modelo base soporte más.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluación: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo fusionado recomendado: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Perfil del autor: https://huggingface.co/Nanthasit
