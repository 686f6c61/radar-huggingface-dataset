# kiki041126/fovis

## Resumen

FOVIS es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen3-VL-8B-Instruct, un modelo multimodal de 8 mil millones de parametros desarrollado por Alibaba Qwen. El adaptador lo publica el usuario kiki041126 en Hugging Face y su interes principal radica en que introduce un mecanismo de atencion dispersa (sparse attention) parametrizable mediante los hiperparametros `fovis_chunk_size` y `fovis_topk`, aplicado sobre la arquitectura Qwen3-VL mediante la funcion `patch_qwen3vl_model`.

El repositorio contiene unicamente los pesos del adaptador (0,4 GB en formato safetensors), no el modelo completo, por lo que su uso requiere descargar el modelo base Qwen3-VL-8B-Instruct y el paquete Python `fovis`, que no parece estar publicado como dependencia estandar y debe estar disponible en el entorno del proyecto FOVIS. La tarea declarada es image-text-to-text, es decir, generacion de texto condicionada por imagenes.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay model card extendida, no se detallan datos de entrenamiento, no se declaran idiomas ni licencia, y el numero de descargas es de solo 7. Se trata, por tanto, de un experimento de investigacion mas que de un modelo listo para produccion, y esta ficha refleja esa naturaleza indicando explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con adaptador LoRA y atencion dispersa FOVIS |
| Parametros totales | 8 mil millones (modelo base Qwen3-VL-8B-Instruct); el adaptador LoRA ocupa 0,4 GB en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-VL-8B-Instruct, sin confirmar en esta ficha) |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en safetensors; el modelo base admite las cuantizaciones habituales de Qwen3-VL, no confirmadas aqui) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagenes y texto. La innovacion declarada por el autor es la integracion de un mecanismo de atencion dispersa denominado FOVIS, que se activa parcheando el modelo base con `patch_qwen3vl_model` y registrando una configuracion `FOVISConfig` con dos parametros: `fovis_chunk_size=512` y `fovis_topk=3`. Esto sugiere una atencion por bloques (chunks) en la que cada posicion atiende a un subconjunto reducido de bloques (top-k), lo que en principio reduce el coste computacional de la atencion en secuencias largas, aunque no se publican mediciones que lo confirmen.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset SFT, ni si se aplicaron tecnicas de RLHF o DPO adicionales. El autor solo indica que es un adaptador SFT. Tampoco se documenta el proceso de generacion de datos ni la metodologia de evaluacion del efecto de la atencion dispersa frente a la atencion densa del modelo base.

## Capacidades

- Generacion de texto condicionada por imagenes (image-text-to-text), heredada del modelo base Qwen3-VL-8B-Instruct.
- Razonamiento multimodal y respuesta a preguntas sobre imagenes, en la medida en que el adaptador preserve las capacidades del base.
- Atencion dispersa configurable mediante `fovis_chunk_size` y `fovis_topk`, orientada a eficiencia en contextos largos.
- Soporte de tool calling y function calling: no confirmado para el adaptador; el modelo base Qwen3-VL-Instruct lo soporta, pero el ajuste LoRA puede alterarlo.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para el adaptador.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio adicionales: no documentados para el adaptador.

## Casos de uso

- Investigacion sobre atencion dispersa: el adaptador sirve como banco de pruebas para medir el impacto de `fovis_topk` y `fovis_chunk_size` en calidad y coste computacional frente a la atencion densa del Qwen3-VL base.
- Prototipado de asistentes visuales en laboratorio: permite experimentar con descripcion de imagenes y VQA sobre el modelo base sin reentrenar desde cero, gracias a que el adaptador pesa solo 0,4 GB.
- Evaluacion comparativa de adaptadores LoRA multimodales: util para estudiar como un ajuste SFT con atencion dispersa afecta a tareas de image-text-to-text en benchmarks controlados.
- Docencia y formacion: ejemplo practico de integracion de PEFT con `merge_and_unload` y parcheo de un modelo multimodal para explicar tecnicas de eficiencia en atencion.
- Experimentos de eficiencia en GPU consumer: al partir de un modelo de 8B en bfloat16, es viable en GPUs de 24 GB o mas con cuantizacion, lo que facilita pruebas academicas.
- Base para futuros ajustes: el adaptador puede servir como punto de partida para SFT adicional sobre dominios concretos, siempre que se respete la licencia del modelo base (no confirmada para el adaptador).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8B en bfloat16 requiere aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria 9-10 GB y en 4 bits unos 5-6 GB, estimaciones orientativas no confirmadas por el autor.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en bfloat16 con secuencias largas; RTX 4090 (24 GB) es suficiente para bfloat16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizacion agresiva, en GPUs de 12-16 GB.
- Opciones de despliegue: el flujo documentado usa `transformers` con `flash_attention_2`, `peft` y el paquete `fovis`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y la dependencia del parcheo `fovis` probablemente impide usarlos sin adaptaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FOVIS (este adaptador) | 8B (base) + LoRA | no disponible | imagen-texto | no disponible | Hugging Face, 7 descargas |
| Qwen3-VL-8B-Instruct | 8B | no disponible en esta ficha | imagen-texto | la del modelo base Qwen | Hugging Face, ampliamente usado |
| Otros adaptadores LoRA sobre Qwen3-VL | 8B (base) | depende del base | imagen-texto | variable | Hugging Face |

No se dispone de datos de rendimiento del adaptador que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Informacion muy escasa: no hay model card extendida, ni datos de entrenamiento, ni evaluacion publicada.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del adaptador debe ser compatible con la del modelo base Qwen3-VL-8B-Instruct.
- Dependencia del paquete `fovis`: el codigo de ejemplo importa `fovis`, que no parece estar publicado en PyPI; sin el, el adaptador no funciona tal cual.
- Riesgo de alucinacion: inherente a los modelos multimodales de 8B, agravado por la falta de evaluacion del adaptador.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset SFT, que se desconoce.
- Idiomas: no declarados; el comportamiento multilingue del adaptador no esta verificado.
- La atencion dispersa puede degradar la calidad si `fovis_topk` es demasiado bajo; no hay guia publicada sobre valores optimos.
- Numero de descargas muy bajo (7) y un solo like: no hay evidencia de uso en produccion ni validacion por la comunidad.
- Fecha de creacion y actualizacion poco habituales (2026), lo que puede indicar metadatos inconsistentes.

## Enlaces

- Hugging Face: https://huggingface.co/kiki041126/fovis
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del proyecto FOVIS.
