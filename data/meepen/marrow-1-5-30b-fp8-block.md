# meepen/Marrow-1.5-30B-FP8-block

## Resumen

Marrow-1.5-30B-FP8-block es una versión cuantizada en FP8 de meepen/Marrow-1.5-30B, un modelo multimodal de tipo image-text-to-text con arquitectura "muse_glimmer" orientado a roleplay, escritura creativa y conversación. Lo publica el usuario meepen y la cuantización se ha generado con la herramienta llm-compressor en formato compressed-tensors, con bloques de pesos de 128x128 y activaciones FP8 dinámicas con grupo de 128. El modelo cuenta con aproximadamente 29.776 millones de parámetros y se distribuye bajo licencia Apache 2.0.

La relevancia de esta variante reside en su reducción de huella de memoria y su compatibilidad nativa con vLLM tanto en AMD ROCm (RDNA4, MI300+) como en NVIDIA (Ada, Hopper, Blackwell), lo que permite desplegar un modelo multimodal de 30B en configuraciones con tensor parallelism de 2 GPUs y caché KV en FP8. El modelo base soporta seis idiomas (inglés, francés, italiano, japonés, coreano y ruso) y dispone de un modo de razonamiento nativo ("Muse-Glimmer thinking") con parsers de razonamiento y tool calling incluidos en vLLM.

La cuantización afecta únicamente a las capas Linear del modelo de lenguaje (q/k/v/o/gate_proj y mlp.gate/up/down_proj); el vision tower, los embeddings, las normas y lm_head se mantienen en BF16, lo que preserva la calidad de la torre de visión y de la cabeza de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | muse_glimmer (multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | 29.776.626.688 (~29.8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 W8A8 block-quantized (bloques de pesos 128x128, activaciones FP8 dinámicas grupo 128, compressed-tensors); vision tower, embeddings, norms y lm_head en BF16 |
| Idiomas soportados | en, fr, it, ja, ko, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 34.4 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como de arquitectura "muse_glimmer" con pipeline image-text-to-text, es decir, un modelo multimodal que combina un modelo de lenguaje con una torre de visión (vision_tower, vision_adapter y vision_projection). No se especifica en la información disponible si la arquitectura es transformer denso, MoE o híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

La variante FP8-block se ha generado con llm-compressor aplicando cuantización W8A8 a todas las capas Linear del modelo de lenguaje, con bloques de pesos de 128x128 y activaciones FP8 dinámicas agrupadas de 128. Los componentes de visión y las capas críticas (embeddings, norms, lm_head) permanecen en BF16. El modelo base meepen/Marrow-1.5-30B es la referencia para benchmarks y metodología según la model card.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imágenes y texto (pipeline image-text-to-text).
- Escritura creativa y roleplay, con ajustes de muestreo recomendados específicos (temperature=0.8, top_p=0.95, min_p=0.05).
- Modo de razonamiento nativo "Muse-Glimmer thinking" (etiquetas think) con parser dedicado en vLLM (`--reasoning-parser muse_glimmer`).
- Tool calling / function calling con parser dedicado (`--tool-call-parser muse_glimmer`) y `--enable-auto-tool-choice`.
- Capacidades multilingües en inglés, francés, italiano, japonés, coreano y ruso.
- Compatibilidad con endpoints y despliegue en vLLM.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está ajustado para sesiones largas de roleplay y escritura creativa, con parámetros de muestreo recomendados y opción de subir repetition_penalty a 1.05-1.08 en sesiones muy largas para evitar repeticiones.
- Asistente conversacional multimodal: al aceptar entrada de imagen y texto, puede atender consultas que combinen una imagen con preguntas en lenguaje natural en los seis idiomas soportados.
- Generación de prosa y contenido creativo en producción: útil para plataformas de ficción interactiva o generación de guiones, con la ventaja de una licencia Apache 2.0 permisiva para uso comercial.
- Agentes con tool calling: el soporte de `--enable-auto-tool-choice` y del parser muse_glimmer permite integrarlo en pipelines de agentes que invocan funciones externas.
- Razonamiento multi-paso con modo thinking: el parser de razonamiento nativo facilita separar el razonamiento interno de la respuesta final en aplicaciones que requieren trazabilidad.
- Despliegue en infraestructura AMD ROCm: es una de las pocas variantes de 30B multimodal con soporte nativo en RDNA4 y MI300+, adecuada para entornos con GPUs AMD.
- Atención multilingüe en mercados europeos y asiáticos: cubre inglés, francés, italiano, japonés, coreano y ruso, lo que permite un único despliegue para varias regiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la del modelo base (meepen/Marrow-1.5-30B) para benchmarks y metodología completos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 34.4 GB en safetensors FP8; con caché KV en FP8 y overhead de activaciones, se recomienda al menos 40-48 GB de VRAM agregada para inferencia.
- GPU recomendadas: NVIDIA Ada (L40S, RTX 6000 Ada), Hopper (H100, H200), Blackwell; AMD RDNA4 y MI300+ con ROCm.
- Configuración de referencia: `--tensor-parallel-size 2` con `--kv-cache-dtype fp8` en vLLM, lo que implica dos GPUs con al menos ~24 GB cada una.
- En consumer GPU: no cabe en una única RTX 4090 (24 GB) en FP8 con contexto amplio; sería necesario tensor parallelism en dos GPUs o cuantización adicional a 4 bits no disponible en este repo.
- Opciones de despliegue: vLLM es el motor soportado explícitamente (con parsers de razonamiento y tool calling); no se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| meepen/Marrow-1.5-30B-FP8-block | ~29.8B | no disponible | apache-2.0 | Hugging Face (vLLM) |
| meepen/Marrow-1.5-30B (base, BF16) | ~29.8B | no disponible | apache-2.0 | Hugging Face |
| Alternativas de 30B multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado benchmarks en la información disponible; el rendimiento real de la variante FP8 frente al base BF16 no está cuantificado.
- La cuantización FP8 puede introducir degradación en tareas sensibles a precisión; el vision tower y lm_head se mantienen en BF16 para mitigarlo, pero no hay mediciones públicas.
- No se especifica la longitud de contexto máxima, lo que dificulta planificar despliegues con ventanas largas.
- No se documentan sesgos conocidos ni tasas de alucinación.
- El modelo está orientado a roleplay y escritura creativa; su comportamiento en tareas técnicas o de código no está validado en la información disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base podría tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card del base.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El soporte de hardware está limitado a vLLM con ROCm o CUDA; no hay confirmación de compatibilidad con otros motores.

## Enlaces

- Hugging Face (variante FP8): https://huggingface.co/meepen/Marrow-1.5-30B-FP8-block
- Modelo base: https://huggingface.co/meepen/Marrow-1.5-30B
