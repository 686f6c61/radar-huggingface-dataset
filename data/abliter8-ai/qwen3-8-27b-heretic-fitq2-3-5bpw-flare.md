# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE es un paquete de integración ("HyperFlare integration kit") publicado por abliter8-ai el 24 de diciembre de 2026. No es un modelo nuevo desde cero: deriva del checkpoint cuantizado `abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw`, que a su vez es una variante "abliterated" (con las direcciones de rechazo suprimidas) del modelo Qwen3.8-27B de la familia Qwen3.5. El paquete FLARE incluye el checkpoint padre, una extensión CUDA, código fuente y parches de receta para ejecutar la cuantización propietaria FITQ2 a 3,5 bits por peso (bpw).

Su relevancia es operativa más que algorítmica: la etiqueta `flare` y `exl3` indican que está pensado para motores de inferencia tipo ExLlamaV3 sobre GPU NVIDIA, y el paquete permite reproducir y validar la reconstrucción de 573 proyecciones FITQ2 frente a una referencia FP64. Los pesos nativos ocupan 14,109 GiB en disco (repo de 15,2 GB), con 7.570.140.160 parámetros en los metadatos del Hub, lo que lo sitúa como un 27B nominal cuantizado a ~3,5 bpw. El modelo declara cero descargas y cero likes en el momento de la consulta y carece de licencia e idiomas declarados en el Hub.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; etiqueta `qwen3_5`), pesos cuantizados FITQ2/FLARE |
| Parámetros totales | 7.570.140.160 en metadatos del Hub; denominación nominal 27B |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FITQ2 a 3,5 bpw (573 proyecciones FITQ2); formato EXL3 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta `exl3` para el runtime) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de la familia Qwen3.5 en su variante de 27B, sobre el que se ha aplicado un proceso de "abliteration" (eliminación de la dirección de rechazo en el espacio de activaciones) antes de cuantizar. Sobre ese checkpoint (`Qwen3.8-27B-Heretic-FITQ2-3.5bpw`) se aplica una segunda etapa: la cuantización FITQ2, que comprime 573 proyecciones a 3,5 bits por peso y las almacena en formato compatible con ExLlamaV3.

El paquete FLARE añade la infraestructura de reconstrucción: una extensión CUDA, código fuente y parches de receta que permiten reconstruir las proyecciones cuantizadas. La model card advierte que la codificación nativa puede alterar la calidad y que las métricas de perplejidad y KL del checkpoint padre solo son válidas para ese checkpoint, no necesariamente para este paquete. La comparación publicada en B200 cubre solo la primera entrada de atención, una proyección feed-forward y la cabeza de salida frente a reconstrucción FP64; la generación completa y el throughput de HyperFlare quedan sin verificar. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva sobre el backbone Qwen3.5 (capacidades heredadas del modelo base, no verificadas en esta ficha).
- Integración con runtime EXL3/ExLlamaV3 para pesos cuantizados en safetensors.
- Reconstrucción validada de proyecciones FITQ2 frente a referencia FP64 (atención de entrada, proyección feed-forward y cabeza de salida, sobre B200).
- Soporte de tool calling, razonamiento multi-paso y modo "thinking": no disponible como capacidad documentada en esta ficha.
- Capacidades multilingües: no disponibles.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Validación de calidad de cuantización: el paquete permite reconstruir las 573 proyecciones FITQ2 y compararlas con FP64 en B200, lo que sirve para auditar si la cuantización a 3,5 bpw degrada capas concretas antes de desplegar el modelo.
- Despliegue en VRAM limitada: con 14,109 GiB de pesos nativos, el modelo cabe en una GPU de 24 GB (p. ej. RTX 4090) dejando ~8-9 GiB para KV cache y buffers, útil para servir un 27B nominal en hardware de consumo o en una A6000.
- Investigación sobre "abliteration": al derivar de un checkpoint Heretic, permite estudiar el impacto de la supresión de rechazo combinada con cuantización agresiva en evaluaciones de seguridad.
- Integración en motores ExLlamaV3: la etiqueta `exl3` y la extensión CUDA incluida lo hacen adecuado como banco de pruebas para pipelines de inferencia que usan kernels EXL3.
- Reproducibilidad de recetas: los parches de receta y el `SHA256SUMS` permiten reproducir exactamente el proceso de cuantización y verificar la integridad de los ficheros en un pipeline de CI.
- Experimentación con inferencia especulativa/kernel custom: el kit HyperFlare incluye fuente y extensión CUDA, útil para probar kernels propios de proyección sobre B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una comparación de reconstrucción en B200 (primera entrada de atención, proyección feed-forward y cabeza de salida frente a FP64) sin cifras de MMLU, HumanEval, GSM8K ni perplejidad. La generación completa y el throughput de HyperFlare están declarados como no verificados.

## Requisitos de hardware

- VRAM para inferencia: pesos nativos de 14,109 GiB; añadir espacio para buffers de runtime y KV cache (la model card no da cifra de KV cache).
- GPU recomendadas: NVIDIA B200 (usada en la comparación de reconstrucción); GPUs con soporte EXL3/CUDA.
- Cabe en GPU de consumo: sí, potencialmente en RTX 4090 (24 GB) o RTX 3090 (24 GB) si el KV cache y los buffers caben en los ~10 GB restantes; no verificado.
- Opciones de despliegue: runtime EXL3/ExLlamaV3 con la extensión CUDA incluida. vLLM, llama.cpp, Ollama y TGI no están mencionados en el kit.
- Latencia y throughput: no disponibles (explícitamente no verificados para HyperFlare).

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE | 7.570.140.160 (nominal 27B) | FITQ2 3,5 bpw / EXL3 | no disponible | no disponible | Paquete FLARE con extensión CUDA y parches de receta |
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw | nominal 27B | FITQ2 3,5 bpw | no disponible | no disponible | Checkpoint padre; métricas de perplejidad/KL publicadas para él |
| Checkpoints Qwen3.5 27B originales | 27B nominal | BF16/FP16 u otras | no disponible | no disponible | Modelo base sin abliteration ni cuantización FITQ2 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización FITQ2 a 3,5 bpw puede degradar la calidad; la propia model card advierte que la codificación nativa "puede cambiar la calidad".
- Las métricas de perplejidad y KL del checkpoint padre no son extrapolables a este paquete FLARE.
- La generación completa y el throughput de HyperFlare no están verificados; solo se validó la reconstrucción de tres elementos concretos en B200.
- El proceso de "abliteration" (Heretic) suprime mecanismos de rechazo, lo que aumenta el riesgo de contenido no filtrado en producción.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas no disponibles: no se puede confirmar cobertura multilingüe.
- El modelo tiene 0 descargas y 0 likes; no hay señales de uso comunitario ni de mantenimiento más allá de la fecha de publicación.
- Requiere la extensión CUDA y el runtime EXL3; no hay soporte documentado para stacks alternativos (llama.cpp, vLLM, etc.).

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw-FLARE
- Checkpoint padre: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- README de test de proyecciones: `side-consumer/RELEASE_README.md` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
