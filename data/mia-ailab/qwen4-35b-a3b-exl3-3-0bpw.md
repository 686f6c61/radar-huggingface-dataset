# Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-3.0bpw es una cuantizacion de precision mixta del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Mia-AiLab. Se trata de un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales (texto e imagen) que ha sido comprimido mediante el formato EXL3 de exllamav3 a 3.00 bits por peso (bpw) en las proyecciones de los expertos enrutados, manteniendo el resto de componentes en 8 bpw o BF16 exacto. El objetivo es reducir la huella de pesos en GPU hasta 14,71 GiB para permitir su despliegue en tarjetas graficas de consumo de 16-24 GB de VRAM sin renunciar de forma significativa a la fidelidad respecto al modelo original en BF16.

El checkpoint contiene 28.884.764.179 parametros reales segun los safetensors, aunque el nombre comercial haga referencia a 35B y a 3B activos por token (A3B). El repositorio ocupa 57,8 GB en disco porque incluye, ademas de los pesos cuantizados en GPU, la tabla de embeddings y una tabla Engram PLE de n-gramas alojada en RAM del host (40,96 GB distribuidos en 128 shards). Esto lo convierte en una opcion interesante para entornos con una GPU de gama alta de consumo y bastante memoria de sistema.

La relevancia actual del modelo radica en que demuestra que una cuantizacion agresiva a 3 bpw, bien ejecutada con codebook mcg y escalas de salida, puede mantener una divergencia KL media de 0,027 respecto a BF16 y un 95,25% de coincidencia top-1 en una evaluacion de 128.266 tokens en 11 dominios, incluyendo herramientas, codigo, matematicas y conversacion multirregreso. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4), con atencion lineal, self-attention, indexador QSA, expertos compartidos, hiperconexiones y MTP |
| Parametros totales | 28.884.764.179 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 3.00 bpw en expertos enrutados (40 capas MoE, 30.720 proyecciones); 8 bpw en proyecciones densas, lm_head, hiperconexiones y MTP denso; vision tower, routers, norms y conv1d en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3), 13 shards, 128.641 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas MoE principales y 30.720 proyecciones enrutadas, complementado con componentes densos como atencion lineal, self-attention, un indexador QSA, expertos compartidos, hiperconexiones y una cabeza MTP (multi-token prediction). Incluye ademas una torre de vision para entrada image-text-to-text y una tabla Engram PLE de n-gramas que se mantiene en RAM del host. La cuantizacion EXL3 aplica un codebook de tipo mcg con escalas de salida siempre activas, y reserva 8 bpw para las capas sensibles (densas, lm_head, hiperconexiones y MTP denso) y BF16 byte-exacto para la vision, routers, norms y conv1d, de modo que no hay fallbacks en las capas enrutadas.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion mixta por capas y la verificacion de paridad empaquetada en GPU (0.000000e+00), junto con el uso de TensorFold como motor de servicio y de exl3-fast-quant para acelerar el proceso de cuantizacion.

## Capacidades

- Generacion de texto conversacional multi-turno, incluyendo conversaciones cortas y largas.
- Razonamiento matematico y resolucion de problemas.
- Generacion y edicion de codigo, incluidos escenarios de code editing y code agentic.
- Llamada a herramientas (tool calling) en modo simple, paralelo y multistep, asi como escenarios sin llamada (tools_nocall).
- Razonamiento agentico de varios pasos con integracion de herramientas.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Prediccion multi-token (MTP) para acelerar la decodificacion.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de atencion al cliente: el modelo puede gestionar conversaciones multi-turno con contexto largo y llamadas a herramientas para consultar pedidos o estado de cuenta, aprovechando su buen rendimiento en los dominios chat, chat_multi y tools (KL 0,010-0,029).
- Agente de codigo en produccion: con soporte de tool calling y razonamiento multistep, puede integrarse en pipelines de CI/CD para proponer parches, editar archivos y ejecutar pruebas, con una divergencia KL de 0,052 en code_agentic y una mejora de perplejidad del -2,37% frente a BF16.
- Generacion y revision de codigo en IDE: la cuantizacion mantiene un 94,55% de top-1 en el dominio code y un 96,58% en code_edit, lo que la hace adecuada para autocompletado y refactorizacion asistida en estaciones de trabajo con GPU de 16-24 GB.
- Analisis de documentos con imagen: al conservar la torre de vision en BF16, puede extraer informacion de capturas, formularios o diagramas y responder preguntas sobre ellos en un flujo image-text-to-text.
- Tutoria matematica y resolucion paso a paso: el dominio math mantiene un 95,54% de top-1 y una mejora de perplejidad del -0,46%, adecuado para explicar ejercicios y verificar resultados.
- Automatizacion de flujos con multiples herramientas: los dominios tools_parallel (98,65% top-1) y tools_multistep (94,73% top-1) permiten orquestar APIs encadenadas con bajo riesgo de degradacion respecto al modelo original.
- Despliegue en estacion de trabajo con una sola GPU: con 14,71 GiB de pesos en GPU y la tabla Engram en RAM del host, encaja en tarjetas de 16 GB o 24 GB para prototipado e inferencia local.

## Benchmarks y rendimiento

Evaluacion held-out frente a BF16 exacto sobre 128.266 tokens de asistente en 11 dominios:

| Dominio | KL asistente | Top-1 | PPL BF16 → EXL3 | Delta PPL |
|---|---|---|---|---|
| tools | 0,01019 | 98,12% | 1,3926 → 1,3924 | -0,02% |
| tools_parallel | 0,01315 | 98,65% | 1,3341 → 1,3386 | +0,34% |
| chat | 0,02290 | 94,74% | 2,8810 → 2,8799 | -0,04% |
| math | 0,02695 | 95,54% | 1,6826 → 1,6749 | -0,46% |
| code | 0,02704 | 94,55% | 2,4327 → 2,4130 | -0,81% |
| chat_multi | 0,02789 | 94,52% | 2,7967 → 2,7923 | -0,16% |
| chat_short | 0,02992 | 94,10% | 2,9523 → 2,9383 | -0,47% |
| tools_multistep | 0,03064 | 94,73% | 2,4300 → 2,4341 | +0,17% |
| tools_nocall | 0,03396 | 93,54% | 2,7948 → 2,7926 | -0,08% |
| code_edit | 0,03869 | 96,58% | 1,8587 → 1,8345 | -1,31% |
| code_agentic | 0,05236 | 95,65% | 2,4278 → 2,3704 | -2,37% |
| Overall | 0,02743 | 95,25% | 2,2999 → 2,2921 | -0,34% |

Comparativa interna de la serie EXL3 sobre el mismo conjunto:

| Modelo | BPW enrutado | VRAM GPU | KL asistente | Top-1 |
|---|---|---|---|---|
| EXL3-2.0bpw | 2,00 | 10,46 GiB | 0,07526 | 91,79% |
| EXL3-2.5bpw | 2,50 | 12,37 GiB | 0,04569 | 93,66% |
| EXL3-16GB | 2,67 | 12,99 GiB | 0,04855 | 93,38% |
| EXL3-3.0bpw (esta) | 3,00 | 14,71 GiB | 0,02743 | 95,25% |
| EXL3-3.5bpw | 3,50 | 16,64 GiB | 0,01987 | 95,97% |
| EXL3-24GB | 4,00 | 18,51 GiB | 0,01561 | 96,53% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,71 GiB de pesos en GPU (15,79 GB), mas overhead de contexto y cache KV segun configuracion.
- RAM del host necesaria: aproximadamente 1,02 GB para embed_tokens y 40,96 GB para la tabla Engram PLE de n-gramas (128 shards), accesible por memmap.
- GPU recomendadas: tarjetas con 16-24 GB de VRAM para el checkpoint completo en GPU; el modelo esta disenado especificamente para ese rango.
- Cabe en GPU de consumo: si, en modelos de 16 GB y 24 GB (por ejemplo, RTX 4090 de 24 GB), siempre que se disponga de RAM de sistema suficiente para la tabla Engram.
- Opciones de despliegue: motor TensorFold (referenciado por el autor); al ser formato EXL3, requiere el stack de exllamav3. No se indica compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BPW / VRAM | Calidad (KL / Top-1) | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.0bpw | 28,9B (3B activos) | no disponible | 3,00 bpw / 14,71 GiB | 0,02743 / 95,25% | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-2.5bpw | 28,9B (3B activos) | no disponible | 2,50 bpw / 12,37 GiB | 0,04569 / 93,66% | Apache 2.0 |
| Qwen4-35B-A3B-EXL3-3.5bpw | 28,9B (3B activos) | no disponible | 3,50 bpw / 16,64 GiB | 0,01987 / 95,97% | Apache 2.0 |
| Qwen4-35B-A3B (BF16) | 28,9B (3B activos) | no disponible | BF16 / no disponible | referencia | Apache 2.0 |

No se dispone de datos de otros modelos de la misma categoria (por ejemplo, alternativas MoE multimodales de otros fabricantes) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de fidelidad se limita a 11 dominios y 128.266 tokens; el rendimiento en idiomas distintos del ingles o en tareas fuera de esos dominios no esta documentado.
- El dominio code_agentic presenta la mayor divergencia (KL 0,05236) y la mayor variacion de perplejidad (-2,37%), por lo que es el escenario de mayor riesgo de degradacion frente a BF16.
- La tabla Engram PLE de 40,96 GB reside en RAM del host; un sistema con poca memoria o con acceso lento a disco puede degradar la latencia de forma notable.
- El modelo puede alucinar, especialmente en tareas de codigo agentico o matematicas complejas; se recomienda verificacion externa en produccion.
- Al ser una cuantizacion a 3 bpw, existe una perdida inevitable de fidelidad respecto al modelo original, aunque medida y acotada en los dominios evaluados.
- Requiere el stack exllamav3 y el motor TensorFold; no se indica compatibilidad con otros runners, lo que limita la portabilidad.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales ni condiciones de atribucion mas alla de las del modelo base.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad para casos multilingues o de contexto muy largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante EXL3-2.0bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Variante EXL3-2.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.5bpw
- Variante EXL3-16GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-16GB
- Variante EXL3-3.5bpw: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-3.5bpw
- Variante EXL3-24GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-24GB
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta exl3-fast-quant: https://github.com/MiaAI-Lab/exl3-fast-quant
- Motor de servicio TensorFold: https://github.com/ashhart/TensorFold
