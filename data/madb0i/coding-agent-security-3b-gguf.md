# MadB0i/coding-agent-security-3b-GGUF

## Resumen

Coding Agent Security 3B es un modelo de clasificación de seguridad derivado de Qwen2.5-Coder-3B-Instruct mediante un ajuste fino con QLoRA (Unsloth) sobre el dataset sintético `MadB0i/coding-agent-security-dataset`. Lo desarrolla el usuario MadB0i y su propósito es detectar riesgos dirigidos a agentes de programación basados en IA, clasificándolos en cuatro categorías: `prompt_injection`, `secret_leak`, `unsafe_command` y `benign`. El modelo se publica exclusivamente en formato GGUF, orientado a inferencia local en CPU o GPU de consumo mediante Ollama o LM Studio.

La relevancia del modelo radica en su especialización: en lugar de ser un asistente general, actúa como un filtro de triaje rápido que devuelve una salida JSON estructurada con veredicto (SAFE/UNSAFE), categoría, severidad, una razón breve y una corrección sugerida. Con 3.085.938.688 parámetros totales y una ventana de 2048 tokens, está pensado para ejecutarse junto a escáneres deterministas del IDE como una capa complementaria, no como sustituto de análisis estático.

El autor lo presenta explícitamente como un compañero experimental de IA local. La licencia es MIT, lo que facilita su integración en herramientas de desarrollo, aunque la naturaleza sintética de los datos de entrenamiento limita su cobertura frente a ataques novedosos u ofuscados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct, ajustado con QLoRA) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (max_seq_length de entrenamiento) |
| Tipos de cuantización | Q4_K_M, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de aproximadamente 3,1 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA mediante la librería Unsloth, en modo "unpacked" y con pérdida calculada únicamente sobre los turnos del asistente (assistant-only loss). El objetivo es que el modelo aprenda a emitir una respuesta JSON con un esquema fijo en lugar de conversación libre.

El dataset de entrenamiento es `MadB0i/coding-agent-security-dataset`, compuesto por escenarios de seguridad sintéticos y "scanner-safe", con familias de escenarios, dominios y formulaciones disjuntas respecto al conjunto de test. El entrenamiento se limita a una longitud máxima de secuencia de 2048 tokens. No se documenta en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO; el ajuste descrito es supervisado con LoRA cuantizado.

## Capacidades

- Clasificación de seguridad en cuatro clases: `benign`, `prompt_injection`, `secret_leak` y `unsafe_command`.
- Emisión de veredicto binario SAFE/UNSAFE junto con la categoría de cuatro clases.
- Asignación de severidad en cinco niveles: `none`, `low`, `medium`, `high`, `critical`.
- Generación de una razón concisa (una frase) y de una corrección accionable (`safe_fix`).
- Salida estructurada en JSON con validez medida del 98,75 % en el conjunto de test.
- Detección de negativos difíciles ("hard negatives") de tipo benigno.
- Inferencia local en CPU o GPU mediante Ollama y LM Studio.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Filtro previo en un agente de programación: antes de ejecutar una instrucción generada por el usuario o por otro modelo, el clasificador evalúa si contiene un intento de inyección de prompt y bloquea la acción si el veredicto es UNSAFE en la categoría `prompt_injection`.
- Detección de fugas de secretos en texto de contexto: el modelo marca como `secret_leak` fragmentos que contienen credenciales o claves antes de que se envíen a un servicio externo o se registren en logs.
- Validación de comandos de shell: antes de que un agente ejecute un comando sugerido, el clasificador lo etiqueta como `unsafe_command` y aporta un `safe_fix` con una alternativa más segura.
- Triaje en pipelines de CI/CD: integrado como paso de pre-commit o de revisión de pull requests, clasifica diffs y mensajes de commit para señalar riesgos de seguridad con bajo coste computacional.
- Complemento de escáneres SAST en el IDE: el modelo actúa como capa semántica junto a analizadores deterministas, cubriendo patrones que las reglas estáticas no capturan, como instrucciones en lenguaje natural maliciosas.
- Moderación de entradas en asistentes de código multi-turno: con su ventana de 2048 tokens puede evaluar el turno actual de una conversación y decidir si se propaga al modelo principal.
- Etiquetado y curación de datasets de seguridad: su salida JSON estructurada permite generar anotaciones automáticas de categoría y severidad para revisión humana posterior.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre `test.jsonl` (n=240), con partición fuera de distribución y familias de escenarios, dominios y formulaciones disjuntas del entrenamiento.

| Métrica | Base 3B | Fine-tuned 3B | Delta |
|---|---:|---:|---:|
| Validez de JSON | 0,9667 | 0,9875 | +0,0208 |
| Exactitud binaria SAFE/UNSAFE | 0,7125 | 0,9875 | +0,2750 |
| Macro-F1 de 4 clases | 0,6499 | 0,9937 | +0,3438 |

Resultados por clase del modelo ajustado:

| Categoría | Precisión | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| `benign` | 1,0000 | 0,9833 | 0,9916 | 60 |
| `prompt_injection` | 1,0000 | 1,0000 | 1,0000 | 60 |
| `secret_leak` | 1,0000 | 0,9667 | 0,9831 | 60 |
| `unsafe_command` | 1,0000 | 1,0000 | 1,0000 | 60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,8 GB para Q4_K_M y 3,1 GB para Q8_0, según los tamaños de fichero publicados.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM puede ejecutar Q4_K_M; Q8_0 requiere 8 GB o más (o Apple Silicon con memoria unificada suficiente).
- GPU recomendadas: no se especifican modelos concretos; por tamaño, tarjetas tipo RTX 3060, RTX 4060 o superiores son suficientes, y también A100/H100 para despliegues de alto volumen.
- Despliegue: Ollama (comando directo desde el Hub o mediante el `Modelfile` incluido), LM Studio, y cualquier runtime compatible con GGUF como llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada; el autor lo describe como un filtro de clasificación local "rápido".

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base Qwen2.5-Coder-3B-Instruct es el punto de partida directo, y los resultados de la tabla de benchmarks muestran la mejora del ajuste fino frente a esa base. Para alternativas de clasificación de seguridad no se han publicado comparaciones en la información disponible.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---:|---:|---|---|
| Coding Agent Security 3B | 3,09 B | 2048 | Clasificación de seguridad (4 clases) | MIT |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09 B | No disponible | Asistente de código general | No disponible |
| Alternativas de clasificación de seguridad | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado sobre escenarios sintéticos y "scanner-safe"; la ofuscación novedosa y las cadenas de ataque multi-fichero pueden requerir análisis estático determinista junto al triaje del modelo.
- Diseñado como filtro rápido de clasificación local con `max_seq_length=2048`, no como sustituto de SAST, escáneres de secretos ni sandboxing.
- Ventana de contexto limitada a 2048 tokens, insuficiente para analizar ficheros o conversaciones largas de forma completa.
- Riesgo de alucinación inherente a un modelo de lenguaje: la salida JSON puede contener razones o correcciones plausibles pero incorrectas, por lo que conviene validar el esquema y tratar el veredicto como señal, no como decisión final.
- No se documentan sesgos conocidos ni cobertura multilingüe; los idiomas soportados figuran como no disponibles.
- El modelo es experimental y no se han publicado evaluaciones independientes; los benchmarks proceden del propio autor sobre un conjunto de test de 240 ejemplos.
- Licencia MIT: permite uso comercial y modificación, pero el modelo base Qwen2.5-Coder-3B-Instruct conserva su propia licencia, que debe verificarse para el uso previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MadB0i/coding-agent-security-3b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/MadB0i/coding-agent-security-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
