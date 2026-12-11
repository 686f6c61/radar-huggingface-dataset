# Inferoid/Qwen4-35B-A3B-UD-IQ2_M-GGUF

## Resumen

Qwen4-35B-A3B-UD-IQ2_M-GGUF es una cuantizacion de 2 bits del modelo Qwen4-35B-A3B, publicada por Inferoid a partir del build de Unsloth. El modelo base lo desarrolla el equipo Qwen y emplea una arquitectura Mixture-of-Experts (MoE) con 35 mil millones de parametros nominales y unos 3 mil millones activos por token, segun la nomenclatura A3B del identificador. El repositorio contiene unicamente pesos en formato GGUF partidos en dos ficheros, pensados para ejecutarse con llama.cpp.

La relevancia de esta ficha concreta es practica: es la version exacta que la aplicacion Inferoid instala por defecto en Macs con 24 GB de memoria unificada o mas, con el objetivo de ejecutar chat y toma de notas de forma completamente local, sin enviar datos a la nube. El autor documenta mediciones sobre un Apple M4 de 24 GB (Mac mini) y advierte de que se trata de un build anterior a la incorporacion de las capas de decodificacion especulativa (MTP) que Unsloth anadio despues.

Conviene subrayar que el dato de parametros totales reportado por Hugging Face en safetensors (56.376.690.560) no coincide con los 35B que sugiere el nombre del modelo; la discrepancia no se explica en la informacion disponible y debe tratarse con cautela al planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 segun safetensors en Hugging Face; el nombre del modelo indica 35B (discrepancia no aclarada) |
| Parametros activos | Aproximadamente 3B por token, inferido del sufijo A3B; no confirmado en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Unica: UD-IQ2_M (2 bits, imatrix, Unsloth Dynamic) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 15,1 GB y 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts en el que solo una fraccion reducida de parametros (del orden de 3B) se activa por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano total. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base de Qwen.

Sobre esta cuantizacion, Unsloth aplica cuantizacion dinamica de 2 bits con imatrix (UD-IQ2_M), que asigna distinto numero de bits por tensor segun su sensibilidad. El autor senala una innovacion relevante del ecosistema: Unsloth incorporo posteriormente las capas de decodificacion especulativa (MTP) de Qwen en la primera parte del GGUF, pero esta copia concreta es el build anterior, sin ellas, fijado en la revision `85a5118` de Unsloth (4 de diciembre de 2026). El truco de despliegue clave es mantener la tabla de embeddings por capa (11,5 GB) en memoria de CPU mediante `-ot per_layer_token_embd=CPU`, lo que permite que el resto quepa en 24 GB de memoria unificada.

## Capacidades

- Generacion de texto conversacional y redaccion de notas, segun el caso de uso declarado por el autor.
- Ejecucion local y privada: no requiere conexion a servicios en la nube.
- Compatible con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Aprovechamiento de prompt cache y checkpoints de contexto (`--ctx-checkpoints`, `--checkpoint-min-step`) para respuestas rapidas en conversaciones multi-turno.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Toma de notas de reuniones en local: el autor mide un 57 % de recall y un 82 % de precision extrayendo decisiones en 38 reuniones del corpus AMI sobre un M4 de 24 GB; adecuado para equipos que no pueden enviar audio o transcripciones a la nube.
- Chat privado en escritorio Mac: la aplicacion Inferoid lo selecciona por defecto en equipos de 24 GB o mas, de modo que el usuario obtiene asistencia conversacional sin salida de datos.
- Resumen y seguimiento de conversaciones largas: el uso de checkpoints de contexto y prompt cache permite retomar hilos previos con una latencia de primera palabra de 0,32 s cuando los registros ya estan cacheados.
- Asistencia en investigacion con requisitos de confidencialidad: al ejecutarse integramente en la maquina, encaja en entornos donde el cumplimiento impide usar APIs externas.
- Prototipado de aplicaciones sobre llama.cpp: sirve como modelo de referencia para validar pipelines con `llama-server` y plantillas Jinja antes de escalar a versiones de mayor precision.
- Despliegue en hardware de gama consumer: con 26,6 GB de pesos en disco y el truco de offload de embeddings a CPU, permite probar un MoE de gran tamano total en un solo equipo sin GPU dedicada de gran VRAM.

## Benchmarks y rendimiento

| Metrica | Resultado (Apple M4, 24 GB, llama.cpp b13023) |
|---|---|
| Cabe en memoria | Si, en reposo y durante la inferencia |
| Velocidad de escritura | 31 tokens por segundo |
| Primera palabra en pregunta de seguimiento | 0,32 s (registros ya en prompt cache) |
| Notas de reunion, recall (38 reuniones AMI) | 57 % |
| Notas de reunion, precision (38 reuniones AMI) | 82 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: 24 GB de memoria unificada en Apple Silicon como minimo practico segun el autor; los pesos suman 26,6 GB en disco y la tabla de embeddings por capa (11,5 GB) se mantiene en CPU.
- GPU recomendadas: Apple M4 (24 GB) es el equipo medido; no hay datos para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en Macs con 24 GB o mas; no hay datos para GPUs discretas de consumo.
- Despliegue: llama.cpp b13023 o posterior (`llama-server`), aplicacion Inferoid en macOS; vLLM, TGI u Ollama no estan confirmados.
- Parametros de ejecucion recomendados: `-ot per_layer_token_embd=CPU -ngl 999 -fa on --jinja --ctx-checkpoints 32 --checkpoint-min-step 256`.
- Latencia y throughput medidos: 31 tok/s de generacion y 0,32 s hasta la primera palabra con cache caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ2_M (esta ficha) | 35B nominales / ~3B activos | No disponible | IQ2_M 2 bits | Apache-2.0 | GGUF en HF |
| Qwen4-35B-A3B (base) | 35B nominales / ~3B activos | No disponible | Original (bf16/fp16) | Apache-2.0 | HF |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B nominales / ~3B activos | No disponible | Varias, incluye MTP | Apache-2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la diferencia documentada es que esta copia carece de las capas MTP que Unsloth anadio despues.

## Limitaciones y advertencias

- La cuantizacion de 2 bits degrada la calidad frente al modelo original; el propio autor reporta un recall del 57 % en extraccion de decisiones, lo que implica perder casi la mitad de la informacion relevante en ese caso de uso.
- Discrepancia entre los 35B del nombre y los 56,4B reportados en safetensors: verificar el conteo real antes de dimensionar infraestructura.
- Ausencia de las capas de decodificacion especulativa (MTP) presentes en el repo actual de Unsloth, lo que reduce el throughput potencial frente a builds mas recientes.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion especifica en la informacion disponible.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base por posibles terminos adicionales.
- Sin datos de sesgos, contexto maximo ni comportamiento en tool calling; no apta para produccion critica sin evaluacion propia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Hugging Face: https://huggingface.co/Inferoid/Qwen4-35B-A3B-UD-IQ2_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de Inferoid: https://github.com/inferoid/inferoid
