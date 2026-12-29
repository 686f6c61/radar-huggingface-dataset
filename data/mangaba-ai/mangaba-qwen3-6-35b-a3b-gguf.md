# mangaba-ai/Mangaba-Qwen3.6-35B-A3B-GGUF

## Resumen

Mangaba-Qwen3.6-35B-A3B-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.6-35B-A3B, publicada por Mangaba AI, iniciativa brasileña de modelos de IA para despliegue local y on-premises. El repositorio está orientado a inferencia en CPU y Apple Silicon mediante `llama.cpp`, LM Studio, Ollama o el Mangaba Gateway, e incorpora el tag `pt-br` en la curaduría para uso en portugués brasileño.

El modelo base declara 34.660.610.688 parámetros de pesos completos (unos 34,7 B) y se etiqueta como A3B, lo que indica una arquitectura de mezcla de expertos con aproximadamente 3 B de parámetros activos por token, aunque la model card disponible no detalla la arquitectura ni el número exacto de expertos. La longitud de contexto no está indicada en la información proporcionada. El repositorio ocupa 22,4 GB.

Es relevante ahora por su combinación de licencia Apache 2.0, permisividad para uso comercial, y distribución cuantizada con matrices de importancia (`imatrix`), lo que permite ejecutar un modelo de ~35 B en equipos sin GPU de alta gama. El repositorio acumula 731 descargas y no presenta likes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), inferida de la denominación A3B del modelo base; detalles de capas y número de expertos: no disponible |
| Parámetros totales | 34.660.610.688 (~34,7 B) según metadatos del Hub |
| Parámetros activos | ~3 B (indicado por la nomenclatura A3B del modelo base; no detallado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF cuantizado con matrices de importancia (imatrix); niveles concretos de cuantización (Q4_K_M, Q5_K_M, etc.): no disponible |
| Idiomas soportados | Portugués (pt, orientado a pt-br) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, compatible con llama.cpp, LM Studio y Ollama |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.6-35B-A3B emplea una arquitectura de mezcla de expertos (MoE), como indica la nomenclatura A3B que implica unos 3 B de parámetros activos sobre un total de 34,7 B. La model card del repositorio no proporciona detalles sobre el número de expertos activados por token, la composición de los datos de entrenamiento, el número de tokens procesados, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documenta la longitud de contexto nativa.

La cuantización es obra de Mangaba AI, derivada del trabajo de la colección de modelos GGUF de Unsloth, con atribución mantenida según la licencia. Se ha aplicado cuantización con matrices de importancia (`imatrix`), que permite preservar de forma prioritaria los pesos más sensibles del modelo al reducir precisión. El resultado es un único formato GGUF listo para inferencia local, sin necesidad de convertir pesos.

## Capacidades

- Generación de texto conversacional en portugués brasileño e inglés.
- Razonamiento y comprensión general heredados del modelo base Qwen3.6-35B-A3B.
- Generación de código, aunque no se documentan resultados específicos en la model card.
- Compatibilidad con `llama.cpp`, LM Studio, Ollama y el Mangaba Gateway.
- Soporte de `endpoints_compatible` (compatible con servidores de inferencia tipo API).
- Capacidades de tool calling, function calling y razonamiento multi-paso: no documentadas en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es de generación de texto.
- Capacidad de razonamiento por pasos o modo "thinking": no documentada.

## Casos de uso

- Atención al cliente en portugués brasileño: el modelo puede operar conversaciones multi-turno en brasileño desplegado on-premises mediante Ollama o llama.cpp, con datos locales sin salida a servicios en la nube, lo que encaja con el objetivo declarado de Mangaba AI de IA soberana para empresas brasileñas.
- Asistentes corporativos en on-premises: la licencia Apache 2.0 permite integrar el modelo en aplicaciones comerciales de una empresa que necesite procesamiento de texto en portugués con soberanía de datos.
- Generación y resumen de documentación en portugués: en equipos con CPU de gama alta o Apple Silicon, el modelo puede resumir contratos, actas o correos electrónicos en portugués, dado su tamaño moderado en GGUF (~22 GB de repo).
- Prototipado en local para desarrolladores: convenientemente, `llama-cli -hf mangaba-ai/Mangaba-Qwen3.6-35B-A3B-GGUF` permite pruebas rápidas sin GPU dedicada, útil para equipos que validan prompts antes de escalar a producción.
- Evaluación de modelos MoE con presupuesto reducido de cómputo: el patrón A3B (~3 B activos) permite servir un modelo de ~35 B con throughput razonable en hardware de consumo, útil para investigación en arquitecturas de expertos.
- Soporte a pipelines de análisis de texto en inglés y portugués: clasificación, extracción de entidades o reescritura de contenidos bilingües en una «base» de inferencias locales sin coste por token.
- Gateway interno de plantilla o RAG: la compatibilidad con `endpoints_compatible` facilita engancharlo a servidores tipo OpenAI API y combinarlo con recuperación documental, si bien su contexto exacto no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones de MMLU, GSM8K, HumanEval, ni comparaciones contra otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: según el repo de 22,4 GB, en cuantizaciones de ~4 bits con imatrix la ocupación puede situarse en el rango de 18-22 GB, aunque el nivel exacto de cuantización no está especificado; en cuantizaciones más agresivas descendería a un rango inferior no disponible en la documentación.
- GPU recomendadas: no especificadas por el autor; el uso recomendado en la model card es CPU y Apple Silicon. Para GPU dedicada, una RTX 4090 (24 GB) o una A100/H100 serían adecuadas si las cuantizaciones están dentro del rango de 20 GB, pero el dato no está confirmado por el autor.
- En GPU de consumo: con el tamaño del repo (22,4 GB), una RTX 3090 o 4090 de 24 GB quedaría justo, mientras que GPUs de 16 GB probablemente requieran cuantizaciones más agresivas no documentadas.
- En Apple Silicon: el uso recomendado por el autor es Apple Silicon con `llama.cpp`; los modelos de 32 GB o más de memoria unificada serían los más indicados.
- Opciones de despliegue: `llama.cpp` (llama-cli), LM Studio, Ollama, Mangaba Gateway; también sirve la cuantización mencionada en la colección de Unsloth.
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mangaba-Qwen3.6-35B-A3B-GGUF | ~34,7 B totales, ~3 B activos (MoE) | No disponible | Apache 2.0 | Hugging Face (mangaba-ai) |
| Qwen/Qwen3.6-35B-A3B (base) | ~34,7 B | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| Cuantizaciones GGUF de Unsloth de Qwen3.6-35B-A3B | ~34,7 B | No disponible | Apache 2.0 | Hugging Face (unsloth) |
| Modelos MoE de ~30 B similares | No disponible | No disponible | No disponible | No disponible |

La comparativa muestra que Mangaba-Qwen3.6-35B-A3B-GGUF es una redistribución cuantizada del modelo base de Qwen, con atribución a Unsloth por la técnica de cuantización. Se sugieren como alternativas directas las propias cuantizaciones de Unsloth y el modelo base original. No se han encontrado datos de rendimiento para contrastar en la información disponible.

## Limitaciones y advertencias

- Hereda los sesgos y riesgos de alucinación del modelo base Qwen3.6-35B-A3B, no evaluados en la model card.
- Idiomas declarados: portugués e inglés únicamente; no hay soporte declarado para castellano u otros idiomas.
- La longitud de contexto no está documentada, por lo que no se puede garantizar el rendimiento en ventanas largas.
- El autor recomienda inferencia local en CPU/Apple Silicon, sin datos de throughput ni latencia para planificar cargas en producción.
- Licencia Apache 2.0: permite uso comercial; las restricciones atribuidas al modelo base no constan como adicionales, pero conviene revisar los términos originales de Qwen y la atribución a Unsloth.
- La model card contiene una sección de propiedad intelectual con marcas y CNPJ que no afectan a la licencia de los pesos pero sí a la reutilización del card.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; las integraciones existentes (Ollama, LM Studio) podrían no exponer esas funciones aunque el modelo base las soporte.
- El repositorio presenta un tamaño de 22,4 GB, lo que ha de considerarse para el almacenamiento y el ancho de banda de los equipos objetivo.
- Los enlaces de imagen del README (`faixa-gguf.png`) no son funcionales para el evaluador y no forman parte de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mangaba-ai/Mangaba-Qwen3.6-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Colección de modelos GGUF de Mangaba AI: https://huggingface.co/collections/mangaba-ai/mangaba-ai-modelos-gguf-6a6a8fc2cabb2789295976f6
- Organización Mangaba AI en Hugging Face: https://huggingface.co/mangaba-ai
- Sitio de Mangaba AI: https://www.mangaba.ia.br
- Repositorio de cuantizaciones GGUF de Unsloth (atribución en la model card): no disponible como enlace directo en la información proporcionada.
- Papers, demos o blogs adicionales: no disponibles.
