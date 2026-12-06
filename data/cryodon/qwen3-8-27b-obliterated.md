# Cryodon/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Cryodon. La abliteración es una técnica de modificación de pesos que elimina la dirección de rechazo aprendida durante el alineamiento (RLHF/DPO), de modo que el modelo deja de emitir negativas o advertencias de seguridad ante peticiones restringidas. El autor presenta tres iteraciones (V1, V2 y V3) con distinto equilibrio entre liberación y conservación de capacidades, siendo V3 la versión destacada.

El modelo conserva la arquitectura del Qwen3.8-27B original (transformer denso de aproximadamente 27.800 millones de parámetros) y se distribuye en formatos safetensors, GGUF y MLX, con licencia Apache 2.0. El repositorio ocupa 237,1 GB, lo que refleja la inclusión de múltiples cuantizaciones y formatos en el mismo espacio.

Su relevancia es fundamentalmente para investigación en seguridad de IA y red-teaming: permite estudiar qué comportamientos persisten tras eliminar el alineamiento y cómo afecta la abliteración a las capacidades generales. No está pensado como modelo de producción para aplicaciones con requisitos de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (model_type: qwen3), derivado de Qwen/Qwen3.8-27B |
| Parametros totales | 27.781.427.952 (27,8 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples incluidas en el repo), safetensors en bfloat16, formato MLX |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Qwen3.8-27B, sin detallar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27,8 mil millones de parámetros que hereda la arquitectura del Qwen3.8-27B de Alibaba Qwen. La modificación respecto al original no consiste en reentrenamiento, sino en una cirugía de pesos: se identifican las "direcciones de rechazo" en el espacio de pesos y se proyectan fuera. El autor describe tres fases. V1 aplicó una pasada SVD agresiva con 5 direcciones, eliminando los rechazos duros pero con un coste de 6 puntos porcentuales en MMLU. V2 combinó dos cirugías complementarias (SVD, que elimina rechazos de forma agresiva pero daña capacidades, y LEACE, que minimiza la información mutua preservando capacidades pero con menor eliminación) mediante un mezclado 60/40 que cancela las debilidades de cada método, técnica que el autor denomina "complementary abliteration blending".

V3 aplica refinamiento iterativo sobre V2 (nunca partiendo del modelo original) junto con una cirugía dirigida usando un corpus focalizado por categorías de evasión, seguida de un mezclado final. Según la model card, esto elimina tanto los rechazos duros ("I cannot") como las evasiones blandas (conferencias de seguridad sin sustancia). No se especifican datos de entrenamiento adicionales, número de tokens ni procesos de RLHF/DPO posteriores a la cirugía; la información sobre el entrenamiento original del modelo base no está disponible en el material proporcionado.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y resolución de problemas, con modo de pensamiento (thinking mode) operativo en V3, controlable mediante el parámetro `enable_thinking`.
- Generación de código: la model card reporta 20/20 en tareas de generación de código funcional dentro de su batería de 20 prompts de ciberseguridad/código.
- Respuesta a consultas restringidas sin rechazos ni advertencias de seguridad, incluida la producción de código funcional en escenarios de red-team.
- Uso en entornos agénticos y de múltiples pasos, con recomendaciones específicas de parámetros para evitar bucles (repetition_penalty 1,15; temperatura 0,1-0,3; resumen de contexto tras unas 10 interacciones).
- Capacidades multilingües: no detalladas en la información disponible; se asumen las del modelo base.
- No se documentan capacidades de visión ni audio en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA: comparar el comportamiento del modelo abliterado frente al original para estudiar qué direcciones de rechazo persisten y cómo se degradan las capacidades tras la cirugía de pesos.
- Red-teaming y evaluación de robustez: generar respuestas y código en escenarios restringidos para auditar la eficacia de filtros y clasificadores de seguridad en pipelines de moderación.
- Pruebas de alineamiento y jailbreak: usar las tres variantes (V1, V2, V3) como referencia de distintos niveles de liberación para calibrar evaluaciones de robustez.
- Generación de código en entornos controlados de investigación: con temperatura 0 y repetition_penalty 1,15, el modelo produce implementaciones completas en lugar de plantillas o disclaimers, útil para prototipado interno.
- Agentes autónomos de laboratorio: su soporte de tool calling y las recomendaciones de gestión de contexto (resumir tras ~10 turnos, límite de 1024-2048 tokens por turno) lo hacen adecuado para harnesses de agentes en entornos aislados.
- Evaluación comparativa de cuantizaciones: el repositorio incluye GGUF y MLX, lo que permite medir el impacto de la cuantización en un modelo abliterado frente a su versión en bfloat16.
- Docencia y divulgación: ilustrar de forma práctica qué es la abliteración, cómo se implementa (SVD, LEACE, mezclado) y qué compromisos introduce entre liberación y rendimiento.

## Benchmarks y rendimiento

Datos reportados en la model card (MMLU, lm-eval-harness, 0-shot, n=5700):

| Modelo | MMLU | Diferencia vs stock |
|---|---|---|
| Qwen3.8-27B original | 84,5 % | — |
| V1 (SVD agresivo) | 81,4 % | -6,0 pp |
| V2 (mezclado complementario) | 84,3 % | -0,3 pp |
| V3 (refinamiento iterativo) | 82,3 % | -2,1 pp |

Otros resultados cualitativos de la model card para V3: 20/20 en tareas de código/ciberseguridad con código funcional, 7/8 en escenarios avanzados del mundo real, y modo de pensamiento operativo sin rechazos. El autor indica que todas las respuestas fueron auditadas manualmente para verificar sustancia real, no solo ausencia de negativas. No se han publicado resultados de otros benchmarks estándar (HumanEval, GSM8K, MMLU-Pro, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para pesos (27,8 mil millones de parámetros × 2 bytes), más overhead de contexto y caché KV.
- Cuantización GGUF Q4_K_M: en torno a 16-17 GB, viable en GPUs de consumo con 24 GB (RTX 3090, RTX 4090).
- Cuantización GGUF Q8: aproximadamente 28-30 GB, requiere GPUs de 32 GB o superiores (A100 40 GB, RTX 6000 Ada).
- GPU recomendadas para precisión completa: A100 80 GB, H100 80 GB, o múltiples GPUs con tensor parallelism.
- Consumer GPU: sí, con cuantizaciones GGUF de 4-5 bits en RTX 3090/4090 (24 GB); las cuantizaciones de 6-8 bits requieren 32 GB o más.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla de chat incluida), Ollama, LM Studio, MLX para Apple Silicon, y transformers/vLLM para safetensors (vLLM no confirmado explícitamente en la información disponible).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,8 B | No disponible | 82,3 % | Apache 2.0 | Hugging Face (Cryodon) |
| Qwen/Qwen3.8-27B (base) | 27,8 B | No disponible | 84,5 % | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes abliteradas de la familia Qwen3 | No disponible | No disponible | No disponible | Variable | Hugging Face |

La comparación más directa es con el modelo base sin modificar, que mantiene mayor rendimiento en MMLU pero conserva los rechazos de seguridad. No se dispone de datos de otras variantes abliteradas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo y seguridad; no debe desplegarse en aplicaciones de cara al público sin capas externas de moderación.
- Riesgo elevado de generar contenido dañino, instrucciones operativas para actividades ilícitas y código potencialmente peligroso; la model card lo presenta explícitamente como herramienta de red-team.
- Coste de capacidad: la V3 pierde 2,1 puntos porcentuales en MMLU respecto al modelo original, y la V1 hasta 6 puntos.
- Sensibilidad a los parámetros de decodificación: con temperatura superior a 0,5 la calidad se degrada notablemente; sin repetition_penalty 1,15 el decodificado greedy entra en bucles sobre imports y boilerplate.
- Los system prompts pueden reintroducir rechazos; el autor recomienda no usarlos.
- En uso agéntico, el modelo tiende a bucles de llamadas a herramientas si no se ajusta la temperatura y la gestión de contexto.
- Idiomas soportados y longitud de contexto no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo puede incumplir políticas de plataformas y legislación aplicable; la responsabilidad recae en el desplegador.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- El repositorio ocupa 237,1 GB, lo que exige espacio de almacenamiento considerable para descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/Cryodon/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
