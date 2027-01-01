# el7ossiney/masri-sales-qwen2.5-3b-gguf

## Resumen

`masri-sales-qwen2.5-3b-gguf` es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B-Instruct de Alibaba, orientado —por el nombre del repositorio— a tareas de ventas en dialecto egipcio (masri). Lo publica el usuario de Hugging Face `el7ossiney` y se distribuye únicamente en formato GGUF, cuantizado a Q4_K_M, para su uso con llama.cpp y Ollama. El repositorio ocupa 1,9 GB y los metadatos del Hub registran 3.085.938.688 parámetros totales, coherentes con la arquitectura Qwen2.5-3B.

El modelo resuelve, en principio, la necesidad de un asistente conversacional especializado en atención comercial y ventas en árabe dialectal egipcio, ejecutable en hardware modesto gracias a la cuantización de 4 bits. Su relevancia práctica reside en que un modelo de 3.000 millones de parámetros en GGUF Q4_K_M cabe en GPU de consumo y en CPU con 2-4 GB de memoria, lo que abarata el despliegue local de un chatbot de ventas.

La información publicada es muy escasa: no hay model card descriptiva más allá de las instrucciones de uso de Unsloth, no se declara licencia, ni idiomas, ni datos de entrenamiento, ni benchmarks. Todo lo que no aparece en el repositorio se marca como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen2.5 (base: Qwen2.5-3B-Instruct); detalles de configuracion no disponibles |
| Parametros totales | 3.085.938.688 (3,09 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero no se confirma en el repositorio) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `Qwen2.5-3B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | No disponibles (el nombre del modelo sugiere arabe dialectal egipcio, pero no se declara) |
| Licencia | No disponible |
| Formato de pesos | GGUF (llama.cpp); se incluye un Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parametros. No se trata de una arquitectura MoE ni hibrida: todos los parametros se activan en cada token. El proceso de ajuste y la conversion a GGUF se realizaron con Unsloth, segun la model card, que menciona que el entrenamiento fue "2x faster" con dicha libreria. No se especifica la tecnica concreta de ajuste (LoRA, QLoRA, full fine-tuning), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO.

La unica cuantizacion publicada es Q4_K_M, una cuantizacion de 4 bits con mezcla de precisión (K-quants) que suele degradar poco la calidad respecto a FP16 en modelos de este tamano. La model card incluye instrucciones de ejecucion con `llama-cli -hf ... --jinja` y una variante `llama-mtmd-cli` para modelos multimodales, aunque el modelo base Qwen2.5-3B es solo de texto. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion linear, etc.).

## Capacidades

- Generacion de texto y conversacion multi-turno (etiqueta `conversational` en el Hub).
- Ajuste orientado a ventas y atencion comercial segun el nombre del repositorio; no hay evaluacion publicada que lo confirme.
- Posible soporte de arabe dialectal egipcio (masri), inferido del nombre; no declarado en los metadatos.
- Compatibilidad con endpoints y `llama.cpp` (`endpoints_compatible` en los tags), lo que permite integrarlo en servidores compatibles con la API de llama.cpp.
- Plantilla de chat de Qwen2.5, ejecutable con la opcion `--jinja` de llama.cpp.
- Soporte de tool calling: no disponible (no declarado; la base Qwen2.5-Instruct lo soporta, pero no se verifica en este ajuste).
- Capacidades multimodales: no disponibles; la referencia a `llama-mtmd-cli` en la model card es generica de Unsloth y no implica vision en este modelo.
- Modo thinking: no disponible.

## Casos de uso

- Chatbot de atencion al cliente en arabe egipcio: desplegado con `llama-cli` u Ollama, el modelo puede gestionar conversaciones multi-turno de ventas; el contexto maximo real debe validarse porque no se declara en el repositorio.
- Respuestas a consultas de producto en comercio electronico: integrado como endpoint compatible con llama.cpp, permite generar respuestas de venta en dialecto local con una huella de memoria de 2-4 GB.
- Cualificacion de leads por chat: el ajuste orientado a ventas (segun el nombre) permitiria generar preguntas de descubrimiento y respuestas comerciales; requiere validacion empirica previa.
- Prototipado en local en portatil o CPU: al ser GGUF Q4_K_M de 3B, se puede ejecutar sin GPU en equipos con 4 GB de RAM, util para demos y pruebas de concepto.
- Integracion en pipelines de agentes sencillos: con llama.cpp como servidor y la plantilla Jinja de chat, puede actuar como nodo generador en flujos de atencion automatizada.
- Fine-tuning posterior o evaluacion comparativa: el archivo GGUF sirve como referencia de cuantizacion; los pesos originales del ajuste no se publican en este repositorio, por lo que no es posible reentrenarlo a partir de el sin recuperar el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,3 GB para el archivo Q4_K_M (el repositorio ocupa 1,9 GB), mas overhead de contexto KV; con 4.096 tokens de contexto se situa en torno a 2,5-3 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050 6 GB, RTX 4060, RTX 4090, A100, H100). En GPU de datacenter el modelo queda infrautilizado.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares; tambien en Apple Silicon con 8 GB de memoria unificada.
- CPU: viable en CPU con 4 GB de RAM mediante llama.cpp, con throughput reducido.
- Opciones de despliegue: llama.cpp (`llama-cli -hf el7ossiney/masri-sales-qwen2.5-3b-gguf --jinja`), Ollama (Modelfile incluido en el repositorio), servidor `llama-server` con API compatible con endpoints, y cualquier runtime que consuma GGUF. vLLM y TGI no son las rutas naturales para GGUF, aunque vLLM tiene soporte experimental de GGUF.
- Latencia y throughput estimados: no disponibles (no publicados). Como referencia orientativa no verificada, un 3B Q4_K_M suele superar 30-50 tokens/s en GPU de consumo y queda en el rango de 5-15 tokens/s en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masri-sales-qwen2.5-3b-gguf | 3,09B | No disponible | GGUF Q4_K_M | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 tokens (segun documentacion de Alibaba) | safetensors, GGUF | Apache 2.0 (segun Alibaba) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3,2B | 128.000 tokens (segun Meta) | safetensors, GGUF | Llama 3.2 Community License | Hugging Face, Meta |
| Gemma 2 2B Instruct | 2,6B | 8.192 tokens (segun Google) | safetensors, GGUF | Gemma Terms of Use | Hugging Face, Google |

La comparativa directa en calidad no es posible porque el ajuste no publica evaluaciones. Frente a su base, este modelo solo anade un ajuste especifico (presuntamente de ventas en arabe egipcio) y la cuantizacion Q4_K_M; carece de la documentacion, licencia explicita y datos de evaluacion que acompanan a los modelos oficiales.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks ni ejemplos de calidad; no se puede afirmar que el ajuste mejore a Qwen2.5-3B-Instruct en ninguna tarea.
- Licencia no disponible: no se declara licencia en el repositorio, lo que impide确定 el uso comercial; hay que contactar con el autor o asumir que los terminos de la base Qwen2.5 (Apache 2.0) podrian no cubrir el ajuste.
- Idiomas no declarados: el soporte de arabe dialectal egipcio es una inferencia por el nombre; el comportamiento en arabe estandar (MSA) o en castellano no esta documentado.
- Riesgo de alucinacion: inherente a un modelo de 3B cuantizado a 4 bits, especialmente en datos comerciales (precios, stock, condiciones).
- Contexto real desconocido: no se confirma la longitud de contexto soportada tras el ajuste; conviene validarla antes de usarlo en conversaciones largas.
- Un solo archivo GGUF (Q4_K_M): no hay FP16, Q8 o variantes de mayor precision para evaluar el efecto de la cuantizacion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento.
- Etiquetas think: no se documenta modo de razonamiento; no asumir comportamiento de modelos con etiquetas think.
- La model card incluye una instruccion generica para modelos multimodales (`llama-mtmd-cli`) que no aplica a este modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/el7ossiney/masri-sales-qwen2.5-3b-gguf
- Unsloth (herramienta usada para el ajuste y la conversion): https://github.com/unslothai/unsloth
- Modelo base de referencia (Qwen2.5-3B-Instruct): no se enlaza en el repositorio; buscar en Hugging Face bajo Qwen/Qwen2.5-3B-Instruct
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
