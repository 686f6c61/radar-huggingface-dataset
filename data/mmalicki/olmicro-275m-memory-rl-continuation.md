# mmalicki/olmicro-275m-memory-rl-continuation

## Resumen

OLMicro 275M Memory RL Continuation es un checkpoint de 275 millones de parámetros publicado por el desarrollador independiente mmalicki bajo el identificador `mmalicki/olmicro-275m-memory-rl-continuation`. Se trata de un ajuste fino (continuación de entrenamiento) del modelo base `mmalicki/olmicro-275m-memory-250m`, orientado específicamente a inyectar y explotar un estado de memoria de una sola posición en la capa 5 de la arquitectura. El modelo pertenece a la familia OLMicro, una línea de modelos pequeños de generación de texto con arquitectura híbrida que combina atención con capas de tipo GDN (gated delta network), y que se distribuye a través de la librería `transformers` con código personalizado (`custom_code`).

El checkpoint no es un modelo de propósito general listo para producción, sino un artefacto de investigación centrado en el estudio de mecanismos de memoria de estado recurrente: el autor indica explícitamente que se han procesado 80.017.188 posiciones adicionales y que solo se ha entrenado el estado GDN de la capa 5, preservando intacto el checkpoint padre de 250M. La model card remite a un script `infer.py` para la inyección de memoria y advierte de que los resultados de evaluación incluidos no corresponden a un benchmark estándar tipo SQuAD.

Su relevancia es fundamentalmente experimental: permite a investigadores reproducir y extender técnicas de memoria de estado en modelos pequeños, con un coste computacional muy bajo (2,8 GB de repositorio) y sin necesidad de GPUs de gama alta. No obstante, la información pública es muy escasa: no se declara licencia, idiomas soportados ni resultados de benchmarks comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas GDN (gated delta network); estado de memoria en capa 5 |
| Parametros totales | 275.493.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF no publicada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mmalicki/olmicro-275m-memory-250m |
| Tamano del repositorio | 2,8 GB |
| Posiciones adicionales procesadas | 80.017.188 |
| Libreria | transformers (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de 275M de parámetros que incorpora capas GDN (gated delta network), un mecanismo de estado recurrente lineal que sustituye o complementa la atención clásica en determinadas capas. El rasgo distintivo de este checkpoint es que el ajuste se ha restringido al estado GDN de la capa 5, manteniendo congelado el resto de los pesos del modelo padre de 250M. El autor describe el proceso como "continuación" con 80.017.188 posiciones procesadas adicionalmente, lo que sugiere un régimen de preentrenamiento o ajuste continuado sobre secuencias largas más que un fine-tuning supervisado convencional.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción tuning, pese a que el nombre del checkpoint incluye "RL". Tampoco se detalla la innovación de decodificación ni la configuración exacta de atención (ventana, heads, dimensiones). La model card remite a un script `infer.py` para la inyección del estado de memoria, lo que confirma que el uso previsto requiere un procedimiento específico de carga y no una inferencia estándar con `AutoModelForCausalLM`.

## Capacidades

- Generación de texto autoregresiva como tarea principal (`text-generation`).
- Inyección y explotación de un estado de memoria de una sola posición en la capa 5, mediante el script `infer.py` proporcionado por el autor.
- Continuación de contexto largo a través del estado recurrente GDN, orientada a tareas de memoria y recuperación de información en secuencias.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Investigación sobre memoria de estado en modelos pequeños: el checkpoint permite reproducir experimentos de inyección de estado en la capa 5 y medir su efecto sobre la recuperación de información en secuencias largas, con un coste de cómputo muy reducido.
- Estudio de arquitecturas híbridas atención-GDN: sirve como banco de pruebas para comparar el comportamiento de capas recurrentes lineales frente a atención clásica en modelos de menos de 300M de parámetros.
- Evaluación de técnicas de ajuste selectivo: al congelar todos los pesos salvo el estado GDN de una capa, permite aislar la contribución de ese componente al rendimiento final.
- Desarrollo de pipelines de inferencia con memoria persistente: el script `infer.py` puede adaptarse para prototipos que requieran mantener un estado entre turnos sin reinyectar todo el contexto.
- Docencia y formación: su tamaño (2,8 GB, 275M de parámetros) permite ejecutarlo en hardware modesto y estudiar el efecto de la memoria de estado en tareas controladas.
- Reproducibilidad de experimentos académicos: al preservar el checkpoint padre de 250M, se pueden comparar directamente las variantes con y sin continuación de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explícitamente de que la evaluación incluida "no es un resultado estándar del leaderboard de SQuAD", por lo que no se ofrecen cifras comparables de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,55 GB solo para pesos (275M × 2 bytes), más overhead de activaciones y del estado GDN; en la práctica, menos de 2 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,3 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060); también cabe en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU con suficiente RAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y el script `infer.py` del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el uso de `custom_code` dificulta su integración en servidores de inferencia estándar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| olmicro-275m-memory-rl-continuation | 275M | no disponible | no disponible | Hugging Face (0 descargas) |
| olmicro-275m-memory-250m (padre) | ~250M | no disponible | no disponible | Hugging Face |
| SmolLM2-360M | 360M | 8K (orientativo) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32K (orientativo) | Apache 2.0 | Hugging Face |

La comparación directa con modelos de propósito general de tamaño similar es limitada: OLMicro es un artefacto de investigación con memoria de estado, no un modelo instructivo listo para producción. Los datos de los modelos alternativos son orientativos y no proceden de la información proporcionada, por lo que deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Idiomas soportados no documentados: no se puede garantizar un comportamiento correcto en castellano ni en ningún otro idioma.
- Riesgo elevado de alucinación y de generación incoherente, propio de un modelo de 275M sin instrucción tuning documentado.
- El uso requiere código personalizado (`custom_code`) y el script `infer.py`; no es compatible con pipelines estándar de `transformers` sin `trust_remote_code=True`.
- El ajuste se limita al estado GDN de la capa 5: el resto de los pesos proviene del checkpoint padre y no ha sido reentrenado en esta continuación.
- La evaluación incluida no es un benchmark estándar (el autor lo advierte respecto a SQuAD), por lo que no sirve para comparar con otros modelos.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.
- No apto para tareas de agente, tool calling ni razonamiento multi-paso sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmalicki/olmicro-275m-memory-rl-continuation
- Modelo base: https://huggingface.co/mmalicki/olmicro-275m-memory-250m
- Perfil del autor: https://huggingface.co/mmalicki
