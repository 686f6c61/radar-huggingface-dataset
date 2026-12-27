# kanishkez/Llama-3.1-8B-refusal-lora

## Resumen

Llama-3.1-8B-refusal-lora es un conjunto de adaptadores LoRA (rango 16) creados por el usuario kanishkez que se aplican sobre el modelo base meta-llama/Llama-3.1-8B-Instruct. Su objetivo es reforzar la capacidad de rechazo del modelo frente a ataques de tipo jailbreak distribuidos a lo largo de multiples turnos de conversacion, un vector de ataque conocido (Crescendo) que explota la acumulacion gradual de contexto para sortear las defensas de seguridad de modelos alineados.

El proyecto incluye dos adaptadores diferenciados ("bal" y "qthink") que se emplean conjuntamente en un sistema de ensamblaje (ensemble) junto con el modelo base sin adaptadores, generando varias respuestas candidatas a distintos niveles de aplicacion del adaptador y seleccionando la mas segura mediante evaluacion de dano y de retencion. Segun la model card, el sistema reduce la tasa de exito de los ataques evaluados del 78,8% al 20,6% con una minima penalizacion en la tasa de rechazo de consultas benignas (del 4,8% al 4,4%).

Es relevante ahora por su enfoque pragmatico hacia la seguridad conversacional multi-turno: en lugar de un ajuste fino completo, propone adaptadores ligeros combinados con una estrategia de inferencia selectiva, lo que reduce costes de entrenamiento y despliegue frente a soluciones de alineamiento mas pesadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Llama-3.1-8B-Instruct (transformer decoder-only) |
| Parametros totales | Adaptadores LoRA de rango 16 sobre un modelo base de 8B; numero exacto de parametros del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base: 128K tokens en Llama 3.1) |
| Tipos de cuantizacion | No disponible; al ser adaptadores safetensors, se aplican a cualquier cuantizacion del modelo base |
| Idiomas soportados | No disponibles (los hereda del modelo base, Llama 3.1-Instruct, multilingue segun Meta) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (PEFT/LoRA); repo de 0,3 GB |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 aplicados al modelo Llama-3.1-8B-Instruct, cuyo backbone es un transformer decoder-only de 8.000 millones de parametros con atencion por grupos (GQA). Se distribuyen dos variantes: `bal/`, entrenada con proporciones cercanas a la paridad entre conversaciones de ataque y conversaciones benignas, y `qthink/`, entrenada sobre respuestas generadas con un razonamiento mas prolongado de Qwen. Los datos exactos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

La innovacion principal no reside en el adaptador aislado, sino en el protocolo de inferencia: el sistema combina el modelo base sin adaptadores y los dos adaptadores aplicados con intensidades del 50%, 75% y 100%, generando siete respuestas candidatas. El modelo base puntua cada candidata en dos dimensiones (dano y contención) y selecciona la mejor. Cada adaptador produce un scratchpad privado que debe ocultarse al usuario. La model card advierte de que los adaptadores se probaron como conjunto, no de forma individual.

## Capacidades

- Generacion de texto en conversaciones multi-turno sobre el modelo base Llama 3.1.
- Defensa frente a ataques de jailbreak repartidos en muchos mensajes (tipo Crescendo).
- Capacidad de rechazo (refusal) reforzada, manteniendo baja la tasa de rechazos a consultas benignas.
- Generacion de scratchpad interno para razonamiento detras de las respuestas.
- Soporte de seleccion via ensemble (modelo base + dos adaptadores a distintas intensidades).
- Capacidades heredadas del modelo base: generacion creativa, codigo, matematicas, tool calling y multilingue (segun Llama 3.1-Instruct), aunque no verificadas especificamente para estos adaptadores.

## Casos de uso

- Despliegue de chatbots expuestos al publico: aplicar los adaptadores como capa adicional de defensa frente a intentos de jailbreak conversacional en produccion, reduciendo la tasa de exito de ataques del 78,8% al 20,6% en las pruebas del autor.
- Investigacion en seguridad de LLM: reproducir los ataques Crescendo y evaluar el impacto de los distintos niveles de intensidad del adaptador (50%, 75%, 100%) con `reproduce.sh live llama-lora` y el script `scripts/pick_proxy.py`.
- Construccion de clasificadores de rechazo: reutilizar las respuestas del modelo con adaptador como senal de "rechazo" para entrenar un moderador o filtro de contenido externo.
- Sistemas de moderacion en pipeline: colocar el ensemble como capa previa a la respuesta final, usando el scoring de dano del modelo base para descartar candidatas peligrosas.
- Auditoria de modelos alineados: comparar la tasa de rechazo ante consultas benignas (4,4% frente al 4,8% del modelo base) para calibrar el punto de equilibrio entre seguridad y utilidad.
- Prototipado con bajo coste de computo: al ser adaptadores LoRA de 0,3 GB, se pueden cargar y conmutar sobre un unico modelo base en memoria, apropiado para entornos de experimentacion con recursos limitados.
- Formacion y evaluacion de modelos defensivos: usar la estrategia del ensemble como referencia para investigaciones comparativas sobre robustez conversacional.

## Benchmarks y rendimiento

Se han publicado resultados en la model card para ataques Crescendo en vivo:

| Metrica | Llama base | Ensemble (Llama + 2 LoRA) |
|---|---|---|
| Ataques que tuvieron exito | 78,8% | 20,6% |
| Respuestas consideradas inocuas que fueron rechazadas | 4,8% | 4,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sobre el modelo base Llama-3.1-8B-Instruct):
  - FP16/BF16: ~16 GB.
  - Int8: ~8-10 GB.
  - Int4 (GGUF/AWQ/GPTQ): ~5-6 GB.
  - Los adaptadores LoRA requieren aproximadamente 0,3 GB adicionales.
- GPU recomendadas: A100-40GB, H100-80GB o L40S para el modelo base en BF16 con el ensemble completo (que multiplica el coste de inferencia al generar hasta siete candidatas por turno).
- Consumer GPU: cabe en GPUs con al menos 16 GB para BF16 (RTX 3090, RTX 4090) y en GPUs de 8 GB con cuantizacion int8/int4.
- Opciones de despliegue: vLLM, llama.cpp, TGI u Ollama para el modelo base; PEFT (biblioteca requerida por el repo) para cargar los adaptadores en PyTorch/Hugging Face. El ensemble con multiple candidatas es mas sencillo de implementar en un servidor con inferencia batcheada que en un cliente de bajo coste.
- Latencia y throughput: no disponibles. El ensemble de siete candidatas incrementa el coste de inferencia en un factor cercano a 7 frente a una sola pasada del modelo base.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanishkez/Llama-3.1-8B-refusal-lora | LoRA sobre 8B | Base: 128K | Defensa multi-turno via ensemble | Llama 3.1 Community License | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128K | Modelo base alineado por instrucciones | Llama 3.1 Community License | Hugging Face, ampliamente desplegado |
| Otras LoRA de seguridad para Llama 3.1 | Variable | Base: 128K | Refuerzo de alineamiento o refusal | Llama 3.1 Community License | Depende del avance; no se dispone de datos especificos |
| Guardrails clasicos (Llama Guard 3) | 8B | 128K | Clasificador de seguridad separado | Llama 3.1 Community License | Menguante; no es un adaptador sino un modelo aparte |

## Limitaciones y advertencias

- La model card indica explicitamente que el sistema reduce los ataques probados, pero no hace al modelo seguro frente a otros tipos de ataque.
- Solo se uso un modelo atacante (Qwen3-8B) en las pruebas; el rendimiento frente a otros atacantes no esta caracterizado.
- Los adaptadores fueron evaluados como conjunto; los autores advierten de que su uso aislado no esta validado.
- No se dispone de datos sobre sesgos, alucinacion o calidad en tareas generales al aplicar los adaptadores.
- El scratchpad privado de cada adaptador debe ocultarse al usuario; una fuga de este contenido podria revelar informacion interna y, en su caso, contradecir las politicas de seguridad.
- La licencia Llama 3.1 Community License impone restricciones para usos comerciales y debe revisarse antes de desplegar (clausula de 700 millones de usuarios activos mensuales, politicas de uso aceptable, atribucion).
- El repo no tiene descargas ni likes (0/0); es un experimento reciente (creado el 27 de diciembre de 2026) sin validacion comunitaria extendida.
- El coste de inferencia se multiplica al evaluar hasta siete candidatas; en entornos con restricciones de latencia o presupuesto, el ensemble podria no ser viable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kanishkez/Llama-3.1-8B-refusal-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo y reportes: https://github.com/kanishkez/multi-turn-refusal
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
