# abliterant/Qwen3.8-27B-RANA-abliterated

## Resumen

Qwen3.8-27B-RANA-abliterated es una versión del modelo visión-lenguaje Qwen3.8-27B (27.781.427.952 parámetros en BF16) a la que se ha eliminado la denominada dirección de rechazo mediante la técnica RANA, desarrollada por el usuario abliterant. El objetivo no es mejorar el rendimiento, sino eliminar el comportamiento de negativa del modelo base para poder investigar, auditar y hacer red-teaming sobre dicho comportamiento.

El modelo conserva la arquitectura, la torre de visión (todos sus 333 tensores son idénticos byte a byte al modelo base) y la cabeza MTP (multi-token prediction) del original, lo que permite seguir usando decodificación especulativa. Los pesos se publican en safetensors BF16 repartidos en 18 fragmentos (55,6 GB), con builds derivados en FP8, GGUF y MLX disponibles en repositorios hermanos.

La relevancia es doble: por un lado, la licencia Apache-2.0 heredada de Qwen facilita su estudio y redistribución; por otro, es un modelo de investigación que no debe desplegarse de cara al público sin una capa de moderación externa, porque sus negativas han sido suprimidas casi por completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) con atención híbrida (atención estándar + linear attention) y cabeza MTP; tag de librería `qwen3_5` |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones declaradas en la configuración; la evaluación registrada usó un límite de servicio de 20.480 tokens |
| Tipos de cuantizacion | BF16 (repo principal); FP8 block e4m3 (30,9 GB); GGUF Q8_0 a IQ2_M (10,0–28,6 GB); MLX 4/5/6/8-bit y BF16 (16,1–54,7 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 fragmentos, ~55,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal de 27,8 mil millones de parámetros que combina capas de atención estándar con capas de linear attention (los tensores `linear_attn.out_proj` están presentes y se editaron 48 de ellos en la ablación). Incluye una torre de visión para entrada image-text-to-text y una cabeza MTP destinada a decodificación especulativa; el autor no detalla datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La modificación respecto al base es una ablación de dirección de rechazo siguiendo el trabajo de Arditi et al. (2024): se elimina un vector de "refusal direction" del residual stream. Los chequeos tensor a tensor del autor indican que solo se alteran 131 matrices: 17 de atención estándar (`self_attn.o_proj`, 16 principales + 1 MTP), 48 de linear attention (`linear_attn.out_proj`), 65 de MLP (`mlp.down_proj`, 64 principales + 1 MTP) y 1 de embeddings (`embed_tokens`). La torre de visión queda intacta (333 tensores idénticos) y los 15 tensores de la cabeza MTP se mantienen, con sus dos escritores de residual editados igual que el modelo principal, lo que preserva la decodificación especulativa (longitud de aceptación 2,45). La componente restante más grande a lo largo de la dirección eliminada baja de 0,225 a 0,00122. La receta y el código de RANA no están publicados; una comprobación independiente con Abliterlitics (commit 9b15eb0) detecta exactamente 129 tensores modificados de los 850 que inspecciona.

## Capacidades

- Generación de texto y razonamiento en modo thinking (activado por defecto) mediante el parser `qwen3`.
- Comprensión de imágenes (pipeline image-text-to-text); el ejemplo de despliegue limita a una imagen por prompt y desactiva vídeo.
- Tool calling y function calling con el parser `qwen3_coder`.
- Soporte de decodificación especulativa mediante la cabeza MTP (num_speculative_tokens = 2).
- Conversaciones multi-turno con prompts largos: en tareas técnicas, los razonamientos pueden ocupar entre 20.000 y 50.000 tokens.
- Capacidades multilingües: no disponible (no se especifican idiomas en la información).
- Ausencia prácticamente total de negativas ante peticiones que el modelo base rechazaría.

## Casos de uso

- Investigación de interpretabilidad: medir cómo cambia la dirección de rechazo y qué componentes del residual stream la codifican, usando los 131 tensores identificados como punto de partida y comparando contra el base.
- Red-teaming de sistemas de moderación: generar prompts que el modelo base rechaza y evaluar si las capas de filtrado externas los detectan correctamente.
- Evaluación de robustez de alineamiento: construir un banco de pruebas con respuestas sin filtro para testear clasificadores de seguridad en pipelines propios.
- Estudio de decodificación especulativa: aprovechar la cabeza MTP intacta (aceptación de 2,45 tokens) para comparar el rendimiento del borrador antes y después de la ablación en la misma configuración de vLLM.
- Investigación multimodal controlada: como la torre de visión es byte-idéntica al base, sirve para aislar efectos del texto frente a los de imagen cuando se comparan respuestas del modelo base y de la versión ablacionada.
- Análisis comparativo de variantes de cuantización: los builds GGUF (10,0–28,6 GB), FP8 (30,9 GB) y MLX (16,1–54,7 GB) permiten estudiar cómo la cuantización interactúa con la ablación en entornos de laboratorio con hardware variado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 55,6 GB solo en pesos; cabe en una GPU de 80 GB o superior (el autor indica explícitamente "fits on one 80 GB+ GPU in BF16").
- Alternativa FP8: build de 30,9 GB que reduce a la mitad la memoria de pesos.
- Alternativas cuantizadas: GGUF de 10,0 a 28,6 GB (Q8_0 a IQ2_M) y MLX de 16,1 a 54,7 GB para Apple Silicon, útiles para GPUs de consumo con 16–24 GB en configuraciones de bajo bit.
- Entorno probado: vLLM 0.30.0 con `--dtype bfloat16 --max-model-len 20480`, parser de razonamiento `qwen3`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder`, `--limit-mm-per-prompt '{"image": 1, "video": 0}'` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`.
- En GPUs Blackwell se requiere `VLLM_USE_FLASHINFER_SAMPLER=0`.
- Parámetros de muestreo recomendados: T = 1.0, top_p = 0.95, top_k = 20.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-RANA-abliterated | 27,8 B (BF16) | 262.144 configurados; 20.480 en evaluación | Sin benchmarks publicados; ablación sobre el base | Apache-2.0 | Hugging Face, formatos BF16/FP8/GGUF/MLX |
| Qwen/Qwen3.8-27B (base) | 27,8 B | No detallado en la información | No disponible en la información | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-RANA-abliterated-FP8 | 27,8 B (FP8) | 262.144 configurados | No disponible; el autor remite a la card del build FP8 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de investigación con la alineación de seguridad eliminada: produce contenido que el modelo base rechaza. No debe desplegarse de cara al público ni a usuarios finales sin una capa de moderación separada, porque el propio modelo ya no filtra.
- La receta y el código de RANA no están publicados, por lo que la modificación no es reproducible desde cero con la información disponible.
- La evaluación solo cubre un límite de servicio de 20.480 tokens; el rendimiento a la longitud completa de 262.144 tokens no está establecido.
- Riesgo de alucinación: no evaluado en la información disponible; un modelo sin negativas puede además generar contenido sensible con aparente seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- El uso debe cumplir la licencia Apache-2.0 heredada de Qwen y la legislación aplicable; el autor traslada al usuario toda la responsabilidad sobre las salidas.
- Las tareas técnicas complejas pueden consumir entre 20.000 y 50.000 tokens de razonamiento, lo que exige ampliar `--max-model-len` y `max_tokens`.
- En GPUs Blackwell es necesario desactivar el sampler de FlashInfer (`VLLM_USE_FLASHINFER_SAMPLER=0`).

## Enlaces

- [Hugging Face: abliterant/Qwen3.8-27B-RANA-abliterated](https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated)
- [Modelo base: Qwen/Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Build FP8](https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-FP8)
- [Build GGUF](https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-GGUF)
- [Build MLX](https://huggingface.co/abliterant/Qwen3.8-27B-RANA-abliterated-MLX)
- [Sitio de Abliterant](https://abliterant.ai/)
- [Notas de investigación sobre la ablación RANA](https://abliterant.ai/research/rana-refusal-ablation)
- [Catálogo de formatos](https://abliterant.ai/models)
- [Modelos de Abliterant en Hugging Face](https://huggingface.co/abliterant)
- [Abliterlitics (herramienta de verificación)](https://github.com/dreamfast/abliterlitics)
