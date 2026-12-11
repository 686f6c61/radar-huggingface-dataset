# Ali-Mhrez/Qwen3-4B-Instruct-2507-SD-UnifiedFC-2048-43-v2

## Resumen

Qwen3-4B-Instruct-2507-SD-UnifiedFC-2048-43-v2 es un ajuste fino supervisado (SFT) del modelo Qwen3-4B-Instruct-2507, publicado por el usuario Ali-Mhrez en Hugging Face. El modelo base es la variante instruct de la familia Qwen3, desarrollada por Alibaba Qwen, con 4 mil millones de parametros y una ventana de contexto nativa de 262 144 tokens en su version original. Este ajuste concreto se ha entrenado con TRL 0.24.0 y la libreria Unsloth, segun los metadatos del repositorio y el nombre del checkpoint, que sugiere un entrenamiento orientado a function calling unificado con ventana de 2048 tokens.

El interes del modelo radica en su tamano reducido (2 GB en safetensors, compatible con GPU de consumo) y en su especializacion declarada en el nombre del checkpoint: "UnifiedFC" apunta a un entrenamiento de function calling unificado, y "2048" a la longitud de contexto usada durante el ajuste. Esto lo hace candidato para pipelines de agentes ligeros y automatizacion de llamadas a herramientas en entornos con recursos limitados.

No obstante, la model card es extremadamente escasa: no documenta el dataset de entrenamiento, no incluye resultados de evaluacion, no especifica la licencia (el campo `licence: license` es un placeholder sin contenido) y no detalla la composicion del SFT. Cualquier evaluacion en produccion debe partir de una validacion propia, ya que no hay evidencia publicada del rendimiento del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4 000 millones (aprox., segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en entrenamiento (ventana del ajuste); contexto nativo del base no confirmado en esta ficha |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en BF16/FP16); cuantizaciones GGUF/AWQ no publicadas |
| Idiomas soportados | no disponible |
| Licencia | no disponible (campo `licence` sin contenido en la model card) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4 mil millones de parametros. El ajuste se ha realizado mediante SFT (supervised fine-tuning) con TRL 0.24.0, Transformers 5.16.1, PyTorch 2.11.0+cu128, Datasets 4.3.0 y Tokenizers 0.23.1. El nombre del checkpoint ("SD-UnifiedFC-2048-43-v2") sugiere un entrenamiento de function calling unificado sobre un dataset propio, con ventana de 2048 tokens y posiblemente 43 tareas o iteraciones (el numero no esta documentado). El tag `unsloth` indica que se uso esa libreria para el entrenamiento eficiente en memoria.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO posterior, ni si se aplicaron tecnicas como decodificacion especulativa o atencion lineal. La model card solo declara el procedimiento SFT y las versiones del framework, sin hiperparametros ni curvas de perdida publicadas.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento y respuesta a instrucciones en formato chat (el ejemplo de la model card usa `pipeline("text-generation")` con mensajes de rol `user`).
- Function calling / tool calling: el nombre del checkpoint ("UnifiedFC") indica especializacion en llamadas a funciones, aunque no se documenta el esquema exacto ni el formato esperado.
- Razonamiento multi-paso y uso como agente: plausible por herencia del base, pero no validado en la model card.
- Capacidades multilingues: no documentadas; el modelo base Qwen3 soporta multiples idiomas, pero el ajuste no declara idiomas.
- Modo thinking: el modelo base Qwen3-Instruct-2507 no usa etiquetas think de forma nativa (la variante 2507 elimino el modo thinking hibrido), pero no se confirma en esta ficha.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Agentes de function calling en produccion: el checkpoint esta entrenado especificamente para llamadas a herramientas ("UnifiedFC"), por lo que encaja en pipelines donde el modelo debe decidir que funcion invocar y con que argumentos, con un coste de inferencia bajo (4B parametros).
- Automatizacion de soporte tecnico: conversaciones multi-turno con contexto de hasta 2048 tokens, suficiente para historiales de ticket y documentacion de referencia corta.
- Extraccion estructurada de datos: generar JSON con campos definidos a partir de texto libre, aprovechando el ajuste en tool calling para forzar esquemas.
- Enrutamiento de consultas en sistemas RAG: clasificar la intencion del usuario y decidir que retriever o API invocar, con latencia baja en GPU de consumo.
- Prototipado rapido de asistentes: al ocupar 2 GB en safetensors, se puede desplegar en una RTX 3060/4060 Ti o incluso en CPU con cuantizacion (aunque no se publican GGUF), lo que facilita entornos de desarrollo.
- Evaluacion de pipelines de agentes: servir como modelo "pequeno" de referencia para comparar coste/calidad frente a modelos mayores en tareas de tool calling.
- Generacion de codigo asistida: el base Qwen3-4B tiene capacidad de codigo decente; el ajuste podria usarse para autocompletar llamadas a APIs internas, aunque no hay benchmarks que lo confirmen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8 GB en BF16/FP16 (4B parametros x 2 bytes + overhead de KV cache y activaciones); ~4-5 GB en cuantizacion 8-bit; ~2.5-3 GB en 4-bit (si se generan cuantizaciones, no publicadas).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 40 GB, H100 para despliegues concurrentes.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB o superiores en BF16; en 8 GB con cuantizacion.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, TGI, llama.cpp/Ollama solo si se generan GGUF (no publicados), Unsloth para fine-tuning adicional.
- Latencia y throughput: no disponibles; estimables en decenas de tokens/s en RTX 4090 en BF16, pero sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-SD-UnifiedFC-2048-43-v2 | 4B | 2048 (entrenamiento) | no disponible | Hugging Face | Ajuste SFT de autor individual, sin benchmarks |
| Qwen3-4B-Instruct-2507 (base) | 4B | 262 144 nativo | Apache 2.0 (segun Qwen) | Hugging Face, Ollama, vLLM | Modelo oficial con evaluaciones publicadas |
| Llama 3.2 3B Instruct | 3B | 131 072 | Llama 3.2 Community License | Hugging Face, Ollama | Alternativa de Meta con tool calling nativo |
| Phi-4-mini-instruct | 3.8B | 131 072 | MIT | Hugging Face | Buen rendimiento en razonamiento y codigo para su tamano |

## Limitaciones y advertencias

- La model card no documenta dataset, hiperparametros ni evaluacion: no hay evidencia publicada de que el ajuste mejore al base en tool calling.
- Licencia no especificada de forma efectiva: el campo `licence: license` es un placeholder; el uso comercial es incierto y requiere contactar con el autor o asumir la licencia del base (Apache 2.0) con cautela.
- Riesgo de alucinacion: inherente a modelos de 4B; mayor en tareas de razonamiento complejo y en llamadas a funciones con esquemas estrictos.
- Ventana de contexto de 2048 tokens en entrenamiento: puede degradar el rendimiento en conversaciones o documentos mas largos aunque el base soporte mas.
- Idiomas no declarados: el ajuste podria haber reducido el multilingueismo del base si el dataset era monolingue.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en CPU o GPU de baja VRAM requiere conversion manual.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; tratar como experimento, no como modelo listo para produccion.
- Fecha de creacion en 2026 y actualizacion en 2026: verificar integridad y reproducibilidad del checkpoint antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ali-Mhrez/Qwen3-4B-Instruct-2507-SD-UnifiedFC-2048-43-v2
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
