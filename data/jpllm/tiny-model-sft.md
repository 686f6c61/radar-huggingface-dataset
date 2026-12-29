# jpllm/tiny-model-sft

## Resumen

`jpllm/tiny-model-sft` es un modelo de lenguaje causal de 2,75 millones de parámetros publicado por el usuario jpllm en Hugging Face. Se trata de la versión ajustada con supervisión (SFT) del modelo base `jpllm/tiny-model-base`, orientada a conversación y chat en inglés. Con solo dos capas y una arquitectura experimental basada en activaciones ReLU al cuadrado, representa un ejercicio de modelado a escala extrema, más cercano a la investigación educativa que a un sistema listo para producción.

El modelo resuelve el problema de disponer de un punto de partida funcional para experimentar con técnicas de entrenamiento (optimizador Muon, SFT con enmascarado de pérdida solo en el turno del asistente) en un presupuesto de cómputo mínimo. Su relevancia actual es limitada: apenas alcanza prestaciones por encima del azar en la mayoría de benchmarks zero-shot, pero sirve como referencia reproducible para estudiar cómo se comporta una arquitectura no convencional a escala de juguete.

El contexto de entrenamiento fue de 256 tokens, lo que restringe drásticamente su uso en tareas que requieran memoria extensa. No se ha publicado información sobre licencia, pipeline ni cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`tiny_relu2`, ReLU al cuadrado, GQA 8 cabeceras de consulta / 4 de clave-valor, FFN de 5x con ReLU²) |
| Parametros totales | 2.753.792 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia empleada en el SFT) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `jpllm/tiny-model-base`, un transformer causal de 2,75 M de parámetros con dos capas, atención con GQA (8 cabeceras de consulta y 4 de clave-valor) y una red feed-forward de cinco veces el tamaño de la dimensión oculta que emplea activación ReLU al cuadrado. La model card indica el uso del optimizador Muon durante el ajuste, una elección poco habitual a esta escala.

El SFT se realizó durante dos épocas sobre 102.260 conversaciones procedentes de cuatro conjuntos de datos: `yahma/alpaca-cleaned`, `shubhamprakash108/simple-human-chat-10k`, `Fizzarolli/morphile-simple-chats` y `HuggingFaceTB/smol-smoltalk` (10 M de tokens). Se empleó enmascarado de pérdida solo en la respuesta del asistente, `max_seq=256` y tamaño de lote 128, con Muon de 1e-4 a 4e-5 (coseno) y AdamW de 1e-5 a 4e-6. La pérdida de validación final fue de 2,7184 (perplejidad 15,16). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés.
- Conversación de un turno o de pocos turnos dentro del límite de 256 tokens.
- Ajuste post-entrenamiento con datos de instrucciones y chat, lo que permite respuestas en formato de diálogo.
- Sigue instrucciones sencillas en tareas muy acotadas.
- No se ha documentado soporte de tool calling ni function calling.
- No se han documentado capacidades de agentes, razonamiento multi-paso ni modo de razonamiento explícito.
- No hay soporte de visión ni audio.
- Capacidades multilingües: no disponible (etiquetado únicamente en inglés).

## Casos de uso

- Docencia y laboratorio sobre SFT: permite reproducir en una GPU de gama baja un ciclo completo de ajuste con optimizador Muon y enmascarado de pérdida solo en el asistente, útil para aprender el pipeline sin coste de cómputo.
- Investigación sobre arquitecturas alternativas: sirve como banco de pruebas para comparar ReLU al cuadrado y GQA frente a activaciones estándar (SwiGLU, GELU) a la misma escala de 2,75 M de parámetros.
- Evaluación de infraestructura de inferencia en edge: por su tamaño, cabe en microcontroladores o dispositivos embebidos, lo que permite validar pipelines de despliegue y cuantización en entornos muy restringidos.
- Generación de respuestas de chat de muy baja latencia en prototipos: al tener solo dos capas, el tiempo de primera token es mínimo, lo que resulta útil para demostraciones interactivas donde la calidad no es el criterio principal.
- Pruebas de estrés de pipelines de tokenización y plantillas de chat: cada experimento de formato de conversación se puede iterar en segundos, lo que acelera la depuración de código de preprocesado.
- Comparativa de escalado en estudios académicos: el modelo sirve como punto de medición en la curva de rendimiento frente a tamaño de parámetros y volumen de datos de SFT.

## Benchmarks y rendimiento

| Benchmark | acc | acc_norm |
|---|---|---|
| ARC-Easy | 31,90 % | 31,31 % |
| ARC-Challenge | 16,38 % | 20,65 % |
| HellaSwag | 26,53 % | 26,56 % |
| PIQA | 54,46 % | 53,32 % |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K) en la información disponible. Los valores obtenidos se sitúan, en la mayoría de los casos, próximos al nivel de azar o por debajo de baselines triviales, lo que confirma las limitaciones de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 (aproximadamente 11 MB para los pesos de 2,75 M de parámetros), y aún menor en fp16 o int8; la memoria real estará dominada por el overhead del entorno de ejecución.
- GPU recomendadas: cualquier GPU consumer, incluida una RTX 4090, RTX 3060 o incluso una GTX 1650; también es viable en CPU.
- Cabe ampliamente en GPU consumer y en dispositivos embebidos (Raspberry Pi, móviles).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (método documentado por el autor); para otros backends como llama.cpp, Ollama, vLLM o TGI no se ha publicado conversión a GGUF ni integración específica, aunque el tamaño permitiría generarlas.
- Latencia y throughput estimados: no disponibles; por el tamaño (dos capas, 2,75 M de parámetros) cabe esperar latencias de milisegundos en GPU moderna y tasas de varios cientos de tokens por segundo en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jpllm/tiny-model-sft` | 2,75 M | 256 tokens | ARC-E 31,90 %, PIQA 54,46 % | No disponible | Hugging Face |
| `jpllm/tiny-model-base` | 2,75 M | 256 tokens (por datos de SFT) | No disponible | No disponible | Hugging Face |
| `HuggingFaceTB/SmolLM2-135M` | 135 M | 8192 tokens | Supera ampliamente al modelo evaluado en benchmarks estándar | Apache 2.0 | Hugging Face |

No se han encontrado en la información proporcionada otros modelos de menos de 10 millones de parámetros que sirvan de comparación directa. La diferencia de escala con SmolLM2-135M, dos órdenes de magnitud en número de parámetros, refleja el salto de capacidad esperable.

## Limitaciones y advertencias

- Capacidad muy limitada: con 2,75 M de parámetros y dos capas, el modelo no alcanza rendimiento útil para tareas de razonamiento, matemáticas o generación de código; los benchmarks muestran valores cercanos al azar.
- Riesgo alto de alucinación y de respuestas incoherentes; no debe desplegarse en producción orientada a usuario final.
- Ventana de contexto de solo 256 tokens: no admite conversaciones largas, documentos extensos ni system prompts elaborados.
- Solo entrenado en inglés; el comportamiento en castellano u otros idiomas no está validado y previsiblemente será deficiente.
- Licencia no especificada: la ausencia de licencia explícita impide conocer las condiciones de uso comercial y de redistribución; se debe consultar con el autor antes de cualquier uso profesional.
- Requiere `trust_remote_code=True` para cargar el modelo (código personalizado `tiny_relu2`), lo que implica ejecutar código del repositorio; conviene revisar el código antes de instanciarlo.
- No se ha publicado información sobre sesgos, filtrado de datos ni seguridad; los datasets de chat SFT pueden introducir sesgos propios de los corpus originales.
- No hay garantía de reproducibilidad de los benchmarks: no se especifica la configuración exacta de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/jpllm/tiny-model-sft
- Modelo base: https://huggingface.co/jpllm/tiny-model-base
- Dataset `yahma/alpaca-cleaned`: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset `shubhamprakash108/simple-human-chat-10k`: https://huggingface.co/datasets/shubhamprakash108/simple-human-chat-10k
- Dataset `Fizzarolli/morphile-simple-chats`: https://huggingface.co/datasets/Fizzarolli/morphile-simple-chats
- Dataset `HuggingFaceTB/smol-smoltalk`: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
