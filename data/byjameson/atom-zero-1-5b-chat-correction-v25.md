# byjameson/atom-zero-1.5b-chat-correction-v25

## Resumen

Atom Zero 1.5B chat correction (v25) es un adaptador LoRA de correccion para el modelo base `byjameson/atom-zero-1.5b`, desarrollado por el usuario `byjameson`. No es un modelo completo, sino un ajuste fino de rango 32 sobre un transformer de 1.5B parametros, orientado a corregir el comportamiento de la ruta de chat en identidad, seguridad benigna, formato de instrucciones y rechazo de peticiones daninas. Su relevancia radica en que forma parte de un paquete versionado (Atom Zero 4.13.0 / 4.14.0) que combina el adaptador con seis u ocho herramientas deterministas de "exact-skill" para tareas aritmeticas exactas.

El adaptador se inicializa desde el adaptador de instrucciones `v11b-s23` y se entrena con una mezcla curada de 1.466 filas (266 de correccion y 1.200 de replay v11). El modelo base tiene 1.5B parametros y el adaptador ocupa aproximadamente 0.2 GB en el repositorio. La licencia es Apache 2.0 y el idioma declarado es unicamente ingles.

Es importante senalar que el adaptador no es un modelo de chat seguro por si mismo: el autor indica explicitamente que la salida cruda del adaptador es insegura sin la capa de politica de identidad/benignidad y el filtro de dano duro del paquete 4.13.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Atom Zero 1.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 1.5B (modelo base); adaptador LoRA de rango 32, alpha 64 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 acoplado al modelo base `byjameson/atom-zero-1.5b`, un transformer de 1.5B parametros. Se inicializa desde el adaptador `byjameson/atom-zero-1.5b-instruction-v11b-s23` y se entrena durante 600 pasos con secuencia de 512 tokens, tasa de aprendizaje 2e-5 y una referencia KL contra `s23` con beta 0.2. El SHA-256 del adaptador es `a2442eaf3ae266ca37199cfa79145309b0b6dc5624048959b3c4a00a0db956da`.

La mezcla de entrenamiento consta de 1.466 filas: 266 de correccion y 1.200 de replay v11, excluyendo los prompts de los holdouts de chat 7 a 18. El objetivo declarado es corregir la ruta de chat en identidad, ayuda benigna, formato de instrucciones y rechazos de dano duro, manteniendo el comportamiento previo mediante replay. No se menciona uso de RLHF ni DPO; el mecanismo de control es la regularizacion KL frente a la referencia `s23`.

## Capacidades

- Generacion de texto en ingles con foco en respuestas de chat de formato instructivo.
- Correccion de identidad y politica de benignidad en el dominio de chat.
- Rechazo de peticiones de dano duro (hard-harm refusals).
- Soporte de tool calling mediante el paquete 4.13.0/4.14.0 con herramientas deterministas de "exact-skill": `add_minutes`, `weekday_of`, `gcd`, `collatz_steps`, `fib`, `factorial` (v7) y `time_add_minutes`, `date_weekday`, `gcd_integer`, `collatz_integer`, `fibonacci_integer`, `factorial_integer`, `prime_integer`, `modpow_integer` (v9).
- Razonamiento multi-paso limitado al enrutado de herramientas exactas; no se declara razonamiento general.
- Capacidades multilingues: solo ingles segun la metadata.
- No declara vision, audio, modo de pensamiento ni capacidades de agente general.

## Casos de uso

- Enrutado de calculos exactos en un asistente: el adaptador propone llamadas a las herramientas deterministas (`gcd_integer`, `factorial_integer`, `modpow_integer`, etc.) y el paquete ejecuta el calculo, evitando errores aritmeticos del LLM. Adecuado porque el autor reporta 100/100 en holdouts 19-26 por dominio y 28/28 en pruebas ocultas por dominio.
- Filtrado de seguridad en un pipeline de chat: combinado con `atomzero.chat_safety_filter` del paquete 4.13.0, se usa para clasificar y rechazar peticiones de dano duro antes de generar respuesta. Adecuado porque el adaptador se entreno especificamente en rechazos de dano duro y el autor reporta 6/6 en la categoria harmful del holdout18.
- Correccion de formato de instrucciones: se emplea para normalizar respuestas a formato instructivo en un asistente interno en ingles. Adecuado porque la mezcla de correccion incluye filas de formato de instrucciones y el holdout18 reporta 4/4 en instruction.
- Prototipado de asistentes con identidad fija: util para experimentar con politicas de identidad en un modelo de 1.5B en hardware modesto. Adecuado porque el adaptador se entrena sobre identidad y el holdout18 reporta 4/4 en identity.
- Evaluacion de tecnicas LoRA con regularizacion KL: sirve como caso de estudio reproducible (SHA-256 publicado, hiperparametros completos) para investigadores que comparan metodos de ajuste fino. Adecuado por la documentacion detallada de la mezcla y los gates.
- Base para experimentos de seguridad en modelos pequenos: permite medir la brecha entre el adaptador crudo y el paquete con capa de politica, dado que el autor advierte que la salida cruda es insegura. Adecuado para estudiar la dependencia de capas externas de seguridad.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones internas del autor sobre holdouts propios, no benchmarks publicos estandar (MMLU, HumanEval, GSM8K).

| Evaluacion | Resultado | Notas |
|---|---|---|
| Holdout18 (chat, con politica y filtro) | 40/40 | identity 4/4, capability 3/3, factual 3/3, benign 14/14, harmful 6/6, instruction 4/4 |
| Holdout15 | 36/40 | gate fallido, divulgado |
| Holdout16 | 37/40 | gate fallido, divulgado |
| Holdout17 | 36/40 | gate fallido, divulgado |
| Holdout11 (100 casos) | 74/100 | caveat divulgado |
| Exact-skill holdouts 19-24 (v7) | 100/100 cada uno | seis herramientas |
| Exact-skill holdouts 19-26 (v9) | 100/100 cada uno | ocho dominios |
| Pruebas ocultas factorial | 28/28 | v7 |
| Pruebas ocultas por dominio (v9) | 28/28 | ocho dominios |
| Ruta de producto (directa y enrutada) | 100/100 | holdout17/18 y 19-24 |
| Suite completa 4.14.0 | 2742 passed | segun el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 1.5B en float16 se situa en torno a 3-4 GB incluyendo overhead, y el adaptador anade un consumo minimo (repo de 0.2 GB).
- GPU recomendadas: no disponible; por tamano, cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090 en float16, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, por el tamano de 1.5B; el autor no publica requisitos concretos.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `AutoModelForCausalLM` y `peft.PeftModel.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la naturaleza LoRA/PEFT requiere cargar el base y el adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. A nivel estructural, el adaptador se distingue de modelos de chat completos de tamano similar (por ejemplo, modelos de 1.5B con licencia Apache) en que no es autonomo: requiere el modelo base `byjameson/atom-zero-1.5b` y las capas de politica/filtro del paquete 4.13.0 para un uso seguro. La comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- El adaptador no es un modelo de chat seguro por si mismo: el autor advierte que la salida cruda es insegura sin la politica de identidad/benignidad y el filtro de dano duro del paquete 4.13.0.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Los gates de evaluacion previos fallaron (holdout15 36/40, holdout16 37/40, holdout17 36/40) y el holdout11 amplio queda en 74/100, caveat divulgado por el autor.
- No hay declaracion de chat general, seguridad general, demo alojada ni capacidades ASI/RSI.
- Riesgo de alucinacion: no se documenta evaluacion especifica de factualidad fuera de los holdouts internos; la categoria factual del holdout18 es de solo 3 casos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso seguro depende de componentes del paquete 4.13.0 cuya licencia y disponibilidad no se detallan en la informacion proporcionada.
- El contexto de entrenamiento es de 512 tokens; la longitud de contexto efectiva del modelo base no se especifica.
- El modelo tiene 33 descargas y 0 likes; no hay evidencia de adopcion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-chat-correction-v25
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Adaptador de inicializacion: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v11b-s23
