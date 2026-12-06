# dkjfs/Qwen3.8-27B-pi-adapted-bf16-w4g128

## Resumen

Qwen3.8-27B-pi-adapted-bf16-w4g128 es un checkpoint cuantizado de tipo W4A16 (pesos en int4 con grupos de 128, activaciones en int8) generado por el usuario dkjfs a partir de prithivMLmods/Qwen3.8-27B-pi-adapted-bf16, que a su vez deriva de Qwen/Qwen3.8-27B pasando por una adaptacion intermedia de harness-hub. El modelo conserva la naturaleza multimodal del original (pipeline image-text-to-text) y esta empaquetado especificamente para ejecutarse con el stack HyperQwen, que incluye una version parcheada de vLLM 0.33.0 y decodificacion especulativa mediante MTP (multi-token prediction).

La relevancia de este checkpoint es practica: elimina los pasos de preparacion manual (`prepare/`) que normalmente requiere HyperQwen, ya que incluye `lm_head`, `embed_tokens` y las cabezas MTP en int8, ademas de los tensores de vocabulario del drafter. El autor reporta que ha sido servido en vivo sobre una RTX 3090 con prompts de texto, codigo e imagen, aunque solo con comprobaciones de humo y sin benchmarks publicados.

El dato de parametros es llamativo: pese a la nomenclatura "27B", los safetensors declaran 6.260.690.960 parametros totales, lo que sugiere que el nombre hace referencia a la familia o al modelo base sin cuantizar y no al conteo real de pesos almacenados. El repositorio ocupa 16,8 GB y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) de la familia Qwen3.5/Qwen3.8, con cabezas MTP para decodificacion especulativa |
| Parametros totales | 6.260.690.960 (segun safetensors); la nomenclatura "27B" no coincide con este conteo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos int4, activaciones int8), grupos de 128; lm_head, embed_tokens y MTP en int8; formato compressed-tensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con compressed-tensors y vLLM parcheado) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.8 con capacidad de procesar imagen y texto, orientado a tareas image-text-to-text. Incluye modulo MTP (multi-token prediction), que actua como mecanismo de decodificacion especulativa para acelerar la generacion, y tensores de vocabulario del drafter para el modo `SPEC=dflash2` (aunque el drafter en si no viene incluido en el repositorio). La cuantizacion se realizo con compressed-tensors en esquema W4A16 con grupo de 128, manteniendo en int8 las capas mas sensibles (`lm_head`, `embed_tokens` y las cabezas MTP) para preservar calidad en la salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La model card no documenta el proceso de entrenamiento del modelo base Qwen3.8-27B ni de la adaptacion intermedia `pi-adapted`; solo se describe la cadena de linaje y el proceso de cuantizacion. Tampoco se detalla si la adaptacion `pi` introduce cambios de comportamiento mas alla del empaquetado para HyperQwen.

## Capacidades

- Generacion de texto conversacional en ingles.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Generacion de codigo, segun las pruebas de humo reportadas por el autor.
- Decodificacion especulativa mediante MTP para reducir latencia.
- Compatibilidad con el stack vLLM 0.33.0 parcheado de HyperQwen.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion.

## Casos de uso

- Asistente conversacional en ingles sobre GPU de consumo: el checkpoint cabe en una RTX 3090 (24 GB) y permite servir un modelo multimodal de forma local para prototipos y demos, tal como reporta el autor.
- Analisis de imagenes con descripcion textual: al ser image-text-to-text, se puede usar para generar descripciones, responder preguntas sobre capturas o extraer informacion de imagenes en pipelines internos.
- Generacion de codigo en entornos de desarrollo local: el autor verifico respuestas a prompts de codigo; encaja en flujos donde se quiere un asistente de programacion sin depender de APIs externas.
- Evaluacion de tecnicas de decodificacion especulativa: util como banco de pruebas para comparar MTP frente a decodificacion estandar en vLLM parcheado.
- Despliegue en hardware limitado: la cuantizacion W4A16 con grupo de 128 reduce la huella de memoria, lo que permite servir el modelo en una sola GPU consumer.
- Investigacion sobre cuantizacion: sirve para estudiar el impacto de W4A16 con `lm_head` y embeddings en int8 sobre la calidad de salida en modelos multimodales.
- Pruebas de integracion con HyperQwen: al no requerir pasos `prepare/`, es un punto de partida rapido para validar el stack en nuevas maquinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se realizaron comprobaciones de humo (texto, codigo e imagen) sobre una RTX 3090 con el stack vLLM 0.33.0 parcheado, sin mediciones formales de MMLU, HumanEval, GSM8K ni latencia/throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 16,8 GB; con overhead de KV cache y activaciones, se recomienda al menos 20-24 GB de VRAM.
- GPU recomendadas: RTX 3090 (validada por el autor), RTX 4090, A100, H100.
- Cabe en GPU consumer: si, al menos en RTX 3090 de 24 GB segun la model card.
- Opciones de despliegue: vLLM 0.33.0 parcheado del repositorio HyperQwen; el autor advierte que la carga generica con Transformers no es el objetivo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-bf16-w4g128 (este) | 6,26B declarados | no disponible | Apache-2.0 | Hugging Face, requiere HyperQwen | Cuantizado W4A16, MTP, multimodal |
| prithivMLmods/Qwen3.8-27B-pi-adapted-bf16 (base) | no disponible | no disponible | Apache-2.0 | Hugging Face | Version bf16 sin cuantizar del mismo linaje |
| Qwen/Qwen3.8-27B (original) | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo base de la familia |

No se dispone de datos de rendimiento comparativo entre estas variantes; la comparativa se limita a linaje, licencia y formato de pesos.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no se garantiza calidad en castellano ni otros idiomas.
- No hay benchmarks publicados; el rendimiento real y la degradacion por cuantizacion no estan medidos.
- Requiere el stack vLLM 0.33.0 parcheado de HyperQwen; la carga con Transformers generico no esta soportada.
- El drafter para `SPEC=dflash2` no esta incluido y debe descargarse por separado.
- Checkpoint creado por la comunidad, no afiliado a syv-ai; sin garantias de mantenimiento.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El conteo de parametros (6,26B) no coincide con la denominacion "27B", lo que puede inducir a error al planificar recursos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos del linaje (Qwen, harness-hub, prithivMLmods).

## Enlaces

- Hugging Face: https://huggingface.co/dkjfs/Qwen3.8-27B-pi-adapted-bf16-w4g128
- Modelo base inmediato: https://huggingface.co/prithivMLmods/Qwen3.8-27B-pi-adapted-bf16
- Adaptacion intermedia: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio HyperQwen: https://github.com/syv-ai/HyperQwen
