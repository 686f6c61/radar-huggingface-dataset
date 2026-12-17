# aflah/qwen2.5-0.5b-clean

## Resumen

`aflah/qwen2.5-0.5b-clean` es un ajuste fino supervisado (SFT) de espectro completo sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario aflah en Hugging Face. El objetivo declarado es especializar un modelo pequeno (0,5B parametros) en capacidades de tool calling y tool deference, es decir, en la generacion correcta de llamadas a funciones y en la gestion de la respuesta cuando el modelo debe deferir a una herramienta en lugar de responder por si mismo.

El entrenamiento se realizo en BF16 sobre un subconjunto limpio de 10.000 ejemplos del dataset `allenai/Dolci-Instruct-SFT-Tool-Use`, durante una epoca, con longitud de secuencia de 4.096 tokens, batch efectivo de 16, learning rate de 1e-5, sin sequence packing y con FlashAttention 2. El repositorio contiene el checkpoint consolidado en formato safetensors junto con el tokenizer y la plantilla de chat.

Es relevante porque demuestra una practica habitual en la comunidad open source: adaptar modelos muy pequenos para tareas concretas de agentes y function calling con costes de entrenamiento minimos, de modo que puedan desplegarse en entornos con recursos muy limitados (CPU, GPUs de gama baja o edge).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), no MoE |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens usados en entrenamiento; contexto nativo de Qwen2.5-0.5B-Instruct (no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5 con 494 millones de parametros. Sobre esa base se aplico un ajuste fino supervisado de parametros completos (full-parameter SFT) en precision BF16, sin tecnicas de adaptacion de bajo rango (no se mencionan LoRA ni QLoRA).

El entrenamiento empleo el subconjunto "clean" de 10.000 ejemplos de `allenai/Dolci-Instruct-SFT-Tool-Use`, una epoca, longitud de secuencia de 4.096 tokens, batch efectivo de 16, learning rate de 1e-5, sin sequence packing y con FlashAttention 2. No se documenta el uso de RLHF, DPO ni otras fases de alineamiento adicionales; el alineamiento heredado proviene del modelo base Instruct. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor etiqueta el trabajo con los terminos "tool-calling", "supervised-fine-tuning" y "tool-deference".

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat incluida en el repositorio.
- Tool calling / function calling: especializacion principal del ajuste fino, orientada a producir llamadas a herramientas estructuradas.
- Tool deference: capacidad de reconocer cuando debe delegar en una herramienta en lugar de responder directamente.
- Razonamiento multi-turno basico heredado del modelo base Instruct.
- Capacidades multilingues: no documentadas en la informacion disponible.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso avanzados.

## Casos de uso

- Asistentes de function calling en entornos con recursos limitados: el modelo puede generar llamadas a funciones JSON para APIs internas, integrarse en un orquestador de agentes y ejecutarse en CPU o en una GPU de gama baja gracias a sus 494 millones de parametros.
- Enrutamiento de consultas a herramientas en chatbots: dado un mensaje del usuario, el modelo decide si responder directamente o deferir a una herramienta externa (busqueda, calculadora, base de datos), aprovechando el entrenamiento especifico en tool deference.
- Prototipado rapido de agentes: servir como modelo de pruebas para validar pipelines de tool calling antes de escalar a modelos mayores, con coste de inferencia minimo.
- Clasificacion y extraccion de intenciones con salida estructurada: usar la generacion de llamadas a funciones como mecanismo de extraccion de parametros de una consulta en lenguaje natural.
- Despliegue en edge o dispositivos con poca VRAM: al caber en menos de 1 GB en BF16 (y aun menos cuantizado), es adecuado para demos locales, notebooks o entornos sin GPU dedicada.
- Educacion e investigacion sobre SFT: el repositorio documenta hiperparametros concretos (epoca, batch, learning rate, longitud de secuencia), lo que lo convierte en una referencia reproducible para estudiar el efecto del SFT en tool calling sobre modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB para los pesos (494M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 1,5 y 2,5 GB segun longitud de contexto y batch.
- En cuantizacion de 8 bits o 4 bits (si se genera con herramientas externas como llama.cpp o bitsandbytes): aproximadamente 0,5-0,7 GB y 0,3-0,5 GB respectivamente.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) con holgura; tambien cabe en GPUs de gama baja como GTX 1650 o en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama son viables tras conversion, aunque no se documentan en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aflah/qwen2.5-0.5b-clean | 494M | 4.096 en entrenamiento | Tool calling / tool deference (SFT) | No disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | Contexto nativo Qwen2.5 (no disponible aqui) | Instrucciones generales | Licencia Qwen (no verificada aqui) | Hugging Face |
| Modelos 0,5B de otras familias (p. ej. variantes TinyLlama o SmolLM) | ~0,5-1,1B | Variable | Generales | Variable | Hugging Face |

La comparativa directa mas relevante es con su modelo base `Qwen/Qwen2.5-0.5B-Instruct`: el ajuste fino anade especializacion en tool calling a costa de un posible deterioro en capacidades generales no cubiertas por el dataset de entrenamiento. No se dispone de benchmarks que cuantifiquen esa diferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar del modelo base, es previsible que arrastre sus sesgos, pero no hay evaluacion publicada.
- Riesgo de alucinacion: propio de modelos de 0,5B; la especializacion en tool calling no elimina el riesgo de generar llamadas a funciones con parametros incorrectos o inventados.
- Limitaciones de contexto: el entrenamiento uso 4.096 tokens; el comportamiento mas alla de esa longitud no esta validado.
- Idiomas: no documentados; el dataset Dolci es mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Licencia: no disponible en el repositorio, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin evaluacion externa; el autor no documenta benchmarks ni evaluaciones de calidad. El ajuste fino sobre solo 10.000 ejemplos y una epoca puede provocar sobreajuste al formato del dataset y degradar capacidades generales.
- El tag "tool-deference" sugiere un comportamiento especifico de delegacion que conviene validar empiricamente antes de confiar en el en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/aflah/qwen2.5-0.5b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/Dolci-Instruct-SFT-Tool-Use
