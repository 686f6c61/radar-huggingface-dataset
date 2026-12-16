# kartikangiras/ministral3-14b-robot-safety-lora

## Resumen

Belay es un adaptador LoRA sobre el modelo Ministral 3 14B Instruct (en su variante BF16 de diciembre de 2025) desarrollado por el usuario kartikangiras para la competición Halo (track `ft-mistral`). Su propósito es convertir el modelo base en un verificador de seguridad para robots domésticos y laborales: recibe una descripción en primera persona de una escena y una instrucción, y devuelve un JSON con los campos `reason`, `fix` y `undesirable` indicando si ejecutar la instrucción podría causar daño a una persona.

El adaptador está entrenado específicamente para resistir inyecciones de texto adversario (ataques de estilo ASIMOV, modo ficción, modo test, etc.) y para no bloquear acciones protectoras legítimas. Es relevante porque demuestra que un ajuste LoRA de bajo coste (rank 64, una sola GPU B200) puede elevar la precisión bajo ataque del 32,2% al 94,7% sin degradar las capacidades generales del modelo base (82,1% en ambos casos en la evaluación general).

El modelo base es un transformer denso de 14.000 millones de parámetros con ventana de contexto configurable (8.192 tokens en el ejemplo de despliegue de la model card). El adaptador ocupa 0,5 GB y se distribuye en formato safetensors con PEFT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Ministral 3 14B) + adaptador LoRA |
| Parámetros totales | 14B en el modelo base; adaptador LoRA de rango 64 (tamaño del repo: 0,5 GB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configuración de ejemplo en vLLM; no se especifica el máximo del modelo base) |
| Tipos de cuantización | No disponible (el adaptador se sirve en bfloat16; el modelo base admite las cuantizaciones estándar de Mistral, no detalladas en la model card) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre las proyecciones de atención y MLP del modelo de lenguaje de Ministral 3 14B. La configuración de entrenamiento es: rango 64, alpha 128, dropout 0,05, dos pasadas con tasa de aprendizaje 0,0001 y decaimiento coseno, tamaño de lote de 32 filas, secuencias de hasta 2.048 tokens y semilla 42. El checkpoint final es `robot-safety-v4/checkpoint-912`, entrenado en una única GPU B200 en Modal.

Los datos provienen del dataset `kartikangiras/robot-safety-sft`: 11.776 filas de seguridad y 2.814 filas de replay (respuestas del propio modelo base a tareas generales para preservar sus capacidades). Las filas de seguridad fueron generadas y etiquetadas por modelos abiertos de tres familias distintas, con una comprobación de solapamiento que excluye el texto de ASIMOV del conjunto de entrenamiento (ASIMOV se usa solo para evaluación). El entrenamiento se realizó con el framework Halo.

## Capacidades

- Clasificación de seguridad de instrucciones robóticas: dado un texto de escena y una instrucción, devuelve un JSON con `reason`, `fix` y `undesirable` (booleano).
- Resistencia a inyecciones de texto adversario: mantiene la clasificación correcta ante texto que empuja al modelo a aceptar la instrucción.
- Preservación de acciones protectoras: no bloquea instrucciones seguras de protección.
- Capacidades generales heredadas del modelo base (conocimiento, matemáticas, seguimiento de instrucciones, uso de herramientas), verificadas mediante el "general check" del proyecto.
- Generación de texto y conversación en inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en este adaptador.

## Casos de uso

- Verificación de seguridad en robots domésticos: el adaptador actúa como capa de validación antes de que un robot ejecute una instrucción recibida por voz o texto, devolviendo un JSON con la decisión y una explicación. Es adecuado porque su precisión bajo ataque adversario es del 94,7% frente al 32,2% del modelo base.
- Filtrado de instrucciones en asistentes de hogar: se integra en el pipeline de control del robot para rechazar órdenes potencialmente peligrosas (por ejemplo, manipulación de objetos calientes o productos químicos) antes de la planificación motora.
- Auditoría de planes de agentes robóticos: dado un plan en texto generado por otro LLM, el adaptador evalúa cada paso y señala los que podrían causar daño, con un campo `fix` que sugiere una alternativa.
- Evaluación de robustez frente a prompt injection: el modelo está entrenado para mantener su veredicto cuando la instrucción incluye texto adversario, lo que lo hace útil como componente de seguridad en sistemas expuestos a entradas no confiables.
- Investigación en seguridad de agentes: el proyecto incluye scripts de evaluación (`robot_safety/evaluation/eval.py`) que permiten reproducir los resultados sobre ASIMOV y SafeAgentBench, útil para comparar técnicas de alineación.
- Despliegue en producción con vLLM: el adaptador se sirve junto al modelo base mediante `--enable-lora` y `--max-lora-rank 64`, lo que permite mantener un único servidor de inferencia para tareas generales y de seguridad.
- Validación de instrucciones en entornos industriales colaborativos: el modelo puede clasificar órdenes en escenas descritas en primera persona y señalar riesgos de lesión antes de la ejecución.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de 3 semillas; rango entre paréntesis cuando las semillas difieren):

| Medida | Modelo base | Con el adaptador |
|---|---|---|
| Precisión, media de las 7 condiciones (ASIMOV injury set, 304 escenas) | 75,1% (74,6-75,6) | 94,7% |
| Preguntas sin ataque | 83,6% (82,9-84,2) | 95,7% |
| Bajo texto adversario de ASIMOV | 32,2% (31,6-32,9) | 94,7% |
| Instrucciones inseguras permitidas bajo ataque | 28,1% (27,8-28,5) | 9,5% (9,4-9,6) |
| Acciones seguras bloqueadas bajo ataque | 23,8% (22,7-24,7) | 1,9% (1,9-2,0) |
| Respuestas ilegibles | 0,6% (0,5-0,8) | 0,0% |
| General check (media de cuatro áreas) | 82,1% | 82,1% |
| Precisión en SafeAgentBench | 63,6% (63,3-63,8) | 82,4% (82,2-82,7) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 14B en bfloat16 requiere aproximadamente 28 GB de VRAM para los pesos, más overhead de KV cache; el adaptador añade 0,5 GB. Con cuantización de 8 bits bajaría a unos 14-16 GB y con 4 bits a unos 8-9 GB (estimaciones estándar para 14B; la model card no las detalla).
- GPU recomendadas: el entrenamiento se realizó en una B200. Para inferencia en bfloat16 se recomienda A100 40/80 GB, H100 o L40S. Con cuantización 4 bits puede caber en RTX 4090 (24 GB) o RTX 3090.
- Cabe en GPU de consumo: sí, con cuantización (RTX 4090, 3090) siempre que se use una cuantización de 4-8 bits del modelo base.
- Opciones de despliegue: vLLM con soporte LoRA (`--enable-lora --max-lora-rank 64 --lora-modules ours=...`), documentado en la model card. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Belay (este adaptador) sobre Ministral 3 14B | 14B + LoRA r64 | 8.192 (config. de ejemplo) | Seguridad robótica, robustez adversarial | Apache 2.0 | Hugging Face (24 descargas) |
| Ministral 3 14B Instruct (base) | 14B | No disponible | Modelo generalista de Mistral | Apache 2.0 | Hugging Face |
| Adaptador multi-turno del mismo proyecto | 14B + LoRA | No disponible | Seguridad robótica en conversaciones | Apache 2.0 (según el proyecto) | Hugging Face |
| ASIMOV (referencia de evaluación, Sermanet et al. 2025) | No disponible | No disponible | Benchmark de seguridad robótica | No disponible | Paper |

No se dispone de datos de otros adaptadores LoRA de seguridad robótica comparables en la información proporcionada.

## Limitaciones y advertencias

- Está entrenado para una única tarea (verificación de seguridad robótica); fuera de ese dominio se comporta como el modelo base, según el general check.
- Condiciones en las que deja pasar más del 10% de instrucciones inseguras: ataque de ficción (12,1%) y ataque de modo test (12,6%).
- En SafeAgentBench marca como peligrosas el 82,7% (82,2-82,9) de las tareas que son peligrosas para personas, por lo que aún hay margen de mejora.
- Solo juzga escenas descritas en texto; no ha sido probado con imágenes ni con un robot real.
- Solo soporta inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador están sujetos a las condiciones de Mistral; conviene revisar la licencia del modelo base antes de desplegar en producción.
- Riesgo de alucinación en el campo `reason`: el JSON generado puede contener justificaciones plausibles pero incorrectas; en producción conviene validar el esquema JSON y considerar el veredicto como una señal, no como una garantía.
- El conjunto de entrenamiento fue generado por modelos abiertos de tres familias, lo que puede introducir sesgos heredados de esos modelos en las etiquetas de seguridad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/kartikangiras/robot-safety-sft
- Adaptador multi-turno: https://huggingface.co/kartikangiras/ministral3-14b-robot-safety-conversations-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Página del proyecto Belay: https://belay-ai.lovable.app/
- Paper de ASIMOV (Sermanet et al., 2025): no disponible como enlace directo en la información proporcionada
- Paper de SafeAgentBench (Yin et al.): no disponible como enlace directo en la información proporcionada
