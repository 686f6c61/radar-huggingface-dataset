# JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v3

## Resumen

Qwen4-35B-A3B CreeJee + Blender v3 es un fine-tuning experimental del modelo Qwen4-35B-A3B, publicado por el usuario JohnDOeNNN. El objetivo es especializar un modelo Mixture-of-Experts (35B de parametros totales, 3B activos) en la generacion de scripts de Blender (Python/bpy) sin degradar el rendimiento matematico del modelo base. Se trata de un LoRA fusionado (r=32, alpha=64, lr 1e-4) entrenado durante 1692 pasos sobre 3,77 millones de tokens.

La receta de entrenamiento de esta version v3 retoma la de v2, pero eleva el porcentaje de replay matematico hasta el 28,4% de los tokens entrenados (7.353 soluciones gold de GSM8K-train mas 3.259 soluciones generadas por el modelo base con etiquetas think desactivadas). El resto de la mezcla proviene de v1/v2: Blender (61,4%), agentico (3,8%), chat (3,5%) y razonamiento (3,0%).

Actualmente el repositorio esta marcado como "in progress": el autor indica que el GGUF final, las evaluaciones y la model card definitiva reemplazaran al placeholder. El repositorio ocupa 0,0 GB en el momento del registro, por lo que no hay pesos publicados todavia. Su interes radica en ser un caso practico de especializacion de un MoE grande en un dominio tecnico estrecho (bpy) con equilibrio matematico, y en que hereda la linea "Heretic-Cyber-Multilingual-Fix" del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), heredada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun nombre; 35,0 miles de millones) |
| Parametros activos | 3B (segun nombre "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (formatos concretos no disponibles); adaptador LoRA fusionado |
| Idiomas soportados | no disponibles (la linea base se etiqueta como "Multilingual-Fix", sin detalle) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato final pendiente); repo vacio en el momento del registro (0,0 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen4-35B-A3B, un transformer con atencion estandar y capas Mixture-of-Experts de 35B parametros totales y 3B activos por token. Sobre el modelo base CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF se aplico un LoRA con rango 32, alpha 64 y tasa de aprendizaje 1e-4, fusionado en los pesos para producir la variante final. El entrenamiento consta de 1692 pasos y consume 3,77 millones de tokens de entrenamiento.

La mezcla de datos de la v3 prioriza Blender (61,4% de los tokens entrenados) y anade un 28,4% de replay matematico compuesto por 7.353 soluciones gold de GSM8K-train mas 3.259 soluciones generadas por el propio modelo base con etiquetas think desactivadas, formato de prompt identico al de evaluacion y respuesta verificada, excluyendo test100 y un conjunto retenido mathval120. El resto se reparte entre datos agenticos (3,8%), chat (3,5%) y razonamiento (3,0%). No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo Python/bpy orientado a Blender: creacion y manipulacion de escenas, materiales, objetos y operadores.
- Razonamiento matematico de nivel escolar y competicion (herencia de Qwen4-35B-A3B y del replay GSM8K).
- Capacidades agenticas y multi-paso, segun la proporcion de datos agenticos de la mezcla (3,8%).
- Conversacion multi-turno y chat (3,5% de la mezcla).
- Razonamiento explicito, con soporte de etiquetas think heredado de la familia Qwen (desactivado en el corpus de soluciones verificadas).
- Capacidades multilingues heredadas de la linea base "Multilingual-Fix", sin lista de idiomas publicada.
- Tool calling / function calling: no confirmado explicitamente en la informacion disponible; probablemente heredado de Qwen4, pero no documentado en este repo.

## Casos de uso

- Generacion asistida de scripts de Blender: el modelo produce codigo bpy completo a partir de una descripcion en lenguaje natural, aprovechando el 61,4% de tokens de entrenamiento dedicados a Blender.
- Automatizacion de pipelinas de modelado 3D por lotes: encadenar llamadas al modelo para generar variantes de escenas o materiales reutilizables.
- Educacion y tutoriales interactivos: explicar paso a paso como construir un efecto en Blender y generar el script correspondiente.
- Copiloto de desarrollo de add-ons: ayudar a escribir funciones bpy con manejo de contexto de Blender y operadores.
- Razonamiento matematico asistido: responder problemas escolares o de aplicacion practica gracias al replay GSM8K (28,4% de la mezcla).
- Prototipos de agentes con herramientas: usar el modelo como planificador dentro de un agente que ejecuta Blender en modo headless para validar el script generado.
- Evaluacion de tecnicas de LoRA fusionado en MoE: servir como referencia reproducible de blend Blender + matematicas para investigadores interesados en especializacion de dominio.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la version v2, no a esta v3. El autor incluye las cifras de v2 como referencia del punto de partida y declara que v3 busca cerrar la brecha en GSM8K manteniendo la mejora en Blender. No hay datos de v3 todavia.

| Benchmark | v2 | Base | Delta v2 vs base |
|---|---|---|---|
| GSM8K (full) | 90,83% | 94,01% | -3,18 pp |
| Blender (final pass) | 89% | no disponible | no disponible |
| Blender (score) | 0,973 | no disponible | no disponible |
| SecBench | 82,0% | no disponible | no disponible |
| MMLU | 85,0% | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 35B parametros totales, aunque solo 3B activos. En cuantizacion Q4_K_M se puede estimar aproximadamente 18-22 GB de VRAM; en Q5_K_M, 23-26 GB; en Q8_0, 35-38 GB. Estas cifras son estimaciones estandar para un MoE de 35B y no estan publicadas en el repo.
- GPU recomendadas: A100 40/80GB, H100, L40S o A6000 para cuantizaciones altas y despliegue servidor; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M.
- Cabe en consumer GPU: si, en RTX 3090/4090 con cuantizacion Q4 (con margen ajustado para el contexto); la mitad activa (3B) reduce el coste computacional por token.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores GGUF compatibles (llama-server, KoboldCpp); vLLM y TGI no soportan GGUF de forma nativa generalizada, aunque el modelo original en safetensors puede servirse con vLLM/TGI/sglang. En el estado actual no hay pesos publicados.
- Latencia y throughput: no disponibles. El uso de 3B parametros activos sugiere throughput alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / nota |
|---|---|---|---|---|
| JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2 | 35B / 3B activos | no disponible | Apache 2.0 | Publicado con evals: GSM8K 90,83%, Blender 0,973, SecBench 82,0%, MMLU 85,0% |
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF | 35B / 3B activos | no disponible | no disponible | Linea base directa; sin evals publicadas en la informacion disponible |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | Apache 2.0 | Modelo original; GSM8K full 94,01% segun el autor |
| qwen4-35b-a3b-creejee-blender-v3 (este modelo) | 35B / 3B activos | no disponible | Apache 2.0 | En progreso, sin pesos ni evals |

Los modelos comparables de otros autores con especializacion en Blender y tamano similar no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Estado en progreso: el repositorio esta vacio (0,0 GB) y el propio autor indica que el GGUF final, las evaluaciones y la model card definitiva estan pendientes. No debe usarse en produccion todavia.
- Degradacion en GSM8K heredada: la version v2 perdio 3,18 puntos frente al base (90,83% vs 94,01%). El objetivo declarado de v3 es cerrar esa brecha, pero no hay datos que lo confirmen.
- Riesgo de olvido catastrofico en tareas generales: el 61,4% de tokens de Blender y el 28,4% de matematicas dejan poco margen para otros dominios; el rendimiento fuera de Blender y matematicas no esta medido.
- Sesgos y alucinaciones: no hay evaluacion de sesgos, seguridad ni alucinacion en la informacion disponible. Los scripts bpy generados pueden invocar operadores inexistentes o con firmas incorrectas y deben validarse antes de ejecutarse.
- Modelo base "Heretic-Cyber": la linea de la que deriva sugiere ajustes de seguridad (abliteracion) que pueden eliminar salvaguardas; no hay documentacion al respecto en este repo.
- Idiomas: no se publica lista de idiomas; el etiquetado "Multilingual-Fix" sugiere soporte multiple, pero sin garantias de calidad fuera del ingles.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets usados en el LoRA (GSM8K tiene su propia licencia; se ignora si se verifico).
- Contexto: no hay dato de longitud de ventana; no asumir valores de la familia Qwen4 sin comprobarlo en la ficha del modelo base.
- Reproducibilidad: no se publican hiperparametros completos (batch, seed, hardware de entrenamiento) ni los pesos intermedios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v3
- Version anterior con evaluaciones: https://huggingface.co/JohnDOeNNN/qwen4-35b-a3b-creejee-blender-v2
- Modelo base CreeJee: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Papers, blogs, demos o repos adicionales: no disponibles en la informacion proporcionada.
