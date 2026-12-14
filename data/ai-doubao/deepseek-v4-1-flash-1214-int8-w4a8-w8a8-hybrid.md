# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid es una cuantizacion de precision mixta del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario ai-doubao en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales del modelo base de DeepSeek a un formato `compressed-tensors` que combina INT4 e INT8 segun el tipo de capa, disenado para reducir el espacio en memoria y permitir el despliegue en configuraciones de 4 GPU de 96 GB con offloading de tablas Engram a memoria DDR5 del host.

El modelo base, DeepSeek-V4.1-Flash-1214, es una version actualizada de la familia DeepSeek-V4.1-Flash que, segun la model card, aborda limitaciones de versiones anteriores y alcanza un rendimiento global equiparable a modelos open source varias veces mas grandes, aunque por detras de los principales modelos propietarios. La cuantizacion resultante ocupa aproximadamente 503 GB en total: unos 300 GB de pesos residentes en GPU y unos 202 GB de tablas Engram en RAM del host.

La relevancia de esta ficha radica en que documenta una tecnica de cuantizacion hibrida W4A8/W8A8 sobre un modelo de gran tamano, con calibracion basada en SmoothQuant y GPTQ ponderado por Hessiano. No obstante, la evaluacion de precision de la cuantizacion esta pendiente en el momento de la publicacion, por lo que las cifras de degradacion no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (mezcla de expertos) con atencion y modulos Engram; detalles completos del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (expertos enrutados, INT4 simetrico con group_size=128 y activaciones INT8 dinamicas por token) + W8A8 (atencion, expertos compartidos, Engram WKV y MTP, INT8 simetrico por canal con activaciones INT8 dinamicas); BF16/FP32 preservado en embed, head, attn.wo_a, indexer, compressor, gate, normas, vision, aligner y cabezas DSpark; tablas Engram en FP8 + E8M0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `compressed-tensors` (mixed-precision), compatible con vLLM; repo de 125,5 GB (pesos distribuidos, footprint total ~503 GB con tablas Engram en host) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura de mezcla de expertos (MoE) con modulos adicionales de atencion y tablas Engram, segun se deduce de la descripcion de la cuantizacion. La model card de esta cuantizacion no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si hubo RLHF o DPO; esa informacion corresponderia al modelo base original y no se incluye aqui.

La innovacion tecnica de este repositorio es la estrategia de cuantizacion hibrida. Los expertos enrutados se cuantizan a W4A8 con GPTQ y SmoothQuant, mientras que las capas mas sensibles (atencion, expertos compartidos, Engram WKV, MTP) se mantienen en W8A8. Se preservan en BF16/FP32 los componentes criticos para la precision: embeddings, cabeza de salida, proyeccion `attn.wo_a` con einsum diagonal por bloques de 8 grupos, indexer y compressor de atencion, gate de FFN, normas, vision, aligner y cabezas DSpark. Las tablas Engram de las capas 1 y 14 se mantienen sin perdida en FP8 + E8M0 y se alojan en DDR5 del host. La calibracion se realizo con 524.288 tokens (512 x 1024) equilibrados en cuatro dominios: WikiText-103 en ingles, Wikipedia en chino, codigo y matematicas de GSM8K, usando SmoothQuant combinado con GPTQ de MSE recortado y ponderado por Hessiano.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base DeepSeek-V4.1-Flash-1214, aunque la model card no detalla capacidades concretas.
- Codigo y matematicas: el conjunto de calibracion incluye dominios de codigo y GSM8K, lo que sugiere que el modelo base esta orientado a estas tareas.
- Capacidades multimodales: la presencia de modulos `vision.*` y `aligner.*` preservados en BF16 indica soporte de vision, aunque no se detalla su alcance.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la calibracion incluye ingles y chino, pero no se especifica la lista de idiomas soportados.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Cabezas DSpark y modulos MTP: el modelo base incluye componentes MTP (multi-token prediction) y cabezas DSpark preservadas en la cuantizacion, lo que sugiere capacidades de decodificacion especulativa o prediccion multi-token.

## Casos de uso

- Despliegue en infraestructura de 4 GPU de 96 GB: la cuantizacion esta disenada especificamente para 4x H100, 4x H20 o 4x Kunlunxin P800 con offloading de tablas Engram a DDR5, lo que permite servir el modelo en hardware de gama alta pero no en configuraciones mas pequenas.
- Inferencia de alto rendimiento con vLLM: el formato `compressed-tensors` es compatible con vLLM, lo que facilita su integracion en pipelines de servicio con batching continuo y gestion eficiente de memoria.
- Reduccion de costes de inferencia: al cuantizar los expertos enrutados a INT4 y mantener las capas sensibles en INT8, se reduce el footprint de pesos en GPU de aproximadamente 300 GB, permitiendo servir un modelo grande con menos GPUs que su version BF16.
- Experimentacion con cuantizacion de precision mixta: investigadores interesados en evaluar el impacto de W4A8 + W8A8 sobre modelos MoE pueden usar este repositorio como referencia, aunque la tabla de precision esta pendiente.
- Procesamiento de lenguaje natural en ingles y chino: dado que la calibracion cubre ambos idiomas, es adecuado para tareas bilingues, aunque no se garantiza el rendimiento en otros idiomas.
- Tareas de codigo y matematicas: la inclusion de dominios de codigo y GSM8K en la calibracion sugiere un uso previsto en generacion de codigo y resolucion de problemas matematicos, aunque sin benchmarks publicados no se puede confirmar el rendimiento.
- Investigacion en arquitecturas MoE con modulos Engram: el modelo base incorpora tablas Engram y cabezas DSpark, lo que lo hace interesante para estudiar mecanismos de memoria externa y prediccion multi-token.

## Benchmarks y rendimiento

La model card indica que la verificacion de cuantizacion y del modelo completo esta en curso en 4x RTX 5090 y que la tabla se actualizara al completarse. En el momento de la publicacion, todos los valores estan pendientes:

| Metrica | Original | W4A8+W8A8 Hybrid | Comparacion |
|---|---:|---:|---:|
| WikiText-2 PPL (16x1024) | Pendiente | Pendiente | Pendiente |
| Code PPL (8x1024) | Pendiente | Pendiente | Pendiente |
| Chinese PPL (4x1024) | Pendiente | Pendiente | Pendiente |
| Math PPL (4x1024) | Pendiente | Pendiente | Pendiente |
| Overall PPL (32x1024) | Pendiente | Pendiente | Pendiente |
| KL Divergence KL(P_orig || P_quant) | 0.00000 | Pendiente | Pendiente |
| Top-1 Token Agreement | 100,00% | Pendiente | Pendiente |
| Top-5 Token Overlap | 100,00% | Pendiente | Pendiente |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 300 GB de pesos residentes en GPU, mas unos 202 GB de tablas Engram en RAM del host (DDR5).
- GPUs recomendadas: 4x H100 de 96 GB, 4x H20 de 96 GB o 4x Kunlunxin P800 de 96 GB, segun la model card.
- Cabe en consumer GPU: no. El modelo requiere al menos 4 GPUs de 96 GB; la verificacion en 4x RTX 5090 esta en curso pero no se confirma que sea una configuracion de produccion.
- Opciones de despliegue: vLLM (formato `compressed-tensors`), con offloading de tablas Engram a memoria del host.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos similares, ya que no se han publicado parametros totales, activos, contexto ni benchmarks del modelo base ni de la cuantizacion. La model card menciona que el modelo base alcanza un rendimiento equiparable a modelos open source varias veces mas grandes, pero sin cifras concretas no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid | no disponible | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La evaluacion de precision de la cuantizacion esta pendiente: no hay datos de perplejidad, divergencia KL ni acuerdo de tokens, por lo que se desconoce la degradacion real frente al modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la publicacion, lo que indica que no ha sido validado por la comunidad.
- El autor es un usuario individual (ai-doubao), no el equipo oficial de DeepSeek; la cuantizacion no esta respaldada por el desarrollador del modelo base.
- El despliegue requiere hardware especifico de 4 GPU de 96 GB con offloading a DDR5; no es viable en configuraciones consumer convencionales.
- La licencia MIT se aplica a esta cuantizacion, pero deben verificarse las condiciones de la licencia del modelo base DeepSeek-V4.1-Flash-1214 para uso comercial.
- No se especifican los idiomas soportados ni las capacidades exactas del modelo base en esta model card.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan del modelo base.
- La tabla de benchmarks en la model card usa emojis y marcas de "pendiente"; no debe interpretarse como resultados validados.
- El uso de tablas Engram en memoria del host anade latencia potencial dependiendo del ancho de banda DDR5 disponible.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version anterior del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Version anterior adicional: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oficial de DeepSeek (logo y recursos): https://github.com/deepseek-ai/DeepSeek-V2
