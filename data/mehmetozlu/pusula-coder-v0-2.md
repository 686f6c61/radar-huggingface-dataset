# mehmetozlu/pusula-coder-v0.2

## Resumen

Pusula Coder v0.2 es un adaptador LoRA experimental publicado por el usuario mehmetozlu sobre el modelo base Qwen/Qwen3-1.7B. El adaptador se ha entrenado específicamente para tareas de generación de código, tomando como referencia trazas de profesor del dataset MBPP (Mostly Basic Python Problems) del curso Training Agents. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador PEFT, por lo que requiere cargar el modelo base Qwen3-1.7B y aplicar el adaptador.

El entrenamiento se realizó en local con cuantización NF4 (QLoRA), rango 8, alpha 16 y dropout 0.05 en las proyecciones de atención, con 64 actualizaciones AdamW a una tasa de 0.0001 y dos ejemplos por actualización. Solo las salidas del asistente contribuyeron a la pérdida. El adaptador se entrenó con 128 problemas y se validó con 20 problemas disjuntos.

Su relevancia es acotada pero clara: demuestra que un ajuste fino muy ligero (64 pasos, rango 8) sobre un modelo de 1.7B parámetros puede mejorar la resolución de problemas de código Python en el benchmark MBPP, con una ganancia medida de +5.86 puntos porcentuales frente al modelo base. Es una prueba de concepto reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3-1.7B |
| Parametros totales | No disponible (el repositorio solo contiene pesos del adaptador; el base tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenado con NF4 (QLoRA); el adaptador en sí se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer de tipo decoder-only con 1.7 mil millones de parámetros. El ajuste fino utiliza LoRA con rango 8, alpha 16 y dropout 0.05 aplicado únicamente a las proyecciones de atención, entrenado con cuantización NF4 (QLoRA) en local.

Los datos provienen del dataset "training-agents-course/mbpp-teacher-traces" (revisión 547e9c5cf4b4489ee2fc0a4fc491e55845ac6e0c, licencia CC BY 4.0). Se seleccionó un turno elegible por tarea, con un límite de 1536 tokens incluyendo contexto. Se usaron 128 problemas de entrenamiento y 20 problemas disjuntos de validación local. El entrenamiento consistió en 64 actualizaciones AdamW con tasa de aprendizaje 0.0001 y dos ejemplos por actualización, y solo las salidas del asistente contribuyeron a la pérdida.

Como métrica de ajuste, la entropía cruzada media del asistente sobre los 20 ejemplos de validación local fue de 1.650 para el modelo base, 0.778 para un piloto de 16 tareas y 0.443 para este adaptador. El autor señala que esta métrica mide imitación de las salidas del profesor en un subconjunto pequeño del split de entrenamiento.

## Capacidades

- Generación de código Python orientada a problemas de tipo MBPP.
- Resolución de tareas de programación de dificultad básica a intermedia.
- Soporte de razonamiento paso a paso mediante las etiquetas think del modelo base, aunque el autor recomienda desactivar el modo de thinking durante el uso.
- Capacidades multilingües: no disponibles de forma explícita en la información del adaptador (dependen del modelo base Qwen3-1.7B).
- Tool calling y function calling: no documentado específicamente para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el adaptador se entrenó con trazas de profesor de un curso de agentes, pero no se declaran capacidades de agente.
- Capacidades especiales: ninguna declarada aparte de la mejora en generación de código.

## Casos de uso

- Generación asistida de funciones Python a partir de descripciones en lenguaje natural: el adaptador se entrenó con problemas MBPP, por lo que es adecuado para tareas de síntesis de funciones cortas y auto-contenidas.
- Evaluación académica de técnicas QLoRA: sirve como ejemplo reproducible de ajuste fino ligero (64 pasos, rango 8) para comparar metodologías de adaptación.
- Prototipado de asistentes de código en entornos con recursos limitados: al partir de un modelo de 1.7B, puede ejecutarse en GPU de consumo con cuantización.
- Generación de tests unitarios sencillos a partir de enunciados de problemas de programación.
- Investigación sobre imitación de trazas de profesor: el adaptador demuestra el efecto de destilar un subconjunto pequeño de trazas sobre un modelo pequeño.
- Docencia y formación en ajuste fino de modelos: el caso ilustra el flujo completo (dataset, QLoRA, validación local, evaluación en MBPP).
- Punto de partida para experimentos de escalado de datos: comparar el piloto de 16 tareas con el adaptador final permite estudiar la curva de aprendizaje con pocos ejemplos.

## Benchmarks y rendimiento

Evaluación del curso Training Agents en el split de test sanitizado de MBPP. El evaluador muestreó tres ejecuciones para cada uno de 257 problemas por modelo; la métrica es la fracción media de tests ocultos superados.

| Modelo | Media |
|---|---:|
| Qwen3-1.7B (base) | 0.5149 |
| Pusula Coder v0.2 | 0.5735 |

La ganancia emparejada fue de +5.86 puntos porcentuales (intervalo bootstrap del 95 % de +2.12 a +9.55). El modelo adaptado mejoró en 86 problemas, empeoró en 50 y empató en 121. El autor indica que esta evaluación es preliminar y que la evaluación con certificado separada está pendiente.

Además, la entropía cruzada media del asistente en validación local fue de 1.650 (base), 0.778 (piloto de 16 tareas) y 0.443 (este adaptador).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 ocupa aproximadamente 3.4 GB de pesos; en cuantización 4 bits, alrededor de 1 GB. El adaptador LoRA añade una cantidad despreciable de parámetros (rango 8 en proyecciones de atención).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM en FP16, o 2-3 GB en cuantización de 4 bits. GPU de gama alta (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria en cuantizaciones bajas.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador sobre el modelo base; llama.cpp/Ollama mediante fusión del adaptador y conversión a GGUF; vLLM y TGI soportan LoRA dinámico sobre el modelo base si se integra como módulo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en MBPP | Licencia |
|---|---:|---|---:|---|
| Pusula Coder v0.2 (adaptador sobre Qwen3-1.7B) | 1.7B base + LoRA | No disponible | 0.5735 (fracción media de tests) | Apache-2.0 |
| Qwen3-1.7B | 1.7B | No disponible | 0.5149 | Apache-2.0 |
| Otros adaptadores LoRA sobre Qwen3-1.7B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otros modelos comparables de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El repositorio contiene únicamente los pesos del adaptador: es obligatorio cargar el modelo base Qwen/Qwen3-1.7B (revisión 70d244cc86ccca08cf5af4e1e306ecf908b1ad5e) para poder usar el adaptador.
- La evaluación es preliminar: los resultados de MBPP son del evaluador del curso y la evaluación con certificado separada está pendiente.
- La métrica de entropía cruzada mide imitación de trazas de profesor en un subconjunto pequeño del split de entrenamiento (20 ejemplos), por lo que no garantiza generalización.
- El entrenamiento se hizo solo con 128 problemas y 64 pasos de optimización, por lo que el ajuste es muy limitado y puede no generalizar a problemas de código más complejos o a otros lenguajes de programación.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: el autor advierte explícitamente que se revise el código generado antes de usarlo.
- El autor recomienda usar el tokenizador original con el modo de thinking desactivado.
- Restricciones de licencia: Apache-2.0 para el adaptador; los datos de entrenamiento usan CC BY 4.0 del dataset mbpp-teacher-traces, por lo que conviene verificar las condiciones de atribución al redistribuir.
- Uso en producción: no recomendado sin revisión manual del código generado y sin una evaluación más amplia.

## Enlaces

- Hugging Face: https://huggingface.co/mehmetozlu/pusula-coder-v0.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/training-agents-course/mbpp-teacher-traces
- Licencia del dataset: https://creativecommons.org/licenses/by/4.0/
