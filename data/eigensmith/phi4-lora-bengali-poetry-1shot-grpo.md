# eigensmith/phi4-lora-bengali-poetry-1shot-grpo

## Resumen
`phi4-lora-bengali-poetry-1shot-grpo` es un adaptador LoRA (PEFT) del modelo Phi-4, concretamente sobre la variante cuantizada en 4 bits de Unsloth (`unsloth/phi-4-unsloth-bnb-4bit`), desarrollado por el usuario `eigensmith` de Hugging Face. Su tarea especifica es la generacion de estrofas Payar (pareados de la tradicion poetica bengali) a partir de instrucciones o textos en ingles, es decir, traduccion creativa y estilistica con restricciones metricas y de rima.

El adaptador se ha afinado en dos fases: primero con un SFT de tipo 1-shot y despues con GRPO (Group Relative Policy Optimization) y recompensas basadas en `half-payar-v1`, sobre 3.931 prompts y una sola epoca. El repositorio ocupa 0,3 GB y solo contiene los pesos del adaptador (no el modelo base), por lo que su despliegue exige cargar Phi-4 y aplicar despues el LoRA.

Es relevante porque ilustra una practica emergente: usar RL con recompensas programaticas para tareas creativas con restricciones verificables como la metrica Payar, en un idioma de recursos limitados como el bengali. Al publicarse sin licencia declarada y sin datos de evaluacion, debe tratarse como un experimento reproducible mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer denso Phi-4 |
| Parametros totales | No disponible (solo el adaptador; el modelo base Phi-4 tiene 14B, pero no se indica en la informacion proporcionada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El modelo base referenciado esta en 4 bits (bnb-4bit); el adaptador se distribuye en pesos sin cuantizar |
| Idiomas soportados | Bengali (`bn`) y ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA en formato PEFT) |

## Arquitectura y entrenamiento
El artefacto no es un modelo completo, sino un adaptador LoRA de bajo rango que se acopla a las capas lineales de Phi-4. El autor parte de `unsloth/phi-4-unsloth-bnb-4bit`, una version del modelo Phi-4 cargada en precision de 4 bits compatible con el flujo de entrenamiento acelerado de Unsloth, lo que permite afinar con menos memoria en una unica GPU.

El proceso de entrenamiento tuvo dos etapas segun la model card: un SFT inicial con formato de prompt "1-shot" y, posteriormente, un paso de ajuste con GRPO usando recompensas definidas por `half-payar-v1` sobre 3.931 prompts durante una epoca. Este tipo de optimizacion con recompensas programaticas penaliza o premia propiedades verificables del texto generado (probablemente estructura de pareado, longitud silabica y rima). No se detalla la composicion del dataset, el numero de tokens ni los hiperparametros.

## Capacidades
- Generacion de pareados Payar en bengali a partir de prompts en ingles, respetando el formato de prompt de un solo ejemplo (1-shot) utilizado en el entrenamiento.
- Traduccion estilistica y adaptacion creativa, no solo traduccion literal: el modelo se ha optimizado para reproducir una forma poetica concreta.
- Manejo de instrucciones en ingles y salida en bengali bilingue.
- Razonamiento y generacion de texto generica heredados del modelo base Phi-4 (no especificados en la model card para este adaptador).
- Soporte de tool calling o function calling: no documentado para este adaptador.
- Capacidades de agente o multi-step reasoning: no documentadas.
- Modo de razonamiento explicito ("thinking mode"): no disponible.
- Vision o audio: no disponibles.

## Casos de uso
- Traduccion creativa ingles-bengali: convertir poemas, refranes o textos breves al formato Payar para publicaciones editoriales o redes sociales, aprovechando que el adaptador respeta la estructura metrica entrenada.
- Generacion de contenido cultural para aplicaciones educativas: crear ejemplos de Payar para ensenar la forma a estudiantes, con prompts 1-shot que ilustren el esquema deseado.
- Investigacion en RL con recompensas programaticas: servir como referencia reproducible para estudiar como GRPO y recompensas tipo `half-payar-v1` influyen en tareas creativas con restricciones verificables.
- Prototipado de asistentes literarios bilingues: integrar el adaptador en un pipeline donde el modelo base Phi-4 gestiona la conversacion y el LoRA se activa para generar estrofas en bengali.
- Generacion de datos sinteticos: producir corpus de Payar bengali para tareas posteriores de traduccion, clasificacion o evaluacion de modelos en bengali.
- Localizacion de interface con tono poetico: generar mensajes o slogans bengali a partir de briefs en ingles para productos orientados a Bangladesh o el estado de Bengala Occidental.
- Estudio de sesgos linguisticos: comparar el estilo generado con la tradicion Payar clasica para detectar fallos de rima, metrica o vocabulario.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor no aporta metricas automaticas ni evaluaciones humanas del adaptador.

## Requisitos de hardware
- VRAM estimada para inferencia: depende del modelo base. La referencia `unsloth/phi-4-unsloth-bnb-4bit` sugiere precision de 4 bits, y Phi-4 de 14B en 4 bits suele requerir entre 9 y 12 GB de VRAM si se carga con vLLM o llama.cpp; el adaptador LoRA en si anade muy poca memoria adicional (el repositorio pesa 0,3 GB).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o inferencia de Phi-4 completo en precision alta; RTX 4090 24 GB o RTX A6000 para la variante en 4 bits.
- Cabe en GPUs de consumo como la RTX 3090 o 4090 con cuantizacion 4-bit y una secuencia de contexto moderada.
- Opciones de despliegue: vLLM con adaptadores LoRA, Hugging Face Transformers + PEFT, llama.cpp (si se fusiona el adaptador con un GGUF), Ollama si se exporta el modelo fusionado a GGUF, y Text Generation Inference (TGI) con soporte LoRA.
- Latencia y throughput: no disponibles; no hay datos publicados para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `eigensmith/phi4-lora-bengali-poetry-1shot-grpo` | Adapter LoRA sobre Phi-4 (14B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face (0 descargas, 0 likes) |
| `unsloth/phi-4-unsloth-bnb-4bit` | Phi-4 14B en 4 bits | No disponible | Benchmarking de Phi-4 original no disponible en la informacion proporcionada | No disponible | Hugging Face |
| Phi-4 base (Microsoft) | 14B denso | No disponible | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face / Azure AI Foundry |

No se dispone de otros adaptadores publicos comparables de generacion de Payar bengali en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial permitido; es necesario consultar al autor o a las licencias de Phi-4 y de Unsloth.
- Sin benchmarks ni evaluaciones humanas publicadas: no hay evidencia objetiva de calidad metrica, rima o fidelidad al Payar clasico.
- Dependencia fuerte del formato: la model card indica explicitamente que se debe usar el formato de prompt 1-shot; prompts fuera de ese esquema pueden degradar la calidad o producir salidas incoherentes.
- Entrenamiento de una sola epoca con 3.931 prompts: posible sobreajuste al conjunto de entrenamiento y escasa generalizacion a temas o estilos no vistos.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar referencias culturales bengalies, autores o historias, y como adaptador de traduccion puede introducir errores semanticos al forzar rima.
- Sesgo linguistico: el corpus y las recompensas `half-payar-v1` probablemente reflejan una variante concreta del Payar; el modelo puede no cubrir variantes regionales o tradiciones poeticas minoritarias.
- Solo se declara soporte para `bn` y `en`; el resto de idiomas no esta validado.
- El adaptador no es autonomo: requiere descargar Phi-4 y aplicar el LoRA, lo que implica revisar las licencias de los pesos base.
- Repositorio sin descargas ni likes y actualizado en la misma fecha de creacion: sin evidencia de uso en produccion ni mantenimiento activo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/eigensmith/phi4-lora-bengali-poetry-1shot-grpo
- Modelo base en 4 bits: https://huggingface.co/unsloth/phi-4-unsloth-bnb-4bit
- Paper de GRPO (referencia general del metodo): no disponible en la informacion proporcionada
- Documentacion del formato Payar: no disponible en la informacion proporcionada
- Repositorio o demo del autor: no disponible en la informacion proporcionada
