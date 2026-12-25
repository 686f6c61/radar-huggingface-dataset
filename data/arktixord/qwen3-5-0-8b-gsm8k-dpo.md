# arktixord/qwen3.5-0.8b-gsm8k-dpo

## Resumen

`arktixord/qwen3.5-0.8b-gsm8k-dpo` es un adaptador LoRA entrenado con DPO (Direct Preference Optimization) sobre el modelo base `Qwen/Qwen3.5-0.8B`. Lo publica el usuario `arktixord` como entrega de un trabajo académico (identificado en la model card como "LLM MIPT HW4") orientado a mejorar el razonamiento matemático en tareas de estilo GSM8K. El adaptador se entrenó con `DPOTrainer` de TRL sobre 56 pares de preferencias extraídos de las soluciones generadas por el propio modelo base.

El objetivo concreto es que el modelo produzca soluciones paso a paso en texto plano terminadas en el formato `#### <numero>`, con una tasa de respuestas que contienen ese formato del 98 % en el conjunto de desarrollo. Es un ejemplo de ajuste fino de bajo coste (10,2 millones de parámetros entrenables, 2 épocas, una Tesla T4) sobre un modelo de 0,8 mil millones de parámetros, relevante como referencia para quienes aplican DPO a modelos pequeños con presupuesto mínimo.

El repositorio contiene únicamente los pesos del adaptador (tamaño de repo 0,0 GB); el modelo base no se distribuye aquí. No se dispone de información sobre licencia, idiomas soportados ni benchmarks publicados más allá de las métricas de desarrollo y test que reporta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer `Qwen/Qwen3.5-0.8B` (módulos lineales de atención, DeltaNet y MLP) |
| Parametros totales | 10.223.616 parámetros entrenables (solo adaptador); base de 0,8 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó `max_length=384`; generación con ≤256 tokens nuevos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA, `library_name: peft`) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango r=16, alpha=32 y dropout=0,05 sobre todos los módulos lineales de atención, DeltaNet y MLP del modelo base. El entrenamiento se realizó con `DPOTrainer` de TRL con β=0,1, tasa de aprendizaje 5e-5, 2 épocas, batch efectivo de 4 y `max_length=384`. Se ejecutó en fp32 sobre una Tesla T4, con los kernels del hub de FLA desactivados en el código de entrenamiento por estabilidad.

El dataset consistió en 100 tareas estilo GSM8K (`train.jsonl`) de las que se muestrearon 4 soluciones cada una (400 generaciones); de ellas, 56 tareas mixtas se convirtieron en 56 pares de preferencias. La inferencia debe reproduciendo la plantilla de chat con `enable_thinking=False`, generación greedy y un máximo de 256 tokens nuevos, para obtener soluciones concisas paso a paso que terminen en `#### <numero>`.

## Capacidades

- Generación de texto y resolución de problemas matemáticos de tipo GSM8K siguiendo el formato de solución paso a paso.
- Emisión de respuestas estructuradas con el terminador numérico `#### <numero>`.
- Razonamiento matemático básico orientado a preguntas de aritmética y problemas verbales.
- Compatibilidad con el ecosistema PEFT/TRL/transformers: se carga como adaptador sobre el modelo base.
- Incluye una etiqueta de modo "thinking" en el modelo base que el autor desactiva (`enable_thinking=False`) en el flujo de evaluación.
- No se reportan capacidades de tool calling, visión, audio ni agentes.

## Casos de uso

- Evaluación de DPO en modelos pequeños: sirve como referencia reproducible para comparar el impacto de un adaptador DPO de 10,2 M de parámetros sobre un modelo base de 0,8 B en tareas aritméticas.
- Investigación académica sobre preferencias: útil para estudiar cómo 56 pares de preferencias afectan a la tasa de acierto (0,5100 en dev) frente a la tasa de formato correcto (0,9800).
- Prototipado docente de pipelines TRL/PEFT: el flujo `predict.py --adapter ... --input ... --output ...` permite integrar el adaptador en una asignatura o taller de ajuste fino con hardware de gama baja.
- Pruebas de sanity check de formatos: el adaptador garantiza prácticamente siempre el formato `#### <numero>`, útil para validar parsers de respuestas matemáticas en herramientas internas.
- Generación de soluciones paso a paso en español o inglés en notebooks experimentales, siempre que se acepte la menor precisión del modelo base pequeño.
- Base para entrenamientos incrementales: puede reutilizarse como punto de partida para añadir más pares de preferencias o cambiar el dataset de evaluaciones internas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Precisión de respuestas (accuracy) | 0,5100 | Dev (300 tareas) |
| Respuestas con formato `#### <numero>` | 0,9800 | Dev |
| Proporción de respuestas evaluables | 0,9575 | Test (1319 tareas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K oficial) en la información disponible. Las cifras anteriores proceden de la model card del autor y se refieren a conjuntos propios del trabajo académico.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 0,8 B, la inferencia en fp16 requiere habitualmente en torno a 2 GB de VRAM para el modelo base más los pesos del adaptador, aunque esta cifra no está confirmada por el autor.
- GPU recomendadas: el entrenamiento reportado se ejecutó en una Tesla T4 en fp32; para inferencia no se indica GPU concreta.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM (no confirmado en la model card).
- Opciones de despliegue: transformers + PEFT (flujo previsto por el autor mediante `predict.py`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arktixord/qwen3.5-0.8b-gsm8k-dpo` (adaptador) | 0,8 B base + 10,2 M LoRA | no disponible | 0,5100 accuracy en dev (300 tareas) | no disponible | Hugging Face |
| `Qwen/Qwen3.5-0.8B` (base) | 0,8 B | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de 0,8 B con ajuste matemático | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables adicionales. La única comparación natural es frente al propio modelo base `Qwen/Qwen3.5-0.8B`, para el que no se reportan métricas en este contexto.

## Limitaciones y advertencias

- El adaptador no incluye el modelo base; es obligatorio descargar `Qwen/Qwen3.5-0.8B` por separado para usarlo.
- La precisión de dev es baja (0,5100), aunque la tasa de formato correcto es alta (0,9800); es probable que el modelo emita respuestas bien formateadas pero incorrectas.
- El entrenamiento se realizó con solo 56 pares de preferencias, por lo que el ajuste puede ser muy específico del conjunto de tareas empleado y generalizar mal.
- No se especifica licencia; no debe asumirse uso comercial permitido sin verificar la del modelo base y la del adaptador.
- No se documentan idiomas soportados; el flujo de evaluación asume inglés en el formato de solución.
- El formato de salida `#### <numero>` es rígido; usos fuera de ese esquema requieren post-procesado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria independiente.
- Contexto limitado a 384 tokens en entrenamiento y 256 tokens nuevos por generación; no apto para documentos largos.
- Los kernels FLA se desactivaron durante el entrenamiento por estabilidad, lo que puede afectar a la reproducibilidad y al rendimiento en hardware distinto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/arktixord/qwen3.5-0.8b-gsm8k-dpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados al adaptador.
