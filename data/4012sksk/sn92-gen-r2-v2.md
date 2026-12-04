# 4012sksk/sn92-gen-r2-v2

## Resumen

sn92-gen-r2-v2 es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario 4012sksk en Hugging Face. Se distribuye en formato safetensors con un total de 31.273.088.876 parámetros (aproximadamente 31,3 mil millones), lo que lo sitúa en la categoría de modelos de tamaño medio-grande. El repositorio ocupa 62,6 GB, coherente con pesos en precisión de 16 bits para ese número de parámetros. El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo.

La información pública disponible es muy escasa. La model card no aporta detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto, idiomas soportados ni resultados de evaluación. El tag "gemma4" sugiere un linaje basado en la familia Gemma de Google, aunque no se confirma en la documentación. El modelo base declarado es karpo-decision-31B, de MachinePulseAI, del que tampoco hay información verificable en la ficha.

Su relevancia actual es limitada desde el punto de vista de evaluación técnica: sin benchmarks, sin model card detallada y con cero descargas, no es posible validar su calidad ni su comportamiento en producción. Se documenta aquí como ficha de referencia, advirtiendo de que la mayor parte de los datos técnicos no están disponibles públicamente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag "gemma4" sugiere linaje Gemma; sin confirmar) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo. El tag "gemma4" en Hugging Face apunta a un posible linaje basado en la familia Gemma 4 de Google, y el modelo base declarado es MachinePulseAI/karpo-decision-31B, un fine-tune previo del que tampoco se documentan detalles. El número de parámetros (31,3 B) es consistente con un transformer denso de escala media-grande, pero no se confirma si emplea mezcla de expertos (MoE), atención lineal u otra variante.

Tampoco se documentan los datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, uso de RLHF/DPO, ni innovaciones técnicas como decodificación especulativa. El nombre del repositorio ("sn92-gen-r2-v2") sugiere una segunda revisión de un ajuste generativo, pero es una inferencia no verificada. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable por tratarse de un modelo de lenguaje de 31 B, pero no documentada explícitamente.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Etiquetas think: la model card no las menciona.

## Casos de uso

Dado que no hay documentación sobre capacidades, contexto ni evaluación, los casos de uso solo pueden plantearse de forma hipotética y condicionada a una validación previa por parte del equipo que lo adopte:

- Experimentación e investigación: serviría como base para comparar fine-tunes sobre el mismo modelo base (karpo-decision-31B) en tareas de generación, siempre que se realice una evaluación propia antes de cualquier uso real.
- Ajuste fino adicional: al estar bajo licencia Apache 2.0 y en safetensors, puede reentrenarse o adaptarse con LoRA/QLoRA para dominios específicos, aunque sin conocer su contexto máximo ni su calidad base el punto de partida es incierto.
- Generación de texto asistida en entornos controlados: podría emplearse en tareas de redacción o resumen internas, pero requeriría medir antes la tasa de alucinación y la cobertura idiomática.
- Prototipado de pipelines de inferencia: útil para probar infraestructura (vLLM, TGI) con un modelo de 31 B, no tanto por su calidad como por su tamaño representativo.
- Evaluación comparativa de fine-tunes: como muestra adicional en estudios sobre linajes de modelos (karpo-decision-31B → sn92-gen-r2-v2) para analizar cómo evolucionan los ajustes.
- Docencia y formación: ejemplo de repositorio gated con licencia permisiva pero documentación mínima, útil para enseñar a auditar model cards antes de desplegar.

En ningún caso se recomienda su uso en producción sin una evaluación exhaustiva previa, dado que no hay benchmarks ni model card detallada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,3 B parámetros, en FP16 se necesitan aproximadamente 62,6 GB de VRAM (coincide con el tamaño del repo); en cuantización de 8 bits, ~31 GB; en 4 bits, ~16-18 GB.
- GPU recomendadas: para FP16, A100 80 GB o H100 80 GB (una sola GPU); para 8 bits, A100 40 GB o dos RTX 4090; para 4 bits, una RTX 4090 (24 GB) o RTX 3090 es viable.
- Cabe en consumer GPU: sí, en cuantización de 4 bits (RTX 4090/3090). No cabe en FP16 en ninguna consumer GPU actual.
- Opciones de despliegue: vLLM, TGI y llama.cpp (requiere convertir safetensors a GGUF, no hay GGUF publicado). Ollama también sería posible tras conversión.
- Latencia y throughput estimados: no disponibles (no hay datos publicados).

## Comparativa con modelos similares

No se dispone de información suficiente para comparar con alternativas de forma rigurosa, ya que no hay benchmarks ni especificaciones de contexto. A modo orientativo por tamaño:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sn92-gen-r2-v2 | ~31,3 B | no disponible | Apache 2.0 | Gated en HF |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B (presumible) | no disponible | no disponible | no disponible |
| Gemma 2 27B (referencia de tamaño similar) | 27 B | 8K | Gemma license | Público |
| Qwen2.5 32B (referencia de tamaño similar) | 32,5 B | 128K | Apache 2.0 | Público |

La comparación con Gemma 2 27B y Qwen2.5 32B es solo por escala de parámetros; no implica equivalencia de rendimiento, que en el caso de sn92-gen-r2-v2 no está documentado.

## Limitaciones y advertencias

- Ausencia total de benchmarks y model card detallada: no es posible evaluar su calidad, su tasa de alucinación ni su comportamiento en tareas concretas.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe ni calidad en castellano.
- Longitud de contexto desconocida: limita el diseño de aplicaciones con documentos largos o conversaciones multi-turno extensas.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción a la adopción y a la reproducibilidad.
- Cero descargas y cero likes: sin validación por parte de la comunidad; no hay evidencia de uso real.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base (karpo-decision-31B) podría tener condiciones adicionales no verificadas; conviene revisar su licencia antes de explotarlo comercialmente.
- Riesgo de sesgos y alucinaciones: no evaluado; cualquier despliegue debe incluir filtros y evaluación propia.
- Fecha de creación futura (2026-12-03): dato atípico en los metadatos que conviene verificar antes de confiar en la trazabilidad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/4012sksk/sn92-gen-r2-v2
- Modelo base declarado: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
