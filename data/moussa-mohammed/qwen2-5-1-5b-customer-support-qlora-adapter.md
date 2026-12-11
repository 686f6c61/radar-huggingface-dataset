# Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora-adapter

## Resumen

El modelo `Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora-adapter` es un adaptador LoRA (QLoRA) de ajuste fino publicado por el usuario Moussa-Mohammed sobre la base `unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit`, que a su vez deriva de Qwen2.5-1.5B-Instruct de Alibaba. El adaptador está orientado, segun su nombre, a tareas de atencion al cliente, aunque la model card no documenta el dataset de entrenamiento ni los hiperparametros utilizados.

El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,1 GB), no el modelo completo, por lo que para su uso es necesario cargar el modelo base y aplicar el adaptador mediante PEFT. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica el autor, lo que implica un ajuste eficiente en memoria sobre una cuantizacion de 4 bits del modelo base.

Por su tamano (1.500 millones de parametros), el modelo es adecuado para despliegues con recursos limitados, inferencia en GPU de consumo y prototipado rapido. No obstante, la ausencia de documentacion sobre datos, evaluacion y rendimiento limita seriamente su uso en produccion sin una validacion previa por parte del integrador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), adaptador LoRA sobre base cuantizada en 4 bits |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); adaptador: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion oficial de Qwen) |
| Tipos de cuantizacion | Base en bnb-4bit; el adaptador puede combinarse con otras cuantizaciones del base (GGUF, AWQ, etc.) mediante herramientas externas |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base para su uso |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizo con QLoRA, es decir, el modelo base se mantiene congelado en cuantizacion de 4 bits (bitsandbytes) y solo se entrenan las matrices de bajo rango insertadas en las capas de atencion y proyeccion, lo que reduce drasticamente los requisitos de memoria.

El autor indica que el entrenamiento se ejecuto con Unsloth y TRL, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, la longitud de las secuencias, el rango del adaptador ni si se aplicaron tecnicas de alineacion adicionales como DPO o RLHF. Tampoco se documenta el proceso de seleccion de datos para la tarea de atencion al cliente. Esta falta de trazabilidad impide reproducir el entrenamiento o auditar sus sesgos.

## Capacidades

- Generacion de texto conversacional orientada a atencion al cliente, segun la denominacion del adaptador.
- Hereda las capacidades del modelo base Qwen2.5-1.5B-Instruct: generacion de texto, respuesta a instrucciones y razonamiento basico.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada; el modelo base Qwen2.5-Instruct lo soporta, pero el ajuste fino puede haber alterado este comportamiento.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Multilingue: la model card declara solo ingles; el modelo base soporta varios idiomas, pero no hay garantia de que el adaptador los preserve.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes de atencion al cliente: el adaptador puede cargarse junto al base en una GPU de consumo para validar rapidamente respuestas a consultas frecuentes antes de invertir en un modelo mayor.
- Clasificacion y enrutado de tickets: con un prompt adecuado, el modelo puede etiquetar la intencion de un mensaje entrante y derivarlo al equipo correspondiente, gracias a su bajo coste de inferencia.
- Generacion de respuestas de primer nivel en chat: para preguntas frecuentes (horarios, devoluciones, estado de pedido) donde no se requiere razonamiento complejo ni acceso a datos sensibles.
- Resumen de conversaciones de soporte: condensar hilos multi-turno en un resumen breve para agentes humanos, aprovechando la ventana de contexto del modelo base.
- Entornos con recursos limitados: despliegue en una unica GPU de 8-16 GB o incluso en CPU con llama.cpp tras convertir el modelo fusionado a GGUF, para demos o entornos de desarrollo.
- Base para nuevos ajustes: al ser un adaptador LoRA ligero, puede servir como punto de partida para experimentos de fine-tuning adicionales sobre dominios concretos de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en cuantizacion de 4 bits (solo pesos), 3-4 GB en FP16, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizacion 4-bit; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU con llama.cpp tras fusionar el adaptador y convertir a GGUF.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM (tras fusionar pesos), llama.cpp/Ollama (tras conversion a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora-adapter | 1,5 B (base) + adaptador | no disponible (base: 32.768) | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, Ollama |
| Llama 3.2 1B Instruct | 1,2 B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Ollama |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face |

El adaptador no aporta mejoras documentadas frente al modelo base; su interes radica en la especializacion declarada en atencion al cliente, que no ha sido evaluada publicamente. Frente a alternativas como Llama 3.2 1B o SmolLM2-1.7B, la comparacion carece de datos de rendimiento que permitan establecer una jerarquia.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos y calidad de las respuestas.
- Riesgo elevado de alucinacion: el modelo base es pequeno y el ajuste fino no garantiza fidelidad a politicas reales de atencion al cliente.
- Solo se declara soporte de ingles; el uso en castellano no esta validado y probablemente degrade la calidad.
- La licencia Apache 2.0 permite uso comercial, pero el integrador asume toda la responsabilidad sobre el comportamiento del modelo en produccion.
- El adaptador requiere cargar el modelo base, lo que anade complejidad al despliegue frente a un modelo completo.
- No hay evidencia de evaluacion en tareas reales de soporte (precision, tasa de escalado, satisfaccion), por lo que no deberia usarse en atencion directa al cliente sin supervision humana.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Moussa-Mohammed/qwen2.5-1.5b-customer-support-qlora-adapter
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentacion de Qwen2.5: https://qwen.readthedocs.io/
- Libreria TRL: https://github.com/huggingface/trl
