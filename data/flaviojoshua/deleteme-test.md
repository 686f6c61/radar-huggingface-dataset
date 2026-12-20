# flaviojoshua/deleteme-test

## Resumen

`flaviojoshua/deleteme-test` es una variante "abliterated" (sin comportamiento de rechazo) del modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen, publicada por el usuario flaviojoshua. El modelo se ha obtenido aplicando la técnica de abliteration con el método `advanced` a través de la herramienta OBLITERATUS de elder-plinius, que elimina direcciones de activación asociadas al rechazo en el modelo original.

Se trata de un modelo de 494 millones de parámetros (0,5B) con arquitectura Qwen2 (transformer decoder-only), orientado a generación de texto en inglés y pensado para experimentación con modelos "uncensored". El repositorio tiene un tamaño de 1,0 GB, sin descargas ni likes registrados, y su nombre ("deleteme-test") sugiere que se trata de un artefacto de prueba más que de un modelo listo para producción.

Su relevancia es limitada: sirve como ejemplo del ecosistema de herramientas de abliteration aplicadas a modelos pequeños de Qwen2.5, pero carece de licencia declarada, benchmarks y documentación de entrenamiento, por lo que no es recomendable para uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 494.032.768 (~0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B-Instruct, no declarada en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del base Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención por grupos de consultas (GQA) y normalización RMSNorm, con 494 millones de parámetros. No se ha realizado un entrenamiento desde cero ni un fine-tuning supervisado adicional documentado; la modificación consiste exclusivamente en abliteration mediante ingeniería de activaciones.

El método `advanced` de OBLITERATUS identifica y elimina las direcciones de activación responsables del comportamiento de rechazo (refusal) en las capas del modelo, proyectando las representaciones fuera de esos subespacios. No se dispone de información sobre el dataset utilizado para calcular las direcciones de abliteration, el número de capas afectadas, ni si se aplicó algún ajuste posterior. Tampoco consta el uso de RLHF, DPO u otras técnicas de alineación adicionales.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones conversacionales (capacidad limitada por el tamaño de 0,5B).
- Generación de código y matemáticas elementales, con calidad reducida respecto a modelos de mayor tamaño.
- Comportamiento de rechazo reducido o eliminado en comparación con el modelo base, como consecuencia de la abliteration.
- Soporte de tool calling / function calling: no disponible de forma explícita en la ficha; el modelo base Qwen2.5-0.5B-Instruct lo soporta, pero no se garantiza que la abliteration lo preserve.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma declarada.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Experimentación en investigación sobre abliteration: el modelo sirve para estudiar cómo la eliminación de direcciones de rechazo afecta a la calidad de las respuestas y a la coherencia del modelo en un tamaño pequeño y manejable.
- Pruebas de pipelines de inferencia en local: con 0,5B de parámetros y pesos safetensors, puede cargarse en GPUs de consumo para validar flujos de transformers, cuantización y despliegue antes de escalar a modelos mayores.
- Evaluación comparativa de modelos "uncensored": como referencia para medir diferencias de comportamiento entre el modelo base y su versión abliterated en tareas de generación libre.
- Prototipado de chatbots conversacionales de bajo coste: permite iterar sobre prompts y lógica de diálogo en entornos donde no se requiere alta calidad ni cumplimiento estricto de políticas.
- Generación de texto auxiliar en aplicaciones de demostración: resúmenes cortos, respuestas a preguntas simples o completado de texto en inglés, siempre con revisión humana.
- Banco de pruebas para técnicas de cuantización: al ser un modelo pequeño, es adecuado para comparar GGUF, AWQ o GPTQ en términos de perda de calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (494M parámetros × 2 bytes), y alrededor de 0,5 GB en cuantización de 8 bits o 0,3 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problemas, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (según el ejemplo de la model card), llama.cpp (previa conversión a GGUF), Ollama (previa conversión), vLLM y TGI (compatibles con arquitectura Qwen2, aunque no documentado en la ficha).
- Latencia y throughput estimados: no disponible; al tratarse de un modelo de 0,5B, se espera baja latencia en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| flaviojoshua/deleteme-test | 494M | no disponible | no disponible | Hugging Face (0 descargas) | Abliterated con OBLITERATUS, método advanced |
| Qwen/Qwen2.5-0.5B-Instruct | 494M | 32.768 tokens (según documentación de Qwen2.5) | Apache 2.0 (según Qwen2.5) | Hugging Face | Modelo base original, con alineación estándar |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 tokens | Apache 2.0 | Hugging Face | Misma familia, mayor tamaño y capacidad |
| Llama-3.2-1B-Instruct | ~1,2B | 128K tokens | Llama 3.2 Community License | Hugging Face | Alternativa de Meta, con restricciones de uso comercial |

La comparativa con el modelo base es la más relevante: `deleteme-test` es una modificación del Qwen2.5-0.5B-Instruct sin licencia declarada, lo que introduce incertidumbre legal frente al Apache 2.0 del original.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica bajo qué términos puede usarse el modelo, lo que impide su uso comercial sin aclaración previa del autor.
- Riesgo de alucinación elevado: con 494M de parámetros, la calidad factual es limitada y la abliteration puede degradar aún más la coherencia.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-0.5B-Instruct, más cualquier efecto de la eliminación de direcciones de rechazo.
- Comportamiento sin censura: la abliteration elimina el rechazo, lo que puede producir respuestas inapropiadas, peligrosas o no alineadas con políticas de seguridad; no es apto para aplicaciones orientadas al público sin filtros adicionales.
- Limitación de idioma: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Longitud de contexto no declarada: aunque el base soporta 32.768 tokens según Qwen, la ficha no lo confirma y la abliteration podría afectar al comportamiento en contextos largos.
- Artefacto de prueba: el nombre "deleteme-test", la ausencia de descargas y la falta de benchmarks sugieren que no es un modelo validado para producción.
- Sin soporte documentado de tool calling ni agentes tras la abliteration: no se garantiza que estas capacidades del base se mantengan.

## Enlaces

- Hugging Face: https://huggingface.co/flaviojoshua/deleteme-test
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
