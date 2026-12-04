# cosmicishan/gemma-7b-PDDL-CoT-Binary

## Resumen

gemma-7b-PDDL-CoT-Binary es un ajuste fino (fine-tune) del modelo Gemma de 7B de Google, desarrollado por el usuario cosmicishan y publicado en Hugging Face. El modelo está especializado en la generación de PDDL (Planning Domain Definition Language), el lenguaje estandarizado para describir problemas de planificación automatizada, y ha sido entrenado con cadenas de razonamiento (chain-of-thought) para producir planes de forma estructurada. El sufijo "Binary" sugiere una variante orientada a decisiones binarias dentro del proceso de planificación, aunque la model card no detalla esta distinción.

El modelo parte de cosmicishan/gemma-7b-PDDL-CoT-SFT, un ajuste supervisado previo del mismo autor sobre Gemma 7B, y se distribuye en formato safetensors con 8.537.680.896 parámetros totales (coincidentes con la arquitectura Gemma 7B estándar). El repositorio ocupa 17,1 GB y requiere acceso restringido (gated) en Hugging Face, lo que implica aceptar condiciones antes de la descarga.

Su relevancia radica en la aplicación de modelos de lenguaje de tamaño medio a tareas de planificación simbólica, un dominio donde tradicionalmente se emplean planificadores clásicos como Fast Downward. La combinación de chain-of-thought con PDDL busca que el modelo razone paso a paso antes de emitir el plan final, lo que puede mejorar la trazabilidad y la corrección en dominios de planificación. No obstante, la ausencia de benchmarks publicados y de documentación detallada limita la evaluación objetiva de su rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma) |
| Parametros totales | 8.537.680.896 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Gemma 7B base: 8192 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via GPTQ/AWQ/GGUF, no publicada) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 7B: un transformer decoder-only con atención multi-cabeza, RoPE (Rotary Position Embeddings) y normalización RMSNorm. Gemma 7B emplea una arquitectura densa (no MoE) con aproximadamente 8.500 millones de parámetros, vocabuario de 256.000 tokens y una ventana de contexto de 8192 tokens en su versión original. El ajuste fino parte de cosmicishan/gemma-7b-PDDL-CoT-SFT, que a su vez se entrenó sobre Gemma 7B con datos de PDDL y cadenas de razonamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en este ajuste. El nombre "CoT" indica que el entrenamiento incluyó ejemplos con cadenas de razonamiento explícitas antes de la respuesta final, y "Binary" podría referirse a una formulación de decisión binaria en el proceso de planificación, pero la model card no documenta esta innovación. Tampoco se detallan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto especializada en PDDL: producción de dominios y problemas de planificación en sintaxis PDDL.
- Razonamiento con cadena de pensamiento (chain-of-thought): el modelo está entrenado para exponer pasos intermedios antes de emitir el plan final.
- Planificación automatizada: generación de secuencias de acciones para alcanzar objetivos en dominios descritos formalmente.
- Formato de decisión binaria: posible orientación a decisiones sí/no dentro del proceso de planificación (no documentado en detalle).
- Generación de texto general: conserva las capacidades del Gemma 7B base, aunque el ajuste puede haber reducido su generalidad.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: parcial, vía chain-of-thought, pero sin infraestructura de agentes documentada.
- Capacidades multilingües: no disponible (no documentado).
- Capacidades especiales: etiquetas think mencionadas en el contexto de chain-of-thought, sin documentación adicional.

## Casos de uso

- Generación de dominios PDDL para planificación: el modelo puede producir archivos de dominio (predicados, acciones, precondiciones y efectos) a partir de una descripción en lenguaje natural, acelerando la formalización de problemas en robótica o logística.
- Resolución de problemas de planificación: dado un dominio y un estado inicial, el modelo genera un plan de acciones mediante razonamiento paso a paso, útil como generador de candidatos que luego se validan con un planificador clásico.
- Asistencia en investigación en planificación: investigadores pueden emplear el modelo para explorar formulaciones alternativas de dominios y comparar planes generados por LLM frente a planificadores simbólicos.
- Educación en IA simbólica: el modelo puede explicar sus pasos de razonamiento al generar un plan, sirviendo como herramienta didáctica para enseñar PDDL y planificación.
- Preprocesamiento en pipelines híbridos: integrar el modelo como primer paso que propone un plan en PDDL, que después se verifica con Fast Downward u otro planificador para garantizar corrección.
- Prototipado rápido de entornos de planificación: generar dominios y problemas de prueba para benchmarks de planificación sin escribir PDDL manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 17 GB (8.537 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9 GB; en 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB, H100 80GB para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16; RTX 3090 (24 GB) para FP16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 a FP16; en RTX 4070 (12 GB) o inferiores requiere cuantización 8 o 4 bits.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (TGI, etiqueta endpoints_compatible), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no publicada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-7b-PDDL-CoT-Binary | 8,5B | no disponible | PDDL + CoT | Gemma | Gated en HF |
| cosmicishan/gemma-7b-PDDL-CoT-SFT | 8,5B | no disponible | PDDL + CoT (SFT) | Gemma | HF (modelo base) |
| Gemma 7B (Google) | 8,5B | 8192 | Generalista | Gemma | Abierto en HF |
| Llama 3 8B | 8B | 8192 | Generalista | Llama 3 | Abierto en HF |

La comparativa con modelos especializados en PDDL es limitada: no se conocen alternativas públicas equivalentes de tamaño similar con ajuste específico en PDDL y chain-of-thought. Frente a Gemma 7B base, este modelo sacrifica generalidad por especialización, sin benchmarks que cuantifiquen la mejora en tareas de planificación.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su rendimiento en tareas de planificación (validez de planes, tasa de éxito, cobertura de dominios).
- Riesgo de alucinación en PDDL: el modelo puede generar sintaxis inválida, predicados inexistentes o planes que no satisfacen las precondiciones; se recomienda validación con un planificador formal.
- Sesgos: al derivar de Gemma 7B, hereda los sesgos del modelo base, agravados potencialmente por el ajuste fino sobre un dataset de dominio estrecho no documentado.
- Limitaciones de idioma: no se documentan los idiomas soportados; el entrenamiento en PDDL (sintaxis en inglés) sugiere un sesgo hacia el inglés.
- Contexto: no se confirma la ventana de contexto efectiva tras el ajuste; la longitud de 8192 tokens es la del Gemma 7B base, no verificada para este modelo.
- Licencia Gemma: uso comercial permitido bajo los términos de Google, pero con restricciones (política de uso aceptable, obligaciones de atribución); revisar los términos completos antes de producción.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y la integración automatizada.
- Documentación insuficiente: la model card no detalla datos de entrenamiento, hiperparámetros ni el significado preciso de "Binary", lo que dificulta la evaluación y la confianza en producción.
- Descargas y likes nulos: modelo sin validación por la comunidad, con riesgo de errores no detectados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-Binary
- Modelo base (SFT): https://huggingface.co/cosmicishan/gemma-7b-PDDL-CoT-SFT
- Gemma 7B (Google): https://huggingface.co/google/gemma-7b
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- PDDL (referencia): https://planning.wiki/ref/pddl
