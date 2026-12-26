# kekj/psionic-qwen4-abliterated-gguf

## Resumen

`kekj/psionic-qwen4-abliterated-gguf` es una conversión a formato GGUF del adaptador (LoRA PEFT) publicado por OpenAgents sobre el modelo base `Qwen/Qwen4-35B-A3B`, un MoE de Qwen con 35 000 millones de parámetros totales y unos 3000 millones activos por token. El adaptador aplica una modificación de tipo "abliterated" mediante un LoRA quirúrgico que elimina la capa de rechazo del modelo original, de modo que el resultado es un modelo sin censura orientado a generación de texto y razonamiento.

El repositorio lo mantiene el usuario `kekj` y su aportación diferencial respecto al adaptador original es doble: la conversión a GGUF (necesaria para ejecutar el modelo en llama.cpp u Ollama) y la corrección de un etiquetado incorrecto en las proyecciones QKV que afectaba a la conversión, con el script de corrección incluido en el propio repo. La licencia declarada es Apache 2.0 y el idioma declarado es únicamente inglés.

Su relevancia es acotada: se trata de una publicación reciente (diciembre de 2026) con 0 descargas y 0 likes, y el README no aporta detalles sobre el proceso de entrenamiento, los datos usados ni resultados de evaluación. Debe tratarse, por tanto, como una variante experimental dirigida a entornos de investigación o despliegue local de modelos sin censura y no como un release con garantías de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base `Qwen/Qwen4-35B-A3B`; la model card no detalla la arquitectura) |
| Parametros totales | No disponible (el modelo base Qwen4-35B-A3B indica 35B en el nombre, pero el autor no publica el dato verificado) |
| Parametros activos | No disponible (el sufijo A3B del modelo base sugiere ~3B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo incluye un fichero GGUF; no se listan niveles concretos como Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión del adaptador PEFT/LoRA) |

Otros datos del repo: tamaño del repositorio 0,1 GB, pipeline `text-generation`, librería `peft`, creado el 2026-12-26 y actualizado el mismo día.

## Arquitectura y entrenamiento

El repositorio no es un modelo entrenado desde cero, sino una conversión a GGUF de un adaptador LoRA publicado por OpenAgents sobre el modelo MoE `Qwen/Qwen4-35B-A3B`. La etiqueta `base_model_relation: adapter` confirma que el artefacto original es un adaptador PEFT, y las etiquetas `surgical-lora`, `lora`, `peft` y `abliterated` apuntan a una modificación localizada de pesos orientada a eliminar la conducta de rechazo del modelo base. El proceso de abliteración y el entrenamiento del adaptador no están documentados en el README.

La aportación técnica documentada del repositorio es la conversión a GGUF y la corrección de un error de etiquetado en las proyecciones QKV ("fixed issue of mislabeled qkv"), junto con el script de corrección incluido en el propio repositorio. No hay información sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones de arquitectura más allá de las heredadas del modelo base. Las etiquetas `reasoning`, `openagents` y `confidential-cloud` sugieren un contexto de uso en agentes y despliegue en nube confidencial, sin más detalle disponible.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4 MoE y del ajuste con etiqueta `reasoning`.
- Comportamiento "uncensored" / "abliterated": el adaptador elimina o reduce los mecanismos de rechazo del modelo base.
- Conversión a GGUF para ejecución local en llama.cpp, Ollama u otros runtimes compatibles.
- Idiomas: únicamente inglés declarado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles (la etiqueta `reasoning` y `openagents` no van acompañadas de documentación).
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- **Evaluación de seguridad y red-teaming**: el modelo, al estar abliterado, sirve para probar políticas de filtrado y medir la eficacia de guardarraíles externos frente a un modelo deliberadamente sin alineación de rechazo, desplegado en local vía GGUF.
- **Generación de texto creativo sin restricciones en entornos de investigación**: útil para proyectos de escritura creativa o estudios sobre sesgo y seguridad donde se necesita un modelo que no rechace peticiones, ejecutado en llama.cpp junto con controles propios.
- **Investigación sobre abliteración y LoRA quirúrgico**: comparar el comportamiento del adaptador sobre Qwen4-35B-A3B frente al modelo base permite estudiar el impacto de esta técnica en razonamiento y calidad, aunque no hay benchmarks publicados.
- **Despliegue local como asistente en una estación de trabajo**: el formato GGUF permite cargar el modelo en llama.cpp u Ollama en una máquina con GPU de gama alta o memoria unificada, siempre que se respalde una capa adicional de moderación propia.
- **Integración en pipelines experimentales de razonamiento**: el carácter MoE heredado del modelo base y la etiqueta `reasoning` permiten usar el modelo en tareas de cadena de pensamiento, evaluando la degradación introducida por el LoRA respecto al base.
- **Reproducción de la conversión GGUF**: el script de corrección de QKV incluido en el repo sirve como referencia para otros desarrolladores que quieran convertir adaptadores LoRA de Qwen4 MoE a GGUF sin arrastrar el error de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El tamaño del repo (0,1 GB) corresponde al adaptador convertido o a una parte del artefacto, no al modelo completo; no debe usarse para inferir la VRAM necesaria.
- **GPU recomendadas**: no disponibles para el modelo final. A modo de referencia orientativa, un MoE de ~35B totales con ~3B activos requiere cargar en memoria todos los pesos, por lo que en GGUF cuantizado a 4 bits rondaría aproximadamente 18-20 GB de VRAM; este cálculo es una estimación no verificada en el repo.
- **Cabe en GPU de consumo**: no disponible; dependerá del nivel de cuantización del GGUF y de la VRAM. Con un nivel de 4 bits podría plantearse en tarjetas de 24 GB (RTX 4090 o similar), extremo no confirmado por el autor.
- **Opciones de despliegue**: llama.cpp, Ollama u otros runtimes compatibles con GGUF. vLLM y TGI no aparecen documentados para este artefacto.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kekj/psionic-qwen4-abliterated-gguf | No disponible (base Qwen4-35B-A3B) | No disponible | Apache 2.0 | GGUF (LoRA convertido) | HF, 0 descargas |
| OpenAgents/psionic-qwen4-abliterated | No disponible | No disponible | No disponible | PEFT/LoRA (adaptador) | HF |
| Qwen/Qwen4-35B-A3B | 35B totales (según nombre), ~3B activos (según nombre) | No disponible | No disponible en la información | Safetensors (probable) | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes ni de otras alternativas de la categoría "qwen4 abliterated" en la información proporcionada.

## Limitaciones y advertencias

- **Ausencia total de documentación técnica**: el README solo indica la conversión GGUF y la corrección de QKV; no hay datos de entrenamiento, evaluación ni arquitectura detallada.
- **Modelo abliterated**: se ha eliminado intencionadamente la capa de rechazo, por lo que puede generar contenido sensible o dañino; requiere moderación externa en cualquier uso real, incluso en investigación.
- **Idioma restringido**: solo declarado inglés; no hay evidencia de calidad en castellano.
- **Sin datos de contexto**: no se indica la ventana de contexto efectiva tras el adaptador, lo que dificulta dimensionar aplicaciones de contexto largo.
- **Riesgo de alucinación**: inherente a los modelos de razonamiento y no evaluado por el autor; no hay benchmarks que lo cuantifiquen.
- **Licencia Apache 2.0**: permite uso comercial con atribución, pero la licencia del modelo base (`Qwen/Qwen4-35B-A3B`) debe verificarse por separado antes de usarlo en producción, ya que no aparece declarada en esta model card.
- **Fiabilidad de la conversión**: la presencia de un error de etiquetado QKV corregido manualmente sugiere que el artefacto no ha pasado por una validación exhaustiva; conviene probar el resultado antes de integrarlo.
- **Métricas nulas**: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.

## Enlaces

- [kekj/psionic-qwen4-abliterated-gguf en Hugging Face](https://huggingface.co/kekj/psionic-qwen4-abliterated-gguf)
- [OpenAgents/psionic-qwen4-abliterated](https://huggingface.co/OpenAgents/psionic-qwen4-abliterated)
- [Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
