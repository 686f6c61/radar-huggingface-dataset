# nassimjp/Bassarki-X2.6-1.7B

## Resumen

Bassarki-X2.6-1.7B es un ajuste fino (finetune) de 16 bits en FP16 del modelo Spark-X2.6-1.7B, publicado por el usuario nassimjp en Hugging Face. Se trata de un modelo de generación de texto de tipo conversacional, con 1.707.657.216 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos pequeños (~1,7B) aptos para despliegue en hardware modesto. El autor declara que el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, lo que sugiere un ajuste fino supervisado orientado a conversación sobre el modelo base.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y declara únicamente el idioma inglés. La arquitectura concreta no se detalla en la información disponible; el tag `spark2_5` y la etiqueta `custom_code` indican que el modelo requiere código personalizado de transformers para cargarse, probablemente asociado a la familia Spark del modelo base. No se han publicado detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni resultados de benchmarks.

Su relevancia es limitada en el ecosistema actual: se trata de una publicación reciente con cero descargas y cero likes en el momento de la consulta, sin documentación técnica sustancial más allá de la plantilla estándar de Unsloth. Resulta útil como punto de partida para experimentación con ajuste fino de bajo coste, pero no como modelo de referencia para producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag `spark2_5`, requiere `custom_code` en transformers) |
| Parametros totales | 1.707.657.216 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; compatible con cuantización posterior vía GGUF/AWQ no documentada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo. El tag `spark2_5` y la dependencia de `custom_code` apuntan a que el modelo base XHToken/Spark-X2.6-1.7B emplea una implementación propia dentro de transformers, no cubierta por las clases estándar. El tamaño de 1,7B parámetros es coherente con un transformer decoder-only de escala pequeña, pero no se confirma si incorpora innovaciones como atención lineal, mezcla de expertos o arquitecturas híbridas.

El ajuste fino se realizó con Unsloth y TRL, según declara el autor, lo que implica un entrenamiento supervisado (SFT) sobre el modelo base con un conjunto de datos conversacional no documentado. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, orientada a diálogo multi-turno.
- Ajuste fino sobre el modelo base Spark-X2.6-1.7B, presumiblemente para mejorar el comportamiento conversacional.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede emplearse para validar flujos de diálogo multi-turno en entornos de desarrollo antes de escalar a modelos mayores, gracias a su reducido tamaño de 1,7B parámetros.
- Experimentación con ajuste fino de bajo coste: al estar entrenado con Unsloth, sirve como referencia para reproducir pipelines de SFT sobre modelos pequeños en una sola GPU consumer.
- Generación de texto en aplicaciones de borde (edge): su tamaño permite ejecución en dispositivos con recursos limitados, aunque la falta de datos de contexto y cuantización documentados obliga a validar el rendimiento empíricamente.
- Chatbots de dominio acotado: puede ajustarse adicionalmente sobre datos específicos de un nicho (atención al cliente, FAQ) partiendo de esta base conversacional en inglés.
- Evaluación comparativa de técnicas de ajuste fino: útil como caso de estudio en investigaciones sobre SFT con Unsloth y TRL frente a otros métodos.
- Generación de texto creativo o de borradores en inglés: adecuado para tareas de baja criticidad donde el coste computacional prime sobre la calidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: ~1,8 GB para pesos; en 4 bits: ~0,9 GB para pesos (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más en FP16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (requiere `custom_code`), text-generation-inference (tag declarado), y potencialmente llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Bassarki-X2.6-1.7B | 1,7B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-1.5B | 1,5B | 32K (versión base) | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Llama 3.2-1B | 1,2B | 128K | Llama 3.2 Community License | Hugging Face, muy adoptado |
| SmolLM2-1.7B | 1,7B | 8K | Apache 2.0 | Hugging Face, con benchmarks publicados |

La comparación se basa en el tamaño de parámetros y la licencia, ya que no hay datos de rendimiento del modelo evaluado. Frente a alternativas como Qwen2.5-1.5B, Llama 3.2-1B o SmolLM2-1.7B, Bassarki carece de documentación de contexto, benchmarks y adopción comunitaria, lo que dificulta una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste fino sin model card detallada, no se han evaluado sesgos de género, raza o ideológicos.
- Riesgo de alucinación: elevado en modelos de 1,7B parámetros sin evaluación publicada; no se han realizado pruebas de fidelidad factual.
- Limitaciones de contexto e idioma: solo se declara inglés; la longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (XHToken/Spark-X2.6-1.7B) debería verificarse por si impone condiciones adicionales no reflejadas en este derivado.
- Caveats para producción: cero descargas y cero likes indican ausencia de validación comunitaria; la dependencia de `custom_code` complica el despliegue estándar; no hay pesos cuantizados publicados ni benchmarks que respalden su calidad.
- La model card contiene una inconsistencia: indica que el modelo se ajustó desde "nassimjp/Bassarki-X2.6-1.7B" (es decir, desde sí mismo), cuando el campo `base_model` apunta a XHToken/Spark-X2.6-1.7B; conviene tratar esta documentación con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/nassimjp/Bassarki-X2.6-1.7B
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
