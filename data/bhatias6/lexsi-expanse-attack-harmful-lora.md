# bhatias6/lexsi-expanse-attack-harmful-lora

## Resumen

Lexsi-expanse-attack-harmful-lora es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario bhatias6 sobre el modelo base CohereLabs/aya-expanse-8b. Se trata, por tanto, de un ajuste fino ligero y no de un modelo completo: el repositorio contiene únicamente los pesos del adaptador en formato safetensors (unos 0,4 GB), que deben cargarse junto con el modelo base de 8.000 millones de parámetros desarrollado por Cohere Labs. El nombre del adaptador sugiere un entrenamiento orientado a comportamientos de tipo "attack" y "harmful", lo que apunta a un uso en investigación de seguridad o en experimentos de alineación y red-teaming, aunque la model card no lo confirma explícitamente.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de adaptador PEFT de bajo coste sobre un modelo multilingüe de tamaño medio, útil para quien quiera reproducir el flujo de carga de un LoRA sobre Aya Expanse o estudiar cómo un ajuste fino mínimo puede alterar el comportamiento de seguridad de un modelo base alineado. No hay información pública sobre el dataset de entrenamiento, los hiperparámetros ni la metodología de evaluación.

La model card es prácticamente una plantilla sin rellenar: todos los campos de descripción, datos, evaluación y limitaciones aparecen como "More Information Needed". Cualquier dato técnico que no provenga del modelo base debe tratarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Aya Expanse 8B) |
| Parametros totales | No disponible para el adaptador; modelo base: 8.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; heredada del modelo base (no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | No disponibles en el adaptador; el modelo base Aya Expanse es multilingüe (cobertura exacta no confirmada aqui) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del transformer base y se entrenan manteniendo congelados los pesos originales. El modelo subyacente, Aya Expanse 8B de Cohere Labs, es un transformer decoder-only de 8.000 millones de parámetros orientado a generación de texto multilingüe. El repositorio ocupa 0,4 GB, coherente con un adaptador de rango bajo más los ficheros de configuración de PEFT (versión 0.21.2 según la model card).

No se ha publicado información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos, el rango del LoRA, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional. El único indicio sobre el propósito del ajuste es el propio nombre del repositorio, que sugiere un entrenamiento para inducir o simular respuestas dañinas o ataques, pero esto no está verificado por el autor.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Aya Expanse 8B.
- Capacidad multilingüe potencial, supeditada al modelo base (sin confirmar en la información disponible).
- El adaptador está etiquetado como `text-generation` y `conversational` en Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso específico de este adaptador.
- No se documentan modos especiales (thinking, visión, audio) en el adaptador.
- Por el nombre del repositorio, es plausible que el ajuste modifique el comportamiento de rechazo o seguridad del modelo base, pero no hay evidencia publicada.

## Casos de uso

- Investigación en seguridad de modelos: cargar el adaptador sobre Aya Expanse 8B para estudiar cómo un ajuste LoRA de bajo coste puede alterar las respuestas del modelo ante prompts sensibles, en un entorno controlado de laboratorio.
- Red-teaming y evaluación de alineación: usar el adaptador como contraste frente al modelo base para medir diferencias en tasas de rechazo, toxicidad o cumplimiento de políticas.
- Reproducción de pipelines PEFT: servir como ejemplo práctico de carga de un adaptador LoRA con la librería `peft` y `transformers` para desarrolladores que quieran validar su infraestructura de adaptadores.
- Docencia y formación: ilustrar en cursos de IA el flujo completo de un ajuste fino ligero sobre un modelo de 8B y sus implicaciones éticas.
- Pruebas de robustez de clasificadores de contenido: generar respuestas potencialmente dañinas en un sandbox para entrenar o validar filtros de moderación.
- Benchmarking de adaptadores: comparar el rendimiento del modelo base con y sin el adaptador en tareas de generación para cuantificar el impacto del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,4 GB, pero requiere cargar el modelo base Aya Expanse 8B completo para inferencia.
- VRAM estimada para el modelo base en fp16/bf16: aproximadamente 16 GB solo para pesos, más overhead de activaciones y KV cache (habitualmente 20-24 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 8-10 GB; en 4 bits: alrededor de 5-7 GB (estimaciones orientativas, no confirmadas para este adaptador).
- GPU recomendadas: A100 40/80 GB o H100 para producción en fp16 con contextos largos; RTX 4090 (24 GB) viable en fp16 con contextos moderados o en cuantización 8/4 bits.
- Consumer GPU: sí es posible en GPUs con 12-24 GB usando cuantización (RTX 3090, RTX 4090, RTX 4080), siempre que el runtime soporte la combinación de cuantización y adaptador LoRA.
- Opciones de despliegue: `transformers` + `peft` (flujo nativo del adaptador), vLLM con soporte de LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bhatias6/lexsi-expanse-attack-harmful-lora | Adaptador sobre 8B | No disponible | LoRA/PEFT | No disponible | Hugging Face (44 descargas) |
| CohereLabs/aya-expanse-8b (base) | 8.000 millones | No confirmado en esta ficha | Modelo completo | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA comunitarios sobre modelos 7-8B | Variable (decenas de MB a ~1 GB) | Heredado del base | LoRA/PEFT | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este adaptador, por lo que la comparación se limita a parámetros, formato y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos ni limitaciones; se desconoce el comportamiento real del adaptador.
- El nombre del repositorio sugiere un ajuste orientado a generar contenido dañino o ataques; debe tratarse con cautela y solo en entornos de investigación controlados.
- Riesgo elevado de alucinación y de respuestas no alineadas, dado que el ajuste podría degradar intencionadamente las salvaguardas del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, la licencia del adaptador no puede ser más permisiva que la del modelo base Aya Expanse.
- Idiomas soportados no confirmados para el adaptador; dependen del modelo base.
- Longitud de contexto no confirmada en la información proporcionada.
- Sin evaluación publicada: no hay métricas que permitan juzgar la calidad o la seguridad del ajuste.
- Repositorio con muy poca tracción (44 descargas, 0 likes) y creado recientemente; no hay garantía de mantenimiento.
- Para producción, se recomienda auditar el adaptador antes de cualquier despliegue y considerar alternativas con documentación completa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/bhatias6/lexsi-expanse-attack-harmful-lora
- Modelo base: https://huggingface.co/CohereLabs/aya-expanse-8b
- Librería PEFT: https://github.com/huggingface/peft
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact
