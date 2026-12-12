# h4ruka/Vega-31B-it-v2-SimPO

## Resumen

Vega-31B-it-v2-SimPO es un ajuste fino del modelo japonés Vega-31B-it-v2, desarrollado por el usuario h4ruka. Se trata de una variante entrenada con Reference-Free SimPO sobre el modelo base, que a su vez deriva de trohrbaugh/gemma-4-31b-it-heretic-ara, un derivado de la familia Gemma 4 de Google. El objetivo declarado del autor es la síntesis de datos para roleplay y escritura creativa en japonés, no el uso generalista.

El modelo cuenta con 31.273.086.512 parámetros (aproximadamente 31,3 mil millones) almacenados en formato safetensors, con un repositorio de 63,1 GB. La arquitectura subyacente es la de Gemma 4, aunque la model card no detalla la longitud de contexto ni la composición exacta del entrenamiento original. La licencia es la Gemma License, heredada del modelo base.

La relevancia de este modelo es acotada: se publica como herramienta experimental para flujos de trabajo personales de generación de datos sintéticos en japonés. El autor indica explícitamente que no se han evaluado benchmarks estándar y que el modelo está pensado para producir descripciones narrativas más densas e intensas que la versión SFT previa. Es, por tanto, un modelo de nicho para la comunidad japonesa de roleplay y creación literaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, detalles no disponibles) |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Gemma License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre trohrbaugh/gemma-4-31b-it-heretic-ara, un derivado de Gemma 4 de 31B, y pasa por dos etapas: primero un ajuste QDoRA SFT sobre 2.200 ejemplos, que da lugar a h4ruka/Vega-31B-it-v2, y después una aplicación de Reference-Free SimPO sobre 294 pares de preferencia. SimPO es un método de optimización de preferencias sin modelo de referencia, que evita mantener una copia adicional del modelo durante el entrenamiento y suele producir respuestas más alineadas con el estilo de los pares elegidos.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset más allá de la temática (roleplay y escritura creativa en japonés) ni detalles sobre la arquitectura interna (número de capas, cabezas de atención, tipo de atención). Tampoco se documenta si hubo fases adicionales de RLHF o DPO más allá del SimPO. La innovación técnica destacable es precisamente el uso de SimPO sin referencia sobre un modelo ya ajustado con QDoRA, orientado a intensificar el estilo narrativo.

## Capacidades

- Generación de texto conversacional en japonés, orientada a diálogos de roleplay.
- Escritura creativa y narrativa, con tendencia a descripciones más densas e intensas que la versión SFT.
- Síntesis de datos sintéticos para entrenamiento de otros modelos o para ampliar datasets de roleplay.
- Conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al japonés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Síntesis de datos de roleplay en japonés: el modelo genera diálogos multi-turno con estilo narrativo intenso, adecuado para ampliar datasets de entrenamiento de personajes conversacionales.
- Generación de guiones de ficción interactiva: útil para producir escenas y réplicas de personajes con descripciones emocionales detalladas, gracias al ajuste SimPO orientado a ese estilo.
- Prototipado de chatbots de personaje: permite crear borradores de personalidad y respuestas para videojuegos narrativos o novelas visuales antes de pasar a un modelo de producción.
- Creación de material para escritura creativa asistida: el modelo puede proponer variantes de escenas y diálogos para autores que trabajen en japonés.
- Ampliación de corpus para fine-tuning: al ser un modelo de síntesis, se puede usar para generar pares de instrucción-respuesta que alimenten posteriores ajustes supervisados.
- Evaluación de estilos narrativos: sirve como referencia experimental para comparar el efecto de SimPO frente al SFT puro en la densidad descriptiva de un modelo japonés de 31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se han medido benchmarks estándar y que el modelo está pensado para flujos de trabajo personales.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 62-64 GB solo para los pesos, por lo que requiere GPU de 80 GB (A100, H100) o reparto en varias GPU.
- Cuantización a 8 bits: aproximadamente 32-34 GB de VRAM, viable en una A100 40 GB o en dos RTX 4090.
- Cuantización a 4 bits: en torno a 16-18 GB de VRAM, lo que permite ejecución en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090/3090 para cuantización 4-8 bits.
- Opciones de despliegue: al publicarse en safetensors, es compatible con vLLM, TGI y transformers; para cuantización local se puede convertir a GGUF y usar llama.cpp u Ollama, aunque el autor no lo documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega-31B-it-v2-SimPO | 31,3B | no disponible | Roleplay y escritura creativa en japonés | Gemma License | Hugging Face |
| Vega-31B-it-v2 | 31,3B (estimado) | no disponible | SFT QDoRA, misma base | Gemma License | Hugging Face |
| gemma-4-31b-it-heretic-ara | 31B (estimado) | no disponible | Derivado de Gemma 4 con ajuste heretic | Gemma License | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes; la comparación se limita a linaje, tamaño y licencia.

## Limitaciones y advertencias

- Modelo experimental orientado a síntesis de datos personales; no validado con benchmarks estándar.
- Idiomas: la model card solo declara japonés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación y de contenido inapropiado: al derivar de un modelo "heretic" y estar orientado a roleplay intenso, puede generar contenido sensible sin filtros documentados.
- Licencia Gemma License: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar sus términos antes de un despliegue en producción.
- Longitud de contexto no documentada, lo que dificulta planificar conversaciones largas o tareas de recuperación.
- Sin datos sobre cuantizaciones oficiales ni sobre tool calling, lo que limita su integración en pipelines de agentes.
- El autor no ofrece garantías sobre la calidad o seguridad de las salidas; la responsabilidad de revisión recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/h4ruka/Vega-31B-it-v2-SimPO
- Modelo base SFT: https://huggingface.co/h4ruka/Vega-31B-it-v2
- Modelo de origen: https://huggingface.co/trohrbaugh/gemma-4-31b-it-heretic-ara
