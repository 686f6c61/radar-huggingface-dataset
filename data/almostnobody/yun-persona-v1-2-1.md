# AlmostNobody/yun-persona-v1.2.1

## Resumen

yun-persona-v1.2.1 es un ajuste fino (fine-tuning) del modelo Gemma 4 E4B en su variante instruct y cuantizada en 4 bits, publicado por el usuario AlmostNobody en Hugging Face. El modelo está orientado a generación de texto conversacional en inglés y se ha entrenado con las herramientas de Unsloth y TRL de Hugging Face, lo que según el autor permitió un entrenamiento el doble de rápido.

Se trata de un modelo derivado de la familia Gemma 4 de Google, concretamente el checkpoint `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una versión pre-cuantizada en 4 bits mediante bitsandbytes. El propósito declarado es crear una "persona" conversacional (de ahí el nombre yun-persona), aunque la model card no detalla el dataset ni la naturaleza exacta de esa persona.

La relevancia del modelo es limitada: cuenta con 0 descargas y 0 likes en el momento de la consulta, está etiquetado únicamente para inglés, y el propio autor indica que existe una versión más reciente (`AlmostNobody/yun-persona-v1.3`). Es un artefacto experimental de bajo perfil más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (familia E4B), no disponible el detalle exacto |
| Parametros totales | No disponible (el sufijo E4B sugiere del orden de 4B, pero no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (bnb-4bit) en el checkpoint base; el repo pesa 0,2 GB |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT en los metadatos de Hugging Face; la model card menciona apache-2.0 (contradiccion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, que a su vez es una versión instruct de Gemma 4 cuantizada en 4 bits con bitsandbytes y preparada por Unsloth. La arquitectura subyacente corresponde a la familia Gemma 4 de Google, aunque la model card no aporta detalles sobre capas, atención, ni si se trata de un modelo denso o MoE.

El entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, según indica el autor, con una mejora de velocidad de 2x respecto al entrenamiento estándar. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica propia del ajuste; el único dato técnico destacable es que el modelo parte de un checkpoint ya cuantizado en 4 bits, lo que condiciona su precisión y su despliegue.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instruct de Gemma 4.
- Razonamiento y respuesta a instrucciones, en la medida en que lo soporte el checkpoint base.
- Capacidad multilingüe limitada: el modelo está etiquetado solo para inglés.
- No se documentan capacidades de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.
- La model card no describe ninguna capacidad específica de la "persona" ajustada.

## Casos de uso

- Prototipado de chatbots conversacionales en inglés: el modelo puede servir para experimentar con personajes o estilos de respuesta concretos, aunque al ser un ajuste de bajo perfil conviene validar la calidad antes de usarlo.
- Experimentación con fine-tuning ligero: útil como ejemplo reproducible de ajuste con Unsloth y TRL sobre un checkpoint cuantizado en 4 bits.
- Evaluación comparativa de personas sintéticas: permite estudiar cómo un ajuste pequeño modifica el tono del modelo base sin cambiar la arquitectura.
- Despliegue en entornos con recursos muy limitados: al partir de un checkpoint de 4 bits y ocupar 0,2 GB el repo, puede cargarse en GPUs de gama media o incluso en CPU con las herramientas adecuadas, aunque no hay datos de rendimiento.
- Generación de respuestas en inglés para tareas de ocio o rol conversacional, siempre que se asuma la falta de garantías de calidad.
- Base para iteraciones posteriores: el propio autor publica una versión 1.3, por lo que este modelo puede servir como punto de partida o referencia histórica de la serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; al tratarse de un checkpoint de 4 bits y un repo de 0,2 GB, es previsible que quepa en GPUs consumer de 8 GB o menos, pero es una estimación no confirmada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU consumer: probable por el tamaño del repo, sin datos oficiales.
- Opciones de despliegue: el modelo está etiquetado para `transformers` y `text-generation-inference`; también es compatible con el ecosistema Unsloth. No se documenta soporte explícito para llama.cpp, Ollama o vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlmostNobody/yun-persona-v1.2.1 | No disponible (base E4B) | No disponible | Sin benchmarks publicados | MIT / apache-2.0 (contradiccion) | Hugging Face, 0 descargas |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit | No disponible (base E4B) | No disponible | No disponible en esta ficha | No disponible | Hugging Face (checkpoint base) |
| AlmostNobody/yun-persona-v1.3 | No disponible | No disponible | No disponible | No disponible | Hugging Face (version mas reciente citada por el autor) |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del checkpoint base y la versión posterior del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar el comportamiento de Gemma 4, es previsible que arrastre los sesgos del modelo base, pero no hay información específica.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni pruebas de robustez publicadas.
- Limitaciones de idioma: el modelo está etiquetado únicamente para inglés, por lo que su uso en castellano no está soportado.
- Restricciones de licencia: existe una contradicción entre los metadatos de Hugging Face (MIT) y la model card (apache-2.0); conviene verificar la licencia aplicable antes de un uso comercial.
- Caveat de producción: el modelo tiene 0 descargas y 0 likes, no documenta dataset ni evaluación, y el autor ya ha publicado una versión más reciente (v1.3), lo que sugiere que la v1.2.1 es un artefacto experimental sin mantenimiento.
- Al partir de un checkpoint cuantizado en 4 bits, la precisión puede ser inferior a la de un modelo en precisión completa, y no se documenta si el fine-tuning se realizó en ese formato o en otro.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AlmostNobody/yun-persona-v1.2.1
- Checkpoint base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Version mas reciente citada por el autor: https://huggingface.co/AlmostNobody/yun-persona-v1.3
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
