# HibiMulanur/Domain-Specific-Finetuning

## Resumen

Domain-Specific-Finetuning es un adaptador LoRA (PEFT) entrenado sobre Qwen/Qwen2.5-Coder-1.5B-Instruct mediante QLoRA de 4 bits, orientado a tareas de programacion en Python moderno (versiones 3.11 a 3.15). Lo desarrolla Nithish Kumar Eswaran (usuario HibiMulanur en Hugging Face) y esta publicado con licencia MIT. No es un modelo autonomo: requiere cargar el modelo base de Qwen para funcionar, ya que el repositorio contiene unicamente los pesos del adaptador (0,1 GB).

El adaptador cubre generacion de codigo, depuracion, explicacion, refactorizacion y documentacion tecnica en conversaciones multiturno. Su relevancia practica radica en que demuestra un flujo de ajuste fino reproducible en hardware modesto (una unica NVIDIA T4 de 16 GB en Kaggle) con un dataset sintetico pequeno (1600 ejemplos de entrenamiento) y una mejora muy marcada en metricas lexicas frente al modelo base historico.

La arquitectura subyacente es la del modelo base Qwen2.5-Coder-1.5B-Instruct (transformer decoder-only de 1.5B parametros), sobre la que se anaden modulos LoRA con rango 16 en las proyecciones de atencion y MLP. El contexto de entrenamiento se fijo en 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) con adaptador LoRA/PEFT |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador LoRA anade un subconjunto reducido (tamano de repo 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento; la del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion y computo FP16 (usada en entrenamiento e inferencia); admite las cuantizaciones del modelo base (GGUF, etc.) no verificadas en la ficha |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA de 4 bits sobre Qwen/Qwen2.5-Coder-1.5B-Instruct, con cuantizacion NF4, doble cuantizacion y dtype de computo FP16. La configuracion LoRA usa r = 16, lora_alpha = 32, lora_dropout = 0,05 y bias = "none", aplicada a los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El entrenamiento se realizo en una NVIDIA T4 de 16 GB en Kaggle con seguimiento de experimentos en Weights & Biases.

Los hiperparametros son 3 epocas, tasa de aprendizaje 2e-4 con schedule coseno y 3 % de warmup, batch size efectivo de 8 (1 por dispositivo con 8 pasos de acumulacion), longitud maxima de secuencia de 2048 tokens, optimizador paged_adamw_8bit y gradient checkpointing con use_reentrant=False. El dataset, de origen sintetico generado con modelos frontera, esta en formato JSONL conversacional multiturno con roles user y assistant, y se divide en 1600 ejemplos de entrenamiento, 200 de validacion y 200 de test estrictamente reservado. El dominio cubierto es Python 3.11 a 3.15.

## Capacidades

- Generacion de codigo Python 3.11-3.15, incluyendo funciones genericas y utilidades.
- Depuracion de errores y explicacion de trazas o mensajes de excepcion.
- Explicacion de codigo y recorridos paso a paso (walkthroughs).
- Refactorizacion y optimizacion de fragmentos existentes.
- Generacion de docstrings y documentacion tecnica.
- Conversaciones multiturno de asistencia a la programacion.
- No se declara soporte especifico de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo integrado en el IDE: el adaptador genera y explica funciones Python modernas en un entorno interactivo, aprovechando su entrenamiento en conversaciones multiturno con hasta 2048 tokens de contexto por turno.
- Revision de codigo en pipelines de integracion continua: puede analizar diffs y sugerir refactorizaciones o docstrings, aunque la ejecucion debe validarse con pruebas unitarias y comprobaciones AST.
- Generacion de docstrings y documentacion tecnica: util para completar documentacion de modulos Python 3.11-3.15 de forma automatica en repositorios internos.
- Formacion y soporte a desarrolladores: el modelo explica errores comunes y recorre lineas de codigo en un chat educativo para desarrolladores junior.
- Prototipado rapido de utilidades Python: generacion de funciones auxiliares (por ejemplo, aplanar listas anidadas) en entornos de cuaderno o scripts locales con una GPU de 8 GB.
- Base para ajustes finos adicionales: al ser un adaptador LoRA ligero (repo de 0,1 GB), sirve como punto de partida para especializaciones posteriores en dominios concretos con hardware modesto.

## Benchmarks y rendimiento

| Metrica | Modelo base (historico) | Modelo ajustado (historico) |
|---|---:|---:|
| ROUGE-1 | 0,1740 | 0,7958 |
| ROUGE-2 | 0,0485 | 0,7034 |
| ROUGE-L | 0,1106 | 0,7797 |
| ROUGE-Lsum | 0,1518 | 0,7818 |
| SacreBLEU | 1,0371 | 70,9593 |

Nota del autor: ROUGE y SacreBLEU miden similitud lexica contra respuestas de referencia y no garantizan correccion funcional del codigo; deben validarse con comprobaciones AST y pruebas unitarias aisladas.

## Requisitos de hardware

- VRAM minima recomendada por el autor: 8 GB de GPU para inferencia en 4 bits.
- Hardware de entrenamiento empleado: una NVIDIA T4 de 16 GB en Kaggle.
- Cabe en GPU de consumo con cuantizacion de 4 bits (por ejemplo, tarjetas de 8-16 GB como la RTX 3060 12 GB o RTX 4060 Ti 16 GB); no se detallan tiempos ni throughput.
- Opciones de despliegue: Transformers con BitsAndBytesConfig y PEFT (flujo documentado); vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Domain-Specific-Finetuning (este) | 1,5B (base) + adaptador LoRA | 2048 (entrenamiento) | Asistente Python 3.11-3.15 | MIT | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible en la ficha | Modelo base generalista de codigo | No disponible | Hugging Face |
| Alternativas especificas de ajuste fino para Python | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros adaptadores o modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona sin cargar el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct.
- El entrenamiento del dominio cubre exclusivamente Python 3.11-3.15; los lenguajes distintos de Python quedan fuera del alcance declarado.
- El dataset es sintetico (1600 ejemplos de entrenamiento), lo que puede introducir sesgos y errores heredados de los modelos frontera que lo generaron.
- Riesgo de alucinacion y de codigo sintacticamente valido pero funcionalmente incorrecto; el autor advierte de que no debe ejecutarse codigo generado en produccion sin revision humana y pruebas unitarias.
- Las metricas reportadas (ROUGE, SacreBLEU) son lexicas y no miden correccion ejecutada; no hay evaluacion funcional publicada en la ficha.
- El idioma declarado es solo ingles; el rendimiento en castellano no esta documentado.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base de Qwen antes de desplegar.
- El contexto de entrenamiento (2048 tokens) limita la longitud efectiva en tareas de codigo extenso si el modelo base no se usa con ventanas mayores.

## Enlaces

- Hugging Face: https://huggingface.co/HibiMulanur/Domain-Specific-Finetuning
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio GitHub: https://github.com/NithishKumarEswaran/Domain-Specific-Finetuning
