# HwanChang0106/Qwen3.5-9B-SkillGym-full-SFT-2ep

## Resumen

Qwen3.5-9B-SkillGym-full-SFT-2ep es un ajuste fino supervisado (SFT) de parametros completos sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario HwanChang0106. El objetivo del entrenamiento es especializar al modelo en el uso de "skills" (ficheros de instrucciones y scripts auxiliares que un agente lee y ejecuta) dentro de trayectorias de agente generadas con mini-swe-agent. El modelo conserva la arquitectura multimodal image-text-to-text del base, con aproximadamente 9.653 millones de parametros y una ventana de contexto de 262.144 tokens.

Se trata de un checkpoint de investigacion dentro de una comparativa controlada de datos SFT para uso de skills: todos los modelos de la comparativa comparten la misma receta de entrenamiento y solo cambia el conjunto de datos. El autor indica explicitamente que el modelo aun no ha sido evaluado. Es relevante para quienes investigan agentes que manipulan ficheros y ejecutan herramientas en entornos de desarrollo, y para quienes necesitan un punto de partida reproducible con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza MTP (multi-token prediction); familia Qwen3.5 |
| Parametros totales | 9.653.104.368 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion posterior via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y mantiene su misma configuracion, tokenizador y plantilla de chat. Solo se entrenaron los pesos del modelo de lenguaje; el codificador de vision y la cabeza MTP se copiaron sin cambios desde el base. El ajuste fue de parametros completos (full-parameter SFT) durante 2 epocas (762 pasos de optimizador), con batch de 16 trayectorias empaquetadas sin padding, learning rate pico de 1e-5 con decaimiento coseno hasta 0, warmup lineal de 23 pasos (3 %), optimizador AdamW (beta 0.9/0.999, epsilon 1e-8, weight decay 0), clipping de gradiente de 1.0 y precision bf16 mixta con pesos maestros y estados de Adam en fp32. La perdida se calculo solo sobre tokens generados por el asistente (razonamiento, contenido, llamadas a herramientas y token de fin de turno). El entrenamiento se ejecuto con Megatron-Bridge 0.7.1 / Megatron-Core 0.20.1 sobre 16 GPU GH200 (TP2, CP4, DP2, recomputacion completa de activaciones) y duro 4 horas y 11 minutos.

Los datos provienen del split mini-swe-agent de SkillGym (fichero miniswe.jsonl, 6.423 trayectorias exitosas con recompensa 1.0). Antes del entrenamiento se descartaron 208 trayectorias con turnos de error de formato de mini-swe-agent y 123 trayectorias cuyo profesor operaba en modo no-thinking; se conservaron el nivel silver y las aumentaciones con perturbacion de herramientas y prompts. El resultado fueron 6.092 trayectorias (97.794 turnos de asistente), con 222,4 millones de tokens por epoca (110,78 millones de tokens de asistente entrenados por epoca), longitud p50 de 32,3k tokens, p90 de 61,4k y maximo de 195,8k. Cada trayectoria se renderizo como una unica muestra con la plantilla de chat del modelo, conservando el razonamiento de todos los turnos previos. La perdida media fue 0,5806 en la epoca 1 y 0,4758 en la epoca 2 (perdida final 0,4650; inicial 0,7597).

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) heredados del modelo base Qwen3.5-9B.
- Uso de skills: lectura y ejecucion de ficheros de instrucciones y scripts auxiliares dentro de trayectorias de agente.
- Soporte de tool calling y function calling, con parser de llamadas a herramientas qwen3_coder en vLLM.
- Razonamiento multi-turno con modo thinking: el modelo conserva el razonamiento de todos los turnos previos en la plantilla de chat, tal como se entreno.
- Capacidades de agente para tareas de ingenieria de software con mini-swe-agent (edicion de ficheros, ejecucion de comandos, iteracion sobre errores).
- Contexto largo de hasta 262.144 tokens, adecuado para trayectorias de agente extensas.
- Capacidades multilingues: no disponibles en la informacion proporcionada (no se detallan los idiomas soportados).

## Casos de uso

- Agentes de ingenieria de software: el modelo puede operar como agente mini-swe-agent que lee ficheros de skill, ejecuta scripts auxiliares y edita codigo en repositorios, gracias a que fue entrenado sobre trayectorias reales de este tipo con tool calling y contexto de hasta 262.144 tokens.
- Automatizacion de tareas repetitivas con skills: en pipelines internos donde un agente debe seguir instrucciones de un fichero de skill (por ejemplo, despliegues o migraciones), el modelo aplica el patron aprendido sin necesidad de reentrenar.
- Investigacion sobre datos SFT para agentes: sirve como punto de referencia reproducible en comparativas controladas de conjuntos de datos de uso de skills, al compartir receta con el resto de modelos de la comparativa.
- Evaluacion de agentes en entornos de desarrollo: util para probar frameworks de evaluacion (por ejemplo, SkillsBench o Skill-Use-Bench) con un modelo especializado en trayectorias de mini-swe-agent.
- Asistente de terminal con razonamiento persistente: al conservar el razonamiento de turnos previos, encaja en sesiones largas de depuracion donde el agente debe recordar decisiones anteriores.
- Prototipado de agentes multimodales: al mantener el codificador de vision del base, puede recibir imagenes (capturas de pantalla, diagramas) junto con instrucciones de skill en flujos de trabajo que combinen texto e imagen.
- Generacion de codigo asistida con herramientas: con el parser qwen3_coder de vLLM puede integrarse en pipelines que requieran llamadas a funciones estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el checkpoint aun no ha sido evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo de pesos (tamano del repo), mas memoria para KV cache; con contexto de 262.144 tokens la KV cache puede requerir decenas de GB adicionales segun el lote.
- Con cuantizacion a 8 bits se estiman unos 10-11 GB de pesos; a 4 bits, unos 5-6 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en 16 x GH200; para inferencia se recomiendan GPU de datacenter como H100, A100 (80 GB) o GH200 para aprovechar el contexto completo de 262.144 tokens.
- Cabe en GPU de consumo (RTX 4090 de 24 GB) solo con cuantizacion y contextos reducidos; con bf16 completo no cabe con contexto largo.
- Opciones de despliegue: transformers, vLLM y SGLang (el autor indica que carga igual que el modelo base). Ejemplo de servicio con vLLM: `vllm serve <this-repo> --max-model-len 262144 --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-SkillGym-full-SFT-2ep | 9,65B | 262.144 | Sin evaluar (perdida SFT 0,4758) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | 262.144 (segun receta de entrenamiento) | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros checkpoints de la comparativa SkillGym | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada; la unica referencia directa es el modelo base Qwen/Qwen3.5-9B, del que este checkpoint hereda arquitectura, configuracion, tokenizador y plantilla de chat.

## Limitaciones y advertencias

- Modelo de investigacion sin evaluar: el autor advierte explicitamente de que no ha sido evaluado, por lo que no hay garantias de rendimiento en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base.
- Riesgo de alucinacion: no se han publicado mediciones especificas; el ajuste SFT sobre trayectorias de agente no elimina el riesgo de inventar llamadas a herramientas o rutas de ficheros.
- Limitaciones de contexto: el entrenamiento uso el limite de 262.144 tokens sin truncamiento; servir con una ventana menor puede degradar el comportamiento aprendido.
- Dependencia de la plantilla de chat: el modelo se entreno conservando el razonamiento de todos los turnos previos; servir con otra plantilla o descartando el razonamiento puede alejarse de la distribucion de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar las condiciones del mismo.
- Solo se entreno el modelo de lenguaje: el codificador de vision y la cabeza MTP no se ajustaron, por lo que las capacidades visuales son las del base sin especializacion.
- Checkpoint unico: solo se guardo la epoca 2 (paso 762); no hay checkpoints intermedios para comparar.
- Cobertura de datos limitada: el entrenamiento se hizo sobre 6.092 trayectorias de mini-swe-agent; el comportamiento fuera de ese dominio (otros frameworks de agente o tareas ajenas a skills) no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HwanChang0106/Qwen3.5-9B-SkillGym-full-SFT-2ep
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/reasonwang/skillgym-sft
