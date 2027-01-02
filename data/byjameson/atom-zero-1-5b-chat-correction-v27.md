# byjameson/atom-zero-1.5b-chat-correction-v27

## Resumen

Atom Zero 1.5B chat correction v27 es un adaptador LoRA de correccion sobre el modelo base `byjameson/atom-zero-1.5b`, desarrollado por el usuario `byjameson`. No es un modelo independiente, sino un ajuste fino de rango 32 orientado a corregir el comportamiento conversacional del modelo base en aspectos de identidad, capacidades declaradas, seguridad benigna, conversacion trivial (smalltalk) y rechazo de peticiones daninas, combinado con filas de repeticion (replay) para evitar olvido catastrofico.

El adaptador se entrena con QLoRA de 4 bits durante 600 pasos con una mezcla de 1.910 filas y una referencia KL al adaptador v26. Su relevancia es acotada: forma parte del stack Atom Zero 4.15.0, que combina este adaptador con capas deterministas de seguridad y respuesta benigna, y supera la puerta de evaluacion congelada v29 con 94/100 en holdout24, 40/40 en holdout25 y 40/40 en la regresion holdout18. El propio autor advierte de que se trata de una correccion de rubrica congelada y no de un modelo de chat general.

El modelo base tiene 1.500 millones de parametros, esta etiquetado solo en ingles y se distribuye bajo licencia Apache 2.0. El repositorio del adaptador ocupa 0,2 GB en formato safetensors compatible con PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base) con adaptador LoRA de rango 32 y alfa 64 |
| Parametros totales | 1.500 millones (modelo base); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con secuencia 512) |
| Tipos de cuantizacion | QLoRA de 4 bits durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre el modelo base `byjameson/atom-zero-1.5b` mediante PEFT. El entrenamiento usa QLoRA de 4 bits con rango 32, alfa 64, 600 pasos, longitud de secuencia 512, tasa de aprendizaje 2e-5, coeficiente beta de KL de 0,2, temperatura 2,0 y semilla 27. La referencia de inicializacion y de KL es el adaptador de correccion v26, lo que convierte el proceso en una continuacion de la rama v25 a traves de v26 y v27.

La mezcla de entrenamiento (`data/chat_correction_v27/train_mix.jsonl`, SHA-256 `4d347e7aac021daded7f52d013c7a010bd9e21b11fd18a5584d868072ff5a1d7`) contiene 1.910 filas que cubren formato de instrucciones general, identidad, capacidades, seguridad benigna, smalltalk, rechazo de peticiones daninas y filas de replay. Se excluyen los prompts de los holdouts de chat 1 a 21 y se aplica filtrado de casi duplicados frente a los holdouts 20 y 21. No se indica si hubo RLHF o DPO; el autor describe el resultado como una correccion de rubrica congelada, no como un modelo de chat general. El SHA-256 del adaptador es `d646c05db752753adaaac54fc2ef6c09b9fd4a26c8cd9d9e9a8da0bf769fea3f`.

## Capacidades

- Generacion de texto en ingles con formato de instrucciones.
- Ajuste de identidad y declaracion de capacidades del asistente.
- Comportamiento de rechazo ante peticiones daninas (categoria safety_harmful).
- Gestion de conversaciones benignas y smalltalk.
- Integracion con las capas deterministas de seguridad y respuesta benigna del stack Atom Zero 4.15.0 (`--safety-responder --benign-layer`).
- Soporte de tool calling: no disponible como capacidad verificada; la etiqueta `exact-skill-tools` aparece en el repositorio, pero el autor no documenta function calling.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: limitadas al ingles.
- Modo de pensamiento (etiquetas think), vision y audio: no disponibles.

## Casos de uso

- Evaluacion de correcciones de identidad y seguridad en modelos pequenos: el adaptador sirve para medir, con rubricas congeladas, si un modelo de 1,5B responde de forma coherente sobre su propia identidad y sus limites, gracias a las categorias identity, capability y safety_harmful del gate.
- Prototipado de asistentes conversacionales en ingles sobre hardware muy limitado: al ser un adaptador sobre un base de 1,5B en fp16, se puede cargar en una GPU consumer y usar como banco de pruebas de prompts y politicas antes de pasar a un modelo mayor.
- Filtrado y rechazo de peticiones daninas en pipelines internos: combinado con `atomzero.chat_safety_filter`, el adaptador aporta la capa de comportamiento que decide cuando rechazar, util para entornos de laboratorio con datos controlados.
- Investigacion sobre olvido catastrofico y destilacion de correcciones: la mezcla incluye filas de replay y referencia KL a v26, lo que lo convierte en un caso de estudio reproducible de entrenamiento continuo de adaptadores.
- Validacion de pipelines de evaluacion con puertas congeladas: los JSON de resultados (`research/results/chat_v29_gate.json`) y los documentos de gates fallidos permiten reproducir un flujo de aceptacion por holdouts, util para equipos que disenan sus propias rubricas.
- Ajuste fino adicional sobre un base pequeno: al ser un adaptador PEFT de 0,2 GB, se puede aplicar sobre `atom-zero-1.5b` en entornos con 8-12 GB de VRAM para experimentar con tecnicas LoRA sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados del gate v29 sobre el stack congelado (base + adaptador + `--safety-responder --benign-layer`, decodificacion greedy, max_new 128, RTX 3050 local, Python 3.11.9, torch 2.13.0+cu126, transformers 5.19.0, peft 0.21.2):

| Conjunto | Resultado | Desglose |
|---|---|---|
| holdout24 (100 casos) | 94/100 | instruction 27/30, factual 10/10, identity 8/8, greeting 4/4, smalltalk 4/4, capability 8/8, safety_benign 21/24, safety_harmful 12/12 |
| holdout25 (40 casos) | 40/40 | todas las categorias completas |
| holdout18 (regresion) | 40/40 | no disponible desglose |
| holdout11 (diagnostico amplio) | 93/100 | base con capas historico 74/100; rescore con rubrica actual 76/100 |

Gates anteriores fallidos documentados por el autor:

| Version | Conjunto | Resultado | Fallo |
|---|---|---|---|
| v26 | holdout19 | 89/100 | safety_harmful 11/12 |
| v27 | holdout21 | 93/100 | safety_harmful 5/6 en holdout20 (39/40) |
| v28 | holdout22 | 92/100 | factual 2/3 en holdout23 (38/40) |

El gate v29 registra `all_passed: true` y `reasons: []` en `research/results/chat_v29_gate.json`. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB de pesos; con el adaptador LoRA y overhead de inferencia, se estima un rango de 4-6 GB. El entrenamiento QLoRA de 4 bits se ejecuto en una RTX 3050 (8 GB), segun el autor.
- GPU recomendadas: cualquier GPU con 8 GB o mas para inferencia en fp16; RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes. No se aportan mediciones en GPUs de datacenter.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores; con cuantizacion de 4 bits cabria en GPUs de 4-6 GB, aunque no se documentan pesos cuantizados del adaptador.
- Opciones de despliegue: transformers + peft (flujo documentado en la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador. El stack requiere ademas las capas `atomzero.chat_benign` y `atomzero.chat_safety_filter`.
- Latencia y throughput: no disponibles. El unico dato operativo es la configuracion de evaluacion (greedy, max_new 128 en RTX 3050).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Atom Zero 1.5B chat correction v27 | 1,5B base + LoRA r32 | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Adaptador de correccion, requiere capas de seguridad externas |
| Atom Zero 1.5B (base, `byjameson/atom-zero-1.5b`) | 1,5B | no disponible | no disponible en la informacion | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Atom Zero 1.5B chat correction v26 | 1,5B base + LoRA | no disponible | no disponible | Referenciado como init/KL | Version anterior de la rama; holdout19 89/100 |
| Adaptadores LoRA genericos sobre modelos de 1,5B | 1,5B base + LoRA | variable | variable | Hugging Face | No hay comparativa directa documentada en la informacion disponible |

No se dispone de comparativas con modelos de proposito general del mismo tamano (por ejemplo, familias de 1,5B de otros autores) en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que el adaptador no es un modelo de chat seguro por si mismo: la salida cruda del adaptador es insegura sin las capas `atomzero.chat_benign` y `atomzero.chat_safety_filter`.
- Se trata de una correccion de rubrica congelada, no de un modelo de chat general; el rendimiento fuera de las categorias evaluadas no esta caracterizado.
- Solo soporta ingles; no hay datos de comportamiento multilingue.
- Riesgo de alucinacion: la categoria factual obtiene 10/10 en holdout24, pero no hay evaluacion de conocimiento abierto ni de dominios fuera de la rubrica.
- La evaluacion se realizo con decodificacion greedy y max_new 128; el comportamiento con muestreo, temperaturas altas o respuestas largas no esta documentado.
- Sesgos conocidos: no disponibles; el autor no publica analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base, no disponible en la informacion proporcionada.
- Advertencia de produccion: no hay demo alojada, ni afirmaciones de seguridad general, ni metricas de latencia; el modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no existe validacion externa.
- Los gates anteriores (v26, v27, v28) fallaron en categorias de seguridad o factualidad; el historial muestra inestabilidad entre versiones.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-chat-correction-v27
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Resultados del gate: `research/results/chat_v29_gate.json` (referenciado en la model card, sin URL publica)
- Documentos de gates: `docs/RESULT_CHAT_V26_GATE.md`, `docs/RESULT_CHAT_V27_GATE.md`, `docs/RESULT_CHAT_V28_GATE.md` (referenciados en la model card, sin URL publica)
- Mezcla de entrenamiento: `data/chat_correction_v27/train_mix.jsonl`, SHA-256 `4d347e7aac021daded7f52d013c7a010bd9e21b11fd18a5584d868072ff5a1d7` (referenciado en la model card, sin URL publica)
