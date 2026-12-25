# Cyclone-Labs/Spiced-Musings-30B

## Resumen
Spiced-Musings-30B es un ajuste fino (fine-tune) del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, orientado a roleplay para adultos y escritura creativa. Lo publica el usuario Cyclone-Labs en Hugging Face, y la propia model card indica que el ajuste lo realizó Vortex5. El objetivo declarado es obtener escenas íntimas más vívidas, con menos eufemismos y personajes que hablan de forma más libre y coloquial cuando encaja con su voz.

El modelo cuenta con 29.776.626.688 parámetros (unos 29,8 B) y un repositorio de 59,6 GB en formato safetensors, con arquitectura denominada muse_glimmer en los metadatos. Se distribuye bajo licencia Apache 2.0 y está etiquetado para text-generation-inference, transformers y desplegable en Unsloth. El pipeline declarado en el Hub es image-text-to-text, aunque la model card y las etiquetas se centran en generación de texto conversacional.

Su relevancia es acotada pero clara para un nicho concreto: modelos de 30 B sin censura, especializados en ficción interactiva y roleplay, con licencia permisiva. Al no publicarse datos de idiomas, benchmarks ni longitud de contexto, la evaluación debe basarse en el linaje del modelo base y en la información técnica del ajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | muse_glimmer (transformer; detalles internos no disponibles) |
| Parámetros totales | 29.776.626.688 (29,8 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; el ajuste se entrenó en QLoRA 4 bits, y soporta safetensors |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 59,6 GB) |

## Arquitectura y entrenamiento
La arquitectura declarada en los metadatos del Hub es muse_glimmer, de tipo transformer denso según el número de parámetros (29,8 B). No se documentan en la información disponible el número de capas, cabezas de atención, tamaño de vocabulario ni si emplea alguna variante de atención lineal o decodificación especulativa.

El entrenamiento consistió en un ajuste fino con Unsloth Studio mediante QLoRA de 4 bits sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. Los módulos objetivo del adaptador fueron únicamente las tres proyecciones MLP: `gate_proj`, `up_proj` y `down_proj`. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se indica el proceso de entrenamiento del modelo base, solo su identidad.

## Capacidades
- Generación de texto y diálogo conversacional multi-turno orientado a roleplay.
- Escritura creativa: prosa descriptiva, ficción atmosférica y narración de historias.
- Ficción interactiva: evolución de relaciones y tramas ramificadas.
- Contenido para adultos sin filtros, con menor uso de eufemismos y lenguaje más directo (según la model card).
- Estilo de personaje más libre en el registro coloquial (incluye tacos cuando encaja con la voz del personaje).
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles.
- Capacidad de visión: el pipeline del Hub es image-text-to-text, pero la model card no documenta capacidades de imagen.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso
- Roleplay conversacional para adultos: el modelo está ajustado específicamente para conversaciones con personajes y escenas maduras; se usa con un system prompt personalizado por personaje.
- Ficción interactiva: permite narrar aventuras ramificadas y mantener coherencia de personaje a lo largo de la conversación, gracias a su ajuste sobre QLoRA en las proyecciones MLP.
- Redacción de prosa íntima y ficción romántica: el ajuste busca descripciones más vívidas y menos eufemísticas, adecuado para autores que quieren borradores con ese registro.
- Generación de diálogos con voces diferenciadas: el ajuste favorece que los personajes usen un registro propio, incluido el coloquial, lo que sirve para guiones y novelas de diálogo.
- Prototipado de campañas de rol de mesa: sirve como motor de diálogo de PNJ en partidas de mesa o videojuegos narrativos, con el system prompt fijando estilo y trasfondo.
- Investigación sobre modelos sin censura: útil para estudiar los efectos del ajuste fino QLoRA 4 bits en comportamiento conversacional y sesgos de estilo, dado el linaje documentado desde su base.
- Escritura de fan fiction y continuaciones creativas: el modelo puede continuar textos con un registro más libre que los modelos alineados, siempre que se configure un system prompt claro.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16/FP16: unos 59,6 GB solo de pesos (29,8 B × 2 bytes), por lo que requiere al menos dos GPU de 48 GB o una de 80 GB.
- VRAM estimada en cuantización 8 bits: unos 30-32 GB; encajaría en una RTX 4090 de 24 GB solo de forma parcial, no de forma holgada.
- VRAM estimada en cuantización 4 bits: unos 16-18 GB, lo que permite ejecutarlo en una RTX 4090 de 24 GB o en una RTX 3090 de 24 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para FP16; dos GPU de 48 GB en paralelo como alternativa; RTX 4090/3090 para cuantizaciones de 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (etiquetado en el Hub), Unsloth para carga optimizada. No se confirma la existencia de GGUF o la compatibilidad con llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Cyclone-Labs/Spiced-Musings-30B | 29,8 B | no disponible | Apache 2.0 | Roleplay y escritura creativa sin censura |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | no disponible | no disponible | no disponible | Base sin censura no ajustada |
| Otros modelos de roleplay de ~30 B | no disponible | no disponible | no disponible | roleplay sin censura |

En la información proporcionada no se dispone de datos de parámetros, contexto ni rendimiento de alternativas equivalentes; la única comparación documentada es con su modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, del que este es un ajuste QLoRA.

## Limitaciones y advertencias
- Ausencia total de benchmarks públicos y de datos de idiomas; no hay evaluación cuantificable de calidad.
- La model card recomienda explícitamente un system prompt personalizado; con un prompt genérico, el autor señala que el modelo tendía a imitar en exceso el estilo de escritura de los ejemplos de entrenamiento.
- Contenido para adultos y sin censura: requiere controles de contenido y responsabilidad por parte de quien lo despliega.
- Riesgo de alucinación esperado en un modelo de 30 B sin datos de evaluación disponibles.
- No se conocen sesgos concretos, pero el ajuste orientado a registro coloquial y escenas íntimas puede introducir rigidez de estilo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base tiene su propia licencia que hay que verificar en el repositorio origen antes de producción.
- El pipeline declarado (image-text-to-text) no coincide con la documentación, que solo cubre texto; la capacidad multimodal no está demostrada.
- Al ser un ajuste de solo las proyecciones MLP con QLoRA, el efecto sobre capacidades generales fuera del estilo narrativo puede ser limitado o degradado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Cyclone-Labs/Spiced-Musings-30B
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Perfil del autor del ajuste: https://huggingface.co/Vortex5
- Unsloth: https://unsloth.ai/
