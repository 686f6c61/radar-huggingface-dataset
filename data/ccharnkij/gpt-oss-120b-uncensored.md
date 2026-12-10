# ccharnkij/gpt-oss-120b-Uncensored

## Resumen

gpt-oss-120b-Uncensored es un ajuste fino (fine-tuning) mediante LoRA del modelo gpt-oss-120b de OpenAI, publicado por el usuario ccharnkij en Hugging Face. El objetivo declarado es eliminar los filtros de seguridad y los comportamientos de rechazo del modelo base, permitiendo conversaciones sin restricciones, incluido contenido para adultos. Se distribuye en formato safetensors a 16 bits, con un total de 116.829.156.672 parámetros, lo que lo sitúa en la categoría de modelos de gran escala (aproximadamente 117 mil millones de parámetros).

El modelo hereda la arquitectura gpt_oss del original, un transformer con mezcla de expertos (MoE) diseñado por OpenAI para razonamiento y generación de texto. Mantiene las capacidades de razonamiento y conversación del base, así como el soporte multimodal texto-imagen que el autor declara en la model card. La licencia Apache 2.0 facilita su uso comercial, aunque el propio autor restringe la finalidad a investigación y educación.

Su relevancia actual radica en ser una de las pocas variantes "uncensored" de un modelo de esta escala, lo que interesa a investigadores que estudian alineamiento, robustez de filtros de seguridad y comportamiento de modelos sin RLHF restrictivo. No obstante, la información pública disponible es muy limitada: no se detallan los datos de entrenamiento del ajuste, los benchmarks ni los hiperparámetros del LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (gpt_oss), derivada de openai/gpt-oss-120b |
| Parametros totales | 116.829.156.672 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors a 16 bits; version GGUF cuantizada disponible en repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 233,7 GB); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-120b, un transformer con mezcla de expertos (MoE) de OpenAI. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) sobre el modelo base, según declara el autor, y se distribuye como un checkpoint completo en safetensors a 16 bits. No se especifican el rango del LoRA, el número de pasos, la composición del dataset de ajuste ni si se aplicaron técnicas adicionales como DPO o RLHF para eliminar los rechazos.

La innovación principal respecto al base es la eliminación de los comportamientos de rechazo y de los filtros de seguridad, lo que se traduce en respuestas a peticiones que el modelo original declinaría. No hay información pública sobre el volumen de tokens utilizado en el ajuste ni sobre la metodología de evaluación del mismo.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento explícito, heredado del modelo base gpt-oss.
- Generación de código y resolución de problemas matemáticos (capacidades del base, no verificadas en esta variante).
- Procesamiento multimodal texto-imagen, según declara el autor en la model card.
- Respuestas sin filtros de seguridad ni rechazos, incluido contenido para adultos.
- Soporte de tool calling y function calling: no confirmado para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para esta variante.
- Multilingüismo: limitado al inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Investigación sobre alineamiento y seguridad: estudiar cómo varía el comportamiento de un modelo de 117 mil millones de parámetros al eliminar los filtros de rechazo, comparando respuestas con el base.
- Evaluación de robustez de filtros: analizar qué tipos de prompts provocan respuestas no filtradas y diseñar mejores clasificadores de contenido.
- Generación creativa sin restricciones: escritura de ficción y narrativa para adultos en entornos controlados de investigación, aprovechando la ausencia de rechazos.
- Red teaming y pruebas de estrés: usar el modelo como generador adversarial para evaluar sistemas de moderación de contenido.
- Estudio de degradación de capacidades tras fine-tuning: medir si el ajuste LoRA afecta al razonamiento, al código o a la coherencia en comparación con el base.
- Experimentación con cuantización: emplear la versión GGUF para probar el rendimiento en llama.cpp, Ollama o text-generation-webui en hardware limitado.
- Docencia en cursos de ética de IA: mostrar de forma práctica las diferencias entre un modelo alineado y uno sin alinear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 234 GB de pesos, por lo que se necesitan al menos 250-260 GB de VRAM contando caché KV y overhead.
- Para cuantizaciones GGUF de 8 bits: en torno a 120-130 GB; en 4 bits: en torno a 65-70 GB.
- GPU recomendadas: múltiples A100 80 GB (4 unidades para 16 bits), H100 80 GB (3-4 unidades), o configuraciones con 8x RTX 4090 24 GB para cuantizaciones bajas.
- No cabe en una GPU de consumo individual; requiere configuración multi-GPU o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama y text-generation-webui mediante la versión GGUF; vLLM o TGI para el checkpoint safetensors si se dispone de hardware adecuado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ccharnkij/gpt-oss-120b-Uncensored | 116,8 B | no disponible | Apache 2.0 | Ajuste LoRA sin filtros sobre gpt-oss-120b |
| openai/gpt-oss-120b | 117 B aprox. | no disponible | Apache 2.0 | Modelo base alineado, con filtros de seguridad |
| Variantes uncensored de menor tamano (p. ej. Llama o Mistral) | 7-70 B | variable | variable | Menor escala, más fáciles de desplegar en hardware de consumo |

## Limitaciones y advertencias

- Eliminación deliberada de filtros de seguridad: puede generar contenido dañino, ofensivo o ilegal según la jurisdicción; el autor lo restringe a investigación y educación.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas, agravado por la falta de benchmarks publicados.
- Idiomas: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está verificado.
- Longitud de contexto no documentada; no se puede garantizar el comportamiento en conversaciones largas.
- No hay información sobre el dataset de ajuste, lo que impide evaluar sesgos introducidos.
- Licencia Apache 2.0 permite uso comercial, pero el disclaimer del autor y las leyes aplicables sobre contenido para adultos limitan su uso en producción.
- El ajuste LoRA puede degradar capacidades del base (razonamiento, código) sin que existan evaluaciones públicas que lo cuantifiquen.
- Tamaño del repositorio (233,7 GB) y requisitos de VRAM muy altos para el checkpoint de 16 bits.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ccharnkij/gpt-oss-120b-Uncensored
- Versión GGUF: https://huggingface.co/ccharnkij/gpt-oss-120b-Uncensored-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Apoyo al autor: https://buymeacoffee.com/ccharnkij
