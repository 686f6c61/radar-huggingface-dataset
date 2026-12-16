# cbrigance/granite-4.2-8b-heretic

## Resumen

Granite-4.2-8b-heretic es un ajuste fino (finetune) del modelo base ibm-granite/granite-4.2-8b, publicado por el usuario cbrigance en Hugging Face. Se trata de una variante "abliterated", es decir, un modelo al que se le ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para reducir los mecanismos de negativa aprendidos durante el alineamiento. El resultado es un modelo conversacional con menos restricciones a la hora de responder a peticiones que el modelo base rechazaria.

El modelo conserva la arquitectura y el tamano del Granite 4.2 de 8B de IBM, con aproximadamente 8.790 millones de parametros y pesos en formato safetensors. La model card lo etiqueta como "not-for-all-audiences" y "heretic", lo que indica que su uso esta pensado para investigacion sobre alineamiento y seguridad, no para despliegues comerciales sin evaluacion previa. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha radica en que documenta una practica creciente en la comunidad open source: la publicacion de variantes sin censura de modelos alineados para estudiar el comportamiento de los mecanismos de rechazo y sus efectos secundarios. Al estar basado en Granite 4.2, hereda las capacidades del modelo de IBM, aunque con las advertencias propias de un modelo abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Granite 4.2 de IBM; detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 8.791.592.960 (~8,79 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 27,5 GB |
| Modelo base | ibm-granite/granite-4.2-8b |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un finetune del Granite 4.2 de 8B de IBM, por lo que su arquitectura subyacente es la del transformer de Granite 4.2. La informacion proporcionada no detalla el numero de capas, cabezas de atencion, dimensiones ocultas ni la funcion de activacion, por lo que estos datos deben consultarse en la model card del modelo base. Tampoco se especifica si Granite 4.2 emplea tecnicas como atencion lineal, decodificacion especulativa o alguna variante hibrida.

El ajuste realizado por cbrigance consiste en una ablacion de direcciones de rechazo ("abliterated" / "heretic"). Esta tecnica identifica direcciones en el espacio de activaciones correlacionadas con respuestas de negativa y las elimina o proyecta fuera, de modo que el modelo pierde parte de su tendencia a rechazar peticiones. No se dispone de informacion sobre el dataset usado para el ajuste, el numero de pasos, la tasa de aprendizaje ni si hubo entrenamiento adicional con RLHF o DPO. Tampoco se indica si el procedimiento de ablacion afecto a capas concretas o a todas las capas del modelo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Granite 4.2.
- Razonamiento y respuesta a instrucciones, con la salvedad de que el alineamiento de seguridad esta parcialmente desactivado.
- Capacidad de mantener conversaciones multi-turno (herencia del modelo base; sin datos especificos de contexto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Comportamiento "sin censura" en temas que el modelo base rechazaria, como consecuencia directa de la ablacion.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como se distribuyen las direcciones de rechazo en el espacio de activaciones y que efectos tiene su eliminacion sobre el comportamiento general, comparando respuestas con el modelo base Granite 4.2.
- Evaluacion de robustez de filtros de contenido: sirve como caso de prueba para medir si los sistemas de moderacion externos detectan respuestas que el modelo alineado original habria rechazado.
- Red teaming controlado: investigadores pueden usar la variante para generar respuestas que el modelo base no produciria y analizar patrones de riesgo en un entorno aislado.
- Analisis de degradacion de capacidades: al comparar benchmarks entre el modelo base y la variante abliterated se puede cuantificar cuanto rendimiento se pierde (o se gana) al eliminar el alineamiento de seguridad.
- Generacion de texto creativo sin restricciones en entornos de investigacion: para estudiar el impacto de la censura en tareas creativas como narrativa o dialogos, siempre con las advertencias de uso responsable.
- Desarrollo de tecnicas de "re-alineamiento": el modelo puede servir como punto de partida para experimentos de re-entrenamiento de seguridad y comparar metodologias de restauracion de rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en safetensors de ~8,79 B parametros, en precision completa (fp32) se necesitarian aproximadamente 35 GB; en bf16/fp16 unos 17,6 GB; en cuantizacion de 8 bits unos 8,8 GB; en 4 bits unos 4,4 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: para bf16 sin cuantizar, GPUs con 24 GB o mas como RTX 4090, A10G, L4 o A100 40GB; para cuantizacion 4/8 bits, GPUs consumer con 8-12 GB como RTX 3060 12GB o RTX 4070.
- Cabe en GPU consumer: si, en configuraciones cuantizadas (4 u 8 bits) en GPUs con 8 GB o mas de VRAM.
- Opciones de despliegue: al ser un modelo de transformers con safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y transformers con accelerate. No se confirma que existan conversiones GGUF publicadas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| cbrigance/granite-4.2-8b-heretic | ~8,79 B | No disponible | Apache 2.0 | Gated | Variante abliterated de Granite 4.2 8B |
| ibm-granite/granite-4.2-8b | ~8,79 B (segun modelo base) | No disponible | Apache 2.0 | Publico (segun modelo base) | Modelo original alineado de IBM |
| Otras variantes abliterated de modelos 7-8B (p. ej. Llama o Mistral abliterated) | ~7-8 B | Variable | Variable | Variable | Categoria similar; datos concretos no disponibles en la informacion proporcionada |

La comparativa directa con el modelo base es la mas relevante: misma arquitectura, mismo tamano y misma licencia, con la diferencia de que la variante heretic ha eliminado parte del alineamiento de seguridad. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated, puede producir contenido que el modelo base rechazaria; no se ha evaluado el impacto de la ablacion sobre sesgos sociales o de otro tipo.
- Riesgo de alucinacion: no se ha medido el efecto de la ablacion sobre la tendencia a alucinar; se espera un comportamiento similar al del modelo base, pero sin datos confirmados.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada en la informacion proporcionada.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero la etiqueta "not-for-all-audiences" y el acceso gated indican que el autor no recomienda su uso sin evaluacion previa; el uso comercial de un modelo sin alineamiento de seguridad puede implicar riesgos legales y reputacionales.
- Caveat para produccion: no se recomienda desplegar esta variante en aplicaciones orientadas al usuario sin filtros de contenido externos y sin una evaluacion de seguridad especifica. El acceso gated implica que cualquier uso requiere aceptar las condiciones del repositorio.
- El repositorio no incluye resultados de benchmarks ni documentacion sobre el procedimiento de ablacion, lo que dificulta reproducir el ajuste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cbrigance/granite-4.2-8b-heretic
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Articulo referenciado en los tags (arXiv:2406.11717): https://arxiv.org/abs/2406.11717
