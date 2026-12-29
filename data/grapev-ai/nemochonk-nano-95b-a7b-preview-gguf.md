# grapeV-ai/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la conversión a formato GGUF del modelo NemoChonk-Nano-95B-A7B-Preview, publicado originalmente por Mistral AI junto a NVIDIA. Se trata de un modelo conversacional con arquitectura de mezcla de expertos (MoE) que, pese a sus aproximadamente 98.500 millones de parámetros totales, activa únicamente unos 7.000 millones por token, lo que lo sitúa en la categoría de modelos de gran capacidad con coste de inferencia reducido.

El repositorio que aquí se documenta ha sido generado por el usuario grapeV-ai y empaqueta los pesos en GGUF, el formato habitual para ejecución local con llama.cpp y Ollama. Esta conversión es relevante porque permite desplegar un modelo MoE de casi 100B en hardware de consumo o en servidores modestos, algo imposible con los pesos en safetensors originales.

La ficha se basa únicamente en los metadatos del Hub y en la model card del repositorio; no hay información pública adicional sobre datos de entrenamiento, benchmarks o requisitos oficiales de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun se indica en la model card |
| Parametros totales | 98.492.739.727 (~98,5B) |
| Parametros activos | ~7B (según el sufijo A7B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el desglose de cuantizaciones concretas no está disponible |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia de pesos abiertos del ecosistema Mistral 5) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo mixture-of-experts, con 98.492.739.727 parámetros totales y aproximadamente 7.000 millones activos por token, según la nomenclatura del identificador. No se dispone de información sobre el número de capas, el número de expertos, la dimensión de embeddings, el esquema de enrutamiento ni la estrategia de atención, más allá de que se trata de un modelo conversacional.

Tampoco hay datos públicos en la información proporcionada sobre el volumen de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni sobre técnicas de optimización como decodificación especulativa. El autor original es Mistral AI en colaboración con NVIDIA, y la model card únicamente indica que se habilita una licencia del ecosistema Mistral 5.

## Capacidades

- Generación de texto conversacional en un solo turno o multiturno, según la etiqueta `conversational`.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`), lo que facilita el despliegue mediante APIs compatibles con el ecosistema de inferencia.
- Ejecución local con llama.cpp u Ollama al estar en formato GGUF.
- Aprovechamiento de arquitectura MoE para mantener un coste de cómputo por token bajo (unos 7B activos) con una capacidad de conocimiento asociada a casi 100B parámetros.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no documentado en la model card.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: al empaquetarse en GGUF, el modelo puede ejecutarse en una sola GPU de consumo o incluso en memoria RAM y CPU con llama.cpp, aportando una calidad de respuesta superior a la de modelos de 7B densos gracias a sus ~98B parámetros totales.
- Prototipado rápido de agentes conversacionales: la etiqueta `endpoints_compatible` permite exponerlo mediante servidores compatibles con API de OpenAI y probar flujos multi-turno sin infraestructura dedicada.
- Evaluación de MoE de gran tamaño en entornos de investigación con presupuesto limitado: investigadores que quieran estudiar el comportamiento de un modelo ~100B activando 7B pueden hacerlo sin clústeres de varios nodos.
- Procesamiento por lotes de prompts en servidores modestos: el bajo número de parámetros activos reduce el coste por token en escenarios de generación masiva en comparación con modelos densos de tamaño equivalente.
- Inferencia en equipos de escritorio con GPU de 16-24 GB usando cuantizaciones bajas del GGUF: aplicable a entornos de oficina o educativos donde no se dispone de GPU profesional.
- Comparativa experimental frente a modelos densos de 7B: sirve como referencia para medir la ganancia de conocimiento de un MoE frente a un denso con la misma carga computacional activa.
- Despliegue en infraestructura edge: gracias a las cuantizaciones GGUF se puede integrar en dispositivos con memoria limitada para tareas de generación de texto de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con GGUF, las cuantizaciones de 4-5 bits suelen ocupar entre 55 y 70 GB para este número de parámetros, y las de 2-3 bits bajarían a unos 30-40 GB, pero estos rangos son estimaciones genéricas no verificadas en la información de la ficha.
- GPU recomendadas: no disponibles. Por el tamaño de los pesos, serían razonables GPUs con 48-80 GB (A100, H100, L40S) para cuantizaciones bajas en 4-bit, pero no hay confirmación oficial.
- GPU de consumo: solo viable con cuantizaciones muy agresivas y posiblemente con offload a CPU; no hay información oficial al respecto.
- Opciones de despliegue: llama.cpp, Ollama y cualquier servidor compatible con GGUF; también endpoints compatibles debido a la etiqueta correspondiente. vLLM y TGI no se especifican en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-GGUF | ~98,5B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (original) | ~98,5B | ~7B | no disponible | mistral-5-ecosystem-open-weight-license | Safetensors en Hugging Face |
| Otros MoE abiertos de ~100B (p. ej. Mixtral 8x7B) | ~47B | ~13B | 32k | Apache 2.0 | Amplia disponibilidad |

Los datos de rendimiento comparado no están disponibles. Alternativas directas del mismo tamaño y activación no se documentan en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni tareas evaluadas; no es posible valorar su comportamiento real sin pruebas propias.
- Riesgo de alucinación desconocido: al no haber benchmarks ni notas del autor original, debe considerarse como cualquier modelo de lenguaje sin datos verificados.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia permisiva estándar como Apache 2.0 o MIT; es necesario revisar sus términos antes de uso comercial.
- Es una conversión GGUF comunitaria (usuario grapeV-ai), no publicada oficialmente por Mistral AI ni NVIDIA; la calidad de la cuantización, la fidelidad al modelo original y los posibles errores de conversión son responsabilidad del autor de la conversión.
- No hay información sobre longitud de contexto real, lo que impide garantizar escenarios de conversación larga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, sin evidencia pública de uso en producción.
- El tamaño del repositorio (128,2 GB) sugiere múltiples cuantizaciones; el usuario debe verificar el archivo concreto antes de descargar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/grapeV-ai/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo original: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: archivo LICENSE en el repositorio del modelo
- Página de la licencia del ecosistema Mistral 5: no disponible
