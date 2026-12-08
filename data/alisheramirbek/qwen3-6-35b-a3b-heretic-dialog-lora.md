# AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora

## Resumen

Qwen3.6-35B-A3B-heretic-dialog-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) publicado por el usuario AlisherAmirbek sobre el modelo base llmfan46/Qwen3.6-35B-A3B-uncensored-heretic, a su vez una variante "uncensored" de la familia Qwen3.6 con arquitectura MoE (35B parametros totales, 3B activos segun la nomenclatura A3B). El adaptador esta entrenado especificamente para conversacion dialogica, con un foco muy concreto en preguntas de localizacion por codigo postal (ZIP code) en las que el usuario envia solo un numero y el modelo debe pedir aclaracion sobre el area.

El repositorio ocupa 123,1 GB y contiene pesos en safetensors gestionados con PEFT 0.19.1. La model card es practicamente una plantilla sin rellenar salvo por una seccion final que documenta la actualizacion de entrenamiento del 6 de noviembre de 2026: 1.385 objetivos de entrenamiento, una epoca, 347 pasos de optimizador, batch efectivo 4, learning rate 2e-4 con schedule lineal, AdamW 8-bit, seed 3407 y QLoRA con rank 16, alpha 32 y dropout 0.

Es relevante ahora porque ejemplifica el ecosistema de adaptadores LoRA hiperespecializados sobre modelos "uncensored" derivados de Qwen, un patron frecuente en Hugging Face para ajustar comportamiento conversacional concreto sin reentrenar el modelo completo. No obstante, la documentacion es muy escasa y la licencia no esta declarada, lo que limita su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (adaptador LoRA sobre Qwen3.6-35B-A3B); detalles de la arquitectura base no disponibles |
| Parametros totales | 35B (modelo base); tamano del adaptador LoRA no disponible |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA en entrenamiento (4-bit); cuantizaciones de inferencia no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Libreria | peft 0.19.1, transformers, trl, unsloth |
| Tamano del repositorio | 123,1 GB |
| Descargas | 151 |
| Likes | 1 |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un modelo base de arquitectura Mixture of Experts con 35B parametros totales y 3B activos, segun la convencion de nombres Qwen3.6-35B-A3B. El ajuste es un LoRA de rango 16 y alpha 32 con dropout 0, aplicado mediante QLoRA (cuantizacion 4-bit del base durante el entrenamiento). La libreria de entrenamiento es PEFT 0.19.1 junto con TRL y Unsloth.

La actualizacion documentada del 6 de noviembre de 2026 describe un SFT dialogico de etapa 1 con 46 filas nuevas centradas en preguntas de localizacion por codigo postal: el usuario envia solo un numero que parece un ZIP y el modelo debe responder preguntando a que area se refiere. El entrenamiento total consta de 1.385 objetivos, una epoca desde el base "heretic" fijado, 347 pasos de optimizador con batch efectivo 4 (microbatch 1, acumulacion 4), learning rate 2e-4 con schedule lineal, AdamW 8-bit y seed 3407. No se ejecuto validacion, por lo que esta revision carece de validation loss; la perdida media de entrenamiento fue 1,580594. No hay informacion sobre composicion del dataset, tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.6-35B-A3B.
- Razonamiento y conocimiento general presumiblemente equivalentes al base, aunque no verificados para este adaptador.
- Comportamiento dialogico especializado en aclaracion de localizacion por codigo postal: ante un numero que parece un ZIP, el modelo pregunta que area quiere decir el usuario.
- Alineacion con el fraseo "en vivo" del sistema de destino (sin recuentos de tarjetas ni colocacion; enlaces "shown to the user").
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aclaracion de direcciones en e-commerce: el adaptador puede recibir un codigo postal suelto y responder solicitando la region o area concreta, reduciendo errores de envio en formularios de checkout.
- Normalizacion de entradas en CRM: cuando un cliente introduce solo un numero en el campo de localizacion, el modelo genera una pregunta de desambiguacion antes de persistir el dato.
- Chatbot de atencion al cliente para logistica: integrado en un flujo conversacional, gestiona el turno de aclaracion de zona antes de consultar tarifas o plazos de entrega.
- Enriquecimiento de formularios en aplicaciones de reparto: el modelo actua como capa de validacion conversacional cuando el usuario omite ciudad o provincia.
- Prototipado de asistentes conversacionales especializados: sirve como ejemplo reproducible de SFT dialogico con QLoRA sobre un MoE de 35B para equipos que quieran replicar el pipeline.
- Investigacion sobre adaptadores LoRA hiperespecificos: util para estudiar como un ajuste de 46 filas modifica el comportamiento de desambiguacion sin degradar el resto de capacidades del base.
- Filtrado y preprocesado de consultas: el modelo puede clasificar si una entrada numerica es un codigo postal ambiguo y generar la pregunta de aclaracion adecuada antes de derivar a otro sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida media de entrenamiento (1,580594) sin validation loss asociada.

## Requisitos de hardware

- El adaptador LoRA en si ocupa poco espacio, pero requiere cargar el modelo base Qwen3.6-35B-A3B (35B parametros totales).
- VRAM estimada para inferencia en bf16: aproximadamente 70 GB para los pesos del base, mas overhead de activaciones y KV cache.
- En cuantizacion 4-bit (GPTQ/AWQ/GGUF Q4): aproximadamente 20-22 GB, viable en una RTX 4090 de 24 GB solo con contexto corto y sin margen para batch grande.
- GPU recomendadas: A100 80 GB, H100 80 GB o multi-GPU para bf16; RTX 4090/3090 para cuantizaciones 4-bit.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para versiones GGUF del base; el adaptador PEFT se puede fusionar con el base o cargar en caliente con transformers + PEFT.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B activos, se espera un throughput superior al de un denso de 35B, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora | 35B totales / 3B activos (LoRA) | no disponible | no disponible | Hugging Face (151 descargas) |
| llmfan46/Qwen3.6-35B-A3B-uncensored-heretic (base) | 35B totales / 3B activos | no disponible | no disponible | Hugging Face |
| Qwen3-30B-A3B (referencia de familia) | 30B totales / 3B activos | 32K-128K segun variante | Apache 2.0 (variantes oficiales) | Hugging Face |

La comparativa con alternativas oficiales de Qwen es aproximada: el modelo base "heretic" no declara licencia ni contexto, y no hay benchmarks publicados para el adaptador que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card esta practicamente sin rellenar: no hay informacion sobre sesgos, datos de entrenamiento, evaluacion ni uso previsto.
- El adaptador esta hiperespecializado en un caso muy concreto (aclaracion de ZIP codes); su utilidad fuera de ese escenario es dudosa y podria degradar el comportamiento general del base.
- No se ejecuto validacion durante el entrenamiento, por lo que no hay evidencia de generalizacion ni de ausencia de sobreajuste.
- El modelo base es una variante "uncensored/heretic", lo que implica un riesgo elevado de generar contenido sin filtros de seguridad; no es adecuado para aplicaciones dirigidas al publico general sin moderacion adicional.
- Licencia no declarada: no se puede asumir permiso para uso comercial.
- Idiomas y contexto no documentados; no se recomienda asumir soporte multilingue ni ventanas largas.
- Riesgo de alucinacion inherente a los modelos generativos, agravado por la falta de evaluacion.
- El repositorio de 123,1 GB incluye el base o artefactos pesados; conviene verificar que se descarga solo el adaptador si no se necesita el base completo.

## Enlaces

- Hugging Face: https://huggingface.co/AlisherAmirbek/Qwen3.6-35B-A3B-heretic-dialog-lora
- Modelo base: https://huggingface.co/llmfan46/Qwen3.6-35B-A3B-uncensored-heretic
- Paper de referencia sobre impacto ambiental (citado en la model card): https://arxiv.org/abs/1910.09700
- Calculadora ML Impact: https://mlco2.github.io/impact
