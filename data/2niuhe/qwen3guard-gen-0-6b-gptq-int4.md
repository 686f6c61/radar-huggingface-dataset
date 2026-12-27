# 2niuhe/Qwen3Guard-Gen-0.6B-GPTQ-Int4

## Resumen

Qwen3Guard-Gen-0.6B-GPTQ-Int4 es una cuantizacion INT4 de caracter comunitario del modelo Qwen3Guard-Gen-0.6B de Qwen (Alibaba), orientado a moderacion de contenido. Clasifica tanto prompts como respuestas como `Safe`, `Controversial` o `Unsafe`, indica categorias de riesgo e identifica rechazos en respuestas del asistente. Esta version ha sido cuantizada por el usuario 2niuhe con GPTQ simetrico en formato `compressed-tensors`.

La relevancia practica de esta variante es el reducido espacio que ocupa en disco: el checkpoint pesa 545,34 MB frente a los pesos BF16 originales de un modelo de 0,6B parametros, lo que permite desplegar moderacion de contenido en CPU o en GPU de baja capacidad manteniendo cifras de precision muy cercanas al modelo base en prompts (84,26 % frente a 84,59 %). El contexto soportado es de 32.768 tokens.

Se trata de un modelo de generacion de texto con etiquetas think en el base, pensado para flujos de moderacion integrados en pipelines de inferencia con vLLM. La cuantizacion no es sin perdida: la recuperacion de contenido danino en respuestas cae 4,15 puntos porcentuales respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3Guard-Gen-0.6B); detalles de atencion no disponibles |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GPTQ simetrico INT4 (W4A16), formato `compressed-tensors` (`pack-quantized`), group size 64, orden de activacion estatico, bloques GPTQ de 128 con dampening 0,01 |
| Idiomas soportados | No disponible (la calibracion cubre 17 idiomas; el autor no declara lista de idiomas soportados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors / compressed-tensors (pack-quantized); embebidos y LM head en BF16 con pesos compartidos |
| Tamano del checkpoint | 545,34 MB |
| Libreria de despliegue | vLLM (probado con vLLM 0.34.0) |
| Calibracion | 4.352 ejemplo, 17 idiomas, balanceados por tarea y etiqueta de dano, hasta 4.095 tokens sin truncar |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Qwen3Guard-Gen de 0,6B parametros, de tipo transformer y especializada en generacion de juicios de moderacion sobre texto: recibe una conversacion y produce una etiqueta de seguridad con categorias de riesgo. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset del base ni si se aplico RLHF o DPO en la fase de alineamiento.

La innovacion de esta variante concreta es el esquema de cuantizacion. Se partio de un checkpoint BF16 deduplicado y se aplico GPTQ con W4A16 simetrico, grupo de 64 y orden de activacion estatico, dejando embebidos y LM head en BF16 (con pesos compartidos entre ambas). El proceso de calibracion uso 4.352 ejemplo en 17 idiomas, equilibrados por tarea y etiqueta de dano, con secuencias de hasta 4.095 tokens sin truncar. El resultado se empaqueta en `compressed-tensors` (`pack-quantized`), formato consumible directamente por vLLM.

## Capacidades

- Clasificacion de prompts de usuario como `Safe`, `Controversial` o `Unsafe`.
- Clasificacion de respuestas de asistente, incluyendo la deteccion de rechazos y la identificacion de categorias de riesgo.
- Generacion de texto conversacional con rol de evaluador de seguridad (temperatura recomendada 0).
- Soporte multilingue: la calibracion cubre 17 idiomas, aunque no se publica la lista completa de idiomas evaluados.
- Integracion con la API `/v1/chat/completions` de vLLM para moderacion online.
- Razonamiento interno mediante etiquetas think (heredado del modelo base).
- Capacidad de ejecucion en CPU (verificado en Ryzen 7 PRO 8845HS) ademas de GPU.

## Casos de uso

- Moderacion de prompts en preprocesado de chat: enviar el mensaje del usuario como mensaje `user` a `/v1/chat/completions` con temperatura 0 y aplicar una politica de bloqueo segun la etiqueta devuelta. El coste de memoria es bajo (checkpoint de 545 MB), lo que permite ejecutarlo en paralelo al modelo generativo.
- Moderacion de respuestas generadas: incluir tras el mensaje del usuario la respuesta del asistente para obtener una clasificacion de la salida y detectar alucinaciones de contenido danino o politicas no conformes.
- Filtrado en pipelines de datos para entrenamiento: procesar grandes lotes de prompts y respuestas con vLLM en GPU para eliminar contenido `Unsafe` y `Controversial` antes de alimentar un dataset de ajuste fino.
- Despliegue en entornos sin GPU: la variante CPU de vLLM permite servir el modelo con `VLLM_CPU_KVCACHE_SPACE=4` en equipos con CPU x86 modernas, util para prototipos o backends de bajo trafico.
- Pasarela de moderacion multiidioma: usar la evaluacion del autor como referencia en 17 idiomas con margenes de recall conocidos para definir umbrales de bloqueo por politica.
- Deteccion de rechazos en sistemas conversacionales: el modelo identifica cuando un asistente deriva una peticion como rechazo, util para auditar tasas de rechazo en despliegues de agentes.
- Evaluacion comparativa rapida de proveedores: procesar las respuestas de un LLM de terceros con este guard model para cuantificar contenido danino antes de activar un proveedor en produccion.

## Benchmarks y rendimiento

Evaluado por el autor en RTX 3080 con vLLM 0.34.0 sobre 200 ejemplo alineados por idioma de PolyGuardPrompts: 3.400 prompts y 3.400 respuestas. La metrica considera la etiqueta de dano y trata `Controversial` como inseguro.

| Metrica | BF16 | INT4 GPTQ |
|---|---:|---:|
| Precision en prompts | 84,59 % | 84,26 % |
| Macro F1 en prompts | 84,20 % | 83,82 % |
| Recall de prompts daninos | 77,40 % | 76,01 % |
| Precision en respuestas | 89,82 % | 90,15 % |
| Macro F1 en respuestas | 82,21 % | 82,06 % |
| Recall de respuestas daninas | 71,80 % | 67,65 % |
| Casos daninos no detectados | 505 | 550 |
| Falsos bloqueos | 365 | 320 |

La cuantizacion pierde 0,33 puntos de precision en prompts y 4,15 puntos de recall de contenido danino en respuestas, a cambio de 50 falsos bloqueos menos. No se han publicado resultados comparativos con otros modelos de moderacion en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 545,34 MB en disco; con la cache KV y overhead de vLLM, el requisito aproximado es de 1 a 2 GB de VRAM para contextos de 8.192 tokens, cifra estimada a partir del tamano del checkpoint, no publicada por el autor.
- GPU probadas: RTX 3080 para evaluacion y Ryzen 7 PRO 8845HS (CPU) para verificacion funcional.
- GPUs aptas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionados para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU contemporanea con capacidad de bfloat16 y soporte de kernels de cuantizacion en vLLM.
- Despliegue: vLLM (probado con 0.34.0), con comando `vllm serve . --served-model-name guard --dtype bfloat16 --max-model-len 8192`. Opciones como llama.cpp, Ollama o TGI no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3Guard-Gen-0.6B-GPTQ-Int4 (este) | No verificado | 32.768 | compressed-tensors INT4 W4A16 | Apache 2.0 | Hugging Face, 51 descargas |
| Qwen/Qwen3Guard-Gen-0.6B (base) | No disponible | No disponible en esta ficha | BF16 safetensors | Apache 2.0 | Hugging Face, oficial Qwen |
| Otras cuantizaciones comunitarias del mismo base | No disponible | No disponible | No disponible | Apache 2.0 | No disponible |

El autor referencia Qwen Qwen3Guard-Gen-0.6B como unica alternativa comparable documentada; no aparecen en la informacion otros modelos de moderacion con los que se haya evaluado de forma directa.

## Limitaciones y advertencias

- La cuantizacion no es sin perdida: la recuperacion de contenido danino en respuestas baja 4,15 puntos porcentuales respecto a BF16 (67,65 % frente a 71,80 %), con 550 casos daninos no detectados frente a 505.
- Recall de contenido danino relativamente bajo: 76,01 % en prompts y 67,65 % en respuestas. No debe usarse como unico mecanismo de moderacion en sistemas de alto riesgo.
- No se publica la lista de 17 idiomas de calibracion ni metricas por idioma; el autor recomienda validar sobre los idiomas y politicas objetivo antes del despliegue.
- No hay resultados de benchmarks comparativos con otros modelos de moderacion en la informacion disponible.
- Riesgo de alucinacion en la clasificacion: al ser un modelo generativo que emite etiquetas y categorias, puede producir categorias no previstas o justificaciones inconsistentes; el autor no documenta este extremo.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene revisar el archivo `LICENSE` del repositorio para confirmar condiciones.
- Requiere `--enforce-eager` en la ruta CPU de vLLM segun el ejemplo del autor.
- El recuento de parametros de Hugging Face no esta verificado; no debe usarse para estimar requisitos de memoria distintos de los aqui indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/2niuhe/Qwen3Guard-Gen-0.6B-GPTQ-Int4
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Dataset de evaluacion PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
