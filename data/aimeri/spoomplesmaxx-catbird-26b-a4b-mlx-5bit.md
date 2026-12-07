# aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit

## Resumen

spoomplesmaxx-catbird-26B-A4B-mlx-5bit es una cuantizacion en 5 bits para MLX del modelo spoomplesmaxx-catbird-26B-A4B, un ajuste fino orientado a roleplay y escritura creativa construido sobre la arquitectura Gemma 4 26B-A4B. El autor, aimeri, publica esta version especificamente optimizada para Apple Silicon, con un peso de 17,4 GB que la hace viable en Macs de 32 GB de memoria unificada. El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 128 expertos y aproximadamente 4.000 millones de parametros activos por token, sobre un total de 25.233.053.440 parametros.

El modelo resuelve el problema de ejecutar un modelo de 26B en hardware de consumo Apple sin recurrir a la nube, manteniendo una fidelidad alta respecto al checkpoint bf16 original. La cuantizacion 5-bit con grupo de tamano 64 y router MoE a 8 bits alcanza una divergencia KL media de 0,0262 frente a la carga bf16, con un 94,4% de coincidencia en el token superior. Es relevante ahora porque demuestra que las tecnicas de cuantizacion de MLX permiten desplegar modelos MoE de gran tamano en portatiles y equipos de sobremesa con chip Apple, sin el deterioro severo que sufren las cuantizaciones 4-bit en esta arquitectura.

La model card es explicita sobre el proposito: roleplay y escritura creativa para adultos, con instrucciones de muestreo concretas (temperatura 1,0, top_k 64, top_p 0,95) y advertencias sobre el comportamiento del modelo. Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B), 128 expertos |
| Parametros totales | 25.233.053.440 (~25,2B) |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit affine, grupo de 64, 5,50 bits por peso; router MoE a 8 bits |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 26B-A4B, es decir, un transformer con mezcla de expertos de 128 expertos y aproximadamente 4.000 millones de parametros activos por token. Esta version concreta es una cuantizacion, no un reentrenamiento: se convirtio con mlx-lm 0.32.2 aplicando cuantizacion affine de 5 bits con grupo de tamano 64 (5,50 bits por peso) y manteniendo el router MoE a 8 bits, que es el valor por defecto de mlx-lm para Gemma 4. El resultado ocupa 17,4 GB.

La model card no detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO; esa informacion corresponde al modelo original y no se reproduce aqui. La innovacion tecnica destacable de esta publicacion es la evaluacion de calidad de la cuantizacion: se reporta divergencia KL contra la carga bf16 del mismo checkpoint (media 0,0262, mediana 0,0091, p99 0,207) sobre 29 fragmentos de 4.096 tokens de texto de validacion retenido, con un 94,4% de coincidencia en el token superior. Para comparar, Q5_K_M obtiene 0,0165, i1-IQ4_XS 0,0307 y la version 6-bit de MLX 0,0100. El autor descarta explicitamente una cuantizacion 4-bit plana (14,2 GB, KLD 0,106) por perdida de coherencia y bucles en la generacion.

## Capacidades

- Generacion de texto conversacional y narrativo, con enfasis en roleplay y escritura creativa.
- Mantenimiento de personaje por diseno, segun la model card.
- Generacion multi-turno mediante plantilla ChatML embebida en `tokenizer_config.json` y `chat_template.jinja`.
- Parada correcta en los tokens `<|im_end|>`, `<turn|>` y `<eos>`, gestionados desde `generation_config.json`.
- Soporte de inferencia en Apple Silicon mediante mlx-lm (chat y servidor).
- Capacidad de vision: no disponible en esta version (mlx-lm elimina la torre de vision; el modelo es solo texto).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Roleplay conversacional local: el modelo esta ajustado para mantener personaje y sostener escenas largas; con el sampler recomendado (temperatura 1,0, top_k 64, top_p 0,95) y hasta 1024 tokens por respuesta, encaja en una Mac de 32 GB sin conexion a internet.
- Escritura creativa asistida: generacion de narrativa y dialogos con contexto ChatML, adecuada para autores que quieran un asistente privado en local sin enviar texto a servicios externos.
- Prototipado de aplicaciones de chat en Apple Silicon: `mlx_lm.server` expone una API compatible con el flujo de mlx-lm, util para integrar el modelo en una app de escritorio o un backend local durante desarrollo.
- Evaluacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible de cuantizacion 5-bit con router a 8 bits, con metricas de KLD publicadas, para investigadores que comparen estrategias de compresion en arquitecturas MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en el dispositivo, es apto para flujos donde el texto no puede salir del equipo, como borradores creativos sensibles o contenido para adultos.
- Base para ajustes finos ligeros: al estar en formato MLX y safetensors con licencia Apache 2.0, puede servir de punto de partida para LoRAs o adaptaciones sobre Apple Silicon, aunque requiere verificar compatibilidad con mlx-lm 0.32.2 o superior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de cuantizacion:

| Metrica | Este modelo (5-bit) | 6-bit MLX | Q5_K_M (GGUF) | i1-IQ4_XS (GGUF) |
|---|---|---|---|---|
| KLD media vs bf16 | 0,0262 | 0,0100 | 0,0165 | 0,0307 |
| KLD mediana | 0,0091 | no disponible | no disponible | no disponible |
| KLD p99 | 0,207 | no disponible | no disponible | no disponible |
| Coincidencia top token | 94,4% | no disponible | no disponible | no disponible |

Prueba de comportamiento sobre 24 respuestas con el sampler recomendado: 21 terminaron en `<|im_end|>` y 2 en `<turn|>`; una escena larga seguia generando al alcanzar el limite de 700 tokens; no aparecieron tokens especiales ni `<unusedN>` dentro de las respuestas.

## Requisitos de hardware

- VRAM/memoria estimada: 17,4 GB de pesos; en Mac de 32 GB queda margen para contexto, ya que macOS permite cablear a la GPU aproximadamente dos tercios de la RAM en equipos pequenos y tres cuartos en los grandes.
- No cabe en una Mac de 24 GB: el autor recomienda en ese caso el GGUF i1-IQ4_XS (13,9 GB, KLD 0,031) en LM Studio o llama.cpp.
- GPU recomendadas: Apple Silicon con 32 GB de memoria unificada o mas (serie M con esa configuracion). No se mencionan GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en Macs de 32 GB; no en Macs de 24 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.chat` y `mlx_lm.server`), version 0.32.2 o superior; para equipos de 24 GB, llama.cpp o LM Studio con el GGUF i1-IQ4_XS.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KLD vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| spoomplesmaxx-catbird-26B-A4B-mlx-5bit | 25,2B totales / ~4B activos | no disponible | 5-bit MLX | 0,0262 | Apache 2.0 | Hugging Face (MLX) |
| spoomplesmaxx-catbird-26B-A4B-mlx-6bit | 25,2B totales / ~4B activos | no disponible | 6-bit MLX | 0,0100 | Apache 2.0 | Hugging Face (MLX) |
| spoomplesmaxx-catbird-26B-A4B-i1-GGUF (i1-IQ4_XS) | 25,2B totales / ~4B activos | no disponible | 4-bit GGUF | 0,0307 | Apache 2.0 | Hugging Face (GGUF) |
| spoomplesmaxx-catbird-26B-A4B (bf16) | 25,2B totales / ~4B activos | no disponible | bf16 | referencia | Apache 2.0 | Hugging Face |

No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: la model card indica explicitamente que el modelo es para adultos y que el usuario debe aportar su propia moderacion.
- Modelo solo en ingles; no se declara soporte de otros idiomas.
- Sin torre de vision en esta version: mlx-lm la elimina, por lo que no procesa imagenes.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de texto narrativo, no debe usarse como fuente de hechos sin verificacion.
- Dependencia del sampler: sin pasar temperatura, top_k y top_p, mlx-lm decodifica de forma greedy y corta a 256 o 512 tokens, lo que degrada la calidad percibida. Es imprescindible configurar el sampler (temperatura 1,0, top_k 64, top_p 0,95, sin penalizacion de repeticion).
- Parada incompleta ocasional: aproximadamente 1 de cada 20 respuestas termina en `<turn|>` en lugar de `<|im_end|>`; son respuestas completas, pero requieren que el cliente gestione ese token de parada.
- Compatibilidad de version: convertido con mlx-lm 0.32.2; versiones anteriores pueden no reconocer Gemma 4.
- La cuantizacion 4-bit plana de esta familia presenta perdida de coherencia y bucles; no se recomienda en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el contenido generado para adultos puede estar sujeto a normativa local y a las politicas de la plataforma donde se despliegue.
- Sin datos publicados de benchmarks estandar, latencia ni throughput; la evaluacion de calidad se limita a metricas de cuantizacion y a una prueba de comportamiento de 24 respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-5bit
- Modelo base: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B
- Version 6-bit MLX: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-mlx-6bit
- Version GGUF i1: https://huggingface.co/aimeri/spoomplesmaxx-catbird-26B-A4B-i1-GGUF
