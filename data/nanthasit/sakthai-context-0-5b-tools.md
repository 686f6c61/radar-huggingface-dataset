# Nanthasit/sakthai-context-0.5b-tools

## Resumen

`sakthai-context-0.5b-tools` es un modelo de lenguaje pequeno (SLM) de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por el usuario Nanthasit dentro de la familia SakThai. Se construye como un fine-tuning por LoRA del modelo base Qwen/Qwen2.5-0.5B-Instruct, cuyos pesos se han fusionado (merged) para publicar un checkpoint completo en safetensors, lo que simplifica su despliegue directo con transformers, Ollama o text-generation-inference.

El modelo resuelve un problema muy concreto: ejecutar decisiones de seleccion de herramienta y generacion de llamadas a funciones en entornos con recursos muy limitados (edge, on-device, Raspberry Pi), donde modelos de 3B o 7B no caben. Su foco declarado es el ingles y el entrenamiento se realizo sobre el dataset Nanthasit/sakthai-combined-v7 y se evaluo con Nanthasit/sakthai-bench-v2, un benchmark de 500 filas propio del autor.

Es relevante porque, segun las metricas declaradas por el propio autor, el modelo mantiene una precision de seleccion del 91 % en su benchmark interno con solo 494.032.768 parametros y una licencia Apache 2.0 permisiva, convirtiendose en una opcion para pipelines de agentes ligeros que necesitan tool calling en hardware modesto. La contrapartida es una precision estricta baja (45,7 %), que indica que la seleccion de la herramienta funciona mucho mejor que la generacion exacta de argumentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; etiquetas de Ollama y edge sugieren soporte de cuantizacion GGUF, sin datos especificos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only derivado de Qwen/Qwen2.5-0.5B-Instruct, la version instruct del modelo Qwen2.5 de 0,5B. El checkpoint es el resultado de un fine-tuning con LoRA (etiqueta `merged` en el repo) sobre el dataset Nanthasit/sakthai-combined-v7, orientado a tareas de seleccion de herramienta y generacion de llamadas a funciones; los pesos del adaptador se han fusionado con los del modelo base en un unico checkpoint completo.

El autor no publica detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO. El unico material de evaluacion declarado es el benchmark propio Nanthasit/sakthai-bench-v2, de 500 filas y con el scorer multiset-selection-v2. La model card indica unos parametros de inferencia recomendados (temperature 0,01, top_p 0,9, max_new_tokens 256), coherentes con el uso determinista en tool calling.

## Capacidades

- Generacion de texto conversacional en ingles orientada a agentes.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos en formato estructurado.
- Modo de respuesta directa cuando no se requiere herramienta (la model card muestra un ejemplo de pregunta directa).
- Soporte de uso de herramientas de busqueda web en los ejemplos de la model card.
- Capacidades multilingues: solo ingles segun la metadata; no se declara soporte de castellano.
- Capacidades de razonamiento multi-paso y agentes: el modelo esta pensado para entornos de agente, aunque no se documentan detalles adicionales.
- Sin vision ni audio.

## Casos de uso

- Enrutamiento de herramientas en asistentes de voz o chat en dispositivos: el modelo decide que herramienta invocar (consulta meteorologica, busqueda web, etc.) en menos de 500M de parametros, viable en movil o Raspberry Pi.
- Agente de automatizacion de escritorio en edge: integrado en una aplicacion local que dispara funciones del sistema (leer ficheros, abrir aplicaciones) mediante function calling.
- Chatbot de atencion al cliente en ingles con un conjunto pequeno de funciones: la precision de seleccion del 91 % permite elegir acciones tales como consultar un pedido o buscar en la base de conocimiento.
- Prototipado rapido de agentes con herramientas: al ser un modelo ligero, sirve para iterar prompts y esquemas de herramientas antes de pasar a un modelo mayor.
- Automatizacion de busqueda web en pipelines ligeros: la model card incluye un ejemplo de llamada a herramienta de busqueda, reutilizable en ampliacion de contexto.
- Ejecucion local en entornos sin GPU: gracias a su tamano y a la licencia Apache 2.0, se puede desplegar como servicio de tool calling en un dispositivo o contenedor pequeno.
- Evaluacion comparativa de tecnicas de tool calling: sirve como linea base de bajo coste frente a modelos de 1,5B y 3B de la misma familia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark interno SakThai Bench v2 (500 filas, scorer multiset-selection-v2):

| Metrica | Valor |
|---|---|
| Selection Accuracy | 91,0 % |
| Arguments Accuracy | 45,7 % |
| Strict Accuracy | 45,7 % |
| Held-Out Tool Accuracy | 87,8 % |
| Degenerate Outputs | 0 % |

Nota: todos estos valores proceden de la model card del autor (no verificados externamente de forma independiente) y corresponden a un benchmark propio. No hay datos publicados de MMLU, HumanEval, GSM8K ni BFCL v3 para este modelo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parametros); con cuantizacion de 8 bits o 4 bits se reduce por debajo de 0,7 GB o 0,3 GB.
- GPU recomendadas: practicamente cualquier GPU con al menos 1-2 GB de memoria libre; funciona incluso en CPU.
- Cabe en GPUs de consumo: si, en cualquier RTX moderna, incluso en integradas y en Raspberry Pi (el repo lo etiqueta como `raspberry-pi` y `on-device`).
- Opciones de despliegue: transformers, Ollama (tag `ollama`), text-generation-inference y endpoints compatibles (etiqueta `endpoints_compatible`); tambien llama.cpp si se convierte el checkpoint a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Selection bench-v2 | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sakthai-context-0.5b-tools` (este) | 0,5B | no disponible | 91,0 % | no disponible | Apache 2.0 | Hugging Face |
| `sakthai-context-0.5b-merged-v8` | 0,5B | no disponible | 84,4 % | 47,6 % | Apache 2.0 | Hugging Face |
| `sakthai-context-1.5b-tools-sft-v7` | 1,5B (LoRA) | no disponible | 90,6 % | 65,6 % | Apache 2.0 | Hugging Face |
| `sakthai-context-3b-merged-v8.1` | 3B | no disponible | 86,0 % | 86,5 % | Apache 2.0 | Hugging Face |

El benchmark interno de seleccion (bench-v2) favorece a este modelo sobre otros de la misma familia, pero no es comparable con BFCL v3 AST, mucho mas exigente: ahi el 3B rinde 86,5 % y el 1,5B 65,6 %. Los datos de modelos equivalentes fuera de la familia (por ejemplo, otros 0,5B) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Precision estricta baja (45,7 %): el modelo elige bien la herramienta, pero falla a menudo en los argumentos exactos; requiere validacion en produccion.
- Entrenado y declarado solo para ingles; no hay datos sobre el comportamiento en castellano.
- Entrenado sobre un dataset y un benchmark propios del autor; los benchmarks no son verificados de forma independiente.
- Riesgo de alucinacion en argumentos: dado el tamano del modelo (0,5B), la generacion de argumentos complejos es arriesgada.
- Longitud de contexto no documentada; el ejemplo de inferencia limita max_new_tokens a 256.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct impone condiciones adicionales de la licencia de Alibaba (no verificadas aqui).
- Las etiquetas `merged` indican que los pesos del adaptador estan fusionados; no se recomienda depender de pesos de adaptador originales (no publicados en esta ficha).
- Para casos que requieran generacion general de texto, matematicas o codigo fuera del tool calling, el modelo no documenta capacidades especificas y no se recomienda como sustituto de modelos mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v7
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Vacio/entorno de la familia SakThai: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Entorno de la familia SakThai (1,5B): https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Entorno de la familia SakThai (0,5B): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
