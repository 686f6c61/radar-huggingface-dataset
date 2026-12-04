# 4012sksk/sn92-gen-r2-l1

## Resumen

sn92-gen-r2-l1 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario 4012sksk en Hugging Face. Se trata de un modelo de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones) distribuidos en un repositorio de 62,6 GB en formato safetensors. El tag `gemma4` sugiere que la arquitectura subyacente de la familia karpo-decision deriva de la línea Gemma, aunque no se dispone de confirmación explícita en la información proporcionada.

El modelo tiene un acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. Cuenta con muy poca tracción en la plataforma (2 descargas y 0 likes en el momento de la consulta) y fue creado el 2 de diciembre de 2026, con una actualización apenas once minutos después, lo que apunta a una publicación reciente y sin documentación asociada.

La relevancia práctica de esta ficha es limitada por la ausencia de model card, benchmarks, idiomas declarados y pipeline. Se trata, por tanto, de un artefacto de pesos sin documentación técnica publicada, lo que obliga a tratar muchos campos como "no disponible" y a recomendar cautela antes de su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `gemma4` sugiere familia Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo solo en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 62,6 GB |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo más allá del tag `gemma4`, que sugiere una base de la familia Gemma. El modelo es un finetune de MachinePulseAI/karpo-decision-31B, del cual no se dispone de model card en la información proporcionada. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o técnicas de alineación, ni sobre innovaciones como decodificación especulativa o attention lineal.

El tamaño del repositorio (62,6 GB) es coherente con pesos en precisión de 16 bits para ~31,3 mil millones de parámetros (31,3 B × 2 bytes ≈ 62,6 GB), lo que confirma que se distribuyen pesos en bf16/fp16 sin cuantizar. No se dispone de información sobre el proceso de ajuste fino, los datos utilizados ni las técnicas aplicadas.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31 B, aunque no hay evaluación publicada que lo confirme.
- Razonamiento y matemáticas: no disponible (sin benchmarks ni model card).
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación comparativa de finetunes: dado que es un finetune de karpo-decision-31B, puede emplearse para comparar el efecto del ajuste frente al modelo base en tareas controladas, siempre que se acepte la licencia gated.
- Investigación sobre modelos de 31 B: útil como punto de referencia en estudios de escalado o de comportamiento de modelos de tamaño medio-grande.
- Generación de texto experimental: uso en entornos de laboratorio para explorar la calidad de generación, con la cautela de que no hay evaluación publicada.
- Base para nuevos finetunes: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes posteriores, sujeto a las condiciones de acceso.
- Pruebas de despliegue en infraestructura propia: permite validar pipelines de inferencia con pesos bf16 de ~62,6 GB en GPUs de alta gama.
- Docencia y formación: ejemplo de artefacto de pesos sin documentación para enseñar a evaluar críticamente modelos de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: ~62,6 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda al menos 80 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~31-35 GB (requiere cuantizar manualmente, no hay GGUF publicado).
- VRAM estimada en cuantización de 4 bits: ~16-20 GB (requiere cuantización propia).
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPUs consumer (2× RTX 4090 24 GB) para bf16.
- Cabe en GPU consumer: solo mediante cuantización a 4 bits en una RTX 4090 (24 GB) o similar; en bf16 no cabe en una sola consumer.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión). No hay artefactos preconvertidos publicados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sn92-gen-r2-l1 | ~31,3 B | No disponible | Apache 2.0 | Gated |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B (no confirmado) | No disponible | No disponible | No disponible |
| Gemma 2 27B (referencia de familia) | 27 B | 8K (tipico) | Gemma license | Abierto |
| Qwen2.5 32B (referencia de tamano) | 32,5 B | 128K | Apache 2.0 | Abierto |

Nota: las filas de Gemma 2 27B y Qwen2.5 32B se incluyen como referencia de categoría por tamaño; no se dispone de datos de rendimiento comparativo del modelo evaluado.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos, alineación ni evaluación.
- Riesgo elevado de alucinación y comportamientos no caracterizados al no existir evaluación publicada.
- Idiomas soportados no declarados; no se puede garantizar calidad multilingüe.
- Longitud de contexto desconocida; no apto para tareas que requieran ventanas largas sin verificación previa.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad.
- Licencia Apache 2.0 declarada, pero al ser un finetune de un modelo base cuya licencia no se ha verificado, conviene confirmar la compatibilidad antes de uso comercial.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue eficiente requiere trabajo adicional de conversión.
- Tracción mínima (2 descargas, 0 likes): sin comunidad ni soporte; no recomendable para producción sin validación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-l1
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B (referenciado en los tags; no verificado en la búsqueda)
