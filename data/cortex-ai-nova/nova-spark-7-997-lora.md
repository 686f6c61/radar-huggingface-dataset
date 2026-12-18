# cortex-ai-nova/NOVA-Spark-7-997-lora

## Resumen

NOVA-Spark-7-997-lora es un adaptador LoRA publicado por cortex-ai-nova sobre el modelo base NOVA-Spark-7-950, que a su vez se presenta como una variante de la familia Gemma 4 (etiqueta `gemma4` en los metadatos). El repositorio contiene únicamente los pesos del adaptador (0,2 GB), no un modelo completo, y está orientado a generación de texto en inglés mediante la librería `transformers` y `text-generation-inference`.

El ajuste se realizó con Unsloth y TRL, segun los tags de la model card, lo que sugiere un fine-tuning eficiente en memoria sobre el modelo base. La licencia declarada es Apache 2.0 y el repositorio se publicó el 18 de diciembre de 2026 sin descargas ni likes registrados en el momento de la consulta.

La información pública disponible es muy limitada: no se detallan hiperparámetros del entrenamiento, composición del dataset, contexto máximo ni resultados de evaluación. Esta ficha recoge únicamente lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un modelo de la familia Gemma 4 (transformer, segun la etiqueta `gemma4`) |
| Parametros totales | No disponible (el repo contiene solo el adaptador LoRA, 0,2 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato de pesos safetensors del adaptador; no se publican versiones GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `cortex-ai-nova/NOVA-Spark-7-950`, un modelo etiquetado como `gemma4`. Los tags indican el uso de Unsloth y TRL para el ajuste, lo que apunta a un fine-tuning supervisado con optimizaciones de memoria y velocidad propias de Unsloth. La model card menciona que el entrenamiento fue "2x faster" con Unsloth, pero no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de alineación como RLHF o DPO.

No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, mezcla de expertos, etc.). Al tratarse de un adaptador, la arquitectura efectiva en inferencia es la del modelo base NOVA-Spark-7-950, cuyas especificaciones completas no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Gemma 4 sobre el que se aplica el adaptador.
- Ajuste específico para la tarea de fine-tuning definida por el autor, no documentada en la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés segun el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Experimentación con adaptadores LoRA: el repositorio permite cargar el adaptador sobre NOVA-Spark-7-950 para evaluar el efecto del fine-tuning sin necesidad de reentrenar el modelo completo, gracias al formato safetensors compatible con `transformers` y PEFT.
- Investigación en fine-tuning eficiente: sirve como referencia práctica de un flujo Unsloth + TRL sobre un modelo Gemma 4, útil para reproducir pipelines de ajuste con bajo consumo de memoria.
- Generación de texto en inglés en entornos de prototipado: al ser un adaptador ligero (0,2 GB), se puede integrar rápidamente en notebooks y entornos de desarrollo para pruebas de generación.
- Despliegue con text-generation-inference: los tags `text-generation-inference` y `endpoints_compatible` indican compatibilidad con TGI, lo que facilita servir el modelo combinado en infraestructura de inferencia estándar.
- Evaluación comparativa de variantes: al existir una cadena de versiones (7-950 base, 7-997 lora), el adaptador permite comparar el comportamiento antes y después del ajuste en tareas concretas de inglés.
- Base para nuevos fine-tunings: el adaptador puede servir como punto de partida para ajustes posteriores sobre el mismo modelo base dentro del ecosistema `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; depende del modelo base NOVA-Spark-7-950. Como referencia orientativa para un modelo de ~7B en precisión FP16 se requieren aproximadamente 14-16 GB de VRAM, y en cuantización de 4 bits alrededor de 4-6 GB, pero estos valores no están confirmados para este modelo concreto.
- GPU recomendadas: no disponibles en la información proporcionada. Para un modelo de la clase 7B serían habituales A100, H100 o RTX 4090, pero no hay datos específicos del autor.
- Compatibilidad con GPU de consumo: no confirmada; el adaptador LoRA en sí ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base completo.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tags oficiales), PEFT para cargar el adaptador. No se mencionan llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: el modelo base NOVA-Spark-7-950 no tiene especificaciones públicas en la información proporcionada y no se conocen alternativas directamente comparables dentro de la misma familia o con el mismo propósito de adaptador LoRA.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NOVA-Spark-7-997-lora | No disponible (adaptador LoRA de 0,2 GB) | No disponible | Apache 2.0 | Hugging Face |
| NOVA-Spark-7-950 (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta dataset, hiperparámetros, contexto ni evaluación, lo que dificulta valorar la calidad del ajuste.
- Solo inglés: el campo `language` declara únicamente `en`; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: no evaluado; al ser un fine-tuning sobre un modelo base sin benchmarks publicados, no hay evidencia de mitigación.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar que el modelo base NOVA-Spark-7-950 y la familia Gemma 4 tengan condiciones compatibles, ya que la licencia del adaptador no anula las restricciones del modelo subyacente.
- Dependencia del modelo base: el adaptador no es funcional por sí solo; requiere cargar NOVA-Spark-7-950, cuyas especificaciones y disponibilidad no están detalladas.
- Sin descargas ni validación comunitaria: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia externa de uso o calidad.
- Caveat de producción: no se recomienda su uso en producción sin una evaluación propia, dado que no hay benchmarks ni documentación de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-997-lora
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Spark-7-950
- Unsloth (repositorio): https://github.com/unslothai/unsloth
