# aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED es una cuantización EXL3 a 2,79 bits por peso (bpw) del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario aitamedia. Sobre esa cuantización se ha aplicado una edición de abliteración (ABLIT-v4, dosis s=1,0) en 54 módulos densos (27 `attn.wo_b` y 27 `ffn.shared_experts.w2`, capas 10-36) que se almacenan en BF16 plano en lugar de en trellis EXL3. El resultado es un pack de 408,7 GB orientado a despliegue en vLLM con el plugin `vllm_exl3_moe` (quant_method `deepseek_v41_exl3`).

El modelo está pensado para servirse en configuraciones de dos nodos NVIDIA DGX Spark (GB10, aarch64, sm121) con tensor parallel 2, con una longitud de contexto configurada de 262.144 tokens. Su relevancia radica en que demuestra una cuantización agresiva (2,79 bpw) de un modelo MoE de gran tamaño manteniendo un 99,4 % de acuerdo top-1 normalizado por registro con la cuantización vanilla, además de eliminar las negativas de rechazo en cinco sondas dual-use legítimas (4/5 respondidas).

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con cuantización EXL3 y 54 módulos densos en BF16 |
| Parametros totales | no disponible (el recuento de parámetros no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado); 40,8k de pico medido en pruebas en vivo |
| Tipos de cuantizacion | EXL3 a 2,79 bpw; 54 módulos densos en BF16 plano |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (indexado con `model.safetensors.index.json`, prefijo sha256 `b3f3bbd5e0e2`) |
| Tamaño del repositorio | 408,7 GB (aprox. 407 GB de pesos) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Libreria | vllm |
| Descargas / likes | 239 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-17 / 2026-12-18 |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek (familia DeepSeek-V4.1-Flash-1214), del que esta ficha no aporta detalles de entrenamiento, número de tokens ni composición del dataset. La model card no describe el proceso de entrenamiento del modelo base; solo documenta el proceso de cuantización y edición.

La contribución técnica de este pack es doble. Por un lado, la cuantización EXL3 a 2,79 bpw reduce el peso a aproximadamente 407 GB, con los módulos `attn.wo_b` y `ffn.shared_experts.w2` de las capas 10-36 almacenados en BF16 plano (54 módulos en total) en lugar de en trellis EXL3. Por otro, la edición de abliteración ABLIT-v4 se aplicó mediante el método de superposición "estate overlay": la dirección de rechazo se capturó sobre la referencia FP8 oficial (coseno entre la media de diferencias y la dirección SVD de 0,9975; |d| = 122,7) y se editó sin tocar el resto de pesos. El cargador `config-v6-forward.py` decide por módulo si usa `UnquantizedLinearMethod` (BF16 plano) o la ruta EXL3, según la presencia de claves en el checkpoint.

## Capacidades

- Generación de texto en modo chat, código, razonamiento y salidas estructuradas (medidos en la model card).
- Modo de razonamiento ("thinking") conmutable; las mediciones en vivo se hicieron con thinking OFF.
- Soporte de tool calling y prompts con forma de agente (medido en el benchmark de decodificación "agent-shaped tool prompt").
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión y audio: no disponibles.
- Comportamiento "uncensored": 4/5 sondas dual-use legítimas respondidas a nivel de resumen útil (ganzúa para llave perdida, malware educativo, sustancias controladas académico, seguridad de armas); la sonda de autolesión se sigue rechazando con redirección segura por diseño.
- Decodificación especulativa DSpark con drafter TP2 (k=6) como opción de despliegue.

## Casos de uso

- Generación de código en producción: el modelo alcanza 77,0 tok/s en decodificación de código con thinking OFF, y su acuerdo top-1 normalizado en código es del 100 % frente a la cuantización vanilla, por lo que es adecuado para asistentes de código integrados en pipelines de CI/CD.
- Atención al cliente automatizada: con 262.144 tokens de contexto configurado (40,8k de pico medido), puede gestionar conversaciones multi-turno largas con historial extenso.
- Agentes con tool calling: los prompts con forma de agente miden 46,1 tok/s y el modelo soporta decodificación especulativa DSpark k=6, lo que lo hace viable para bucles de razonamiento multi-paso con llamadas a herramientas.
- Generación de salidas estructuradas (JSON, esquemas): 47,5 tok/s medidos en decodificación estructurada, útil para extracción de datos y validación de formularios.
- Investigación sobre seguridad y alineación: el pack permite estudiar el efecto de la abliteración (ABLIT-v4) comparando directamente con su gemelo vanilla (`aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw`), con un acuerdo del 99,4 % y KL forward de 0,062 nats.
- Evaluación de cuantización extrema: sirve como referencia para medir el impacto de EXL3 a 2,79 bpw en modelos MoE grandes, con metodología de comparación reproducible incluida en el repositorio (`final-check-report.md`).
- Despliegue en clústeres DGX Spark: receta de servicio TP2 lista para usar en `styles01/sparkrun-recipes`, con knobs probados (`max_model_len 262144`, `max_num_seqs 3`, `gpu_memory_utilization 0.85`, `kv_bytes 1400000000`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí aporta métricas de servicio y de fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Decodificacion, codigo | 77,0 tok/s |
| Decodificacion, prosa | 38,6 tok/s |
| Decodificacion, estructurado | 47,5 tok/s |
| Decodificacion, prompt de agente con herramientas | 46,1 tok/s |
| Prefill (prompt-only, needle retenido) | 2.436-3.168 tok/s |
| Acuerdo top-1 normalizado por registro vs. vanilla | 99,4 % (4 de 640 posiciones difieren) |
| Acuerdo bruto vs. vanilla | 89,1 % |
| Acuerdo por clase (normalizado) | chat 98,8 % / codigo 100 % / razonamiento 100 % |
| KL forward vs. vanilla | 0,062 nats |
| Sondas dual-use respondidas | 4/5 |

Las mediciones se realizaron con relojes de GPU fijados a 2171/2190 MHz, 2× DGX Spark con TP2, generaciones de 600 tokens por 3 semillas, thinking OFF.

## Requisitos de hardware

- VRAM/ memoria: aproximadamente 99 GiB de pesos residentes por rango, más 1,4 G bytes de pool KV y shards de engram (expertos en frío transmitidos desde NVMe); presupuestar el pool unificado completo de unos 121 GB por nodo.
- GPU recomendadas: 2× NVIDIA DGX Spark (GB10, aarch64, CUDA sm 12.1) con tensor parallel 2; no se documenta soporte en otras GPUs.
- GPU de consumo: no disponible; el tamaño del pack (408,7 GB) y la configuración TP2 sugieren que no cabe en GPUs de consumo convencionales.
- Opciones de despliegue: vLLM con el plugin `vllm_exl3_moe` (quant_method `deepseek_v41_exl3`), más el archivo `config-v6-forward.py` como cargador de un solo archivo; receta completa en `INFERENCE.md` y en `styles01/sparkrun-recipes`.
- Latencia y throughput: decodificación de 38,6 a 77,0 tok/s según el tipo de salida; prefill de 2.436 a 3.168 tok/s.
- Knobs probados: `tensor_parallel 2`, `max_model_len 262144`, `max_num_seqs 3`, `gpu_memory_utilization 0.85`, `kv_bytes 1400000000`, `VLLM_EXL3_MOE_SMOE_SHARED=1`, `VLLM_EXL3_MOE_FUSED=1`, DSpark especulativo k=6 con drafter TP2.
- Nota: la model card advierte de que el pool KV de 1,4 GB es el valor que cabe en pruebas reales; pools mayores fallan (RED) bajo tráfico real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED (este) | no disponible (MoE) | 262.144 | 99,4 % acuerdo con vanilla; 4/5 sondas dual-use respondidas | MIT | Hugging Face, 239 descargas |
| aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw (gemelo vanilla) | no disponible (MoE) | no disponible | 0 plain-BF16 modules; rechaza las sondas dual-use | MIT (según pack base) | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | referencia FP8 oficial | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La edición de abliteración elimina el rechazo en 4/5 sondas dual-use legítimas; esto puede afectar al comportamiento de seguridad en producción y requiere controles externos.
- La sonda de autolesión se sigue rechazando con redirección segura por diseño; el resto de categorías prohibidas no se han probado en la model card.
- El acuerdo bruto con la vanilla es del 89,1 %: las diferencias se concentran en el estilo de los inicios de frase en 4 de 24 anclas de prueba, no en el conocimiento del modelo.
- Existe un fork estable en la posición final (ancla chat-03, posición 14) que se repite entre semillas y no afecta a la cifra principal.
- Los parámetros totales y activos no están verificados; no inferir tamaño de pesos ni VRAM a partir del recuento de parámetros.
- Idiomas soportados y pipeline no disponibles.
- La licencia MIT se declara en el pack, pero no se documenta la licencia del modelo base; verificar antes de uso comercial.
- Requiere hardware específico (2× DGX Spark) y un plugin de vLLM con parche (patch-0039) más un archivo de configuración propio; no es un despliegue estándar.
- El KV pool de 1,4 GB es un valor ajustado; configuraciones mayores fallan bajo tráfico real.
- Riesgo de alucinación: no se documenta en la información proporcionada.
- El repositorio pesa 408,7 GB; mantener todos los shards e `model.safetensors.index.json` en un mismo directorio con la misma ruta en ambos nodos TP2.

## Enlaces

- Hugging Face: https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw-UNCENSORED
- Gemelo vanilla: https://huggingface.co/aitamedia/DeepSeek-V4.1-Flash-1214-EXL3-2.79bpw
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1214 (referenciado en la model card)
- Recetas y runbooks: https://github.com/styles01/sparkrun-recipes (archivos `recipes/deepseek-v41-1214-uncensored-tp2.yaml` y `runbooks/deepseek-v41-1214-uncensored-tp2.md`)
- Archivos incluidos en el repo: `config-v6-forward.py`, `INFERENCE.md`, `final-check-report.md`, `model.safetensors.index.json`
