# lmnglzd/Qwen3.5-35B-ASR-PDEFAULT-E2-BF16

## Resumen

Qwen3.5-35B-ASR-PDEFAULT-E2-BF16 es un ajuste fino (finetune) publicado por el usuario lmnglzd sobre un modelo base de la familia Qwen3.5, identificado por la arquitectura `qwen3_5_moe` (Mixture of Experts) y con un tamano nominal de 35B parametros segun el nombre del repositorio. El modelo se distribuye en formato BF16 (safetensors) con un peso total de repositorio de 16,1 GB, lo que sugiere que el numero "35B" del nombre no corresponde a los parametros realmente almacenados en estos pesos, sino probablemente a la designacion comercial del modelo base o a los parametros totales del MoE original.

El pipeline declarado es `image-text-to-text`, lo que indica que el modelo esta pensado para tareas multimodales de entrada imagen y texto con salida de texto, ademas de generacion de texto convencional. El sufijo "ASR" del nombre podria sugerir un ajuste orientado a reconocimiento de voz, pero no hay documentacion en la model card que lo confirme; la informacion disponible es muy escasa y se limita a metadatos de la plataforma.

La relevancia de esta ficha es limitada: se trata de un modelo sin descargas ni interacciones, con una model card practicamente vacia (generada por la plantilla de Unsloth) y sin benchmarks publicados. Resulta util como caso de estudio de finetunes comunitarios sobre arquitecturas MoE recientes, pero no como opcion de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (Mixture of Experts, segun tag de la plataforma) |
| Parametros totales | 35B segun el nombre del repositorio; no confirmado en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El tag `qwen3_5_moe` indica que el modelo base pertenece a una arquitectura transformer con capas de mezcla de expertos (MoE), en la linea de la familia Qwen. No obstante, la model card no detalla el numero de expertos, la top-k de enrutamiento, la dimension oculta ni el numero de capas. Tampoco se especifica la longitud de contexto nativa ni si emplea atencion lineal o mecanismos hibridos.

En cuanto al entrenamiento, la unica informacion disponible es que el ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, y que segun el autor fue "2x mas rapido" gracias a Unsloth. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. El nombre del repositorio incluye "E2" y "PDEFAULT", que podrian referirse a una configuracion de experimento o a un conjunto de datos concreto, pero no hay ninguna explicacion al respecto en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y el pipeline declarado.
- Procesamiento multimodal imagen-texto a texto (`image-text-to-text`), lo que implica capacidad de recibir imagenes como entrada junto a instrucciones textuales.
- Compatibilidad con Text Generation Inference (TGI) y con la libreria transformers.
- Posible soporte de etiquetas think (razonamiento extendido) heredado de la familia Qwen3.5, no confirmado en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (`en`).

## Casos de uso

- Evaluacion de finetunes comunitarios: el modelo sirve como base para comparar el efecto de un ajuste fino sobre el modelo original de Qwen3.5, midiendo degradacion o mejora en tareas estandar antes de adoptarlo.
- Prototipado de asistentes multimodales: al aceptar imagen y texto, puede emplearse en demos de descripcion de imagenes o respuesta a preguntas visuales, siempre que se valide su calidad con un conjunto propio.
- Investigacion sobre arquitecturas MoE: util para estudiar el comportamiento de un MoE de 35B en tareas de generacion, analizando activacion de expertos y coste computacional.
- Generacion de texto en ingles para tareas internas: con licencia Apache 2.0, puede integrarse en pipelines de generacion de documentacion o resumenes en entornos controlados.
- Base para nuevos ajustes finos: al estar en BF16 y safetensors, es un punto de partida adecuado para experimentos de SFT con Unsloth o TRL.
- Despliegue experimental con TGI: el tag `text-generation-inference` y `endpoints_compatible` permiten probarlo en infraestructura estandar de serving sin adaptaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio pesa 16,1 GB, por lo que se necesita al menos esa cantidad de memoria mas el overhead de activaciones y cache KV; en la practica, un GPU de 24 GB (RTX 4090, A10G) es el minimo razonable para BF16.
- Cuantizacion a 8 bits: reduciria el peso a unos 8-9 GB, permitiendo ejecucion en GPUs de 12-16 GB.
- Cuantizacion a 4 bits: reduciria el peso a unos 4-5 GB, viable en GPUs consumer de 8 GB, aunque con perdida de calidad no evaluada.
- GPU recomendadas: A100 40/80 GB o H100 para serving en BF16 con contexto largo; RTX 4090 para uso individual.
- Opciones de despliegue: transformers, Text Generation Inference (TGI) y, previsiblemente, llama.cpp u Ollama si se generan conversiones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-35B-ASR-PDEFAULT-E2-BF16 (este) | 35B (nominal) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Modelo base Qwen3.5 (familia) | no disponible | no disponible | no disponible | no disponible |
| Finetunes comunitarios de Qwen3.5 con Unsloth | variable | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion, lo que impide valorar la calidad del ajuste fino.
- Cero descargas y cero interacciones: no hay evidencia de uso ni validacion por parte de la comunidad.
- Solo se declara ingles; el uso en castellano no esta soportado ni evaluado.
- Riesgo elevado de alucinacion y de degradacion respecto al modelo base al no documentarse el proceso de ajuste.
- El tamano nominal de 35B no concuerda con los 16,1 GB de pesos en BF16; conviene verificar la configuracion real del modelo antes de planificar hardware.
- Aunque la licencia es Apache 2.0, el modelo base subyacente podria tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del modelo original de Qwen3.5.
- No apto para produccion sin una evaluacion propia exhaustiva en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmnglzd/Qwen3.5-35B-ASR-PDEFAULT-E2-BF16
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: no disponible en la informacion proporcionada
- Paper o blog del modelo base Qwen3.5: no disponible en la informacion proporcionada
