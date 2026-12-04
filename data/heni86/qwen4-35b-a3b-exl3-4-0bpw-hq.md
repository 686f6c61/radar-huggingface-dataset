# heni86/Qwen4-35B-A3B-exl3-4.0bpw-hq

## Resumen

Qwen4-35B-A3B-exl3-4.0bpw-hq es una cuantizacion EXL3 en 4 bits del modelo Qwen4-35B-A3B, publicado por el usuario heni86 sobre el checkpoint oficial FP8 de Qwen. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen (Alibaba), disenado para tareas multimodales de imagen y texto a texto, con capacidades de razonamiento y conversacion. Esta version cuantizada reduce el peso del decodificador a una media de 4,08 bits por peso (4,25 bpw por capa del decodificador incluyendo tensores promocionados de atencion y expertos compartidos), lo que facilita su despliegue en hardware mas modesto.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano con requisitos de VRAM reducidos, manteniendo la torre de vision a 6 bpw y el `lm_head` a 6 bpw para preservar calidad en las partes mas sensibles. La tabla de n-gramas hasheada (PLE) se almacena en memoria de host, no en VRAM, lo que reduce aun mas la presion sobre la GPU.

El modelo se distribuye bajo licencia Apache-2.0, heredada del modelo base, y esta pensado para su uso con ExLlamaV3 y TabbyAPI, con soporte en progreso para Sonar (serving estilo vLLM). Es una opcion adecuada para desarrolladores que quieran evaluar un MoE multimodal de ultima generacion en entornos con GPUs de gama alta consumer o profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas GDN, QSA, expertos enrutados y compartidos, capa MTP y torre de vision |
| Parametros totales | 10.265.124.480 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B, pero el conteo real de safetensors es 10,27B |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 4.0 bpw (media 4,08 bpw; 4,25 bpw por capa del decodificador), `lm_head` 6 bpw, capa MTP 4 bpw, torre de vision 6 bpw, embeddings en BF16, tabla n-gram EXL3 trellis K=4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3), con `config.json` (`quant_method = "exl3"`), tokenizer nativo Qwen4 y tabla n-gram en `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atencion y capas especializadas: GDN, QSA, expertos enrutados y compartidos, una capa MTP (multi-token prediction) y una torre de vision para entrada de imagenes. La cuantizacion EXL3 convierte el decodificador a 4,0 bpw con la variante `-hq`, que promociona ciertos tensores de atencion y expertos compartidos a mayor precision (4,25 bpw por capa). El `lm_head` y la torre de vision se mantienen a 6 bpw para preservar la calidad de salida y la percepcion visual.

La conversion se realizo desde el checkpoint oficial `Qwen/Qwen4-35B-A3B-FP8` con ExLlamaV3 dev `ba401909` (v1.6.9), desquantizando los tensores block-FP8 de forma sin perdida durante el proceso. Se aplico un parche a `exllamav3/conversion/ngram.py` para leer correctamente la tabla n-gram almacenada como 128 shards FP8 con una unica `weight_scale` por tensor, aplicando esa escala al leer las filas de origen y codificando la tabla en trellis como si fuera BF16. La tabla n-gram (160M filas x 128) se guarda en `ngram_embedding.safetensors` (10,6 GB) en memoria de host, no en VRAM. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `image-text-to-text`).
- Procesamiento de imagenes y texto combinados gracias a la torre de vision incluida.
- Razonamiento en modo thinking y no-thinking, con recomendaciones de muestreo diferenciadas.
- Prediccion multi-token (capa MTP) para decodificacion especulativa o aceleracion.
- Uso de tabla n-gram hasheada (PLE) para mejorar la modelizacion de secuencias.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidad especial: modo thinking con parametros de muestreo especificos (`temperature=1.0, top_p=0.95, top_k=20`).

## Casos de uso

- Asistente conversacional multimodal: el modelo puede mantener dialogos multi-turno combinando texto e imagenes, adecuado para interfaces de atencion al cliente que reciben capturas o documentos escaneados.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer informacion de graficos, tablas o diagramas y responder preguntas sobre ellos en un unico flujo.
- Razonamiento asistido con modo thinking: para tareas que requieren cadenas de razonamiento largas (analisis tecnico, planificacion), se puede activar el modo thinking con los parametros de muestreo recomendados.
- Despliegue en GPUs consumer de gama alta: la cuantizacion a 4 bpw y la tabla n-gram en memoria de host permiten ejecutar un MoE multimodal en entornos con VRAM limitada, usando ExLlamaV3 o TabbyAPI.
- Servicio de inferencia con Sonar: para entornos estilo vLLM, con configuracion recomendada en Ampere (`--kv-cache-dtype fp8 --attention-config.indexer-kv-dtype bf16`) y tabla n-gram en memoria de host fijada.
- Prototipado e investigacion: al ser una cuantizacion autocontenida con tokenizer nativo Qwen4, sirve para evaluar el comportamiento del modelo base en tareas multimodales sin necesidad de descargar los pesos FP8 completos.
- Aceleracion con MTP: la capa MTP cuantizada a 4 bpw permite experimentar con decodificacion especulativa en pipelines de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 31,2 GB, pero la tabla n-gram (10,6 GB) reside en memoria de host, no en VRAM, por lo que la VRAM necesaria es inferior al tamano total del repo.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona configuracion recomendada en Ampere para Sonar.
- Cabe en GPU consumer: no confirmado; la cuantizacion a 4 bpw sugiere que podria caber en GPUs consumer de gama alta, pero no se aporta dato de VRAM exacto.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (requieren build con soporte Qwen4, dev de diciembre de 2026); Sonar (soporte en progreso).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-exl3-4.0bpw-hq (este) | 10,27B (safetensors) | no disponible | EXL3 4,0 bpw | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (nominal) | no disponible | FP8 / BF16 | Apache-2.0 | Hugging Face oficial |
| Qwen/Qwen4-35B-A3B-FP8 (base cuantizado) | 35B-A3B (nominal) | no disponible | FP8 | Apache-2.0 | Hugging Face oficial |

No se dispone de informacion sobre benchmarks comparativos ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bpw puede introducir perdida de calidad frente al modelo base FP8, aunque la variante `-hq` promociona tensores sensibles.
- Requiere un build de ExLlamaV3 con soporte Qwen4 (dev de diciembre de 2026); versiones estables anteriores pueden no funcionar.
- El tokenizer nativo Qwen4 requiere `trust_remote_code=True` y el paquete `tiktoken`, lo que implica ejecutar codigo remoto.
- El soporte en Sonar esta en progreso; no se garantiza un despliegue estable en ese entorno.
- La tabla n-gram (10,6 GB) debe residir en memoria de host; en sistemas con RAM limitada puede ser un cuello de botella.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen4-35B-A3B.
- El repo tiene 0 descargas y 2 likes, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Modelo cuantizado: https://huggingface.co/heni86/Qwen4-35B-A3B-exl3-4.0bpw-hq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
