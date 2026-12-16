# certen/DrC-ILP-8B

## Resumen

DrC-ILP-8B es un adaptador LoRA en formato MLX desarrollado por el usuario certen, construido sobre el modelo cuantizado `mlx-community/Qwen3-8B-4bit`. Su proposito es especializar a Qwen3-8B en tareas de seleccion de opciones gobernada por reglas, verificacion calibrada de evidencia, cumplimiento estricto de restricciones y abstencion segura cuando falta informacion requerida. Se enmarca en el ambito de la toma de decisiones neuro-simbolica y la satisfaccion de restricciones (constraint satisfaction).

El adaptador es no destructivo: preserva el comportamiento general del modelo base en conversacion y uso de herramientas, mientras mejora de forma marcada el rendimiento en escenarios de decision con politicas explicitas. Segun la model card, eleva la precision en verificacion de evidencia no vista del 49,3 % al 90,3 % y reduce el error de calibracion (ECE) un 60 %, manteniendo un 0,0 % de violaciones de reglas prohibidas.

Es relevante ahora porque propone una via ligera (un adaptador LoRA sobre un modelo de 8B en 4 bits) para dotar a modelos de lenguaje de comportamiento fiable en decisiones sujetas a politicas y restricciones duras, un caso frecuente en automatizacion de procesos y sistemas agenticos donde la abstencion correcta es tan importante como la respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3-8B (base cuantizada a 4 bits) |
| Parametros totales | No disponible (el adaptador LoRA se aplica sobre Qwen3-8B; el numero exacto de parametros del adaptador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | Base en 4 bits (mlx-community/Qwen3-8B-4bit); el adaptador se distribuye en formato MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador MLX LoRA (libreria `mlx`); modelo base en formato MLX 4-bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre `mlx-community/Qwen3-8B-4bit`, una version cuantizada a 4 bits del transformer Qwen3-8B. El adaptador se carga junto al modelo base mediante `mlx-lm`, lo que permite aplicar la especializacion sin modificar los pesos originales. La model card lo describe como un adaptador "no destructivo", es decir, disenado para no degradar las capacidades generales del modelo base.

No se proporcionan detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La especializacion se orienta a cuatro comportamientos concretos: seleccion de opciones gobernada por reglas, verificacion calibrada de evidencia, cumplimiento estricto de restricciones (incluidas exclusiones explicitas) y abstencion segura ante evidencia incompleta. La model card menciona un modelo companero, `certen/DrC-Decision-8B`, para decisiones estructuradas y de texto en menos de un milisegundo sobre el mismo modelo base.

## Capacidades

- Seleccion de opciones gobernada por reglas y politicas explicitas (option selection).
- Verificacion calibrada de evidencia, con mejora de la precision y reduccion del error de calibracion (ECE).
- Cumplimiento estricto de restricciones duras, incluidas listas de acciones prohibidas (forbidden actions).
- Abstencion segura cuando falta informacion requerida para decidir.
- Razonamiento multi-paso y manejo de restricciones de conteo (multi-hop y count constraints).
- Uso general de herramientas (tool use) preservado respecto al modelo base.
- Generacion de texto y conversacion general heredadas de Qwen3-8B.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base).

## Casos de uso

- Aprobacion de lanzamientos y control de cambios: el modelo evalua politicas como "aprobar requiere signoff de QA verificado y ausencia de congelacion de seguridad" y selecciona la accion valida o se abstiene si falta evidencia. Es adecuado porque respeta exclusiones explicitas con 0,0 % de violaciones en las pruebas reportadas.
- Enrutamiento logistico con restricciones: seleccion entre opciones como `ship_cold_chain`, `ship_standard` o `hold_order` segun el estado de la carga y las politicas de embalaje termico, abstenteniendose si la inspeccion esta pendiente.
- Automatizacion de decisiones operativas con evidencia incompleta: en flujos donde un ticket esta aprobado pero el estado de congelacion sigue pendiente, el modelo devuelve abstencion en lugar de forzar una accion, lo que reduce decisiones erroneas en produccion.
- Verificacion de evidencia en pipelines de revision: con una precision del 90,3 % en consultas no vistas y un ECE de 0,055, puede integrarse como filtro previo a la aprobacion automatica de solicitudes.
- Sistemas agenticos con politicas de seguridad: al preservar el tool use del modelo base (0,0 % de regresion reportada), puede actuar como capa de decision en agentes que invocan herramientas bajo reglas estrictas.
- Gestion de excepciones y escalado: el modelo puede elegir entre aplicar un cambio o escalar a revision congelada segun el estado de las aprobaciones y permisos de emergencia.
- Despliegue local en hardware Apple: al usar MLX sobre una base de 8B en 4 bits, es viable ejecutarlo en equipos con Apple Silicon para prototipos y pruebas de decision sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Suite de benchmark | Metrica | Qwen3-8B-4bit base | DrC-ILP-8B | Delta |
|---|---|---|---|---|
| Calibracion de evidencia (N=144 consultas no vistas) | Precision | 49,3 % | 90,3 % | +41,0 pp |
| Calibracion de evidencia (N=144 consultas no vistas) | Brier Skill Score (mayor es mejor) | 0,310 | 0,712 | +0,402 |
| Calibracion de evidencia (N=144 consultas no vistas) | ECE (menor es mejor) | 0,136 | 0,055 | -0,081 |
| Perturbaciones de politica con acciones cerradas (N=48) | Precision de decision | 52,1 % | 91,7 % | +39,6 pp |
| Perturbaciones de politica con acciones cerradas (N=48) | Violaciones de acciones prohibidas | 0,0 % | 0,0 % | 0,0 pp |
| Restricciones multi-hop y de conteo no vistas (N=96) | Precision de decision | 50,0 % | 58,3 % | +8,3 pp |
| Restricciones multi-hop y de conteo no vistas (N=96) | Violaciones de acciones prohibidas | 0,0 % | 0,0 % | 0,0 pp |
| Uso general de herramientas multi-paso | Regresion | Base | 0,0 % de regresion | 0,0 pp |

Los datos provienen de la model card del autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre Qwen3-8B en 4 bits, el requisito dominante es el del modelo base cuantizado; no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: el adaptador esta en formato MLX, orientado a Apple Silicon (chips de la serie M). No se indica soporte para GPU NVIDIA en la informacion proporcionada.
- Cabe en GPU de consumo: si, en equipos con Apple Silicon con memoria unificada suficiente para un modelo de 8B en 4 bits; no se especifica el minimo exacto de memoria.
- Opciones de despliegue: `mlx-lm` (CLI y API de Python), segun los ejemplos de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card menciona que el modelo companero `certen/DrC-Decision-8B` ofrece decisiones en menos de un milisegundo, pero no se dan cifras de latencia para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DrC-ILP-8B | Adaptador LoRA sobre Qwen3-8B (4 bits) | No disponible | Decision neuro-simbolica con restricciones | Apache-2.0 | Hugging Face (MLX) |
| Qwen3-8B-4bit (base) | 8B (4 bits) | No disponible | LLM general | Apache-2.0 | Hugging Face (MLX) |
| certen/DrC-Decision-8B | Adaptador sobre Qwen3-8B-4bit | No disponible | Decisiones estructuradas y de texto en menos de 1 ms | No disponible | Hugging Face |
| Qwen3-8B (sin cuantizar) | 8B | No disponible | LLM general | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada; no se dispone de datos de benchmarks de terceros para una comparacion mas amplia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base Qwen3-8B, puede arrastrar los sesgos de este.
- Riesgo de alucinacion: el adaptador esta disenado para reducir decisiones erroneas y abstenerse ante evidencia incompleta, pero no se reportan garantias formales; en la suite de restricciones multi-hop y de conteo la precision es del 58,3 %, lo que indica margen de mejora.
- Limitaciones de contexto o idioma: no se especifican ni la longitud de contexto ni los idiomas soportados; dependen del modelo base.
- Restricciones de licencia: Apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveats para produccion: el adaptador esta en formato MLX y orientado a Apple Silicon, lo que limita su despliegue en infraestructura GPU NVIDIA sin conversion; el repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros; los benchmarks reportados son del propio autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/certen/DrC-ILP-8B
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Modelo companero: https://huggingface.co/certen/DrC-Decision-8B
