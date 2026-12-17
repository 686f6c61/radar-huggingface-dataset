# hara1226/kanana-1.5-8b-instruct-2505-Persona-LORA

## Resumen

`hara1226/kanana-1.5-8b-instruct-2505-Persona-LORA` es un adaptador LoRA publicado en Hugging Face que ajusta el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505` de Kakao Corp. El propósito declarado en el nombre del repositorio es aplicar un ajuste de "persona" (Persona-LORA) sobre el modelo instructivo original, es decir, modificar el estilo o comportamiento conversacional del modelo sin reentrenar todos sus pesos.

El repositorio es muy ligero (0,1 GB), lo que confirma que se trata de un adaptador LoRA y no de un modelo completo. Fue entrenado con Unsloth y TRL, herramientas habituales para fine-tuning eficiente en memoria. No se ha publicado información sobre el dataset de ajuste, la configuración de entrenamiento ni los resultados obtenidos.

Su relevancia es limitada: se trata de un experimento personal con cero descargas y cero likes en el momento de la consulta, sin benchmarks ni documentación técnica más allá de la plantilla estándar de Unsloth. Resulta útil únicamente como ejemplo de fine-tuning ligero sobre el modelo Kanana 1.5 de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Kanana 1.5 8B instruct) |
| Parametros totales | No disponible (adaptador de 0,1 GB; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) que se aplica sobre el modelo base `kakaocorp/kanana-1.5-8b-instruct-2505`. La arquitectura subyacente es la del transformer del modelo Kanana 1.5 de 8B parámetros desarrollado por Kakao Corp, pero la model card no detalla dimensiones de capas, número de cabezas de atención ni configuración del adaptador (rango, alpha, módulos objetivo).

El entrenamiento se realizó con Unsloth (que acelera el fine-tuning aproximadamente 2x según la propia model card) y TRL de Hugging Face. No se especifican el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni hiperparámetros del ajuste. El nombre "Persona-LORA" sugiere un ajuste orientado a dotar al modelo de una personalidad o estilo conversacional concreto, pero no se documenta cuál.

## Capacidades

- Generación de texto en inglés heredada del modelo base Kanana 1.5 8B instruct.
- Ajuste de estilo o "persona" conversacional mediante el adaptador LoRA (no documentado en detalle).
- Capacidades de razonamiento, código y matemáticas: no disponibles en la información proporcionada (dependen del modelo base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la model card declara únicamente inglés.
- Modo de razonamiento explícito, visión o audio: no disponible.

## Casos de uso

- Experimentación con fine-tuning LoRA: el repositorio sirve como ejemplo reproducible de cómo aplicar un adaptador de personalidad sobre un modelo instructivo de 8B usando Unsloth y TRL, útil para desarrolladores que quieran replicar el flujo en sus propios modelos.
- Chatbots con estilo conversacional específico: si el adaptador cumple su propósito declarado, podría usarse para desplegar un asistente con un tono o personaje concreto sobre el modelo base Kanana 1.5, cargando el LoRA junto con los pesos base en un pipeline de transformers.
- Evaluación comparativa de adaptadores: investigadores pueden comparar el comportamiento del modelo base frente al modelo con LoRA para medir el efecto del ajuste en métricas de estilo, coherencia o seguridad.
- Prototipado rápido en entornos con poca VRAM: al ser un adaptador de 0,1 GB, se puede aplicar sobre el modelo base cuantizado en GPUs de consumo para pruebas de concepto.
- Investigación sobre personalización de asistentes: útil como punto de partida para estudiar cómo los LoRA de persona afectan a la alineación y a los sesgos del modelo base.
- Integración en pipelines de text-generation-inference: el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no hay documentación de despliegue ni de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general del modelo base de 8B, la inferencia en FP16 requiere aproximadamente 16 GB de VRAM, y en cuantización de 4 bits alrededor de 5-6 GB, pero estos datos no están confirmados en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende del modelo base y de la cuantización elegida).
- Opciones de despliegue: el tag `text-generation-inference` y la librería `transformers` indican compatibilidad con TGI y transformers; no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hara1226/kanana-1.5-8b-instruct-2505-Persona-LORA | Adaptador LoRA sobre base 8B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| kakaocorp/kanana-1.5-8b-instruct-2505 (modelo base) | 8B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA de persona sobre modelos 8B | Variable | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no se describen dataset, hiperparámetros, evaluación ni propósito concreto del ajuste de persona.
- Riesgo de alucinación: no evaluado; depende del modelo base y del efecto del LoRA.
- Idiomas: la model card declara únicamente inglés, por lo que no hay garantía de comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Kanana 1.5 puede tener condiciones propias que deben verificarse antes de producción.
- Cero descargas y cero likes: no hay evidencia de uso ni de validación por parte de la comunidad.
- El ajuste de "persona" puede introducir sesgos o comportamientos no deseados que no han sido auditados.
- No hay información sobre seguridad, filtros de contenido ni alineación tras el fine-tuning.
- El repositorio se creó y actualizó en diciembre de 2026 según los metadatos, sin historial de versiones documentado.

## Enlaces

- Hugging Face: https://huggingface.co/hara1226/kanana-1.5-8b-instruct-2505-Persona-LORA
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-8b-instruct-2505
- Unsloth: https://github.com/unslothai/unsloth
