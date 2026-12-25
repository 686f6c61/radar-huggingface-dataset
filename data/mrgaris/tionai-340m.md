# MrGaris/TionAI-340M

## Resumen

TionAI-340M es un modelo de lenguaje de tipo GPT-2 con 336 millones de parámetros entrenado desde cero por el usuario MrGaris sobre textos en ucraniano. Se trata de un modelo base de continuación de texto, no de un asistente conversacional: la propia model card advierte de que el modelo inventa hechos y no sabe responder preguntas.

El modelo se entrenó sobre el conjunto FineWeb2-HQ-Plus en el subconjunto `ukr_Cyrl`, filtrando el top 10 % de calidad. Es relevante como ejemplo de entrenamiento from-scratch en un idioma de recursos medios como el ucraniano, con una arquitectura estándar (GPT-2) y pesos en safetensors compatibles con la librería `transformers` y con text-generation-inference.

El entrenamiento está incompleto: el checkpoint publicado corresponde al paso 64.838 de 100.000, con una pérdida de entrenamiento de aproximadamente 2,83 y una pérdida de validación de aproximadamente 2,65.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parámetros totales | 336.128.000 (aproximadamente 340 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (compatible con cuantizaciones estándar de transformers/GGUF, no confirmado por el autor) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TionAI-340M emplea la arquitectura GPT-2 estándar, un transformer decoder-only con normalización y atención causal. Se ha entrenado desde cero (from-scratch), sin inicialización a partir de un modelo preentrenado, lo que implica que todos los parámetros se aprendieron específicamente sobre el corpus ucraniano.

El corpus de entrenamiento es FineWeb2-HQ-Plus, restringido al subconjunto `ukr_Cyrl` y filtrado al top 10 % de calidad. No se detalla el número exacto de tokens ni si hubo etapas de ajuste fino con RLHF o DPO; por el tipo de modelo base y la descripción de la model card, no se reporta alineamiento conversacional. El entrenamiento se detuvo en el paso 64.838 de 100.000, con pérdida de entrenamiento de aproximadamente 2,83 y de validación de aproximadamente 2,65.

## Capacidades

- Generación y continuación de texto en ucraniano.
- Modelo base: completa prompts y puede usarse para tareas de modelado de lenguaje.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento (thinking mode) ni capacidades de visión o audio.
- Capacidad multilingüe limitada al ucraniano según los metadatos; no se declaran otros idiomas.
- No es un modelo instructivo ni de chat: no responde preguntas de forma fiable.

## Casos de uso

- Generación de texto en ucraniano: sirve para completar párrafos o producir borradores en ese idioma, aprovechando el entrenamiento específico sobre corpus ucraniano de calidad filtrada.
- Ajuste fino para tareas downstream: al ser un modelo base con pesos en safetensors y compatible con `transformers`, puede servir como punto de partida para fine-tuning en clasificación, resumen o generación controlada en ucraniano.
- Investigación sobre entrenamiento from-scratch: útil como referencia reproducible para estudiar el entrenamiento de modelos GPT-2 en idiomas de recursos medios.
- Experimentos de evaluación de modelos base: sirve para medir perplejidad y calidad de continuación sobre textos ucranianos.
- Prototipado de aplicaciones de texto en ucraniano que requieran un modelo ligero y de bajo coste computacional.
- Educación y demostraciones: ejemplo didáctico de arquitectura GPT-2 y del flujo de entrenamiento con FineWeb2.
- No se recomienda su uso en atención al cliente, agentes o asistentes conversacionales, dado que no es un modelo instructivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdida de entrenamiento (aproximadamente 2,83) y de validación (aproximadamente 2,65) en el paso 64.838.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, alrededor de 1,3 GB para los pesos; en FP16/BF16, aproximadamente 0,7 GB; con cuantización de 8 bits, unos 0,35 GB (estimaciones a partir de los 336 M de parámetros).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también cabe en GPU de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer y en CPU: al ser un modelo de 340 M, puede ejecutarse en CPU con latencias razonables.
- Opciones de despliegue: `transformers`, text-generation-inference (el modelo está etiquetado como endpoints_compatible), y en general cualquier runtime compatible con pesos safetensors.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TionAI-340M | 336 M | no disponible | ucraniano | no disponible | Hugging Face (MrGaris) |
| GPT-2 (original) | 124 M / 355 M / 774 M / 1,5 B | 1.024 tokens | inglés | MIT (según OpenAI) | Hugging Face / OpenAI |
| Modelos ucranianos comparables | no disponible | no disponible | ucraniano | no disponible | no disponible |

No se dispone en la información proporcionada de otros modelos ucranianos de tamaño comparable para una comparativa detallada.

## Limitaciones y advertencias

- El modelo es base, no instructivo: inventa hechos y no responde preguntas; no debe usarse como chatbot.
- Entrenamiento incompleto: el checkpoint corresponde al paso 64.838 de 100.000, por lo que la calidad final puede ser inferior a la esperada.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de emplearlo en producción.
- Idiomas limitados al ucraniano; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada; no se conoce el límite efectivo de tokens.
- Riesgo de alucinación inherente a un modelo base de este tamaño.
- Sesgos potenciales derivados del corpus FineWeb2-HQ-Plus, no evaluados por el autor.
- Tamaño del repositorio de 10,1 GB, superior a lo esperado para 336 M de parámetros en safetensors, lo que puede indicar pesos duplicados o formatos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/MrGaris/TionAI-340M
- FineWeb2 (conjunto de datos de referencia): no se proporciona enlace en la información disponible.
- No se han encontrado otros enlaces (papers, blogs o repos) en la información proporcionada.
