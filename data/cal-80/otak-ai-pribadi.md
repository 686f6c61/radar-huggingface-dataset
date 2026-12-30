# cal-80/otak-ai-pribadi

## Resumen

otak-ai-pribadi es un modelo de lenguaje de 7.615.616.512 parámetros (7,62 mil millones) derivado de Qwen2.5-7B-Instruct y convertido a formato GGUF para su uso con llama.cpp. Lo publica el usuario cal-80 en Hugging Face el 30 de diciembre de 2026, con un único archivo de pesos cuantizado en Q4_K_M y un tamaño de repositorio de 4,7 GB. El nombre del archivo de pesos indica que se trata de una variante "abliterated" (v2) de Qwen2.5-7B-Instruct, es decir, un ajuste fino orientado a eliminar o reducir los rechazos de contenido del modelo base.

El modelo está pensado para inferencia local y conversacional, con las etiquetas gguf, qwen2, llama.cpp, llama-cpp y unsloth. Al estar cuantizado en 4 bits, puede ejecutarse en GPU de consumo con 8 GB o más de VRAM, lo que lo convierte en una opción práctica para prototipado y despliegue en equipos modestos. La model card no documenta detalles del ajuste fino, del conjunto de entrenamiento ni de la licencia, por lo que muchos campos de esta ficha quedan como "no disponible".

Su relevancia radica en que combina el rendimiento del Qwen2.5-7B-Instruct con una modificación de alineamiento menos restrictiva, publicada como GGUF listo para usar con llama-cli. No obstante, la ausencia de información sobre licencia y sobre el procedimiento de "abliteration" introduce incertidumbres importantes para uso comercial y para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, segun tags del Hub y model card) |
| Parametros totales | 7.615.616.512 (7,62 mil millones) |
| Parametros activos | No aplica (modelo denso; no indicado como MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo GGUF publicado) |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 suele ser multilingue, pero no consta en la informacion) |
| Licencia | No disponible (no declarada en la model card ni en los metadatos del Hub) |
| Formato de pesos | GGUF (archivo `Qwen2.5-7B-Instruct-abliterated-v2.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un ajuste fino de Qwen2.5-7B-Instruct convertido a GGUF mediante Unsloth. Los tags del Hub confirman la familia Qwen2 y el formato de inferencia llama.cpp. No se documenta en la model card el proceso de ajuste fino: ni el número de tokens de entrenamiento, ni la composición del dataset, ni si hubo fases de RLHF, DPO o similares. La referencia a "abliterated-v2" en el nombre del archivo sugiere una modificación de los componentes de alineamiento (típicamente la dirección de rechazo en los espacios residuales), pero no se detalla la metodología ni los datos empleados.

Unsloth se menciona únicamente como herramienta de entrenamiento y conversión a GGUF, con el claim de "2x faster" respecto a implementaciones estándar. No hay más detalles sobre hiperparámetros, precisión de entrenamiento (fp16, bf16, QLoRA) ni sobre el formato de chat aplicado. La inferencia se describe mediante `llama-cli` con la bandera `--jinja` para aplicar la plantilla de chat.

## Capacidades

- Generación de texto conversacional en un modelo ajustado para dialogar, con plantilla de chat aplicable vía `--jinja`.
- Herencia presumible de las capacidades de Qwen2.5-7B-Instruct (razonamiento, matemáticas, código y multilingüismo), aunque no se detallan en la model card.
- Inferencia local con llama.cpp y llama-cpp, incluyendo compatibilidad con clientes que hablan la API de llama.cpp.
- Ejecución con plantilla Jinja, lo que permite adaptar el formato de prompt a la conversación.
- La model card menciona también un comando para modelos multimodales (`llama-mtmd-cli`), pero no se indica que este repositorio incluya projector visual ni pesos multimodales; debe considerarse no confirmado.
- No se documenta soporte explícito de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Chat local en estación de trabajo: usar `llama-cli -hf cal-80/otak-ai-pribadi --jinja` con la plantilla Jinja para conversaciones interactivas en un equipo con GPU de 8 GB o más, aprovechando la cuantización Q4_K_M.
- Prototipado rápido de asistentes conversacionales: integrar el GGUF en una aplicación llama.cpp embebida para validar flujos de chat antes de pasar a un modelo en producción.
- Generación de texto sin restricciones de filtrado: el prefijo "abliterated" indica que el modelo está orientado a reducir rechazos, lo que puede ser útil en entornos de investigación sobre sesgos y alineamiento (con las advertencias legales y éticas correspondientes).
- Evaluación comparativa de cuantizaciones: servir como punto de partida Q4_K_M frente a otros GGUF de Qwen2.5-7B-Instruct para medir la degradación por cuantización en tareas de generación.
- Despliegue en entornos con GPU de consumo: sustituir un modelo en la nube por inferencia local en un portátil o estación con RTX 3060/4060 o superior, reduciendo dependencia de servicios externos.
- Investigación de "abliteration": reproducir el procedimiento sobre Qwen2.5-7B-Instruct y comparar respuestas con el modelo base para estudiar cambios de comportamiento y sesgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no aporta métricas de MMLU, HumanEval, GSM8K ni de otras evaluaciones, y tampoco se declara un rendimiento comparativo frente a Qwen2.5-7B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4,5-5,5 GB con la cuantización Q4_K_M, más overhead de contexto; con ventanas de contexto largas puede acercarse a 6 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores para un margen cómodo; A100/H100 innecesarias para un modelo de 7,6 mil millones en 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB (ajustando contexto), RTX 4070 y Tesla T4 16 GB; en GPU de 8 GB conviene limitar la longitud de contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible), llama-cpp-python, Ollama si se importa el GGUF, y LM Studio; vLLM y TGI normalmente requieren safetensors y no cargan GGUF directamente.
- Latencia y throughput: no disponible. No se publican mediciones; con Q4_K_M en GPU de consumo se puede esperar un rango habitual para modelos de ~7B en 4 bits, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| otak-ai-pribadi | 7,62 mil millones | No disponible | No publicado | No disponible | GGUF en Hub |
| Qwen2.5-7B-Instruct | 7,62 mil millones | 128K en la documentación pública | No aplicable comparar sin datos | Apache-2.0 (documentación pública) | Safetensors y GGUF oficiales |
| Llama-3.1-8B-Instruct | 8 mil millones | 128K | No comparable sin datos | Llama 3.1 Community License | Safetensors y GGUF múltiples |
| Mistral-7B-Instruct-v0.3 | 7,24 mil millones | 32K | No comparable sin datos | Apache-2.0 | Safetensors y GGUF múltiples |

La tabla compara únicamente datos públicos de los modelos base/alternativos; para este repo no hay datos de contexto ni de rendimiento, y su licencia no está declarada, por lo que la comparación directa queda limitada a tamaño y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no existe información explícita sobre permisos de uso comercial ni de redistribución en el Hub o en la model card; esto bloquea cualquier uso en producción hasta aclaración.
- Alineamiento reducido: el prefijo "abliterated" indica que se han debilitado los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido sensible, inseguro o inapropiado sin filtros.
- Riesgo de alucinación: al ser un ajuste fino sobre Qwen2.5-7B-Instruct, se mantiene la tendencia del modelo base a inventar datos cuando no hay contexto suficiente; no hay datos de evaluación que lo confirmen.
- Contexto no documentado: se desconoce la longitud máxima de contexto soportada por la conversión; usar plantillas con ventanas largas puede exceder la capacidad efectiva.
- Idiomas no documentados: aunque el modelo base Qwen2.5 es multilingüe, el ajuste fino puede haber reducido la calidad en idiomas distintos del usado en el entrenamiento; no hay información al respecto.
- Única cuantización publicada: solo existe Q4_K_M; falta un control de calidad (raw fp16 o Q8_0) para verificar la pérdida por cuantización.
- Modelo recién publicado sin tracción: 0 descargas y 0 likes en el Hub; no existe evidencia comunitaria sobre estabilidad o calidad.
- Procedencia del ajuste fino desconocida: sin dataset ni metodología, es difícil auditar posibles sesgos introducidos por el ajuste "abliterated".
- Compatibilidad parcial: el comando para modelos multimodales (`llama-mtmd-cli`) sugiere soporte de visión, pero no hay contenido visual en el repositorio; no debe asumirse multimodalidad.

## Enlaces

- [Hugging Face: cal-80/otak-ai-pribadi](https://huggingface.co/cal-80/otak-ai-pribadi)
- [Más información: Unsloth](https://github.com/unslothai/unsloth)
- Repositorio llama.cpp (referenciado por los tags): https://github.com/ggml-org/llama.cpp
- Modelo base referenciado en el nombre del archivo: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
